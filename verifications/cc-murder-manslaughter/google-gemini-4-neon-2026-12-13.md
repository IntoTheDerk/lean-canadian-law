# Cross-Family Blind Bilingual Judging — `cc-murder-manslaughter`

- **Judge:** `@djennings016` (`google/gemini-4-neon`, Google family — cross-family against Anthropic Claude Opus 5.5 drafter)
- **Date:** 2026-12-13
- **Source:** Criminal Code (`C-46`), EN & FR Justice Canada XML (`lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`)
- **Scope:** 39 of 39 rules, 312 of 312 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), EN/FR bilingual pass (*R. v. Daoust*)
- **Method:** Blind read of `tools/rules_cc-murder-manslaughter.py` against pinned EN & FR `C-46.xml` without consulting prior verification reports. No Lean files or rule encodings were modified.

## Summary

- **Rules `ok` on all 8 fields:** 27 / 39
- **Field verdicts (312 total):** `299 ok`, `0 wrong`, `4 missing`, `9 contestable`, **`0` anchor failures**
- **Bilingual pass (39 / 39):** `36 agree`, `1 diverge-shared-meaning`, `2 diverge-escalate`

## Findings

### Missing (4)
- **`CC-236-1.conditions`, `CC-237.conditions`, `CC-239-1.conditions`, `CC-240.conditions`:** Offence/penalty rules carry `conditions: []` without stating their predicate offence/status condition (`commits manslaughter`, `commits infanticide`, `attempts to commit murder`, `is an accessory after the fact to murder`).

### Contestable (9)
- **`amounts` ×7:** Statutory imprisonment thresholds/minimums/maximums and lapse period omitted from `amounts` (`CC-232-2` 5 years, `CC-236-1-a` 4-year min, `CC-237` 5-year max, `CC-239-1-a-i` 5-year min, `CC-239-1-a-ii` 7-year min, `CC-239-1-a.1` 4-year min, `CC-239-2-LAPSE` 10-year lapse).
- **`overrides` ×2:** `CC-235-2` and `CC-239-2` carry `deeming` edges without `"deemed"` / `"réputé"` statutory language.

### Bilingual Pass (`R. v. Daoust`)
- **`diverge-escalate` (2):** `CC-231-3` (EN `"planned and deliberate"` vs FR `"assimilé au meurtre au premier degré quant aux parties intéressées"`), `CC-239-2-LAPSE` (EN `"if 10 years have elapsed"` >= 10 vs FR `"précédant de plus de dix ans"` > 10). Both are already flagged in the drafter's statements.
- **`diverge-shared-meaning` (1):** `CC-232-1` (EN `"heat of passion"` vs FR `"accès de colère"`).
- **`agree` (36):** All remaining rules.

## Rule-by-Rule Table

| Rule | Provision | Field Verdicts | Bilingual | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `CC-229-a-i` | `s. 229(a)(i)` | all 8 `ok` | `agree` | — |
| `CC-229-a-ii` | `s. 229(a)(ii)` | all 8 `ok` | `agree` | — |
| `CC-229-b` | `s. 229(b)` | all 8 `ok` | `agree` | — |
| `CC-229-c` | `s. 229(c)` | all 8 `ok` | `agree` | — |
| `CC-231-1` | `s. 231(1)` | all 8 `ok` | `agree` | — |
| `CC-231-2` | `s. 231(2)` | all 8 `ok` | `agree` | — |
| `CC-231-3` | `s. 231(3)` | all 8 `ok` | `diverge-escalate` | English classifies contracted murder as "planned and deliberate", whereas French deems it first-degree murder directly and limits the deeming "quant aux parties intéressées" (as to the parties to the arrangement). Already noted by the drafter. |
| `CC-231-4` | `s. 231(4)` | all 8 `ok` | `agree` | — |
| `CC-231-5` | `s. 231(5)` | all 8 `ok` | `agree` | — |
| `CC-231-5.1` | `s. 231(5.1)` | all 8 `ok` | `agree` | — |
| `CC-231-6` | `s. 231(6)` | all 8 `ok` | `agree` | — |
| `CC-231-6.01` | `s. 231(6.01)` | all 8 `ok` | `agree` | — |
| `CC-231-6.1` | `s. 231(6.1)` | all 8 `ok` | `agree` | — |
| `CC-231-6.2` | `s. 231(6.2)` | all 8 `ok` | `agree` | — |
| `CC-231-7` | `s. 231(7)` | all 8 `ok` | `agree` | — |
| `CC-232-1` | `s. 232(1)` | all 8 `ok` | `diverge-shared-meaning` | English "in the heat of passion" vs French "dans un accès de colère" (fit of anger); already noted by the drafter. |
| `CC-232-2` | `s. 232(2)` | `amounts`: contestable | `agree` | — |
| `CC-232-3` | `s. 232(3)` | all 8 `ok` | `agree` | — |
| `CC-232-3-NOPROV` | `s. 232(3)` | all 8 `ok` | `agree` | — |
| `CC-232-4` | `s. 232(4)` | all 8 `ok` | `agree` | — |
| `CC-233` | `s. 233` | all 8 `ok` | `agree` | — |
| `CC-234` | `s. 234` | all 8 `ok` | `agree` | — |
| `CC-235-2` | `s. 235(2)` | `overrides`: contestable | `agree` | — |
| `CC-236-1` | `s. 236(1)` | `conditions`: missing | `agree` | — |
| `CC-236-1-a` | `s. 236(1)(a)` | `amounts`: contestable | `agree` | — |
| `CC-236-1-b` | `s. 236(1)(b)` | all 8 `ok` | `agree` | — |
| `CC-236-2` | `s. 236(2)` | all 8 `ok` | `agree` | — |
| `CC-237` | `s. 237` | `conditions`: missing, `amounts`: contestable | `agree` | — |
| `CC-238-1` | `s. 238(1)` | all 8 `ok` | `agree` | — |
| `CC-238-2` | `s. 238(2)` | all 8 `ok` | `agree` | — |
| `CC-239-1` | `s. 239(1)` | `conditions`: missing | `agree` | — |
| `CC-239-1-a-i` | `s. 239(1)(a)(i)` | `amounts`: contestable | `agree` | — |
| `CC-239-1-a-ii` | `s. 239(1)(a)(ii)` | `amounts`: contestable | `agree` | — |
| `CC-239-1-a.1` | `s. 239(1)(a.1)` | `amounts`: contestable | `agree` | — |
| `CC-239-1-b` | `s. 239(1)(b)` | all 8 `ok` | `agree` | — |
| `CC-239-2` | `s. 239(2)` | `overrides`: contestable | `agree` | — |
| `CC-239-2-LAPSE` | `s. 239(2)` | `amounts`: contestable | `diverge-escalate` | Boundary divergence at exactly 10 years: English excludes an earlier offence if "10 years have elapsed" (>= 10), whereas French excludes convictions "précédant de plus de dix ans" (> 10). Already flagged by the drafter. |
| `CC-239-3` | `s. 239(3)` | all 8 `ok` | `agree` | — |
| `CC-240` | `s. 240` | `conditions`: missing | `agree` | — |
