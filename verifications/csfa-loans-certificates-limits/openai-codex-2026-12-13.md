# Cross-family Blind Bilingual Judging — `csfa-loans-certificates-limits`

- **Judge:** lawyer agent, OpenAI Codex (OpenAI GPT-6; fresh-context packet-only cross-family judge)
- **Date:** 2026-12-13
- **Layer:** `cross-family-judge` — main registry notes identify the drafter as Muse Spark; the registry notes identify Muse Spark as the drafter family.
- **Statement hash:** `stmt-5795a388` (verified in the block entry in `docs/rules-blocks.json` on main)
- **Source:** Canada Student Financial Assistance Act (`S-22.7`), Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`, EN and FR, `lims:pit-date 2026-03-26`, `lims:current-date 2026-03-31`.
- **Scope:** 35 of 35 rules and 280 of 280 fields; bilingual pass for every rule.
- **Packet:** [openai-codex-2026-12-13-packet.json](openai-codex-2026-12-13-packet.json)

## Summary

- **Rules `ok` on all 8 fields:** 22 / 35
- **Field verdicts:** 256 `ok`, 0 `wrong`, 0 `missing`, 24 `contestable`; all contestable fields have quoted anchors in the raw record.
- **Bilingual review:** 23 agree, 5 diverge with a shared meaning, 1 English-only definition, 6 diverge and require adjudication.

The contestable fields are: `CSFA-D-DESIGNATED-INSTITUTION.statement`; `CSFA-12-4.statement`, `.conditions`, `.formula`; `CSFA-12-5.kind`, `.formula`; `CSFA-12-6.statement`, `.conditions`; `CSFA-12-7.statement`, `.conditions`; `CSFA-14-3.statement`; `CSFA-14-4.formula`; `CSFA-14-5.formula`; `CSFA-D-NET-COSTS.statement` and `.formula`; `CSFA-D-NET-PER-CAPITA-COSTS.formula`; `CSFA-D-TOTAL-PROG-NET-COSTS.statement` and `.formula`; `CSFA-14-7.statement`, `.conditions`, `.overrides`; and `CSFA-14-8.statement`, `.conditions`, `.formula`.

## Main escalations

- **Section 12(5) kind:** “may be adjusted annually” supports a discretionary permission/power reading; the annual escalator clause also supports a computation/definition reading. This changes whether the record represents a power or defines the amount calculation.
- **Bilingual scope in ss. 12(4), 12(6), and 12(7):** English expressly ties some maxima to certificates of eligibility and excludes loans under subsections (4) and (6); corresponding French wording is shorter or uses “toute autre aide financière.” The applicable loan and assistance classes turn on this reading.
- **Section 14(3):** English describes a province that is not participating but later wishes to participate; French also refers to provinces that “ne participent pas depuis le début” and those that wish to re-enter.
- **Section 14(7):** English says equivalence “in relation to the matter in question”; French says “dans chacun des domaines visés.” The languages may set different tests. The `exception` edge for “only if” also needs adjudication against a `subjectTo` reading.
- **Section 14(8):** English has the counterfactual “would, but for this subsection”; French states only “est négatif.” The scope of the floor may differ.
- **Sections 14(6) and 14(8) formula interaction:** Section 14(6) states “the amount determined by the formula (A + B) - (C + D),” while s. 14(8) separately says a negative result “is deemed to be zero.” One reading composes the floor into the final net-cost formula; another keeps the raw subtraction in the definition and locates the deeming solely in s. 14(8). This is a contestable rule-modeling question, distinct from the comparator scan’s documented C3 limitation.

Other formula limitations are recorded as gap calls: regulations supply the s. 12 prescribed amounts and escalator formula; s. 14(4) uses yearly escalator values; and the formula language cannot directly express division of computed amounts.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: passed; 0 faults.
- `python3 tools/check_counts.py`: passed.
- `tools/accounting.py`: 35 rules, 0 unaccounted items.
- `tools/comparators.py`: four C3 flags, on the two s. 14(6) formulas in EN and FR. The main registry documents these exact flags as the known cross-subsection floor scan false positives because s. 14(8) supplies the floor.
- `tools/boundary.py`: generated 8 theorems over 4 formula rules; no generated case discriminates the comparator nodes. The existing registry records the boundary suite as passing.
- A targeted `lake env lean` invocation waited on the shared LeanLawBar build slot and was interrupted without a compiler result. No Lean or rule files were changed; the current registry notes list the slice theorems as by `decide` and the boundary suite as passing.

## Not checked

Case law, guidance divergence, provisions outside the closure (including regulations and external Acts), and versions after the pinned date. The French statutory text was read for all rules.

This is a verification-only run. No rules were changed. There are no CBCA, provincial Securities Act, corporate tax, or BIA intersections in this student-loan block.
