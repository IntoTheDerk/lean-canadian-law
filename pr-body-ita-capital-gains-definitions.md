Closes #1083

Statement hash: stmt-4e9afa92

## What landed

Rules block **ita-capital-gains-definitions** (Income Tax Act, Subdivision c in part), encoded end to end by the house method: generator first (`tools/rules_ita-capital-gains-definitions.py`), statute text from the repo's cached Justice Canada XML (lims:pit-date 2026-06-18), golden cases fixed from the text, slice rendered to `CaLaw/Rules/CapitalGainsDefinitions.lean` and registered in `CaLaw.lean`.

Scope, whole: the s. 54 definitions not in ita-capital-gains-core (exemption threshold, flow-through share class of property, fresh-start date, specified property; "disposition" and "eligible capital property" in s. 54 are repealed tombstones and yield no rules), s. 54.2, and s. 55 (the s. 55(1) definitions, ss. 55(2) to (2.5), the s. 55(3)(a) and (b) exceptions with ss. 55(3.01) and (3.02), ss. 55(3.1) to (3.5), s. 55(4), ss. 55(5)(a) to (f), s. 55(6)). Plus 28 re-encoded closure definitions (s. 248(1), s. 89(1), s. 66(15), s. 249(1), s. 251, s. 110.6(1) terms used by the block and not encoded in any earlier slice). Terms already encoded in ita-capital-gains-core and the other landed slices are relied on, not repeated.

## Counts

- 82 rules (80 definition, 2 exemption)
- 72 override edges: 32 resolved inside the block, 40 marked unencoded
- 182 definition links
- 6 typed Expr formulas
- Closing section in the slice: sectionLabels plus the five kernel theorems (ids_unique, sections_exist, provisions_match_sections, quotes_present, overrides_resolve) and def_links_resolve, all by decide; 15 combination-edge theorems, 11 golden theorems, 2 interaction theorems, and typed CgDefCond predicates for all 82 conditional rules (164 cond cases plus the coverage theorem, 0 prose conditions). The CgDefFact / CgDefCase / CgDefCond machinery is added to `CaLaw/Rules.lean` on the sibling pattern.
- Prose formula debt, named: 5 rules carry their computation in prose because the Expr type cannot state it (ITA-55-2.3, ITA-55-5B, ITA-89-PUC, ITA-89-CDA, ITA-248-TCP); each such statement says so.

## Scans

- Comparator accounting (tools/comparators.py, EN + FR): 6 formula rules, 0 unaccounted items. The one finding (ITA-54-ET bare subtraction under the s. 257 nil floor) was fixed by carrying the formula as an excess node.
- Layer 1 accounting (tools/accounting.py): 82 rules, 22 unaccounted items, all adjudicated in `verifications/ita-capital-gains-definitions/accounting-2026-12-13.md` (9 D1 scanner artifacts, 8 T1 triggers carried in statements, conditions or prose debt, 5 N1 fractions carried as amounts pairs or inside prose-debt totals). Two earlier scan rounds fixed 65 items before adjudication (definition links, deeming edges, the comparator fix).

## Second reading

A separate same-family bilingual pass (Muse Spark, anthropic/claude-fable-5; drafting family Muse Spark, filed openly as a second reading) over all 82 rules and 656 fields, English and French: 77 of 82 rules right on every field (651 ok, 0 wrong, 0 missing, 5 contestable, all the formula field on the prose-debt rules); 0 anchor failures. Bilingual pass: 81 agree, 1 diverge-shared-meaning (s. 54 exemption threshold: EN "on or after August 16, 2011" vs FR "après le 15 août 2011", the same day boundary), 0 diverge-escalate. Artifact: `verifications/ita-capital-gains-definitions/anthropic-claude-fable-5-2026-12-13.md` and `.json`.

## Checks

- `python3 tools/check_design_rules.py`: 0 errors
- `python3 tools/check_counts.py`: passed
- `python3 tools/check_golden.py --committed-only`: passed
- Local Lean build skipped: memory is tight on this VM (about 1.5 GB free); CI does the full build.

## Registry

`docs/rules-blocks.json`: only the ita-capital-gains-definitions entry changed (status done, holder richardsondx, claimIssue 1083, claimedOn 2026-12-13, the second reading in verifications, note ending with the statement hash), verified by parsed diff against the canonical dump.
