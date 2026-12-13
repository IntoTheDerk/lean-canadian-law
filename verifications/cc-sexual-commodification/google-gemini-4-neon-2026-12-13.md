# Cross-Family Blind Bilingual Judging — `cc-sexual-commodification`

- **Judge:** `@djennings016` (`google/gemini-4-neon`, Google family — cross-family against Anthropic Claude Opus 5.5 drafter)
- **Date:** 2026-12-13
- **Source:** Criminal Code (`C-46`), EN & FR Justice Canada XML (`lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`)
- **Scope:** 24 of 24 rules, 192 of 192 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), EN/FR bilingual pass (*R. v. Daoust*)
- **Method:** Blind read of `tools/rules_cc-sexual-commodification.py` against pinned EN & FR `C-46.xml` without consulting prior verification reports. No Lean files or rule encodings were modified.

## Summary

- **Rules `ok` on all 8 fields:** 21 / 24
- **Field verdicts (192 total):** `189 ok`, `0 wrong`, `0 missing`, `3 contestable`, **`0` anchor failures**
- **Bilingual pass (24 / 24):** `23 agree`, `1 diverge-shared-meaning`, `0 diverge-escalate`

## Findings

### Contestable (3)
- **`CC-286.1-1-b-ii.amounts`:** Omits the `$5,000` summary maximum fine from `amounts`, whereas sibling `CC-286.1-1-b-i` includes it.
- **`CC-286.1-2.conditions`:** Second condition writes `"the person whose sexual services are obtained is under the age of 18 years"`, slightly narrowing the communication limb where services are sought rather than obtained.
- **`CC-286.1-3.overrides`:** Carries a `deeming` edge on `"is to be considered as an earlier offence"` (FR `"il est tenu compte de toute condamnation antérieure"`), though neither `"deemed"` nor `"réputé"` appears in the statutory text.

### Bilingual Pass (`R. v. Daoust`)
- **`diverge-shared-meaning` (1):** `CC-286.2-5` (EN para. `(b)` `"position of trust, power or authority"` vs FR `"son pouvoir ... ou de la confiance"`).
- **`diverge-escalate` (0):** None.
- **`agree` (23):** All remaining rules.

## Rule-by-Rule Table

| Rule | Provision | Field Verdicts | Bilingual | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `CC-286.1-1` | `s. 286.1(1)` | all 8 `ok` | `agree` | — |
| `CC-286.1-1-a-i` | `s. 286.1(1)(a)(i)` | all 8 `ok` | `agree` | — |
| `CC-286.1-1-a-ii` | `s. 286.1(1)(a)(ii)` | all 8 `ok` | `agree` | — |
| `CC-286.1-1-b-i` | `s. 286.1(1)(b)(i)` | all 8 `ok` | `agree` | — |
| `CC-286.1-1-b-ii` | `s. 286.1(1)(b)(ii)` | `amounts`: contestable | `agree` | — |
| `CC-286.1-2` | `s. 286.1(2)` | `conditions`: contestable | `agree` | — |
| `CC-286.1-3` | `s. 286.1(3)` | `overrides`: contestable | `agree` | — |
| `CC-286.1-4` | `s. 286.1(4)` | all 8 `ok` | `agree` | — |
| `CC-286.1-5` | `s. 286.1(5)` | all 8 `ok` | `agree` | — |
| `CC-286.2-1` | `s. 286.2(1)` | all 8 `ok` | `agree` | — |
| `CC-286.2-2` | `s. 286.2(2)` | all 8 `ok` | `agree` | — |
| `CC-286.2-3` | `s. 286.2(3)` | all 8 `ok` | `agree` | — |
| `CC-286.2-4-a` | `s. 286.2(4)(a)` | all 8 `ok` | `agree` | — |
| `CC-286.2-4-b` | `s. 286.2(4)(b)` | all 8 `ok` | `agree` | — |
| `CC-286.2-4-c` | `s. 286.2(4)(c)` | all 8 `ok` | `agree` | — |
| `CC-286.2-4-d` | `s. 286.2(4)(d)` | all 8 `ok` | `agree` | — |
| `CC-286.2-5` | `s. 286.2(5)` | all 8 `ok` | `diverge-shared-meaning` | In para. (b), English lists "position of trust, power or authority", whereas French reads "son pouvoir ... ou de la confiance" (folding authority into pouvoir). Under R. v. Daoust, both convey abuse of trust/power/authority over the service provider. |
| `CC-286.2-6` | `s. 286.2(6)` | all 8 `ok` | `agree` | — |
| `CC-286.3-1` | `s. 286.3(1)` | all 8 `ok` | `agree` | — |
| `CC-286.3-2` | `s. 286.3(2)` | all 8 `ok` | `agree` | — |
| `CC-286.4` | `s. 286.4` | all 8 `ok` | `agree` | — |
| `CC-286.5-1-a` | `s. 286.5(1)(a)` | all 8 `ok` | `agree` | — |
| `CC-286.5-1-b` | `s. 286.5(1)(b)` | all 8 `ok` | `agree` | — |
| `CC-286.5-2` | `s. 286.5(2)` | all 8 `ok` | `agree` | — |
