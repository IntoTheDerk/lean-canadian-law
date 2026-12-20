# Cross-Family Blind Bilingual Verification: `cpp-survivor-death-amounts`

- **Act:** Canada Pension Plan (`C-8`), pinned XML (`lims:pit-date=2024-12-17`, `lims:current-date=2026-10-19`)
- **Reviewer:** `google/gemini-4-neon` (family: `google`, independent of drafter `anthropic/claude-opus-5.5`)
- **Date:** 2026-12-14
- **Protocol:** Blind field-by-field bilingual (`EN` / `FR`, *R. v. Daoust*) audit without reading prior verification reports; 0/76 anchor verification failures against pinned `C-8.xml`.

## Summary

- **Rules audited:** 38 (31 all-ok, 7 with findings)
- **Fields audited:** 304 (`ok`: 297, `wrong`: 0, `missing`: 7, `unclear`: 0)
- **Bilingual (`EN`/`FR`):** `agree`: 33, `diverge-shared-meaning`: 5, `diverge-unresolved`: 0

## Field Findings (`missing`: 7, `wrong`: 0, `unclear`: 0)

All 7 findings are omitted `overrides` edges on provisions whose statutory counterparts in `CPP-57-2-B` (within this same block) do record override edges:

1. **Missing `deeming` edges on `s. 51` (3 rules):**
   - **`CPP-57-3` (`57(3)(b)`):** `"shall be read as a reference to the year in which the contributor died"` / `"il doit se lire comme si la mention qui y est faite ... était une mention de l'année au cours de laquelle le cotisant est décédé"` — omits `deeming` edge targeting `"51"`.
   - **`CPP-58-3.3` (`58(3.3)(b)`):** `"is to be read as a reference to the year in which the contributor died"` — omits `deeming` edge targeting `"51"`.
   - **`CPP-58-3.6` (`58(3.6)(b)`):** `"is to be read as a reference to the year in which the contributor died"` — omits `deeming` edge targeting `"51"`.
2. **Missing `exception` edges on `ss. 46(3)–(6)` / `46(3.1)–(6)` (4 rules):**
   - **`CPP-58-2-A` (`58(2)(a)`), `CPP-58-2-B` (`58(2)(b)`), `CPP-58-2-C` (`58(2)(c)`), `CPP-58-2-D` (`58(2)(d)`):** Each expressly disapplies `ss. 46(3) to (6)` (base portion) and, in `(a)` and `(c)`, `ss. 46(3.1) to (6)` (first and second additional portions) (`"without regard to subsections 46(3) to (6)"` / `"sans tenir compte des paragraphes 46(3) à (6)"`), but leaves `overrides` empty.

## Bilingual (`EN`/`FR`, *R. v. Daoust*) Notes

- **`CPP-46-5` (`46(5)`):** EN uses conjunctive `"and"` (`"receives a retirement pension under this Act and a survivor’s pension under this Act"`), while FR uses `"ou encore"` (`"reçoit une pension de retraite conformément à la présente loi, ou encore reçoit une pension de survivant conformément à celle-ci"`). Shared meaning is conjunctive; encoding matches.
- **`CPP-58-1-A` (`58(1)(a)`):** EN plural `"a survivor with dependent children"` vs FR singular `"un survivant avec enfant à charge"`. Shared meaning (with *Interpretation Act* s. 33(2)) covers one or more dependent children; encoding matches.
- **`CPP-58-3.1` (`58(3.1)`) & `CPP-58-3.4` (`58(3.4)`):** EN prints `"paragraphs 3(a) to (e)"` (missing parentheses around subsection 3), while FR cleanly prints `"aux alinéas (3)a) à e)"`. Shared meaning is `paragraphs 58(3)(a) to (e)`; encoding matches.
- **`CPP-58-6` (`58(6)`):** EN opens with `"Subject to subsection (6.1),"` whereas FR omits `"Sous réserve du paragraphe (6.1)"`. Because `s. 58(6.1)` itself begins `"Lorsque le paragraphe (6) s’applique..."`, the shared meaning still subordinates `s. 58(6)` to `s. 58(6.1)`; the encoding's `subjectTo` edge matches.

## Formula & Debt Notes

- All 29 typed formulas (`CPP-46-5` through `CPP-70.1-9`) faithfully capture the statutory arithmetic, including the `excess` floor reading for `"an amount that, when added to X, is equal to Y"` (explicitly documented in the `statement` fields of `CPP-58-2-A..D`, `CPP-58-6`, `CPP-58-6.2`, `CPP-58-8`, `CPP-58-8.1`).
- `CPP-57-3` (`formula: null`) and `CPP-58-7` (`formula: null`) both properly document their prose formula debt (no variable-divisor operator in the core expression language; `"in a manner similar to"` discretionary computation).
