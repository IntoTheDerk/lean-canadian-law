# Cross-family verification: OAS general recovery

## Run record

- **Block:** `oas-general-recovery` — Old Age Security Act (O-9), Part IV, ss. 26.1 to 47.
- **Layer:** `cross-family-judge`. The drafter is recorded as Google Gemini in the block entry on `upstream/main`; this run is OpenAI Codex.
- **Reviewer of record:** independent cross-family lawyer agent, OpenAI Codex (GPT-6; `gpt-6-luna` runner).
- **Date:** 2026-12-13.
- **Source:** Justice Canada `laws-lois-xml` snapshot `855cdfc`, O-9, lims pit-date 2025-10-01, lims current-date 2025-10-14, English and French.
- **Statement hash:** `stmt-27c1ae7e`, verified against the `oas-general-recovery` entry in `upstream/main:docs/rules-blocks.json` (claim issue 34).
- **Packet:** [packet-openai-codex-2026-12-13.json](packet-openai-codex-2026-12-13.json), with all 120 draft records, EN/FR XML, direct and transitive definition closure, override neighborhoods, 245 hand-authored fact patterns, and the error-pattern library.

## Scope and results

All 120 rules and all 960 fields were judged: kind, actor, statement, conditions, amounts, formula, overrides, and defLinks. Each provision was checked in both official languages. There are 92 rules right on every field; field verdicts are 920 ok, 12 wrong, 8 missing, and 20 contestable. The raw JSON contains each rule's eight verdicts and exact packet anchors for every non-ok field.

Wrong fields: kind 8, actor 1, statement 1, conditions 1, overrides 1. Missing fields: conditions 4, statement 1, overrides 1, defLinks 2. Contestable fields: statement 9, actor 5, conditions 3, overrides 2, kind 1. No amounts or formula field defects were found.

Notable findings include unsupported applicationGate/saving kinds; the s. 27 CPI adjustment is a duty; s. 30(2) contains two distinct deemings but one edge; s. 31(4) preserves the Minister's independent authority rather than exempting a class; the statement for s. 37(2.1) conflates the amount of the debt with the amount payable; s. 38(1)'s French text limits the instruments to those required to administer the Act or regulations; and the conditions fields omit statutory limitations in ss. 44.1(4), 44.2(2), and 44.2(11). The bilingual escalations and competing readings are in the raw record, including ss. 28(2), 36(3), 37(2.3), 37(4), 38(2), 44(2), 44.1(3), and 44.2(1).

The raw record lists field-by-field differences from each of the three prior runs: 45 against the 2026-12-11 Anthropic Claude Fable run, 36 against the 2026-12-10 Google Gemini run, and 41 against the 2026-12-10 Google Gemini 4 Neon run. These are disagreements for review, not automatic findings against those runs.

## Mechanical layers

- `python3 tools/rules_oas-general-recovery.py`: 120 rules; 60 override edges (24 resolved inside the block, 36 marked unencoded); all quote, override-words, and section checks pass.
- `python3 tools/check_golden.py --committed-only`: passed; every committed-file expectation reproduced, including the 245 hand-authored rule cases.
- `python3 tools/check_counts.py`: passed; counts agree with every recountable CSV.
- `lake build CaLaw`: passed, 86 jobs.
- `lake env lean CaLaw/Rules/OasGeneralRecovery.lean`: passed.
- `sorry` / `native_decide` scan across `CaLaw` and `Rules`: clean.
- Accounting: not applicable; no `tools/accounting-vars-oas-general-recovery.json` exists. The registry documents 49 earlier accounting false positives for this block; this did not affect a required check.
- Comparators and boundary suite: not applicable; the block has no typed formulas.

No rules were modified. Verdicts and fixes remain separate. This block concerns OAS administration and repayment; no CBCA or provincial securities statute intersection was identified. Income Tax Act s. 180.2 recovery tax remains outside this block, as recorded in its scope. No GST/HST or BIA rule is in this block.

## Not checked

- French version: checked for all rules.
- Case law: not checked.
- Guidance divergence: not checked.
- Provisions outside the closure: not checked. The recorded gaps include OAS Parts I–III, OAS Regulations, and the external statutes named in the registry entry.
- Versions after the pinned date: not checked.

The reviewer is the run itself; no human sign-off or credential is recorded.
