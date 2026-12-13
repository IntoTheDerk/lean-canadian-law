# Cross-Family Blind Bilingual Verification: `cpp-survivor-death-payment`

- **Block:** `cpp-survivor-death-payment` (Canada Pension Plan `C-8`, Part II `s. 60(3)–(5)`, `ss. 71–73`, `s. 74(2)(b)/(3)/(3.1)`, `s. 75(2)`, `s. 76(2)–(3)`, 19 rules)
- **Layer:** `cross-family-judge` (Layers 0–7, packet-only authority)
- **Judge:** Google Gemini (`google/gemini-4-neon`), contributed by `djennings016` on `2026-12-13`
- **Drafter:** Anthropic Claude (Opus 5.5) — **cross-family verified**
- **Source:** Justice Canada `C-8.xml` (EN & FR, `lims:pit-date="2024-12-17"`, `lims:current-date="2026-10-19"`)

## Summary
- **Rules checked:** 19 / 19 (13 right on all 8 fields)
- **Fields checked:** 152 / 152 — **146 `ok`**, **0 `wrong`**, **0 `missing`**, **6 `contestable`**
- **Bilingual pass (`R. v. Daoust`):** 19 `agree`, 0 `diverge-shared-meaning`, 0 `diverge-escalate`
- **Anchor verification:** 0 anchor failures (every non-`ok` finding verified as a contiguous verbatim substring of the official EN/FR XML packet)
- **Scope discipline:** No Lean files or rule encodings were modified by this verification run.

## Non-`ok` Field Findings

| Rule ID | Field | Verdict | Finding & Verbatim Anchor |
| :--- | :--- | :--- | :--- |
| `CPP-72-A` | `amounts` | `contestable` | s. 72 closing words impose a 12-month retroactivity limit governing both paras. (a) and (b); amounts records ages 35 and 65 but omits the 12-month limit (ordinal "twelfth-month" vs. cardinal period convention). Anchor (eng): `"earlier than for the twelfth-month preceding the month following the month in which the application was received"` |
| `CPP-72-B` | `amounts` | `contestable` | s. 72(b) carries the 12-month retroactivity limit in its quote and conditions, while amounts is empty. Anchor (eng): `"earlier than for the twelfth-month preceding the month following the month in which the application was received"` |
| `CPP-73-2` | `overrides` | `contestable` | s. 73(2) is a saving preserving s. 73(1) rather than carving out of it; recorded as exception -> 73(1) because OverrideKind has no dedicated saving kind. Anchor (eng): `"does not affect the right of the survivor referred to in paragraph (b) to continue to receive the survivor’s pension in accordance with subsection (1)"` |
| `CPP-74-2-B` | `amounts` | `contestable` | s. 74(2)(b) imposes a 12-month retroactivity limit in its quote and conditions, while amounts is empty. Anchor (eng): `"earlier than the twelfth month preceding the month following the month in which the application was received"` |
| `CPP-75-2-A` | `overrides` | `contestable` | s. 75(2)(a) creates a statutory rebuttable presumption of decision-making responsibility with overrides: [] (convention between presumption and deeming override edges). Anchor (eng): `"is presumed to have decision-making responsibility for the child or orphan"` |
| `CPP-75-2-B` | `overrides` | `contestable` | s. 75(2)(b) creates a statutory rebuttable presumption of decision-making responsibility with overrides: [] (convention between presumption and deeming override edges). Anchor (eng): `"is presumed to have decision-making responsibility for the child or orphan"` |

## Not Checked

- Canada Pension Plan Regulations (prescribed persons, bodies, time interval, and prescribed amount under ss. 60(4) and 71(2))
- Case law and Social Security Tribunal decisions on "reasonable inquiries", decision-making responsibility, and conjugal cohabitation
- Provisions outside the closure: s. 42(1)-(2) definitions, s. 44(1)(d) entitlement, s. 55.1 credit splitting, s. 62 payment limit, and repealed s. 2(1) spouse definition
- Versions after the pinned Justice Canada XML date (lims:pit-date 2024-12-17, lims:current-date 2026-10-19)
