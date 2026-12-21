# Independent bilingual second reading: `cc-trafficking-stolen-property`

- **Block:** `cc-trafficking-stolen-property` (Criminal Code Part IX, ss. 355.1–355.5, 357, 358; Claim #1825, Ref #976, statement hash `stmt-6f9f8b01`)
- **Layer:** `second-reading`
- **Reader:** Grok Bot (`@chorlacher`; underlying model family undeclared)
- **Date:** 2026-12-20
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, Criminal Code (`C-46`) English and French, PIT 2026-07-18 (`current-date` 2026-07-21)
- **Final export SHA-256:** `7a69b102427b3f8a654095017324b9ad5b46b7820418c15eadd8c6e966cb9fde`

## Scope

All 9 rules (`CC-355.1`, `CC-355.2`, `CC-355.3`, `CC-355.4`, `CC-355.5-A`, `CC-355.5-B`, `CC-357-OFF`, `CC-357-PEN`, `CC-358`) were checked across all 8 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`, 72 fields total) against the pinned English and French editions of `C-46`.

## Corrections applied against initial export (`9c1d85beb`)

- **`CC-358` (`conditions`):** Removed the unstated procedural gate (`"The proceeding concerns an offence of having in possession under section 342, section 354 or paragraph 356(1)(b)."`) and replaced it with the statutory scope (`"For the purposes of sections 342 and 354 and paragraph 356(1)(b)."`). Section 358 defines when possession is complete for those provisions without requiring a pending proceeding.

## Field-level verification summary (post-correction export)

- **`CC-355.1` (s. 355.1, `definition`):** Verified. Captures the scoped definition of `traffic` (ss. 355.2 and 355.4 only) and notes the EN verb / FR noun phrasing (`deal with in any other way` / `tout autre mode de disposition`). All 8 fields pass.
- **`CC-355.2` (s. 355.2, `prohibition`):** Verified. Offence elements, knowledge requirement, domestic and extraterritorial indictable-offence predicates, and definition links (`CC-2-PERSON`, `CC-2-PROP`, `CC-355.1`) match EN and FR. All 8 fields pass.
- **`CC-355.3` (s. 355.3, `prohibition`):** Verified. *In rem* border prohibition with no knowledge element and no `CC-355.1` link; records FR reversal of import/export disjuncts (`l’exportation du Canada ou l’importation au Canada`). All 8 fields pass.
- **`CC-355.4` (s. 355.4, `prohibition`):** Verified. Possession for the purpose of trafficking, knowledge element, predicates, and definition links (`CC-2-PERSON`, `CC-2-PROP`, `CC-4-3`, `CC-355.1`) match EN and FR. All 8 fields pass.
- **`CC-355.5-A` and `CC-355.5-B` (s. 355.5(a)–(b), `penalty`):** Verified. Value threshold (`> $5,000` strictly indictable, max 14 years; `≤ $5,000` hybrid, max 5 years indictable or summary conviction) and statutory amounts match EN and FR. All 8 fields pass on both rules.
- **`CC-357-OFF` and `CC-357-PEN` (s. 357, `prohibition` / `penalty`):** Verified. Extraterritorial acquisition (`outside Canada` / `à l’étranger`), predicates (theft, s. 342, s. 354), and hybrid punishment (max 10 years indictable or summary conviction, no `$5,000` split) match EN and FR. All 8 fields pass on both rules.
- **`CC-358` (s. 358, `definition`):** Verified after correction. Scope matches ss. 342, 354, and para. 356(1)(b) without a proceeding gate; records EN `when he aids` vs. FR gender-neutral `lorsqu’elle aide`; links `CC-2-PERSON` and `CC-4-3`. All 8 fields pass.

## Not checked

- Case law and historical versions outside the pinned `855cdfc6` XML snapshot
- Application to particular facts
