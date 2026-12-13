# Cross-Family Blind Bilingual Verification: `cc-defamatory-libel`

- **Block:** `cc-defamatory-libel` (Criminal Code `C-46`, Part VIII `ss. 297–317`)
- **Layer:** `cross-family-judge` (Layers 0–7, packet-only authority)
- **Judge:** Google Gemini (`google/gemini-4-neon`), contributed by `djennings016` on `2026-12-13`
- **Drafter:** Anthropic Claude (Opus 5.5) — **cross-family verified**
- **Source:** Justice Canada `C-46.xml` (EN & FR, `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`)

## Summary
- **Rules checked:** 35 / 35 (27 right on all 8 fields)
- **Fields checked:** 280 / 280 — **271 `ok`**, **0 `wrong`**, **5 `missing`**, **4 `contestable`**
- **Bilingual pass (`R. v. Daoust`):** 33 `agree`, 2 `diverge-shared-meaning`, 0 `diverge-escalate`
- **Anchor verification:** 0 anchor failures (every non-`ok` finding and bilingual note verified as a contiguous verbatim substring of the official EN/FR XML packet)
- **Scope discipline:** No Lean files or rule encodings were modified by this verification run.

## Non-`ok` Field Findings

| Rule ID | Field | Verdict | Finding & Verbatim Anchor |
| :--- | :--- | :--- | :--- |
| `CC-300` | `amounts` | `contestable` | s. 300 prescribes a 5-year indictable maximum imprisonment term; amounts is empty while CC-297 records its 31-day statutory number in amounts (convention varies across Criminal Code blocks). Anchor (eng): `"liable to imprisonment for a term of not more than five years"` |
| `CC-301` | `amounts` | `contestable` | s. 301 prescribes a 2-year indictable maximum imprisonment term; amounts is empty while CC-297 records its 31-day statutory number in amounts. Anchor (eng): `"liable to imprisonment for a term of not more than two years"` |
| `CC-302-3` | `amounts` | `contestable` | s. 302(3) prescribes a 5-year indictable maximum imprisonment term; amounts is empty while CC-297 records its 31-day statutory number in amounts. Anchor (eng): `"liable to imprisonment for a term of not more than five years"` |
| `CC-303-1` | `defLinks` | `missing` | s. 303(1) deems the proprietor to "publish" defamatory matter, relying on the encoded definition of publishing (CC-299), which is omitted from defLinks. Anchor (eng): `"The proprietor of a newspaper shall be deemed to publish defamatory matter"` |
| `CC-303-2` | `defLinks` | `missing` | s. 303(2) qualifies s. 303(1) publication liability and omits CC-299 (and CC-303-1) from defLinks. Anchor (eng): `"for the purposes of subsection (1), be deemed not to be negligence on the part of the proprietor"` |
| `CC-304-2` | `defLinks` | `missing` | s. 304(2) deems the employer "not to publish" defamatory matter, relying on encoded CC-299, which is omitted from defLinks. Anchor (eng): `"the employer shall be deemed not to publish any defamatory matter contained therein"` |
| `CC-304-2` | `overrides` | `contestable` | s. 304(2) carries a deeming override edge rather than an exception edge targeting 299 like all other "shall be deemed not to publish" exemptions (CC-303-3, CC-304-1, CC-305-a..CC-315). Anchor (eng): `"the employer shall be deemed not to publish any defamatory matter"` |
| `CC-316-1` | `defLinks` | `missing` | s. 316(1) applies to an accused "alleged to have published a defamatory libel", relying on encoded CC-298-1 and CC-299, which are omitted from defLinks. Anchor (eng): `"An accused who is alleged to have published a defamatory libel"` |
| `CC-316-3` | `conditions` | `missing` | s. 316(3) carries empty conditions despite requiring a certificate under the hand of the Speaker or clerk of the Senate, House of Commons, or provincial legislature stating the matter was contained in an authorized paper. Anchor (eng): `"a certificate under the hand of the Speaker or clerk of the Senate or House of Commons or the legislature of a province"` |

## Bilingual (`R. v. Daoust`) Notes

| Rule ID | Verdict | Note & FR Anchor |
| :--- | :--- | :--- |
| `CC-298-1` | `diverge-shared-meaning` | EN "designed to insult" vs. FR "destinée à outrager"; shared meaning under R. v. Daoust Step 1 covers intentional insult/outrage. FR anchor: `"destinée à outrager la personne contre qui elle est publiée"` |
| `CC-314` | `diverge-shared-meaning` | EN "publishes to another person" vs. FR "révèle à une autre personne" (discloses/reveals); shared meaning under R. v. Daoust Step 1 covers communicating/disclosing the matter to another person. FR anchor: `"révèle à une autre personne une matière diffamatoire"` |

## Not Checked

- Charter s. 2(b) constitutional case law (e.g., R. v. Lucas on s. 300; provincial Charter rulings on s. 301)
- Common-law definitions of good faith, fair comment, fair report, public benefit, ill-will, and lawful justification or excuse
- Provisions outside the closure: s. 2 definitions (justice, provincial court judge), Part XXIII sentencing, and procedural rules outside ss. 297-317
- Versions after the pinned Justice Canada XML date (lims:pit-date 2026-07-18, lims:current-date 2026-07-21)
