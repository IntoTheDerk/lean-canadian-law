"""Generate federal coverage from a fresh successful Semantica run."""
from collections import Counter
import json
from pathlib import Path
import re
import sys

if __package__:
    from .semantic_ci_verdict import REQUIRED
else:
    from semantic_ci_verdict import REQUIRED


def read(path):
    return json.loads(Path(path).read_text())


def inventory():
    registry = {b["id"]: b["act"] for b in read("docs/rules-blocks.json")["blocks"]}
    pilots = read("results/f6-rules.json")
    files = {"pilot-cc": pilots["C-46"], "pilot-ita": pilots["I-3.3"]}
    for path in Path("results").glob("*-rules.json"):
        block = path.name.removesuffix("-rules.json")
        if block != "f6":
            files["ita-cwb" if block == "stage1-cwb" else block] = read(path)
    # Match every block to one generated Lean module, including shared IDs.
    modules = Counter()
    for directory in ("Rules", "CaLaw/Rules"):
        for path in Path(directory).glob("*.lean"):
            ids = re.findall(r'\bid\s*:=\s*"([^"]+)"', path.read_text())
            if ids:
                modules[tuple(sorted(ids))] += 1
    blocks = {}
    for block, rows in files.items():
        ids = sorted(r["id"] for r in rows)
        if not ids or len(ids) != len(set(ids)) or not modules[tuple(ids)]:
            raise ValueError(f"{block}: inconsistent Lean and results inventory")
        modules[tuple(ids)] -= 1
        blocks[block] = (registry[block], set(ids))
    if any(modules.values()):
        raise ValueError("Lean rules without a results block")
    return blocks


def report(rows):
    bindings = read("semantic/bindings.json")
    targets = read("semantic/targets.json")
    for entries in (bindings, rows):
        if Counter(r["semantic_id"] for r in entries) != Counter(REQUIRED):
            raise ValueError("expected one entry per required binding")
    if set(targets) != REQUIRED or any(
        r["state"] != "VERIFIED" or r["action"] != "verified" for r in rows
    ):
        raise ValueError("expected fresh VERIFIED verdicts for all targets")
    blocks = inventory()
    bundles = {d["interpretation_bundle_id"]: d for d in
               (read(p) for p in Path("semantic/interpretations").glob("*.json"))}
    covered = set()
    checks = []
    for binding in bindings:
        sid = binding["semantic_id"]
        target = targets[sid]
        block, rule = target["block"], target["rule"]
        if rule is not None:
            if rule not in blocks[block][1]:
                raise ValueError(f"{sid}: missing encoded rule")
            covered.add((block, rule))
        bundle = bundles[binding["interpretation_bundle_id"]]
        pins = [dict(source_id=s["source_id"], language=s["language"], sha256=s["sha256"],
                     revision=bundle["snapshot_revision"]) for s in bundle["spans"]]
        if pins != binding["sources"] or {p["language"] for p in pins} != {"en", "fr"}:
            raise ValueError(f"{sid}: inconsistent bilingual pins")
        checks.append(dict(semantic_id=sid, **target, verdict="VERIFIED",
                           scope=binding["expected_scope"], unresolved=bundle["unresolved"]))
    detail = []
    acts = {}
    for block, (act, ids) in sorted(blocks.items()):
        count = sum((block, rule) in covered for rule in ids)
        detail.append(dict(act=act, block=block, encoded=len(ids), verified=count))
        totals = acts.setdefault(act, dict(encoded=0, verified=0))
        totals["encoded"] += len(ids)
        totals["verified"] += count
    instruments = read("results/counts.json")["instruments"]
    regs = {"SOR/2002-184" for block in blocks if block.startswith("pcmltfr-")}
    return dict(schema="calaw-semantic-coverage/2", snapshot=Path("docs/source-commit.txt").read_text().strip(),
                totals=dict(encoded=sum(a["encoded"] for a in acts.values()), verified=len(covered),
                            bindings=len(checks)), instruments=dict(acts_with_rules=len(acts),
                acts=instruments["en-acts"], regulations_with_rules=len(regs), regulations=instruments["en-regs"]),
                acts=dict(sorted(acts.items())), blocks=detail, checks=checks)


def markdown(data):
    t, i = data["totals"], data["instruments"]
    lines = ["# Federal semantic coverage", "",
             f"**{t['verified']:,} of {t['encoded']:,} encoded rules** have a proof at the stated scope "
             f"across {t['bindings']} verified bindings. Each block and rule ID counts once. "
             "Shared definitions in different modules count separately. Findings alone add no rule.", "",
             f"Some rules are encoded in **{i['acts_with_rules']} of {i['acts']:,} Acts** and "
             f"**{i['regulations_with_rules']} of {i['regulations']:,} regulations**. "
             "Each instrument counts once across languages. Presence does not imply complete encoding. "
             "PCMLTFR blocks appear under the parent Act and include SOR/2002-184.", "",
             "[Proof scopes, competing readings and open dependencies](coverage.json) · "
             "[Contributor guide](README.md)", "", "## By Act", "",
             "| Act | Verified | Encoded |", "|---|---:|---:|"]
    for act, a in data["acts"].items():
        lines.append(f"| {act} | {a['verified']} | {a['encoded']} |")
    lines += ["", "## By block", "", "| Block | Verified | Encoded |", "|---|---:|---:|"]
    lines += [f"| {b['block']} | {b['verified']} | {b['encoded']} |" for b in data["blocks"]]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    data = report(read(sys.argv[1])["bindings"])
    output = Path(sys.argv[2] if len(sys.argv) > 2 else "semantic")
    output.mkdir(parents=True, exist_ok=True)
    (output / "coverage.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    (output / "coverage.md").write_text(markdown(data))
