# Cross-Family Blind Bilingual Judging — `csfa-loans-certificates-limits`

- **Judge:** `@djennings016` (`google/gemini-4-neon`, Google family — cross-family against Meta Muse Spark drafter)
- **Date:** 2026-12-13
- **Source:** Canada Student Financial Assistance Act (`S-22.7`), EN & FR Justice Canada XML (`lims:pit-date="2026-03-26"`, `lims:current-date="2026-03-31"`)
- **Scope:** 35 of 35 rules, 280 of 280 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), EN/FR bilingual pass (*R. v. Daoust*)
- **Method:** Blind read of `tools/rules_csfa-loans-certificates-limits.py` against pinned EN & FR `S-22.7.xml`. First independent cross-family verification of this block. No Lean files or rule encodings were modified.

## Summary

- **Rules `ok` on all 8 fields:** 30 / 35
- **Field verdicts (280 total):** `274 ok`, `0 wrong`, `0 missing`, `6 contestable`, **`0` anchor failures**
- **Bilingual pass (35 / 35):** `30 agree`, `5 diverge-shared-meaning`, `0 diverge-escalate`

## Findings

### Contestable (6)
- **`CSFA-D-DESIGNATED-INSTITUTION.conditions`:** Places the `s. 3(1)` limb and the `Canada Student Loans Act` inclusion limb as two entries in a conjunctive array rather than a single disjunctive condition.
- **`CSFA-12-2.conditions`:** Places the three mandatory considerations `(a)–(c)` inside `conditions` alongside the trigger, though they describe how the determination must be made rather than preconditions to the duty arising.
- **`CSFA-12-5.kind`:** Carried as `definition`, though `"may be adjusted annually"` confers a discretionary adjustment power (`power`).
- **`CSFA-14-1.conditions`:** Fourth condition (`"the payment is made not later than six months..."`) states the timing obligation of the Minister's duty rather than a precondition to the duty arising.
- **`CSFA-14-1.amounts`:** Omits the 12-month notice period and 6-month payment deadline from `amounts` (contrast `CSFA-14-4` and `CSFA-D-NET-PER-CAPITA-COSTS`, which populate `amounts` for integer year bounds).
- **`CSFA-14-3.amounts`:** Omits the 6-month minimum notice period from `amounts`.

### Bilingual Pass (`R. v. Daoust`)
- **`diverge-shared-meaning` (5):** `CSFA-D-APPROPRIATE-AUTHORITY`, `CSFA-D-DESIGNATED-INSTITUTION`, `CSFA-D-PRESCRIBED` (English-only definition `(Version anglaise seulement)`), `CSFA-12-2` (FR adds `"notamment"` and `"établissement agréé"`), `CSFA-14-5` (FR para. `(b)` `"régime provincial de prêts d'études"`).
- **`diverge-escalate` (0):** None.
- **`agree` (30):** All remaining rules.

## Rule-by-Rule Table

| Rule | Provision | Field Verdicts | Bilingual | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `CSFA-D-APPROPRIATE-AUTHORITY` | `s. 2(1)` | all 8 `ok` | `diverge-shared-meaning` | English specifies "in respect of a province ... designated for the province", while French reads "Toute autorité désignée en vertu du paragraphe 3(1)"; provincial designation is implicit in s. 3(1). |
| `CSFA-D-DESIGNATED-INSTITUTION` | `s. 2(1)` | `conditions`: contestable | `diverge-shared-meaning` | English structures the Canada Student Loans Act branch as an inclusion ("and includes"), while French structures it as an alternative ("ou"); identical extension of coverage (already noted by drafter). |
| `CSFA-D-LENDER` | `s. 2(1)` | all 8 `ok` | `agree` | — |
| `CSFA-D-MINISTER` | `s. 2(1)` | all 8 `ok` | `agree` | — |
| `CSFA-D-PRESCRIBED` | `s. 2(1)` | all 8 `ok` | `diverge-shared-meaning` | English-only definition ("Version anglaise seulement"); French renders "prescribed" contextually in each provision as "déterminée par le ministre" or "réglementaire"/"prévu par règlement". Drafter documents this explicitly. |
| `CSFA-D-QUALIFYING-STUDENT` | `s. 2(1)` | all 8 `ok` | `agree` | — |
| `CSFA-D-BORROWER` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-FINANCIAL-ASSISTANCE` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-FT-STUDENT` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-LOAN-YEAR` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-PT-STUDENT` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-PERIOD-OF-STUDIES` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-POST-SECONDARY-LEVEL` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-PROGRAM-OF-STUDIES` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-STUDENT-LOAN` | `s. 2(2)` | all 8 `ok` | `agree` | — |
| `CSFA-D-SERVICE-PROVIDER` | `s. 6.2(1)` | all 8 `ok` | `agree` | — |
| `CSFA-12-1` | `s. 12(1)` | all 8 `ok` | `agree` | — |
| `CSFA-12-2` | `s. 12(2)` | `conditions`: contestable | `diverge-shared-meaning` | French adds "notamment" (making the factor list expressly non-exhaustive) and specifies "établissement agréé" (designated educational institution) where English says "an institution". Shared meaning requires considering the three listed factors. |
| `CSFA-12-3` | `s. 12(3)` | all 8 `ok` | `agree` | — |
| `CSFA-12-4` | `s. 12(4)` | all 8 `ok` | `agree` | — |
| `CSFA-12-5` | `s. 12(5)` | `kind`: contestable | `agree` | — |
| `CSFA-12-6` | `s. 12(6)` | all 8 `ok` | `agree` | — |
| `CSFA-12-7` | `s. 12(7)` | all 8 `ok` | `agree` | — |
| `CSFA-12-8` | `s. 12(8)` | all 8 `ok` | `agree` | — |
| `CSFA-13` | `s. 13` | all 8 `ok` | `agree` | — |
| `CSFA-14-1` | `s. 14(1)` | `conditions`: contestable, `amounts`: contestable | `agree` | — |
| `CSFA-14-2` | `s. 14(2)` | all 8 `ok` | `agree` | — |
| `CSFA-14-3` | `s. 14(3)` | `amounts`: contestable | `agree` | — |
| `CSFA-14-4` | `s. 14(4)` | all 8 `ok` | `agree` | — |
| `CSFA-14-5` | `s. 14(5)` | all 8 `ok` | `diverge-shared-meaning` | In para. (b), English refers to a "provincial student financial assistance plan", whereas French reads "régime provincial de prêts d’études" (student loan plan); both cross-reference the same s. 14(1) notice. |
| `CSFA-D-NET-COSTS` | `s. 14(6)` | all 8 `ok` | `agree` | — |
| `CSFA-D-NET-PER-CAPITA-COSTS` | `s. 14(6)` | all 8 `ok` | `agree` | — |
| `CSFA-D-TOTAL-PROG-NET-COSTS` | `s. 14(6)` | all 8 `ok` | `agree` | — |
| `CSFA-14-7` | `s. 14(7)` | all 8 `ok` | `agree` | — |
| `CSFA-14-8` | `s. 14(8)` | all 8 `ok` | `agree` | — |
