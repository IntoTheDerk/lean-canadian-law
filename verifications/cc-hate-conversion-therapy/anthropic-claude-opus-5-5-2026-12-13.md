# Cross-family verification: `cc-hate-conversion-therapy`

- **Block:** `cc-hate-conversion-therapy` (Criminal Code, C-46, Part VIII, ss. 318 to 320.104)
- **Statement hash:** `stmt-fc509f1b`
- **Layer:** `cross-family-judge`
- **Judge model:** Anthropic Claude (`claude-opus-5-5`, Claude Code CLI)
- **Drafter model (recorded on main):** Google Gemini (`Gemini 4 Neon`, Antigravity) — different model family
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), Justice Canada XML (`lims:pit-date` 2026-07-18), English and French

## Scope & Summary

- **Rules judged:** 61 (all rules in the slice)
- **Fields judged:** 488 (61 rules × 8 fields: `kind`, `actor`, `statement`, `conditions`, `overrides`, `quote`, `amounts`, `defLinks`)
- **Result:** **PASS WITH MINOR NOTES** — **479 ok / 0 wrong / 0 missing / 9 contestable** (`52/61` rules all-ok across all 8 fields; `61/61` rules with zero `wrong` findings).

| Field | ok | wrong | missing | contestable |
|---|---:|---:|---:|---:|
| `kind` | 61 | 0 | 0 | 0 |
| `actor` | 61 | 0 | 0 | 0 |
| `statement` | 59 | 0 | 0 | 2 |
| `conditions` | 61 | 0 | 0 | 0 |
| `overrides` | 58 | 0 | 0 | 3 |
| `quote` | 60 | 0 | 0 | 1 |
| `amounts` | 58 | 0 | 0 | 3 |
| `defLinks` | 61 | 0 | 0 | 0 |
| **Total** | **479** | **0** | **0** | **9** |

## Contestable Notes (9)

1. **`CC-319-6` (`overrides`)** — `forGreaterCertainty` targets unencoded `"section 319"` even though `319(1)`, `319(2)`, and `319(2.2)` are all encoded in-slice (contrast `CC-320.1001-3`).
2. **`CC-320-7` (`overrides`) & `CC-320.1-8` (`statement`)** — `CC-320-7` targets only `320(1)` whereas `"No proceeding under this section"` gates all of s. 320 (and s. 320.1 via s. 320.1(8)).
3. **`CC-320.101` (`overrides`)** — `forGreaterCertainty` self-loop on `320.101` (defensible; alternatively could target `320.102`–`320.104`).
4. **`CC-320.1001-5-a`, `-b`, `-c` (`amounts`)** — Exclusive upper bounds (`"less than five / 10 / 14 years"`) are not separate amount entries, and the `< 2 years` indictable gap is unstated in the rule statements.
5. **`CC-319-7-PUB` (`statement`)** — Follows open English `"includes"` without noting closed French `"Tout lieu auquel"`.
6. **`CC-319-2.2` (`quote`)** — Contains `"a listed entity , as defined"` (XML tag-stripping space required by the verbatim substring checker).

## Bilingual EN/FR Comparison

- 55 rules `versions-agree`, 6 rules `diverge-shared-meaning`, 0 `diverge-escalate`.
- Notable shared-meaning divergences: `s. 320.1001(1)` (EN offence-motivated vs. FR offender-motivated `"en étant motivé"`), `s. 320.1(1),(5),(7)` (EN `"is ... computer data"` vs. FR `"contient des données informatiques"`), `s. 320(8)` `hate propaganda` (EN `"would constitute"` vs. FR `"constitue"`), `s. 319(7)` `public place` (EN open `"includes"` vs. FR closed `"Tout lieu"`). None changes an encoded field.

## Disagreements with Prior Runs

- Prior run on main: same-family blind bilingual second reading (Google Gemini, 2 rounds, 0 wrong after fixes).
- Disagreements: 0 on `wrong` verdicts; this cross-family audit adds 9 `contestable` notes (most notably `CC-319-6` unencoded target) and 6 bilingual shared-meaning observations.

## Not Checked

- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date
