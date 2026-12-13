# Cross-Family Blind Bilingual Judging — `csfa-loans-agreements`

- **Judge:** `@djennings016` (`google/gemini-4-neon`, Google family — cross-family against Meta Muse Spark drafter)
- **Date:** 2026-12-13
- **Source:** Canada Student Financial Assistance Act (`S-22.7`), EN & FR Justice Canada XML (`lims:pit-date="2026-03-26"`, `lims:current-date="2026-03-31"`)
- **Scope:** 46 of 46 rules, 368 of 368 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), EN/FR bilingual pass (*R. v. Daoust*)
- **Method:** Blind read of `tools/rules_csfa-loans-agreements.py` against pinned EN & FR `S-22.7.xml` without consulting prior verification reports. No Lean files or rule encodings were modified.

## Summary

- **Rules `ok` on all 8 fields:** 41 / 46
- **Field verdicts (368 total):** `362 ok`, `0 wrong`, `1 missing`, `5 contestable`, **`0` anchor failures**
- **Bilingual pass (46 / 46):** `39 agree`, `7 diverge-shared-meaning`, `0 diverge-escalate`

## Findings

### Missing (1)
- **`CSFA-5C.overrides`:** Provision opens with `"subject to the regulations"` (FR `"sous réserve des règlements"`), which is placed in `conditions`, but `overrides` is `[]` instead of carrying a `subjectTo` edge targeting `"the regulations"` (contrast `CSFA-6`).

### Contestable (5)
- **`CSFA-D-DESIGNATED-INSTITUTION.conditions`:** Places the `s. 3(1)` limb and the `Canada Student Loans Act` inclusion limb as two entries in a conjunctive array rather than a single disjunctive condition.
- **`CSFA-5A.conditions`, `CSFA-6.2-1.conditions`:** List non-limiting permissible agreement contents as separate entries in `conditions` rather than preconditions.
- **`CSFA-6.2-2.conditions`, `CSFA-6.2-2.amounts`:** Third condition states the 2-business-day timing obligation of the duty rather than a precondition, and omits `2` business days from `amounts`.

### Bilingual Pass (`R. v. Daoust`)
- **`diverge-shared-meaning` (7):** `CSFA-D-APPROPRIATE-AUTHORITY`, `CSFA-D-DESIGNATED-INSTITUTION`, `CSFA-D-PRESCRIBED` (English-only term), `CSFA-3-1`, `CSFA-4-1`, `CSFA-5C`, `CSFA-6.2-1`.
- **`diverge-escalate` (0):** None.
- **`agree` (39):** All remaining rules.

## Rule-by-Rule Table

| Rule | Provision | Field Verdicts | Bilingual | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `CSFA-D-APPROPRIATE-AUTHORITY` | `s. 2(1)` | all 8 `ok` | `diverge-shared-meaning` | English specifies "for the province", which is implicit in French "désignée en vertu du paragraphe 3(1)". |
| `CSFA-D-DESIGNATED-INSTITUTION` | `s. 2(1)` | `conditions`: contestable | `diverge-shared-meaning` | English inclusion ("and includes") vs French alternative ("ou"); identical extension of coverage. |
| `CSFA-D-LENDER` | `s. 2(1)` | all 8 `ok` | `agree` | — |
| `CSFA-D-MINISTER` | `s. 2(1)` | all 8 `ok` | `agree` | — |
| `CSFA-D-PRESCRIBED` | `s. 2(1)` | all 8 `ok` | `diverge-shared-meaning` | English-only definition ("Version anglaise seulement"); French renders contextually. |
| `CSFA-D-QUALIFYING-STUDENT` | `s. 2(1)` | all 8 `ok` | `agree` | — |
| `CSFA-D-BORROWER` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-CONSOLIDATED-AGREEMENT` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-COURSE` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-FINANCIAL-ASSISTANCE` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-FT-STUDENT` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-LOAN-YEAR` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-PT-STUDENT` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-PERIOD-OF-STUDIES` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-POST-SECONDARY-LEVEL` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-PROGRAM-OF-STUDIES` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-STUDENT-LOAN` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-STUDENT-LOAN-AGREEMENT` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-2-3` | `s. 2(3)` | all 8 `ok` | `agree` | — |
| `CSFA-2-4` | `s. 2(4)` | all 8 `ok` | `agree` | — |
| `CSFA-3-1` | `s. 3(1)` | all 8 `ok` | `diverge-shared-meaning` | French para. (b) explicitly says "la même autorité, ou une autre autorité compétente" where English says "an appropriate authority" (already noted by drafter). |
| `CSFA-3-1A` | `s. 3(1)` | all 8 `ok` | `agree` | — |
| `CSFA-3-2` | `s. 3(2)` | all 8 `ok` | `agree` | — |
| `CSFA-4-1` | `s. 4(1)` | all 8 `ok` | `diverge-shared-meaning` | English "the government of the province" vs French "la province" (already noted by drafter). |
| `CSFA-4-2` | `s. 4(2)` | all 8 `ok` | `agree` | — |
| `CSFA-4-3` | `s. 4(3)` | all 8 `ok` | `agree` | — |
| `CSFA-5` | `s. 5` | all 8 `ok` | `agree` | — |
| `CSFA-5A` | `s. 5(a)` | `conditions`: contestable | `agree` | — |
| `CSFA-5B` | `s. 5(b)` | all 8 `ok` | `agree` | — |
| `CSFA-5C` | `s. 5(c)` | `overrides`: missing | `diverge-shared-meaning` | French reads "du plafond ou du montant maximal" where English reads "the maximum amount" (already noted by drafter). |
| `CSFA-5E` | `s. 5(e)` | all 8 `ok` | `agree` | — |
| `CSFA-5F` | `s. 5(f)` | all 8 `ok` | `agree` | — |
| `CSFA-5G` | `s. 5(g)` | all 8 `ok` | `agree` | — |
| `CSFA-5H` | `s. 5(h)` | all 8 `ok` | `agree` | — |
| `CSFA-5I` | `s. 5(i)` | all 8 `ok` | `agree` | — |
| `CSFA-6` | `s. 6` | all 8 `ok` | `agree` | — |
| `CSFA-6.1-1` | `s. 6.1(1)` | all 8 `ok` | `agree` | — |
| `CSFA-6.1-2` | `s. 6.1(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-SERVICE-PROVIDER` | `s. 6.2(1)` | all 8 `ok` | `agree` | — |
| `CSFA-6.2-1` | `s. 6.2(1)` | `conditions`: contestable | `diverge-shared-meaning` | French adds "aux étudiants admissibles" (to qualifying students), which is implicit in English (already noted by drafter). |
| `CSFA-6.2-2` | `s. 6.2(2)` | `conditions`: contestable, `amounts`: contestable | `agree` | — |
| `CSFA-6.2-3` | `s. 6.2(3)` | all 8 `ok` | `agree` | — |
| `CSFA-6.3` | `s. 6.3` | all 8 `ok` | `agree` | — |
| `CSFA-6.31` | `s. 6.31` | all 8 `ok` | `agree` | — |
| `CSFA-6.4` | `s. 6.4` | all 8 `ok` | `agree` | — |
| `CSFA-6.5` | `s. 6.5` | all 8 `ok` | `agree` | — |
