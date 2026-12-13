# Cross-Family Blind Bilingual Verification: `cc-duties-negligence`

- **Block:** `cc-duties-negligence` (Criminal Code `C-46`, Part VIII `ss. 214–221`, 22 rules)
- **Layer:** `cross-family-judge` (Layers 0–7, packet-only authority)
- **Judge:** Google Gemini (`google/gemini-4-neon`), contributed by `djennings016` on `2026-12-13`
- **Drafter:** Anthropic Claude (Opus 5.5) — **cross-family verified**
- **Source:** Justice Canada `C-46.xml` (EN & FR, `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`)

## Summary
- **Rules checked:** 22 / 22 (15 right on all 8 fields)
- **Fields checked:** 176 / 176 — **168 `ok`**, **0 `wrong`**, **2 `missing`**, **6 `contestable`**
- **Bilingual pass (`R. v. Daoust`):** 20 `agree`, 2 `diverge-shared-meaning`, 0 `diverge-escalate`
- **Anchor verification:** 0 anchor failures (every non-`ok` finding and bilingual note verified as a contiguous verbatim substring of the official EN/FR XML packet)
- **Scope discipline:** No Lean files or rule encodings were modified by this verification run.

## Non-`ok` Field Findings

| Rule ID | Field | Verdict | Finding & Verbatim Anchor |
| :--- | :--- | :--- | :--- |
| `CC-215-1-a` | `amounts` | `contestable` | s. 215(1)(a) sets an explicit age threshold ("under the age of sixteen years"); amounts is empty (convention varies across Criminal Code blocks). Anchor (eng): `"for a child under the age of sixteen years"` |
| `CC-215-3` | `conditions` | `missing` | s. 215(3) penalty rule carries conditions: [] despite being conditioned on committing an offence under subsection 215(2). Anchor (eng): `"Every one who commits an offence under subsection (2)"` |
| `CC-215-3` | `amounts` | `contestable` | s. 215(3) prescribes a 5-year indictable maximum imprisonment term; amounts is empty. Anchor (eng): `"liable to imprisonment for a term not exceeding five years"` |
| `CC-215-4-c` | `amounts` | `contestable` | s. 215(4)(c) specifies both a 1-month failure period and an under-16 age threshold; amounts is empty. Anchor (eng): `"failed for a period of one month to make provision for the maintenance of any child of theirs under the age of sixteen years"` |
| `CC-216` | `overrides` | `missing` | s. 216 carries an explicit statutory exception ("except in cases of necessity") with overrides: [] rather than a fact-based exception edge. Anchor (eng): `"except in cases of necessity"` |
| `CC-218` | `amounts` | `contestable` | s. 218 specifies an under-10 age threshold and a 5-year indictable maximum; amounts is empty. Anchor (eng): `"a child who is under the age of ten years"` |
| `CC-220-a` | `amounts` | `contestable` | s. 220(a) prescribes a mandatory minimum punishment of 4 years imprisonment where a firearm is used; amounts is empty. Anchor (eng): `"a minimum punishment of imprisonment for a term of four years"` |
| `CC-221` | `amounts` | `contestable` | s. 221 prescribes a 10-year indictable maximum imprisonment term; amounts is empty. Anchor (eng): `"liable to imprisonment for a term of not more than 10 years"` |

## Bilingual (`R. v. Daoust`) Notes

| Rule ID | Verdict | Note & FR Anchor |
| :--- | :--- | :--- |
| `CC-214-AOE` | `diverge-shared-meaning` | EN "take charge of" / "likely to leave that child exposed to risk" vs. FR "prendre soin d’un enfant" / "pouvant l’exposer à des dangers" (already noted in statement; shared meaning under R. v. Daoust Step 1). FR anchor: `"pouvant l’exposer à des dangers contre lesquels il n’est pas protégé"` |
| `CC-217.1` | `diverge-shared-meaning` | EN "reasonable steps" / "bodily harm" vs. FR "mesures voulues" / "blessure corporelle" (already noted in statement; shared meaning under R. v. Daoust Step 1). FR anchor: `"prendre les mesures voulues pour éviter qu’il n’en résulte de blessure corporelle pour autrui"` |

## Not Checked

- Case-law standards for "necessaries of life", "lawful excuse", "under his charge", "reasonable knowledge, skill and care", "cases of necessity", "reasonable steps", and "wanton or reckless disregard" (marked and substantial departure)
- Provisions outside the closure: s. 2 definitions (bodily harm, common-law partner, firearm, mental disorder), s. 222(5)(b) culpable homicide, s. 787(1) general summary conviction penalty, and repealed s. 214 definitions
- Versions after the pinned Justice Canada XML date (lims:pit-date 2026-07-18, lims:current-date 2026-07-21)
