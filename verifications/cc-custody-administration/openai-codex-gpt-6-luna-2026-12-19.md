# Verification: Custody administration and related orders

- **Block:** `cc-custody-administration` (`stmt-eaea42af`)
- **Reviewer:** Independent lawyer agent, OpenAI Codex GPT-6 Luna
- **Date:** 2026-12-19
- **Layer:** `second-reading`. The `upstream/main` entry records an earlier OpenAI Codex GPT-6 family review as same-family as the drafter. This reviewer is also OpenAI Codex GPT-6 family, so the required layer is `second-reading`.
- **Source:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; Criminal Code C-46, point-in-time 2026-07-18, XML current-date 2026-07-21. EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.

## Scope and findings

All 32 rules and all eight fields were read against the provision text in English and French, with the rule-shape contract and error-pattern library. Three isolated GPT-6 reviews independently covered batches 746–746.1, 748–749, and 750–751.1. The raw record contains 256 field verdicts.

| Field | Contestable | Wrong |
| --- | ---: | ---: |
| statement | 9 | 0 |
| conditions | 1 | 0 |
| actor | 4 | 0 |
| kind | 4 | 0 |
| overrides | 0 | 1 |

The clear wrong field is the exception edge target on `CC-746.1-1`: the quoted exception names the outside enactment that may derogate, while the recorded target restates the prohibition. Contestable calls concern the bilingual offence reference in s. 746; scope wording in ss. 746.1(1) and (3); inferred actors and the application-gate boundary in s. 750(3)(a)–(c); classification of s. 750(6); and an explanatory external-law reservation in s. 750(2). The English/French filing wording in s. 751.1 is recorded and reserved in the rule, but remains an escalation if its forum or filing instrument changes an outcome.

## Disagreements with the earlier review

The registry reports the earlier final reading as clean on 224/224 fields. This review differs on `CC-746.statement`; `CC-746-b.statement` and `.conditions`; `CC-746.1-1.actor`, `.statement`, and `.overrides`; the parent and child statement fields in `CC-746.1-3` and paragraphs (a)–(c); `CC-750-2.statement`; kind and actor for `CC-750-3-a`, `-b`, and `-c`; `CC-750-6.kind`; and `CC-751.1-ENTRY.statement`. These calls require adjudication or a separate fix review; this verification does not edit rules.

## Gaps and escalations

Bilingual and field-level questions are listed with their quotations and competing readings in the raw JSON. Gap calls name dependencies outside this block, including parole authorities and transition enactments. No accounting- or comparator-bearing typed formula exists in this block. No CBCA or provincial securities-law intersection was identified.

## Mechanical checks

- Block generator/checker: passed — 32 rules, 9 edges (1 internal), 19 definition links, 57 prose conditions, zero typed formulas; bilingual designation, thresholds, commencement/repeal, quote, override-word, and section checks passed.
- `python3 tools/check_golden.py --committed-only`: passed; zero faults.
- `python3 tools/check_counts.py`: passed.
- `lake env lean CaLaw/Rules/CcCustodyAdministration.lean`: passed.
- `sorry` / `native_decide` scan of the slice and meaning module: no matches.
- Accounting vars file: none for this block. Comparators and boundary suites: not applicable (zero typed formulas).
- `lake build CaLaw`: passed; 250 jobs completed successfully. Existing compiler/linter warnings were emitted; no build errors.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The French version was checked.

## Process note

The isolated batch judges reviewed only assigned draft records, bilingual pinned XML, rule-shape contract, and error-pattern library, without prior-verification reasoning. During relay catch-up, the coordinating agent saw the existing final-reading summary before compiling the batches; this limitation is recorded here and in the raw JSON.
