# Golden cases for `pcmltfr-msb-vasp-reporting-b`

Written before drafting, directly from official English (`SOR-2002-184.xml`) and French (`DORS-2002-184.xml`) texts of the *Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations* (SOR/2002-184), sections 124, 124.1, 125, 126, 127, 128, 129, 131, and 132. Statement hash: `stmt-58315106`. Claim issue: `#1164`.

## Case 1 — Virtual currency Travel Rule (`s. 124.1(1)(a)–(b)` and `(2)`)
- **Facts:** A Canadian money services business (MSB) required under SOR/2002-184 to keep a record in respect of a virtual currency transfer sends an outgoing VC transfer and later receives an incoming VC transfer that still lacks the originator's address despite reasonable measures taken under para. 124.1(1)(b).
- **Expected statutory result:**
  1. Under `s. 124.1(1)(a)` (`duty`), the MSB must include with the outgoing transfer the name, address, and (if any) account number or other reference number of both the requesting person/entity and the beneficiary.
  2. Under `s. 124.1(1)(b)` (`duty`), the MSB must take reasonable measures to ensure incoming transfers include the para. (1)(a) information.
  3. Under `s. 124.1(2)` (`duty`), the MSB must develop and apply written risk-based policies and procedures to determine whether to suspend or reject the incomplete incoming transfer and what follow-up measures to take.

## Case 2 — Foreign / virtual currency conversion to CAD (`s. 125`)
- **Facts:** An MSB receives two virtual currency transfers: Asset A has a Bank of Canada published exchange rate in effect at the time of the transaction; Asset B has no Bank of Canada published exchange rate.
- **Expected statutory result:**
  1. Asset A converts to CAD using the Bank of Canada published exchange rate in effect at the time of the transaction (`s. 125(a)`).
  2. Asset B converts to CAD using the exchange rate the MSB would use in the ordinary course of business at the time of the transaction (`s. 125(b)`).

## Case 3 — 24-hour cash aggregation deeming (`s. 126`)
- **Facts:** Within 24 consecutive hours, a customer brings `$6,000` cash in the morning and `$4,000` cash in the afternoon to an MSB required to report large cash receipts; the MSB knows both transactions are conducted by the same person.
- **Expected statutory result:**
  - Total is `$10,000` (`>= $10,000`) across `2` (`>= 2`) transactions within `24` consecutive hours, and knowledge under `s. 126(a)` holds.
  - Under `s. 126` (`definition`, `deeming` override), the two transactions are deemed to be a single transaction of `$10,000` or more. (By contrast, `$9,999.99` total, or transactions `25` hours apart, or without knowledge of any of paras. (a)–(c), does not trigger s. 126.)

## Case 4 — 24-hour virtual currency aggregation + `$75M` beneficiary application gate (`s. 129(1)` and `s. 129(2)`)
- **Facts:** An MSB receives two virtual currency transfers totaling `$12,000` CAD within 24 consecutive hours from two unrelated senders for the same beneficiary, a public corporation whose last audited balance sheet shows `$75,000,000` net assets, whose shares trade on the Toronto Stock Exchange, and which operates in Canada (a FATF member).
- **Expected statutory result:**
  - Only para. `129(1)(c)` (same beneficiary) would have applied.
  - Because the beneficiary satisfies `s. 129(2)(b)` (`minimum net assets of $75 million`, Canadian/ITA s. 262(1) designated stock exchange, FATF member country), `s. 129(2)` (`applicationGate`, `exception` edge to `129(1)`) displaces `s. 129(1)(c)`, so the two transfers are NOT deemed a single transaction under para. `(1)(c)`.
  - If the corporation had `$74,999,999` net assets, `s. 129(2)(b)` would NOT apply and `s. 129(1)(c)` would trigger.

## Case 5 — Report transmission format & filing deadlines (`ss. 131(1)–(3)` and `132(1)–(3)`)
- **Facts:** An MSB with electronic technical capabilities initiates an international EFT of `$10,000`, receives `$10,000` in virtual currency, and receives `$10,000` in cash on Day 0.
- **Expected statutory result:**
  1. Under `s. 131(1)` (`duty`), all reports must be sent electronically per FINTRAC guidelines (paper format under `s. 131(2)` applies only if the sender lacks technical capabilities).
  2. Under `s. 131(3)` (`duty`, `forGreaterCertainty`), all known information falling within any singular-phrased item in Schedules 1 to 7 must be reported.
  3. Under `s. 132(1)` and `s. 132(2)`, the EFT and virtual currency reports must be sent within **5 working days** after initiation/receipt; under `s. 132(3)`, the cash report must be sent within **15 days** after receipt.
