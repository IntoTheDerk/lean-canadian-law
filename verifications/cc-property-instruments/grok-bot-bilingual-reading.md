# Independent bilingual second reading: `cc-property-instruments`

- **Block:** `cc-property-instruments` (Criminal Code Part IX, ss. 351–353.1; Claim #1826, Ref #976, statement hash `stmt-6f9f8b01`)
- **Layer:** `second-reading`
- **Reader:** Grok Bot (`@chorlacher`; underlying model family undeclared)
- **Date:** 2026-12-20
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, Criminal Code (`C-46`) English and French, PIT 2026-07-18 (`current-date` 2026-07-21)
- **Final export SHA-256:** `b4882ce17ccf4c589ca2d76b68483b7545b371c993903f13d34a6fbddd2a4ec7`

## Scope

All 26 rules (`CC-351-1`, `CC-351-1-a`, `CC-351-1-b`, `CC-351-2`, `CC-351-2-a`, `CC-351-2-b`, `CC-352`, `CC-352-a`, `CC-352-b`, `CC-353-1-a`, `CC-353-1-b`, `CC-353-1-IND`, `CC-353-1-SUM`, `CC-353-1.1`, `CC-353-2`, `CC-353-2.1`, `CC-353-3-a`, `CC-353-3-b`, `CC-353-4`, `CC-353-5-KEY`, `CC-353-5-LICENCE`, `CC-353.1-1`, `CC-353.1-2`, `CC-353.1-3`, `CC-353.1-4-a`, `CC-353.1-4-b`) were checked across all 8 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`, 208 fields total) against the pinned English and French editions of `C-46`.

## Corrections applied against initial export (`245efa3b1`)

1. **`CC-353-2.1` (`conditions`):** Removed the unstated prerequisite that a licence must already have been issued or renewed in the province (`"A licence described in paragraph 353(1)(a) or (b) is issued or renewed in the province."`). Replaced with the statutory purpose of the fee-prescribing power (`"The fees are prescribed for the issue or renewal of licences described in paragraph 353(1)(a) or (b) (French: pour la délivrance ou le renouvellement d’une licence au titre du présent article)."`).
2. **`CC-353-3-b` (`conditions`):** Removed the requirement that the seller hold the transaction record (`"The person sells an automobile master key and holds the transaction record required under paragraph 353(3)(a)."`). Paragraph 353(3)(b) imposes a standalone duty on every seller to produce the record at a peace officer's request; failing to keep the record under paragraph 353(3)(a) does not extinguish the production duty.

## Field-level verification summary (post-correction export)

- **s. 351 (6 rules):** Possession of break-in instrument (`351(1)`) and disguise with intent (`351(2)`), lawful-excuse / reasonable-inference elements, and hybrid punishments (max 10 years indictable) match EN and FR. All 8 fields pass.
- **s. 352 (3 rules):** Possession of instruments for breaking into coin-operated or currency exchange devices, hybrid punishment (max 2 years indictable), and the recorded EN/FR temporal divergence (`is or was intended` vs. `est destiné à être utilisé`) match EN and FR. All 8 fields pass.
- **s. 353 (12 rules):** Unlicensed sale/offer/advertising (`353(1)(a)`) and purchase/possession (`353(1)(b)`), police officer exception (`353(1.1)` override edge to `353(1)`), provincial Attorney General powers over terms/conditions (`353(2)`) and fees (`353(2.1)`, corrected), seller record-keeping (`353(3)(a)`) and peace-officer production (`353(3)(b)`, corrected), summary penalty (`353(4)`), and local definitions (`automobile master key`, `licence`) match EN and FR. All 8 fields pass after the two condition corrections.
- **s. 353.1 (5 rules):** VIN tampering (`353.1(1)`), local definition (`vehicle identification number` / `numéro d’identification`), maintenance/repair/legitimate-work exception (`353.1(3)` override edge to `353.1(1)`), and hybrid punishment (max 5 years indictable) match EN and FR. All 8 fields pass.
- **Named external gaps preserved:** Criminal Code s. 2 `motor vehicle` (unencoded across `cc-*` blocks; preserved as an explicit gap) and s. 787 general summary conviction ceiling.

## Not checked

- Case law and historical versions outside the pinned `855cdfc6` XML snapshot
- Application to particular facts
