# CPP contributions: independent cross-family verification

## Run metadata

- Reviewer: lawyer agent, OpenAI Codex (gpt-6-luna); date: 2026-12-13.
- Layer: `cross-family-judge`; `main` records the drafter family as Muse, which differs from OpenAI Codex.
- Claim: #44; statement hash: `stmt-0774fcfb` (verified against `docs/rules-blocks.json`).
- Source: Canada Pension Plan, C-8, Justice Canada XML snapshot `855cdfc`, EN and FR, `pit-date` 2024-12-17; all 231 rules reviewed against this pinned version.
- Scope: Part I, ss. 5–41, including the block’s encoded closure rules.

## Results

All 231 rules were reviewed across all eight fields (1,848 field judgments).

| Field verdict | Count |
|---|---:|
| OK | 1,757 |
| Wrong | 26 |
| Missing | 41 |
| Contestable | 24 |

Quote provenance across 231 rules: ok 175, missing 21, wrong 34, contestable 1.

Notable findings include: the s. 4(2) application gate is not an exemption; s. 21.01(2) contains an unsupported literal amount list; ss. 25(12) and 25(13) combine distinct powers/duties; ss. 26.1(2), 35(1), and 38(5) misstate statutory role/kind; and CPP-27.3 cites s. 26.1(3) although the source is s. 26.1(2). These and all other non-OK field verdicts are reasoned and anchored in the raw JSON.

Three statutory calls remain contestable after isolated adjudication: CPP-8-9 (EN/FR cross-reference scope), CPP-40-3 (definition vs application gate), and CPP-40-4 (definition vs application gate; condition trigger separately incomplete). The raw record preserves both readings and their source phrases.

## Prior-run reconciliation

The raw JSON lists every field-level status disagreement with the three available cross-family records: google-gemini-2026-12-11: 469; google-gemini-4-hydrogen-2026-12-11: 393; google-gemini-4-neon-2026-12-11: 136. The earlier second-reading entry on `main` has only aggregate counts and no per-rule raw artifact, so it cannot be reconciled field by field.

## Mechanical and Lean checks

- `check_golden.py --committed-only`: pass.
- `check_counts.py`: pass.
- Accounting checker: skipped; no cpp-contributions accounting variables file exists.
- Comparator: 26 formula rules; two `$40` scanner items are the documented subtraction-operand false positive in s. 34(3).
- Boundary: 63 theorems generated for 26 formula rules; documented coverage gap remains for the sub-$40 comparator flip in s. 34(3).
- Targeted Lean checks for the rule and boundary files: pass; full `lake build CaLaw`: pass (86 jobs).
- `tools/rules_cpp-contributions.py`: 231 rules, 69 override edges; quote, override-word, and section checks passed.

## Not checked

- French version — checked against the pinned French XML.
- Case law.
- Guidance divergence.
- Provisions outside the closure.
- Versions after the pinned date.

Priority intersection: CPP s. 23(2) intersects the Bankruptcy and Insolvency Act and Companies’ Creditors Arrangement Act. No CBCA or provincial Securities Act intersection was identified in this run.

Full rule-by-rule judgments, quoted statutory anchors, bilingual review, quote provenance, disagreements, and escalation records are in the adjacent JSON artifact. No judged rule encoding was modified.
