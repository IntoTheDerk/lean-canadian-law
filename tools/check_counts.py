#!/usr/bin/env python3
"""Check that results/counts.json agrees with the results CSVs.

This is the consistency gate CI can run from committed files
alone (the source XML and the generator cache are not in the
repo, so a full regeneration is a maintainer step; see
CONTRIBUTING.md). Counts that exist only in counts.json
(sections, subdivisions, tombstones) cannot be recounted here
and are reported as unchecked, not passed.
"""
import csv
import json
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rows(name):
    with open(os.path.join(ROOT, "results", name),
              encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    counts = json.load(open(os.path.join(ROOT, "results",
                                         "counts.json"),
                            encoding="utf-8"))
    problems = []

    def expect(label, got, want):
        if got != want:
            problems.append(f"{label}: counts.json {want} != "
                            f"CSV recount {got}")

    internal = rows("faults-internal.csv")
    expect("internal faults", len(internal), counts["faults"]["internal"])
    cross = rows("cross-refs.csv")
    expect("cross references", len(cross), counts["crossRefs"]["resolves"])
    outcomes = Counter(r["outcome"] for r in cross)
    if set(outcomes) != {"resolves"}:
        problems.append(f"cross-refs outcomes not all 'resolves': "
                        f"{dict(outcomes)}")
    tagged = counts["internalRefs"] + len(cross)
    external_faults = rows("faults-external.csv")
    expect("external faults", len(external_faults),
           counts["faults"]["external"])
    def ext_kind(target):
        if target == "":
            return "missingLink"
        if target in ("gazette", "const"):
            return target
        return "notInIndex"
    kinds = Counter(ext_kind(r["target"]) for r in external_faults)
    for kind, want in counts["faults"]["externalBreakdown"].items():
        expect(f"external faults kind {kind}", kinds.get(kind, 0), want)
    defrefs = rows("faults-defRefs.csv")
    expect("definition faults", len(defrefs), counts["faults"]["defRefs"])
    expect("duplicates", len(rows("duplicates.csv")),
           counts["faults"]["duplicates"])
    expect("divergences", len(rows("divergences.csv")),
           counts["divergences"])
    expect("historical differences", len(rows("historical-differences.csv")),
           counts["historicalDifferences"])
    expect("tagging gaps", len(rows("tagging-gaps.csv")),
           counts["taggingGaps"])
    block = rows("block-refs.csv")
    expect("block references", len(block),
           sum(counts["blockRefs"].values()))
    bk = Counter(r["kind"] for r in block)
    for kind, want in counts["blockRefs"].items():
        expect(f"block references kind {kind}", bk.get(kind, 0), want)
    quoted = rows("quoted-refs.csv")
    expect("quoted references", len(quoted),
           sum(counts["quotedRefs"].values()))
    qk = Counter(r["kind"] for r in quoted)
    for kind, want in counts["quotedRefs"].items():
        expect(f"quoted references kind {kind}", qk.get(kind, 0), want)
    table = rows("table-refs.csv")
    expect("table references", len(table), counts["tableRefs"]["total"])
    unres = sum(1 for r in table
                if r["resolves_against_host"] == "no")
    expect("table references unresolved", unres,
           counts["tableRefs"]["unresolved"])
    expect("url references", len(rows("url-refs.csv")), counts["urlRefs"])
    if problems:
        print(f"COUNTS CHECK FAILED: {len(problems)} problem(s)")
        for p in problems:
            print(" -", p)
        return 1
    print("COUNTS CHECK PASSED: counts.json agrees with every "
          "recountable CSV (sections, subdivisions and tombstones "
          "exist only in counts.json and are unchecked here)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
