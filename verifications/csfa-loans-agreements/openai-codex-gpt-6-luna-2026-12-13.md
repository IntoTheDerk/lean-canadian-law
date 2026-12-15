# Verification: csfa-loans-agreements

- **Model:** Independent lawyer agent, OpenAI Codex (gpt-6-luna)
- **Date:** 2026-12-13
- **Layer:** second-reading. The main registry entry identifies Muse Spark but does not explicitly state the drafter’s model family, so the registry rule requires this label.
- **Statement hash:** `stmt-0845483a` (`docs/rules-blocks.json`)
- **Source:** Canada Student Financial Assistance Act (S-22.7), official English and French Justice Canada XML at `lims:pit-date 2026-03-26`, source commit `37bd482b1bbcff2da542853f6b14c7cf5b6f836f`; current-date 2026-03-31.

## Scope

All 46 rules and all 368 fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks) were judged. The packet included the full English and French provision text, linked definitions, override neighbourhood, the slice’s golden and combination theorems, and the current error-pattern library. A bilingual pass covered every rule.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- `"$LEANLAWBAR_LAKE_SHIM" build CaLaw`: passed (86 jobs; includes `CaLaw.Rules.CsfaLoansAgreements`).
- `tools/accounting.py`: reported 11 unaccounted items. No vars file exists for this block. The output is attached in the raw record and was not re-decided as a reading finding.
- `tools/comparators.py` and `tools/boundary.py`: not applicable; the block has no typed formulas.

## Findings

Across 368 fields: **347 ok, 10 wrong, 5 missing, and 6 contestable**. The findings include statement-scope errors, omitted statutory branch limits, a missing subject-to edge, missing/surplus definition links, and bilingual scope questions.

- **Wrong statements (8):** D-FINANCIAL-ASSISTANCE and D-STUDENT-LOAN (usage notes overstate where the terms occur); 3-1A (combines geographically distinct designation powers); 5A (summary drops statutory time and insolvency limits); 5C (claims s. 12 is encoded in an unclaimed sibling block); D-SERVICE-PROVIDER (adds a section-only scope); 6.2-1 (does not encode the French qualifying-student limit in the shared scope); 6.31 (omits the delayed-application transition).
- **Wrong conditions (1):** 6.5 drops the actor and federal-law limits on offence ground (a).
- **Missing conditions (4):** 3-1A (designation branch/geography); 3-2 (class-designation limit); 6.2-2 (service-provider agreement requirement); 6.31 (transitional cohort criteria).
- **Missing override (1):** 5C, “subject to the regulations.”
- **DefLinks wrong (1):** 6.2-2 omits the business-day definition and carries a surplus student-loan link for the separate “guaranteed student loan” term.
- **Contestable (6):** D-DESIGNATED-INSTITUTION statement and conditions (English “and includes” / French “ou”); D-QUALIFYING-STUDENT statement and conditions (student status / course attendance); 4-1 statement (government of the province / province); 5C actor (agreement parties / lender as performance bearer).

There are **26 gap calls**. Five escalations address the D-DESIGNATED-INSTITUTION category, D-QUALIFYING-STUDENT paragraph (c), the s. 4(1) agreement party, and the bilingual transition attached to s. 6.31. The transition review compares 2026, c. 3, s. 575(1): English and French differ on whether the cohort must continue in the same program as well as at the same institution.

## Against the earlier Fable run

Nine field verdicts differ. This run newly flags the 6.2-1 shared-scope statement and the 6.31 delayed-application transition; it records the 6.2-2 defLinks defect as `wrong` because it includes both a missing and a surplus link (the earlier run classified it `missing`). Three bilingual issues remain contestable here where the earlier run resolved the shared meaning. The raw JSON lists every differing field.

This run also rechecked the slice build and golden/combination theorems that the earlier Fable record left unchecked. The block’s accounting flags remain attached and were not independently adjudicated.

## Not checked

- **French version:** reviewed across all rules; the definition of “prescribed” is marked English-only and has no French counterpart.
- **Case law:** not included in the packet or reviewed.
- **Guidance divergence:** CRA, ESDC, and Service Canada guidance was not reviewed.
- **Provisions outside the closure:** regulations, external statutes, sibling blocks, unencoded Act provisions and the full s. 14 cost regime were not fully reviewed. Targeted citations noted in findings were checked for context.
- **Versions after the pinned date:** not checked.

There is no direct CBCA or provincial Securities Act issue in this block’s ss. 2–6.5 scope.

## Bottom line

The statutory agreement structure is mostly represented, but the findings above include material scope defects, missing links and an unencoded transition. No rules were changed in this verification run.

Raw verdicts: [openai-codex-gpt-6-luna-2026-12-13.json](openai-codex-gpt-6-luna-2026-12-13.json).
