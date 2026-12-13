# Cross-Family Blind Bilingual Judging — `cc-bodily-harm-threats`

- **Judge:** `@djennings016` (`google/gemini-4-neon`, Google family — cross-family against Anthropic Claude Opus 5.5 drafter)
- **Date:** 2026-12-13
- **Source:** Criminal Code (`C-46`), EN & FR Justice Canada XML (`lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`)
- **Scope:** 45 of 45 rules, 360 of 360 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), EN/FR bilingual pass (*R. v. Daoust*)
- **Method:** Blind read of `tools/rules_cc-bodily-harm-threats.py` against pinned EN & FR `C-46.xml` without consulting prior verification reports. No Lean files or rule encodings were modified.

## Summary

- **Rules `ok` on all 8 fields:** 39 / 45
- **Field verdicts (360 total):** `354 ok`, `0 wrong`, `0 missing`, `6 contestable`, **`0` anchor failures**
- **Bilingual pass (45 / 45):** `40 agree`, `3 diverge-shared-meaning`, `2 diverge-escalate`

## Findings

### Contestable (6)
- **`overrides` ×2:** `CC-244-3` and `CC-244.2-4` carry `deeming` edges on `"is to be considered as an earlier offence"` (FR `"il est tenu compte de toute condamnation antérieure"`) without `"deemed"` / `"réputé"` statutory language.
- **`amounts` ×4:** `CC-263.1-3-a`, `CC-263.1-3-b`, `CC-263.1-3-c`, `CC-263.1-3-d` omit the statutory year bracket bounds (`2`, `5`, `10`, `14`) from `amounts` (contrast `CC-244-2-a` / `CC-244.2-3-a` / `CC-244-3` / `CC-244.2-4`, which populate `amounts` for integer year thresholds).

### Bilingual Pass (`R. v. Daoust`)
- **`diverge-escalate` (2):** `CC-244-3` and `CC-244.2-4` (10-year boundary divergence: EN `"if 10 years have elapsed"` >= 10 vs FR `"précédant de plus de dix ans"` > 10 — both already noted by the drafter).
- **`diverge-shared-meaning` (3):** `CC-244.2-2` (`railway vehicle` vs `matériel ferroviaire`), `CC-247-4` (`a person` vs `une autre personne`), `CC-264-2` (EN `"from place to place"` omitted in FR).
- **`agree` (40):** All remaining rules.

## Rule-by-Rule Table

