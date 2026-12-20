# Golden cases and worked fact patterns for `eta-admin-collection-core`

Written before drafting, directly from official English and French XML texts of the *Excise Tax Act* (R.S.C., 1985, c. E-15), Part IX, Division VIII, Subdivision E, sections 313 to 320. Statement hash: `stmt-9efbaca0`. Claim issue: `#1165`.

## Golden Case 1 — Collection limitation period, restart, and extension (`s. 313(2.1)–(2.6)`)
- **Facts:** The Minister sends a notice of assessment for a Part IX tax debt on April 1, 2010. The taxpayer does not acknowledge the debt, no collection action is taken, and no s. 313(2.6) extension event occurs. On April 2, 2020 (more than 10 years later), the Minister seeks to commence a collection action.
- **Expected statutory result:**
  - Under `s. 313(2.2)(a)(i)` and `(b)`, the 10-year collection limitation period began on April 1, 2010 and ended 10 years later (subject to `s. 313(2.6)`).
  - Under `s. 313(2.1)` (`prohibition`), the Minister may not commence an action to collect the tax debt after the end of the limitation period.
  - Had the Minister postponed collection under `s. 315(3)` for 90 days, `s. 313(2.6)(a)` would extend the end date by 90 days; had the taxpayer acknowledged the debt in writing under `s. 313(2.4)(b)` before expiry, `s. 313(2.3)(a)` would restart a fresh 10-year period.

## Golden Case 2 — Assessment prerequisite vs. interest carve-out (`s. 315(1)–(3)`)
- **Facts:** A registrant owes unassessed net tax and accrued statutory interest. The Minister wants to register a Federal Court certificate under `s. 316` before issuing an assessment.
- **Expected statutory result:**
  - Under `s. 315(1)` (`prohibition`), the Minister may not take collection action under `ss. 316 to 321` for the assessable net tax until it has been assessed; interest is expressly excepted (`other than interest` / `outre exiger des intérêts`).
  - Once a notice of assessment is sent, the unpaid assessed remainder is payable forthwith to the Receiver General (`s. 315(2)`), unless postponed on stipulated terms during a dispute (`s. 315(3)`).

## Golden Case 3 — Enhanced garnishment priority & 4-year assessment limit (`s. 317(3), (7), (9), (10)`)
- **Facts:** A third party owes `$50,000` to a GST/HST tax debtor whose receivables are subject to a bank's security interest. The Minister issues a `s. 317(3)` requirement to pay. The third party ignores it, and 5 years after receipt of the notice the Minister attempts to assess the third party under `s. 317(9)`.
- **Expected statutory result:**
  - Under `s. 317(3)` (`power`, `notwithstanding` other Part IX / federal enactments other than BIA / provincial enactments / any law and any security interest), on receipt of the notice the required amount becomes Crown property up to the assessed liability in priority to the bank's security interest.
  - Non-compliance triggers liability under `s. 317(7)` for the required amount, assessable under `s. 317(9)`, **but** `s. 317(10)` (`prohibition`) bars making an assessment more than **4 years** after the notice was received.

## Worked Fact Pattern A — Surrender of excess security (`s. 314(3)`, typed formula)
- **Statutory rule:** `surrenderAmount = excess(securityValue, securedAmount)` = `max(0, securityValue - securedAmount)`.
- **Sub-case A1 (excess present):** Taxpayer furnished `$120,000` security under `s. 314(2)` for a disputed assessment. At the time the Minister receives the taxpayer's written surrender request, the remaining tax/net tax/penalty/interest secured is `$85,000`.
  - Required surrender: `excess(120000, 85000) = $35,000`.
- **Sub-case A2 (exact match / shortfall):** At receipt of written request, security value is `$85,000` and secured debt is `$85,000` (or `$90,000`).
  - Required surrender: `excess(85000, 85000) = $0` (`excess(85000, 90000) = $0`).

## Worked Fact Pattern B — Non-compliance liability for `s. 317(2)` lending/advance garnishment (`s. 317(8)`, typed formula)
- **Statutory rule:** `liability = lesser(aggregateLoanedAdvancedPaid, requiredPaymentAmount)`.
- **Sub-case B1 (amount loaned < required amount):** Minister issued a `s. 317(2)` notice requiring a bank to pay `$100,000` out of future advances to a secured tax debtor within 90 days. In breach of the notice, the bank advances `$42,500` to the debtor.
  - Bank's liability to Her Majesty: `lesser(42500, 100000) = $42,500`.
- **Sub-case B2 (amount loaned > required amount):** Under the same `$100,000` notice, the bank advances `$150,000`.
  - Bank's liability to Her Majesty: `lesser(150000, 100000) = $100,000`.
