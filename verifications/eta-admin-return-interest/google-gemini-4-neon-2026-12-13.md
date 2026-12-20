# eta-admin-return-interest: cross-family-judge run, 2026-12-13

- **Block:** `eta-admin-return-interest` (Excise Tax Act (E-15))
- **Judge:** independent blind bilingual judge, Google Gemini (google/gemini-4-neon, via Antigravity under @muzammilrahimi); cross-family to the recorded Grok drafter
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Google Gemini 4 Neon judging a Grok-drafted block from full Excise Tax Act Body EN/FR packets and docs/rule-shape.md only (zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Excise Tax Act (E-15), E-15.xml, English and French, lims:pit-date 2026-10-29, lims:current-date 2026-10-29, src-data/laws-lois-xml
- **Scope:** 22 of 22 rules, 176 of 176 fields (all 8 fields per rule), English and French bilingual pass on all 22 rules (checkout `6d5088d`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 169 |
| wrong | 3 |
| missing | 1 |
| contestable | 3 |

Rules right on all 8 fields: **17 of 22**. Verbatim XML anchor failures: **0**.

Defects by field: statement: 1 contestable; conditions: 2 wrong, 2 contestable; overrides: 1 missing; defLinks: 1 wrong.

Bilingual pass (22 rules): **17** agree, **4** diverge-shared-meaning, **1** diverge-escalate. Gap calls: **5**. Escalations: **1**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `ETA-278-3` | `statement` | `contestable` | Summarizes paragraphs (c) and (d) as 'a public trustee corporation, or a deposit-taking mortgage lender', omitting the requirement in both paragraphs that the corporation be authorized under the laws of Canada or a province and omitting paragraph (d)'s alternative business prong ('or investing in mortgages or hypothecary claims on real estate'). |
| `ETA-278-3` | `conditions` | `wrong` | Lists 'The person can reasonably pay or remit by electronic payment' as a top-level condition gating the entire duty, whereas the statutory parenthetical 'unless the person cannot reasonably pay or remit the amount in that manner' excuses only the electronic-payment method while preserving the duty (for amounts of $10,000 or more) to pay or remit to the Receiver General's account at or through a listed financial institution in paragraphs (a) to (d). Also omits 'under this Part'. |
| `ETA-279-A` | `overrides` | `missing` | The provision explicitly carves out returns filed by electronic filing under s. 278.1 ('other than a return filed by way of electronic filing under section 278.1' / 'sauf celle produite par voie électronique en application de l’article 278.1'), which is an encoded section in this block and should be recorded as an exception override edge rather than leaving overrides empty. |
| `ETA-279-B` | `conditions` | `contestable` | Lists the two mutually exclusive disjunctive branches (paragraphs (a) and (b)) in a flat conditions array without indicating they are alternatives, and includes the signatory's status in paragraph (b) ('and the signatory is the personal representative') while omitting the signatory's office from paragraph (a). |
| `ETA-279-B` | `defLinks` | `wrong` | Links to ETA-278p1-1 ('electronic filing'), which is neither used nor referenced anywhere in the officer/personal-representative deeming clause of s. 279 encoded by ETA-279-B. |
| `ETA-280-41` | `conditions` | `wrong` | The second condition string ('The compounded interest is deemed required to be paid at the end of that day, and is added to the amount if it has not been paid by the end of the next day') states the provision's operative legal consequences rather than a condition; the actual second condition (triggering addition to the unpaid amount) is only that the person has not paid the interest so computed by the end of the next following day. |
| `ETA-280-7` | `conditions` | `contestable` | Condition 1 presupposes a demand ('The demand covers...') without stating the statutory precondition that the Minister has served a demand requiring payment or remittance on or before a specified date. |

## Bilingual escalations

1. **`ETA-278p1-3`** (`bilingual`):
   - Reading A: English ('on the day the Minister acknowledges acceptance of it'): the electronically filed return is deemed filed only when the Minister acknowledges acceptance of the return (stricter standard; narrower shared meaning under R. v. Daoust step 1).
   - Reading B: French ('le jour où il en accuse réception'): the electronically filed return is deemed filed when the Minister acknowledges receipt of the return (broader standard potentially supported by electronic-filing administrative purpose under R. v. Daoust step 2; can yield an earlier deemed filing date and lower or avoid s. 280.1 late-filing penalties).

## Gap calls

- Unencoded external statutory definitions relied on by ss. 278–280.3: 'prescribed' (s. 123(1)), 'reporting period' (s. 123(1) / s. 245), 'net tax' (s. 225), 'selected listed financial institution' (s. 123(1) / s. 225.2), 'officer' (s. 123(1)), 'personal representative' (s. 123(1)), 'credit union' (s. 123(1)), 'bank' (s. 123(1) / Bank Act), 'Minister' (s. 123(1)), and 'Receiver General' (Interpretation Act / Financial Administration Act); several (e.g. 'reporting period', 'selected listed financial institution', 'credit union') are not explicitly named as gaps in the rules.
- Unencoded external ETA sections referenced by this block: s. 221 (supplier collection, s. 278(2)), s. 228(2.1) (SLFI net-tax payment, ss. 280(1.1) and 280(4.01)), s. 237(1) (instalments, ss. 280(2) and 280(4)), s. 238(2.1) (SLFI final return, ss. 280(1.1) and 280(4.01)), s. 264 (referenced in ss. 280(7) and 280.2), and s. 281 (relief/penalties qualifying s. 280(1)).
- Unencoded external statutes and regulations: Bank Act s. 524(2) (s. 278(3)(a)), Financial Administration Act s. 155.1 and s. 155.1(3) (s. 280.3), Interest and Administrative Charges Regulations Part II (s. 280.3), and ETA regulations setting the prescribed interest rate (ss. 280(1)–(3)) and prescribed persons/classes for mandatory electronic filing (s. 278.1(2.1)).
- Extra-statutory Ministerial specifications not in the Act: electronic means specified by the Minister (s. 278(0.1)), prescribed manner of filing (s. 278(1)), written electronic-filing manner and eligibility criteria (ss. 278.1(1)–(2)), and Minister-specified manner for mandatory electronic filers (s. 278.1(2.1)).
- Interest compounding schedule and day-count calculation (underlying s. 280(1), (1.1), (2), (3), and (4.1)) remain outside typed formulas, and conditions across the block remain unlifted prose strings (marked debt).

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 1): `ETA-278-3 [overrides/T1] trigger 'subject to' in the provision text is not covered by any override edge's words: ...h (a) a bank, other than an authorized foreign bank that is subject to the restrictions and requirements referred to in subsection 524(2) of...`
- `tools/check_design_rules.py` (exit 0): `design-rules: 77 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-10-29)
