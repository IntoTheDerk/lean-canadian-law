#!/usr/bin/env python3
"""Read-only Handover process adapter. Evidence comes from the isolated snapshot."""

import hashlib
import json
import re
import sys
from pathlib import Path

SOURCES = {
    "en": (
        "https://nrc-publications.canada.ca/eng/view/ft/?id=515340b5-f4e0-4798-be69-692e4ec423e8",
        "77c5b044fa90817d852eb5382eb7890179753125b11a9dbf7299609ee256b1a0",
    ),
    "fr": (
        "https://publications-cnrc.canada.ca/fra/voir/td/?id=2dccbff0-9027-4f1d-9c8b-63d0f9713863&dsl=fr",
        "5048e84b8cb3393cbd6e53178ad7b076d2aba0ff64fcc39e81d415c0491147a5",
    ),
}
NBC = {
    "nbc-part3-fire-protection": (
        {"3.2.3": 22},
        ["3.2.3.1.-" + c for c in "ABCDE"] + ["3.2.3.7."],
        "edb2b045d07262022527eaac8dd95869cecb8a26e90b755bfca6cc29d313e973",
    ),
    "nbc-part9-spatial-separation": (
        {"9.10.14": 5, "9.10.15": 5},
        ["9.10.14." + n + ".-" + c for n in "45" for c in "AB"] + ["9.10.15.4."],
        "44962e973a507ada7b2955e07da99b81e82c1a88a00a75aaa98d5f7582e1407b",
    ),
}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def span(value):
    parts = [int(x) for x in value.split("–")]
    require(1 <= len(parts) <= 2 and 0 < parts[0] <= parts[-1] <= 3000, "Invalid range")
    return range(parts[0], parts[-1] + 1)


def verify_nbc(key, raw, pages):
    scope, tables, baseline = NBC[key]
    text = raw.decode()
    # Only locator values can vary without a fresh review of the surrounding prose.
    skeleton = re.sub(r"(?m)^(\| [0-9][^|]+\| )[^|]+\| [^|]+\|", r"\1EN | FR |", text)
    require(
        hashlib.sha256(skeleton.encode()).hexdigest() == baseline,
        "Scope or commentary changed",
    )
    for lang, (url, digest) in SOURCES.items():
        require(url in text and digest in text, "Missing source fingerprint")
        printing = "First Printing" if lang == "en" else "Première impression"
        require(printing in "".join(pages[lang][:5]), "Wrong printing")
    articles, found = [], []
    for line in text.splitlines():
        if not re.match(r"^\| \d", line):
            continue
        label, en, fr, *subject = [x.strip() for x in line.split("|")[1:-1]]
        if subject:
            found.append(label)
            for lang, word, value in (("en", "Table", en), ("fr", "Tableau", fr)):
                locations = span(value)
                require(
                    len(locations)
                    == (2 if label in ("3.2.3.1.-B", "3.2.3.1.-C") else 1),
                    "Wrong table extent",
                )
                for page in locations:
                    require(
                        re.search(
                            r"(?m)^\s*"
                            + word
                            + r"\s+"
                            + re.escape(label)
                            + r"(?:\s|$)",
                            pages[lang][page - 1],
                        ),
                        f"{lang} table {label} on {page}",
                    )
        else:
            prefix, numbers = label.rsplit(".", 1)
            for n in span(numbers):
                article = f"{prefix}.{n}"
                articles.append(article)
                for lang, value in (("en", en), ("fr", fr)):
                    (page,) = span(value)
                    require(
                        re.search(
                            r"(?m)^\s*"
                            + re.escape(article + ".")
                            + r" {2,}(?!Division)[A-ZÉÀ]",
                            pages[lang][page - 1],
                        ),
                        f"{lang} article {article} on {page}",
                    )
    require(
        articles
        == [f"{p}.{i}" for p, count in scope.items() for i in range(1, count + 1)]
        and found == tables,
        "Missing or duplicate locators",
    )
    return f"candidate against en.txt and fr.txt: {len(articles)} articles, {len(found)} tables"


def review(root):
    key = (root / "scope").read_text()
    candidate = (root / "candidate").read_bytes()
    if key in NBC:
        return verify_nbc(
            key,
            candidate,
            {l: (root / (l + ".txt")).read_text().split("\f") for l in SOURCES},
        )
    # Only deterministic builds or independently supplied reference files.
    reference = (root / "reference").read_bytes()
    require(
        reference and candidate == reference, "candidate differs from trusted reference"
    )
    return "candidate matches independent reference byte for byte"


if __name__ == "__main__":
    try:
        result = review(Path(json.load(sys.stdin)["snapshot"]))
        print(json.dumps({"verdict": "PASS", "reason": result}))
    except (ValueError, IndexError, KeyError, OSError) as error:
        print(json.dumps({"verdict": "INCONCLUSIVE", "reason": str(error)}))
