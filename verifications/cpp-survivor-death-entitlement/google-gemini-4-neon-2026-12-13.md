# Cross-Family Blind Bilingual Judging — `cpp-survivor-death-entitlement`

- **Judge:** `@djennings016` (`google/gemini-4-neon`, Google family — cross-family against xAI Grok drafter)
- **Date:** 2026-12-13
- **Source:** Canada Pension Plan (`C-8`), EN & FR Justice Canada XML (`lims:pit-date="2024-12-17"`, `lims:current-date="2026-10-19"`)
- **Scope:** 28 of 28 rules, 224 of 224 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), EN/FR bilingual pass (*R. v. Daoust*)
- **Method:** Blind read of `tools/rules_cpp-survivor-death-entitlement.py` against pinned EN & FR `C-8.xml` without consulting prior verification reports. No Lean files or rule encodings were modified.

## Summary

- **Rules `ok` on all 8 fields:** 20 / 28
- **Field verdicts (224 total):** `215 ok`, `1 wrong`, `0 missing`, `8 contestable`, **`0` anchor failures**
- **Bilingual pass (28 / 28):** `25 agree`, `3 diverge-shared-meaning`, `0 diverge-escalate`

## Findings

### Wrong (1)
- **`CPP-44p2.conditions`:** Third prose condition leaves `"Unless, at the time of the contributor's death, the individual had been cohabiting..."` unnegated inside a conjunctive conditions array instead of stating the negated predicate (`"had not been cohabiting..."`).

### Contestable (8)
- **`CPP-44-1-D.conditions`, `CPP-44-3.conditions`:** Disjunctive branches listed as separate entries in the prose conditions array.
- **`CPP-44p1-4.kind`:** Carried purely as `definition` (`actor: the Act`), though the provision also imposes a mandatory Ministerial recovery duty (`"the Minister shall recover those amounts"`).
- **`CPP-63-1.actor`, `CPP-63-1.conditions`:** Uses `"a person whose spouse has died"` as actor on a payment bar (contrast `the Minister` on `CPP-63-6`/`CPP-63-7`), and restates the consequent inside `conditions`.
- **`CPP-63-5.overrides`, `CPP-63p1-4.overrides`:** Carry `deeming` edges on `"as though"` (`"comme si"`) without `"deemed"` / `"réputé"` language.
- **`CPP-63-7-1.conditions`:** Repeats the rule consequent (`"Subsection 63(7) does not apply if..."`) inside the prose condition.

### Bilingual Pass (`R. v. Daoust`)
- **`diverge-shared-meaning` (3):** `CPP-44-1-D` (`dependent children` vs `enfant à charge`), `CPP-44p1-2` (`required time period` vs `délai prescrit`), `CPP-44p2` (`continuous period of at least one year` vs `depuis au moins un an`).
- **`diverge-escalate` (0):** None.
- **`agree` (25):** All remaining rules.

## Rule-by-Rule Table

| Rule | Provision | Field Verdicts | Bilingual | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `CPP-44-1-C` | `s. 44(1)(c)` | all 8 `ok` | `agree` | — |
| `CPP-44-1-D` | `s. 44(1)(d)` | `conditions`: contestable | `diverge-shared-meaning` | English uses plural "survivor with dependent children", whereas French uses singular "survivant avec enfant à charge"; shared meaning covers one or more dependent children. |
| `CPP-44-1-F` | `s. 44(1)(f)` | all 8 `ok` | `agree` | — |
| `CPP-44-3` | `s. 44(3)` | `conditions`: contestable | `agree` | — |
| `CPP-44p1-1` | `s. 44.1(1)` | all 8 `ok` | `agree` | — |
| `CPP-44p1-2` | `s. 44.1(2)` | all 8 `ok` | `diverge-shared-meaning` | English reads "within the required time period", whereas French reads "dans le délai prescrit" (prescribed time limit). |
| `CPP-44p1-3` | `s. 44.1(3)` | all 8 `ok` | `agree` | — |
| `CPP-44p1-4` | `s. 44.1(4)` | `kind`: contestable | `agree` | — |
| `CPP-44p1-5` | `s. 44.1(5)` | all 8 `ok` | `agree` | — |
| `CPP-44p1-6` | `s. 44.1(6)` | all 8 `ok` | `agree` | — |
| `CPP-44p1-7` | `s. 44.1(7)` | all 8 `ok` | `agree` | — |
| `CPP-44p1-8` | `s. 44.1(8)` | all 8 `ok` | `agree` | — |
| `CPP-44p2` | `s. 44.2` | `conditions`: wrong | `diverge-shared-meaning` | English specifies "a continuous period of at least one year", whereas French reads "depuis au moins un an" (continuity implied by "vivait ... depuis"). |
| `CPP-63-1` | `s. 63(1)` | `actor`: contestable, `conditions`: contestable | `agree` | — |
| `CPP-63-2` | `s. 63(2)` | all 8 `ok` | `agree` | — |
| `CPP-63-3` | `s. 63(3)` | all 8 `ok` | `agree` | — |
| `CPP-63-4` | `s. 63(4)` | all 8 `ok` | `agree` | — |
| `CPP-63-5` | `s. 63(5)` | `overrides`: contestable | `agree` | — |
| `CPP-63-6` | `s. 63(6)` | all 8 `ok` | `agree` | — |
| `CPP-63-7` | `s. 63(7)` | all 8 `ok` | `agree` | — |
| `CPP-63-7-1` | `s. 63(7.1)` | `conditions`: contestable | `agree` | — |
| `CPP-63-8` | `s. 63(8)` | all 8 `ok` | `agree` | — |
| `CPP-63-9` | `s. 63(9)` | all 8 `ok` | `agree` | — |
| `CPP-63-10` | `s. 63(10)` | all 8 `ok` | `agree` | — |
| `CPP-63p1-1` | `s. 63.1(1)` | all 8 `ok` | `agree` | — |
| `CPP-63p1-2` | `s. 63.1(2)` | all 8 `ok` | `agree` | — |
| `CPP-63p1-3` | `s. 63.1(3)` | all 8 `ok` | `agree` | — |
| `CPP-63p1-4` | `s. 63.1(4)` | `overrides`: contestable | `agree` | — |
