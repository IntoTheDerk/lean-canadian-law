# Independent second reading: interprovincial transfers

- **Reviewer:** independent blind field-by-field reading, OpenAI Codex GPT-6 Luna
- **Date:** 2026-12-19
- **Layer:** second-reading. The block entry on `main` records no drafter model family, so the layer is second-reading under the registry rule.
- **Source:** Criminal Code C-46, point-in-time 2026-07-18, Justice Canada XML commit `855cdfc65207a6906c414e09a77d7f93267c5356`; EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.
- **Scope:** all 16 rules and eight fields per rule (128 field verdicts).

## Findings

120 fields were marked `ok`; eight were marked `contestable`; none were marked `wrong` or `missing`. The four bilingual questions below account for all eight contestable field calls. Each is already flagged in the corresponding rule text, but remains outcome-sensitive and merits adjudication before relying on the rule in a case that turns on it.

| Rule | Fields | Quoted phrase | Question left open |
|---|---|---|---|
| CC-672.86-1 | statement, conditions | “le fonctionnaire que désigne l’un ou l’autre” | Whether the French officer designation allows one officer to provide both provinces’ consents, while English states each side’s authorization separately. |
| CC-672.86-2.1 | statement, conditions | “aux fins de garde”; “en liberté” | Whether custody can be the sole French recommendation purpose, and whether the French status term has the same scope as “not detained in custody.” |
| CC-672.88-1-DUTIES | statement, conditions | “shall perform the duties”; “peut exercer toutes les attributions” | The English mandatory duty and the French permissive formulation do not have an agreed shared modal effect. |
| CC-672.89-1-DUTIES | statement, conditions | “shall continue to perform the duties”; “peut continuer à exercer les attributions” | The same modal divergence affects the sending Board’s continuing duties. |

These are disagreements with the earlier same-family second reading, which recorded the affected fields as passing while noting the language differences and reservations. The earlier run’s reservations are retained in the encoded statements; this run records the fields as contestable pending Layer 6 adjudication. No rule changes are proposed.

The kinds, actors, empty amounts and formulas, override edges, and definition links were judged consistent with the cited operative text and rule-shape contract. The cross-reference and transfer limitations, including the distinct functions in ss. 672.88 and 672.89, were checked per rule. No case law or external guidance was used.

## Mechanical checks

- `python3 tools/check_golden.py --committed-only`: passed, zero faults.
- `python3 tools/check_counts.py`: passed.
- Block checker: 16 rules; 5 edges (2 resolved, 3 marked unencoded); 50 definition links; 25 prose conditions; 3 combinations; 13 golden assertions; quote, override-word and section checks passed.
- `tools/accounting.py`: two `subject to` hits on CC-672.86-3 and CC-672.86-3-b. These match the documented false positives: the phrase qualifies attendance conditions and does not override another provision. No formula variables file exists for this block.
- Comparator and boundary checks: not applicable; the block has no typed formulas.
- `lake env lean CaLaw/Rules/CcMentalDisorderInterprovincialTransfers.lean`: passed. Full `lake build CaLaw`: passed (253 jobs). No `sorry` or `native_decide` found in the slice.

## Gap calls and escalations

The French officer-designation question, the additional French custody purpose/status wording in s. 672.86(2.1), and the modal divergence in the duties provisions are recorded as gap calls/escalations in the raw JSON. Other case-specific dispositions, authority capacity, agreement validity, and the legal effects of provisions outside the encoded closure remain outside this review.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The French version was checked for all four provisions above and is therefore not listed as unchecked.

## Artifact

Raw field verdicts: `verifications/cc-mental-disorder-interprovincial-transfers/openai-codex-gpt-6-luna-2026-12-19.json`.