| Rule | Provision | Field Verdicts | Bilingual | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `CC-244-1` | `s. 244(1)` | all 8 `ok` | `agree` | — |
| `CC-244-2-a` | `s. 244(2)(a)` | all 8 `ok` | `agree` | — |
| `CC-244-2-b` | `s. 244(2)(b)` | all 8 `ok` | `agree` | — |
| `CC-244-3` | `s. 244(3)` | `overrides`: contestable | `diverge-escalate` | Boundary divergence at exactly 10 years: English excludes if "10 years have elapsed" (>= 10), whereas French excludes convictions "précédant de plus de dix ans" (> 10). Already noted by the drafter. |
| `CC-244-4` | `s. 244(4)` | all 8 `ok` | `agree` | — |
| `CC-244.1-AIRGUN` | `s. 244.1` | all 8 `ok` | `agree` | — |
| `CC-244.2-1-a` | `s. 244.2(1)(a)` | all 8 `ok` | `agree` | — |
| `CC-244.2-1-b` | `s. 244.2(1)(b)` | all 8 `ok` | `agree` | — |
| `CC-244.2-2` | `s. 244.2(2)` | all 8 `ok` | `diverge-shared-meaning` | English uses undefined "railway vehicle", whereas French uses "matériel ferroviaire" (the s. 2 term for railway equipment). Already noted by the drafter. |
| `CC-244.2-3-a` | `s. 244.2(3)(a)` | all 8 `ok` | `agree` | — |
| `CC-244.2-3-b` | `s. 244.2(3)(b)` | all 8 `ok` | `agree` | — |
| `CC-244.2-4` | `s. 244.2(4)` | `overrides`: contestable | `diverge-escalate` | Same 10-year boundary divergence as s. 244(3): English >= 10 years vs French > 10 years. Already noted by the drafter. |
| `CC-244.2-5` | `s. 244.2(5)` | all 8 `ok` | `agree` | — |
| `CC-245-1-a` | `s. 245(1)(a)` | all 8 `ok` | `agree` | — |
| `CC-245-1-b` | `s. 245(1)(b)` | all 8 `ok` | `agree` | — |
| `CC-245-2-a` | `s. 245(2)(a)` | all 8 `ok` | `agree` | — |
| `CC-245-2-b` | `s. 245(2)(b)` | all 8 `ok` | `agree` | — |
| `CC-245-3` | `s. 245(3)` | all 8 `ok` | `agree` | — |
| `CC-246-a` | `s. 246(a)` | all 8 `ok` | `agree` | — |
| `CC-246-b` | `s. 246(b)` | all 8 `ok` | `agree` | — |
| `CC-247-1-a` | `s. 247(1)(a)` | all 8 `ok` | `agree` | — |
| `CC-247-1-b` | `s. 247(1)(b)` | all 8 `ok` | `agree` | — |
| `CC-247-2` | `s. 247(2)` | all 8 `ok` | `agree` | — |
| `CC-247-3` | `s. 247(3)` | all 8 `ok` | `agree` | — |
| `CC-247-4` | `s. 247(4)` | all 8 `ok` | `diverge-shared-meaning` | English reads "to a person", whereas French reads "à une autre personne" (another person, matching ss. 247(2) and (5)). Already noted by the drafter. |
| `CC-247-5` | `s. 247(5)` | all 8 `ok` | `agree` | — |
| `CC-248` | `s. 248` | all 8 `ok` | `agree` | — |
| `CC-262-a` | `s. 262(a)` | all 8 `ok` | `agree` | — |
| `CC-262-b` | `s. 262(b)` | all 8 `ok` | `agree` | — |
| `CC-263-1` | `s. 263(1)` | all 8 `ok` | `agree` | — |
| `CC-263-2` | `s. 263(2)` | all 8 `ok` | `agree` | — |
| `CC-263-3-a` | `s. 263(3)(a)` | all 8 `ok` | `agree` | — |
| `CC-263-3-b` | `s. 263(3)(b)` | all 8 `ok` | `agree` | — |
| `CC-263-3-c` | `s. 263(3)(c)` | all 8 `ok` | `agree` | — |
| `CC-263.1-1` | `s. 263.1(1)` | all 8 `ok` | `agree` | — |
| `CC-263.1-2-a` | `s. 263.1(2)(a)` | all 8 `ok` | `agree` | — |
| `CC-263.1-2-b` | `s. 263.1(2)(b)` | all 8 `ok` | `agree` | — |
| `CC-263.1-3-a` | `s. 263.1(3)(a)` | `amounts`: contestable | `agree` | — |
| `CC-263.1-3-b` | `s. 263.1(3)(b)` | `amounts`: contestable | `agree` | — |
| `CC-263.1-3-c` | `s. 263.1(3)(c)` | `amounts`: contestable | `agree` | — |
| `CC-263.1-3-d` | `s. 263.1(3)(d)` | `amounts`: contestable | `agree` | — |
| `CC-263.1-4` | `s. 263.1(4)` | all 8 `ok` | `agree` | — |
| `CC-264-2` | `s. 264(2)` | all 8 `ok` | `diverge-shared-meaning` | In para. (a), English reads "repeatedly following from place to place", whereas French reads "suivre ... de façon répétée" (omitting "from place to place"). |
| `CC-264-4` | `s. 264(4)` | all 8 `ok` | `agree` | — |
| `CC-264-5` | `s. 264(5)` | all 8 `ok` | `agree` | — |
