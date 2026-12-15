# Cross-Family Blind Bilingual Judging — `cc-conjugal-marriage`

- **Judge:** `@djennings016` (`google/gemini-4-neon`, Google family — cross-family against Anthropic Claude Opus 5.5 drafter)
- **Date:** 2026-12-13
- **Source:** Criminal Code (`C-46`), EN & FR Justice Canada XML (`lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`)
- **Scope:** 23 of 23 rules, 184 of 184 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), EN/FR bilingual pass (*R. v. Daoust*)
- **Method:** Blind read of `tools/rules_cc-conjugal-marriage.py` against pinned EN & FR `C-46.xml` without consulting prior verification reports. No Lean files or rule encodings were modified.

## Summary

- **Rules `ok` on all 8 fields:** 12 / 23
- **Field verdicts (184 total):** `171 ok`, `1 wrong`, `1 missing`, `11 contestable`, **`0` anchor failures**
- **Bilingual pass (23 / 23):** `22 agree`, `1 diverge-shared-meaning`, `0 diverge-escalate`

## Findings

### Wrong (1)
- **`CC-292-2.conditions`:** Leaves `"unless the one witness's evidence is corroborated in a material particular by evidence that implicates the accused"` unnegated inside a conjunctive conditions list instead of stating the negated predicate (`"is not corroborated..."`).

### Missing (1)
- **`CC-291-1.conditions`:** Penalty rule carries `conditions: []` despite requiring commission of bigamy (`s. 290(1)`) as its predicate condition.

### Contestable (11)
- **`amounts` ×10:** Statutory duration, age, and maximum sentence figures omitted from `amounts` (`CC-290-2-b` 7-year absence, `CC-291-1` 5-year max, `CC-292-1` 5-year max, `CC-293-1-a` 5-year max, `CC-293-1-b` 5-year max, `CC-293.1` 5-year max, `CC-293.2` under age 16 and 5-year max, `CC-294-a` 2-year max, `CC-294-b` 2-year max, `CC-295` 2-year max).
- **`CC-293-1-b.defLinks`:** Omits in-slice reference to `CC-293-1-a` despite incorporating `"a relationship mentioned in paragraph (a)"` (contrast `CC-290-1-b` linking `CC-290-1-a-*`).

### Bilingual Pass (`R. v. Daoust`)
- **`diverge-shared-meaning` (1):** `CC-290-2-b` (EN `"absent from him ... preceding the time"` vs FR `"absent ... qui ont précédé le jour"`).
- **`diverge-escalate` (0):** None.
- **`agree` (22):** All remaining rules.

## Rule-by-Rule Table

| Rule | Provision | Field Verdicts | Bilingual | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `CC-290-1-a-i` | `s. 290(1)(a)(i)` | all 8 `ok` | `agree` | — |
| `CC-290-1-a-ii` | `s. 290(1)(a)(ii)` | all 8 `ok` | `agree` | — |
| `CC-290-1-a-iii` | `s. 290(1)(a)(iii)` | all 8 `ok` | `agree` | — |
| `CC-290-1-b` | `s. 290(1)(b)` | all 8 `ok` | `agree` | — |
| `CC-290-2-a` | `s. 290(2)(a)` | all 8 `ok` | `agree` | — |
| `CC-290-2-b` | `s. 290(2)(b)` | `amounts`: contestable | `diverge-shared-meaning` | English specifies "absent from him ... immediately preceding the time", while French reads "absent ... qui ont précédé le jour" (day rather than time, omitting "from him"). Under R. v. Daoust, the shared meaning is seven years continuous absence from the spouse immediately preceding the ceremony. |
| `CC-290-2-c` | `s. 290(2)(c)` | all 8 `ok` | `agree` | — |
| `CC-290-2-d` | `s. 290(2)(d)` | all 8 `ok` | `agree` | — |
| `CC-290-3` | `s. 290(3)` | all 8 `ok` | `agree` | — |
| `CC-290-4` | `s. 290(4)` | all 8 `ok` | `agree` | — |
| `CC-290-5` | `s. 290(5)` | all 8 `ok` | `agree` | — |
| `CC-291-1` | `s. 291(1)` | `conditions`: missing, `amounts`: contestable | `agree` | — |
| `CC-291-2` | `s. 291(2)` | all 8 `ok` | `agree` | — |
| `CC-292-1` | `s. 292(1)` | `amounts`: contestable | `agree` | — |
| `CC-292-2` | `s. 292(2)` | `conditions`: wrong | `agree` | — |
| `CC-293-1-a` | `s. 293(1)(a)` | `amounts`: contestable | `agree` | — |
| `CC-293-1-b` | `s. 293(1)(b)` | `amounts`: contestable, `defLinks`: contestable | `agree` | — |
| `CC-293-2-EVID` | `s. 293(2)` | all 8 `ok` | `agree` | — |
| `CC-293.1` | `s. 293.1` | `amounts`: contestable | `agree` | — |
| `CC-293.2` | `s. 293.2` | `amounts`: contestable | `agree` | — |
| `CC-294-a` | `s. 294(a)` | `amounts`: contestable | `agree` | — |
| `CC-294-b` | `s. 294(b)` | `amounts`: contestable | `agree` | — |
| `CC-295` | `s. 295` | `amounts`: contestable | `agree` | — |
