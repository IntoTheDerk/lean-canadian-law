"""Compare immutable Justice Canada archives for the completed rules blocks."""
import argparse
import hashlib
import json
import re
import tarfile
import xml.etree.ElementTree as ET
from pathlib import Path

from generate import repeal_only

ROOT = Path(__file__).resolve().parents[1]
LIMS = "{http://justice.gc.ca/lims}"
PIN = (ROOT / "docs/source-commit.txt").read_text().strip()


def paths(code):
    if code == "C.R.C., c. 945":
        return {"en": "eng/regulations/C.R.C.,_c._945.xml",
                "fr": "fra/reglements/C.R.C.,_ch._945.xml"}
    if code.startswith("SOR/"):
        name = code.replace("/", "-")
        return {"en": f"eng/regulations/{name}.xml",
                "fr": f"fra/reglements/{name.replace('SOR-', 'DORS-')}.xml"}
    return {"en": f"eng/acts/{code}.xml", "fr": f"fra/lois/{code}.xml"}


def normalize(node):
    # Keep text order, legal structure, link targets and temporal attributes.
    # Ignore XML identities, pagination and editorial refresh timestamps.
    attrs = sorted((k, v) for k, v in node.attrib.items()
                   if k not in {LIMS + x for x in ("fid", "id", "lastAmendedDate", "current-date")})
    children = [(normalize(c), " ".join((c.tail or "").split())) for c in node]
    return node.tag, attrs, " ".join((node.text or "").split()), children


def status(root):
    if root.find("Repealed") is not None:
        return "repealed"
    if root.get("in-force") == "no":
        return "not-in-force"
    return "consolidated" if root.get("in-force") == "yes" else "unknown"


def parse(raw, path):
    root = ET.fromstring(raw)
    meta = {"path": path, "sha256": hashlib.sha256(raw).hexdigest(),
            "date": root.get(LIMS + "current-date"), "status": status(root)}
    sections = {}
    refs = {}
    placeholders = set()
    for section in root.findall("Body/Section"):
        label = (section.findtext("Label") or "").strip().rstrip(".")
        if not label:
            continue
        encoded = json.dumps(normalize(section), ensure_ascii=False).encode()
        sections.setdefault(label, []).append(hashlib.sha256(encoded).digest())
        body = " ".join("".join(c.itertext()) for c in section
                        if c.tag not in ("Label", "MarginalNote"))
        if repeal_only(body):
            placeholders.add(label)
        for ref in section.iter("XRefInternal"):
            target = re.match(r"^(\d+(?:\.\d+)*[a-zA-Z]?)\b", "".join(ref.itertext()).strip())
            if target:
                refs.setdefault(label, set()).add(target[1])
    for i, schedule in enumerate(root.findall("Schedule")):
        sections[f"schedule-{i}"] = hashlib.sha256(repr(normalize(schedule)).encode()).digest()
    return meta, sections, refs, placeholders


def archive(filename, codes):
    wanted = {path: (code, lang) for code in codes for lang, path in paths(code).items()}
    records = {code: {} for code in codes}
    with tarfile.open(filename, "r|gz") as tar:
        commit = tar.pax_headers["comment"]
        if not re.fullmatch("[a-f0-9]{40}", commit):
            raise ValueError("Expected a GitHub commit archive")
        for member in tar:
            path = member.name.removeprefix("laws-lois-xml-" + commit + "/")
            if path in wanted:
                code, lang = wanted[path]
                records[code][lang] = parse(tar.extractfile(member).read(), path)
    return commit, records


def rule_sections(block, code):
    name = block["id"]
    pilot = name in ("pilot-ita", "pilot-cc")
    stem = "f6" if pilot else "stage1-cwb" if name == "ita-cwb" else name
    file = ROOT / "results" / (stem + "-rules.json")
    if not file.exists():
        return set()
    rules = json.loads(file.read_text())
    if pilot:
        rules = rules[code]
    return {str(r["section"]) for r in rules}


def changes(before, after, sections):
    reasons = set()
    if not sections:
        reasons.add("scope-unmapped")
    for pair in (before, after):
        if set(pair) != {"en", "fr"}:
            return ["source-missing"]
        en, fr = pair["en"][0], pair["fr"][0]
        if not en["date"] or en["date"] != fr["date"] or en["status"] != fr["status"]:
            reasons.add("language-mismatch")
        if en["status"] != "consolidated":
            reasons.add("check-status")
    for lang in before:
        _, old, refs, placeholders = before[lang]
        _, new, new_refs, new_placeholders = after[lang]
        tracked = set(sections)
        old_schedules = {key for key in old if key.startswith("schedule-")}
        new_schedules = {key for key in new if key.startswith("schedule-")}
        for label in sections:
            if label.startswith("Sch."):
                if not old_schedules or not new_schedules:
                    reasons.add(f"{lang}:check-{label}")
                tracked.update(old_schedules | new_schedules)
                continue
            if label not in old or label not in new or label in placeholders | new_placeholders:
                reasons.add(f"{lang}:check-{label}")
            tracked.update(refs.get(label, set()) | new_refs.get(label, set()))
        for label in tracked:
            if old.get(label) != new.get(label):
                reasons.add(f"{lang}:{label}")
    return sorted(reasons)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline")
    parser.add_argument("candidate")
    parser.add_argument("--out", type=Path, default=ROOT / "results/law-history.json")
    args = parser.parse_args()
    registry = json.loads((ROOT / "docs/rules-blocks.json").read_text())
    blocks = [b for b in registry["blocks"] if b["status"] == "done"]
    codes = {b["id"]: ("SOR/2002-184" if b["id"].startswith("pcmltfr-")
                       else b["act"].rsplit("(", 1)[1].rstrip(")")) for b in blocks}
    events = json.loads((ROOT / "docs/law-events.json").read_text())
    dependencies = json.loads((ROOT / "docs/law-dependencies.json").read_text())
    instruments = {key for deps in dependencies.values() for key in deps} | set(codes.values()) | {e["code"] for e in events}
    pin, old = archive(args.baseline, instruments)
    if pin != PIN:
        raise ValueError("Baseline differs from docs/source-commit.txt")
    candidate, new = archive(args.candidate, instruments)
    result = {"baseline": pin, "candidate": candidate, "laws": {}, "blocks": {}}
    for code in sorted(instruments):
        result["laws"][code] = {
            key: {lang: record[0] for lang, record in data[code].items()}
            for key, data in (("baseline", old), ("candidate", new))}
    for block in blocks:
        code = codes[block["id"]]
        reviews = []
        for run in block.get("verifications", []):
            source = str(run.get("sourceVersion", ""))
            pinned = any(pin.startswith(s) for s in re.findall(r"\b[0-9a-f]{7,40}\b", source))
            reviews.append({"date": run.get("date"), "citesBaseline": pinned})
        sections = rule_sections(block, code)
        extra = dependencies.get(block["id"], {})
        reasons = []
        for other, labels in extra.items():
            sections.difference_update(labels)
            reasons.extend(f"{other} · {reason}" for reason in
                           changes(old[other], new[other], set(labels)))
        reasons.extend(changes(old[code], new[code], sections))
        result["blocks"][block["id"]] = {
            "code": code, "reviews": reviews,
            "dependencies": extra, "review": reasons}
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
