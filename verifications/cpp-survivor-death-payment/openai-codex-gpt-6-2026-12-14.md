# Independent cross-family verification: cpp-survivor-death-payment

- **Reviewer of record:** independent cross-family lawyer agent, OpenAI Codex (GPT-6)
- **Date:** 2026-12-14
- **Layer:** cross-family-judge
- **Drafter family recorded on main:** Anthropic Claude (Opus 5.5), identified in the block notes as the family of the same-family second readers; this run is from a different family.
- **Statement hash / claim:** `stmt-13410e81`, claim issue #1004
- **Source version:** Canada Pension Plan (C-8), official Justice Canada XML in the repository snapshot; `lims:pit-date=2024-12-17`, `lims:current-date=2026-10-19`; English and French.
- **Scope:** 19/19 rules and all 8 fields per rule (152 fields); bilingual shared-meaning pass on all provisions.

## Mechanical layers

- `check_golden.py --committed-only`: passed; every committed-file expectation reproduced.
- `check_counts.py`: passed.
- `accounting.py`: 19 rules, 0 unaccounted items.
- Block checker: 19 rules, 11 override edges (4 encoded, 7 unencoded), 5 definition links; all quote, override-word, section, defLink, and condition checks passed.
- Targeted `lake env lean CaLaw/Rules/CppSurvivorDeathPayment.lean`: passed.
- Full `lake build CaLaw`: passed (127 jobs). Existing warnings in unrelated files; build completed successfully.

## Findings

- **Contestable: kind and overrides, CPP-75-2-A and CPP-75-2-B (4 fields).** The text says “in the absence of any evidence to the contrary” the named person “is presumed to have decision-making responsibility.” One reading treats this as defining a presumed legal status and as a deeming direction; another treats it as an evidentiary presumption rather than a definition or legal fiction. `docs/rule-shape.md` does not settle the distinction. Both readings and the exact anchor are in the raw verdict file. No rule edits were made.
- **No wrong or missing fields.** The three 12-month limits in CPP-72-A, CPP-72-B and CPP-74-2-B are represented in conditions and/or statements. I therefore judge the `amounts` concerns raised by the earlier Gemini run as okay: the encoding contract does not require duplicating a represented limit in the amounts array.
- **Bilingual:** all 19 English/French pairs agree in operative meaning; no divergence changes a rule.
- **Gap calls:** recorded per relevant rule. The packet does not resolve regulations and external provisions named in the registry gap list.

## Disagreements with prior runs

- Gemini marked the `amounts` fields of CPP-72-A, CPP-72-B and CPP-74-2-B contestable; this run marks them okay because the 12-month limits remain in the statement/conditions.
- Gemini marked the `kind` fields of CPP-75-2-A/B okay; this run marks them contestable alongside the already-contestable override fields because the project taxonomy does not resolve whether these rebuttable presumptions are definitions/status rules.
- The prior Gemini run also marked both override fields contestable; this run reaches the same contestable result and records the two readings.

## Not checked

- Case law and Social Security Tribunal decisions on “reasonable inquiries,” decision-making responsibility, and conjugal cohabitation.
- Guidance divergence.
- Provisions outside the closure: regulations; s. 42 definitions; s. 44(1)(d); ss. 55 to 55.3; s. 62; and repealed s. 2(1) spouse definition.
- Versions after the pinned XML dates above.

The French version was checked, not left unchecked. No CBCA or provincial Securities Act intersection applies to this Canada Pension Plan payment block.

## Artifacts

- Raw field verdicts: [openai-codex-gpt-6-2026-12-14.json](openai-codex-gpt-6-2026-12-14.json)
- Registry entry: `docs/rules-blocks.json`, `cpp-survivor-death-payment.verifications`
