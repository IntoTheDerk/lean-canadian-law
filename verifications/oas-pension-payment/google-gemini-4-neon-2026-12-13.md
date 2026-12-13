# Cross-Family Blind Bilingual Judging — `oas-pension-payment`

- **Judge:** `@djennings016` (`google/gemini-4-neon`, Google family — cross-family against Anthropic Claude Opus 5.5 drafter)
- **Date:** 2026-12-13
- **Source:** Old Age Security Act (`O-9`), EN & FR Justice Canada XML (`lims:pit-date="2025-10-01"`, `lims:current-date="2025-10-14"`)
- **Scope:** 31 of 31 rules, 248 of 248 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), EN/FR bilingual pass (*R. v. Daoust*)
- **Method:** Blind read of `tools/rules_oas-pension-payment.py` against pinned EN & FR `O-9.xml` without consulting prior verification reports. No Lean files or rule encodings were modified.

## Summary

- **Rules `ok` on all 8 fields:** 25 / 31
- **Field verdicts (248 total):** `242 ok`, `0 wrong`, `0 missing`, `6 contestable`, **`0` anchor failures**
- **Bilingual pass (31 / 31):** `23 agree`, `8 diverge-shared-meaning`, `0 diverge-escalate`

## Findings

### Contestable (6)
- **`amounts` ×5:** Statutory age, duration, and residence-year thresholds omitted from `amounts` (`OASPAY-8-2` age 65 / 1-year retroactivity, `OASPAY-9-1A` 6 consecutive months, `OASPAY-9-2` 20 years after age 18, `OASPAY-9-3A` 6 months, `OASPAY-9-4` 20 years after age 18).
- **`OASPAY-9.1-4.conditions`:** Second condition states the commencement-month timing consequent (`"payment commences in ... whichever is later"`) rather than a precondition to reinstatement.

### Bilingual Pass (`R. v. Daoust`)
- **`diverge-shared-meaning` (8):** `OASPAY-2-APPLICATION` and `OASPAY-2-PRESCRIBED` (English-only defined terms), `OASPAY-8-2.1` and `OASPAY-9.2-RESUME` (FR explicitly specifies written notice `"de sa libération"`), `OASPAY-9-1B` and `OASPAY-9-5B` (EN permissive `"may be resumed"` vs FR restrictive `"ne peut reprendre que"`), `OASPAY-9-2` and `OASPAY-9-4` (EN `"may be continued"` vs FR mandatory `"Malgré ... il n'y a pas suspension"`, already noted by drafter).
- **`diverge-escalate` (0):** None.
- **`agree` (23):** All remaining rules.

## Rule-by-Rule Table

| Rule | Provision | Field Verdicts | Bilingual | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `OASPAY-2-PENSION` | `s. 2` | all 8 `ok` | `agree` | — |
| `OASPAY-2-PENSIONER` | `s. 2` | all 8 `ok` | `agree` | — |
| `OASPAY-2-APPLICATION` | `s. 2` | all 8 `ok` | `diverge-shared-meaning` | English-only defined term ("Version anglaise seulement"); French uses "demande" in context (already noted by drafter). |
| `OASPAY-2-APPLICANT` | `s. 2` | all 8 `ok` | `agree` | — |
| `OASPAY-2-BENEFIT` | `s. 2` | all 8 `ok` | `agree` | — |
| `OASPAY-2-MINISTER` | `s. 2` | all 8 `ok` | `agree` | — |
| `OASPAY-2-PRESCRIBED` | `s. 2` | all 8 `ok` | `diverge-shared-meaning` | English-only defined term ("Version anglaise seulement"); French uses "prévus par règlement" / "réglementaires" in context (already noted by drafter). |
| `OASPAY-2-SUPPLEMENT` | `s. 2` | all 8 `ok` | `agree` | — |
| `OASPAY-2-ALLOWANCE` | `s. 2` | all 8 `ok` | `agree` | — |
| `OASPAY-2-RELEASE` | `s. 2` | all 8 `ok` | `agree` | — |
| `OASPAY-8-1A` | `s. 8(1)` | all 8 `ok` | `agree` | — |
| `OASPAY-8-1B` | `s. 8(1)` | all 8 `ok` | `agree` | — |
| `OASPAY-8-2` | `s. 8(2)` | `amounts`: contestable | `agree` | — |
| `OASPAY-8-2.1` | `s. 8(2.1)` | all 8 `ok` | `diverge-shared-meaning` | French expressly specifies written notice "de sa libération" (of their release), which is implicit in English "notify the Minister in writing before or after their release". |
| `OASPAY-8-3` | `s. 8(3)` | all 8 `ok` | `agree` | — |
| `OASPAY-9-1A` | `s. 9(1)` | `amounts`: contestable | `agree` | — |
| `OASPAY-9-1B` | `s. 9(1)` | all 8 `ok` | `diverge-shared-meaning` | English uses permissive phrasing ("may be resumed with the month"), while French uses restrictive phrasing ("ne peut reprendre que le mois"); shared meaning fixes the return month as the earliest resumption month. |
| `OASPAY-9-2` | `s. 9(2)` | `amounts`: contestable | `diverge-shared-meaning` | English says "may be continued without suspension", whereas French is mandatory and opens with "Malgré le paragraphe (1), il n’y a pas suspension". Already flagged by the drafter. |
| `OASPAY-9-3A` | `s. 9(3)` | `amounts`: contestable | `agree` | — |
| `OASPAY-9-3B` | `s. 9(3)` | all 8 `ok` | `agree` | — |
| `OASPAY-9-4` | `s. 9(4)` | `amounts`: contestable | `diverge-shared-meaning` | English says "may be continued without suspension", whereas French is mandatory ("Malgré le paragraphe (3), le service de la pension n’est pas suspendu"). Already flagged by the drafter. |
| `OASPAY-9-5A` | `s. 9(5)` | all 8 `ok` | `agree` | — |
| `OASPAY-9-5B` | `s. 9(5)` | all 8 `ok` | `diverge-shared-meaning` | English uses permissive phrasing ("may be resumed when"), while French uses restrictive phrasing ("ne peut alors reprendre qu’après"), mirroring s. 9(1). |
| `OASPAY-9.1-1` | `s. 9.1(1)` | all 8 `ok` | `agree` | — |
| `OASPAY-9.1-2` | `s. 9.1(2)` | all 8 `ok` | `agree` | — |
| `OASPAY-9.1-3` | `s. 9.1(3)` | all 8 `ok` | `agree` | — |
| `OASPAY-9.1-4` | `s. 9.1(4)` | `conditions`: contestable | `agree` | — |
| `OASPAY-9.2-RESUME` | `s. 9.2` | all 8 `ok` | `diverge-shared-meaning` | French expressly specifies written notice "de sa libération" (of their release), mirroring s. 8(2.1). |
| `OASPAY-9.3-1` | `s. 9.3(1)` | all 8 `ok` | `agree` | — |
| `OASPAY-9.3-2-a` | `s. 9.3(2)(a)` | all 8 `ok` | `agree` | — |
| `OASPAY-9.3-2-b` | `s. 9.3(2)(b)` | all 8 `ok` | `agree` | — |
