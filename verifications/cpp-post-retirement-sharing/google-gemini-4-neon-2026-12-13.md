# cpp-post-retirement-sharing: cross-family-judge run, 2026-12-13

- **Block:** `cpp-post-retirement-sharing` (Canada Pension Plan (C-8))
- **Judge:** independent blind bilingual judge, Google Gemini (google/gemini-4-neon, three blind sittings via Antigravity under @muzammilrahimi); cross-family to the recorded Anthropic Claude / Muse Spark drafter
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Google Gemini 4 Neon judging an Anthropic Claude / Muse Spark block from full Canada Pension Plan Body EN/FR packets and docs/rule-shape.md only (three blind sittings, zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Canada Pension Plan (C-8), C-8.xml, English and French, lims:pit-date 2024-12-17, lims:current-date 2026-10-19, src-data/laws-lois-xml
- **Scope:** 77 of 77 rules, 616 of 616 fields (all 8 fields per rule), English and French bilingual pass on all 77 rules (checkout `6d5088d`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 559 |
| wrong | 3 |
| missing | 44 |
| contestable | 10 |

Rules right on all 8 fields: **37 of 77**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 3 contestable; actor: 2 contestable; statement: 2 wrong, 4 missing, 2 contestable; conditions: 14 missing; amounts: 12 missing; formula: 3 contestable; overrides: 1 wrong, 10 missing; defLinks: 4 missing.

Bilingual pass (77 rules): **63** agree, **12** diverge-shared-meaning, **2** diverge-escalate. Gap calls: **15**. Escalations: **2**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CPP-48-2` | `actor` | `contestable` | Subsection 48(2) uses impersonal passive phrasing ('there may be deducted') and does not name the Minister, unlike sections 55(1)/(4)/(8); subsections 48(3) and 48(4) use the same passive calculation framing and carry actor 'the Act'. |
| `CPP-48-2` | `overrides` | `missing` | Omits exception/notwithstanding override edges for the carve-out 'calculated without regard to subsections (3) and (4)' targeting encoded provisions 48(3) and 48(4). |
| `CPP-48-4` | `overrides` | `missing` | Subparagraph 48(4)(a)(i) contains a deeming rule directing that any fraction of a month be taken to be a complete month; no deeming override edge is encoded for it. |
| `CPP-48-5` | `kind` | `contestable` | Subsection 48(5) does not gate whether another rule applies; it locks in the drop-out percentage already used under s. 48(4) for subsequent benefits calculated from the same average, making it a computation rule/override ('definition' or 'duty') rather than an 'applicationGate'. |
| `CPP-48-5` | `conditions` | `missing` | Conditions is empty despite the triggering prerequisites that a deduction/calculation has been made under s. 48(4) (explicit in FR) and that another benefit is being calculated based on that same average monthly pensionable earnings. |
| `CPP-53p3-1` | `statement` | `wrong` | Inaccurately groups F with A to E as ratios for the five years before the year the contributor became a family allowance recipient; in fact A to E cover those five prior years, whereas F applies to the year in which the contributor became a family allowance recipient (either a previously attributed amount under s. 53.3, 0 if January, or min(1, G/[H × (M6/12)])). The statement also omits the definitions of M1–M6, Q (including the 36-month / 0.4 factor), R (floor of 36), and T. |
| `CPP-53p3-1` | `amounts` | `missing` | Amounts is empty while formula is null, omitting explicit statutory constants and thresholds in s. 53.3(1): the 36-month threshold/floor in Q and R, the 0.4 factor in Q, the 12-month divisor/minuend in F and M1, the cap of 1 in F, and the 5-year lookback. |
| `CPP-53p3-2` | `formula` | `contestable` | The typed formula applies binary 'greater' to only two child variables (attributedAmountChildA, attributedAmountChildB), whereas s. 53.3(2) applies to any number of children greater than one; although the statement notes this two-child specialization, the typed formula does not model 3 or more children. |
| `CPP-53p3-5` | `amounts` | `missing` | Omits the 5-year lookback window ('five years before the year in which they became a family allowance recipient'), which is a statutory numeric threshold not carried in the typed formula. |
| `CPP-53p4-1` | `statement` | `contestable` | Accurately summarizes A to E but omits the operative definitions of F (prior attribution, January zero, or min(1, G/[H × (M6/12)])), M1–M6 (including 12 − M6), R (greater of 36 and sum of M1–M6), and T (YAMPE minus YMPE), leaving key variables in the prose formula unexplained. |
| `CPP-53p4-1` | `amounts` | `missing` | Amounts is empty while formula is null, omitting explicit statutory constants in s. 53.4(1): the 36-month floor in R, the 12-month divisor/minuend in F and M1, the cap of 1 in F, and the 5-year lookback. |
| `CPP-53p4-2` | `formula` | `contestable` | The typed formula applies binary 'greater' to only two child variables, whereas s. 53.4(2) applies to any number of children greater than one; although documented in the statement, the formula does not model 3 or more children. |
| `CPP-53p4-4` | `amounts` | `missing` | Amounts is empty while formula is null, omitting both the 5-year lookback window and the 12-month divisor in A × (M ÷ 12). |
| `CPP-53p4-4` | `formula` | `contestable` | Left as prose formula debt because of two parallel replacements, even though both paragraphs (a) and (b) use the exact same Expr-representable formula A × (M ÷ 12) typed in CPP-53p3-5 and could have been split into two rules with typed formulas. |
| `CPP-54` | `defLinks` | `missing` | Section 54 applies to a division under section 55 or section 55.1, but defLinks only links CPP-55-4 and omits the corresponding s. 55.1 / s. 55.2(5) base-division rule in this slice (compare CPP-54p1 and CPP-54p2, which link CPP-55p2-5p1 and CPP-55p2-5p2). |
| `CPP-55-1` | `overrides` | `missing` | The override phrase 'Subject to this section, subsections 55.2(2), (3) and (4) and section 55.3' omits any subjectTo edge for 'this section' (FR: 'des autres dispositions du présent article', which subordinates s. 55(1) to the rest of s. 55 such as ss. 55(2) and 55(6)), and narrows 'section 55.3' to only '55.3(1)'. |
| `CPP-55-2` | `statement` | `contestable` | Paragraph (b) summary says 'preceding the registered date of the marriage or the judgment', collapsing 'the effective date of the judgment granting a divorce' into 'the judgment'; under divorce law a divorce judgment's rendering date and effective date can fall in different calendar years. |
| `CPP-55-2` | `overrides` | `missing` | Paragraph (c) contains two distinct deeming clauses (deemed cohabitation throughout the year of marriage, and deemed non-cohabitation at any time during the year of divorce or annulment), but only one deeming edge is encoded and its words quote only the first deeming. |
| `CPP-55-6` | `statement` | `missing` | Paragraph (d) in the statement omits 'under this Act or a provincial pension plan', omitting that disability-excluded months under a provincial pension plan (e.g., QPP) are also barred from division. |
| `CPP-55-6` | `conditions` | `missing` | Conditions is empty even though s. 55(6)(a)–(d) sets out four distinct statutory triggers/periods in which division is prohibited. |
| `CPP-55-6` | `amounts` | `missing` | Omits the statutory multiplier 2 ('twice the Year's Basic Exemption' / 'le double de l'exemption de base de l'année') in paragraph (a). |
| `CPP-55-8` | `actor` | `contestable` | Subsection 55(8) both imposes a notification duty (on the Minister) and grants a right of appeal to the applicant, the former spouse, or the former spouse's estate; naming only 'the Minister' omits the actors holding the appeal right. |
| `CPP-55-8` | `statement` | `wrong` | Overstates appeal standing as 'a person dissatisfied with the division or its result', whereas s. 55(8) restricts the right of appeal specifically to 'the applicant or the former spouse or the former spouse's estate'. |
| `CPP-55-8` | `conditions` | `missing` | Omits the condition triggering the right of appeal ('where the applicant or the former spouse or the former spouse’s estate is dissatisfied with the division or the result thereof'). |
| `CPP-55p1-1` | `conditions` | `missing` | The condition for paragraph (c) omits the statutory alternative in subparagraph (c)(i) that one of the former common-law partners died during the one-year separation period, making the encoded condition stricter than the Act. |
| `CPP-55p1-1` | `amounts` | `missing` | The amounts list is empty despite four explicit statutory time thresholds/deadlines in s. 55.1(1): the 1-year separation period in (b)(i) and (c)(i), the 3-year post-death application limit in (b)(ii), and the 4-year application limit in (c)(ii). |
| `CPP-55p1-1` | `overrides` | `missing` | The chapeau 'Subject to this section and sections 55.2 and 55.3' is encoded with subjectTo edges only to 55.2(3) and 55.3(1), omitting encoded gating, discretionary, barring, and incapacity provisions in the same slice: 55.1(3), 55.1(5), 55.2(7), 55.2(8), 55.2(8.1), 55.2(8.2), and 55.3(2). |
| `CPP-55p1-2` | `statement` | `missing` | The statement summarizes subparagraph (b)(i) only as incapacity to form or have the intention to live separate and apart, omitting the second statutory alternative of becoming incapable of continuing to live separate and apart of the person's own volition. |
| `CPP-55p1-5` | `conditions` | `missing` | Conditions capture paragraphs (a) and (b) but omit the chapeau temporal limitation that refusal must occur before the division is made and cancellation within the prescribed period after the division is made (as well as the Minister's satisfaction requirement). |
| `CPP-55p2-3` | `conditions` | `missing` | The conditions list omits two statutory requirements of paragraph (a): that the agreement must be a written agreement and that it must have been entered into on or after June 4, 1986. |
| `CPP-55p2-4` | `conditions` | `missing` | The conditions list is empty, omitting the statutory triggers that activate the Minister's notification duty: being informed of a divorce or nullity judgment or receiving an application under s. 55 or s. 55.1(1)(b) or (c). |
| `CPP-55p2-7` | `conditions` | `missing` | The conditions list is empty, omitting both the trigger condition (a cohabitation month for which either person contributed to a provincial pension plan) and the internal 'unless' carve-out where provincial-plan UPE are divided in a substantially similar manner. |
| `CPP-55p2-8` | `statement` | `missing` | Paragraph (d) in the statement omits 'under this Act or a provincial pension plan', omitting that disability-excluded months under a provincial pension plan also bar division of base UPE. |
| `CPP-55p2-8` | `conditions` | `missing` | The conditions list is empty despite four explicit statutory prohibition triggers in paragraphs (a) through (d). |
| `CPP-55p2-8` | `amounts` | `missing` | The amounts list captures ages 18 and 70 but omits the statutory threshold multiplier 'twice' (2x) the Year's Basic Exemption in paragraph (a). |
| `CPP-55p2-8p1` | `conditions` | `missing` | The conditions list is empty despite three explicit statutory prohibition triggers in paragraphs (a) through (c). |
| `CPP-55p2-8p1` | `amounts` | `missing` | The amounts list captures ages 18 and 70 but omits the statutory threshold multiplier 'twice' (2x) the Year's Basic Exemption in paragraph (a). |
| `CPP-55p2-8p2` | `conditions` | `missing` | The conditions list is empty despite the two explicit statutory prohibition triggers in paragraphs (a) and (b). |
| `CPP-55p2-9` | `overrides` | `missing` | The phrase 'but subject to the division' is given a subjectTo edge only to 55.2(5), omitting subjectTo edges to the encoded additional-tier division rules 55.2(5.1) and 55.2(5.2) even though the edge note itself states that subsections 55.2(5) to (5.2) effect the division. |
| `CPP-55p3-1` | `defLinks` | `missing` | Missing defLink to CPP-55p3-3 (s. 55.3(3)), which expressly defines 'a period of incapacity' for the purposes of subsections 55.3(1) and (2). |
| `CPP-55p3-2` | `conditions` | `missing` | The conditions list omits the chapeau triggering prerequisites (that the application is made under s. 55(1) or s. 55.1(1)(b)/(c) or prescribed information is received under s. 55.1(1)(a), and that the Minister is satisfied on evidence provided by or on behalf of a person subject to the division). |
| `CPP-55p3-2` | `amounts` | `missing` | The amounts list captures 12 months and 30 days but omits the 1-month deadline cap ('not more than one month after the month in which the person had ceased to be so incapable') in subparagraph (c)(ii). |
| `CPP-55p3-2` | `defLinks` | `missing` | Missing defLink to CPP-55p3-3 (s. 55.3(3)), which expressly defines 'a period of incapacity' for the purposes of subsections 55.3(1) and (2). |
| `CPP-55p3-3` | `overrides` | `missing` | Missing an exception override edge (targetEncoded=false) for the words 'except as otherwise prescribed', which point outside the slice to exceptions in the Regulations. |
| `CPP-55p3-4` | `overrides` | `missing` | Per docs/rule-shape.md, an application gate carries subjectTo override edges sitting on the gate provision targeting the gated rules; CPP-55p3-4 has no edges linking 'This section applies only to...' to 55.3(1) and 55.3(2). |
| `CPP-44-1G` | `overrides` | `wrong` | The override words are 'Subject to this Part' (Part II as a whole, including commencement, calculation, and eligibility rules), but the encoded target narrows this to '60(1)', which is not named in s. 44(1). Under rule-shape.md, an override aiming outside the slice should name the statutory target ('this Part'). |
| `CPP-59p1-1p1` | `amounts` | `missing` | Because formula is null (prose formula debt), amounts captures C = 0.00625 but omits the explicit annual-to-monthly divisor 12 in the statutory formula [(A × F/B) × C × D × E]/12. |
| `CPP-59p1-3` | `amounts` | `missing` | Because formula is null (prose formula debt), amounts captures C = 0.00208 and the 0.15/0.3/0.5/0.75 phase-in multipliers, but omits the explicit annual-to-monthly divisor 12 in [(A × F/B) × C × D × E]/12. |
| `CPP-59p1-5` | `amounts` | `missing` | Because formula is null (prose formula debt), amounts captures C = 0.00833 but omits the explicit annual-to-monthly divisor 12 in [(A × F/B) × C × D × E]/12. |
| `CPP-59p1-7` | `defLinks` | `missing` | Subsection 59.1(7) expressly modifies factor E for the calculations under subsections (1.1), (3), and (5) (all encoded as CPP-59p1-1p1, CPP-59p1-3, and CPP-59p1-5), yet defLinks is empty, inconsistent with CPP-59p1-2, CPP-59p1-4, and CPP-59p1-6 which link to the calculation subsections they modify. |
| `CPP-65p1-1` | `overrides` | `missing` | The phrase 'but subject to this section' is mapped to subjectTo edges only for 65.1(6) and 65.1(7), omitting a subjectTo edge to 65.1(4) (CPP-65p1-4), which directly prohibits the Minister from approving an assignment where a binding opt-out agreement exists (and omitting other governing rules of s. 65.1 such as 65.1(9)-(11)). |
| `CPP-65p1-4` | `conditions` | `missing` | The conditions list omits three explicit preconditions in paragraph 65.1(4)(a): that the agreement is in writing, that it is between persons subject to an assignment under s. 65.1, and that it was entered into on or after June 4, 1986. |
| `CPP-65p1-5` | `conditions` | `missing` | The Minister's duty to notify the other spouse or common-law partner is triggered upon receiving an application from one spouse or common-law partner for an assignment under s. 65.1, yet conditions is empty (unlike CPP-65p1-12, which encodes its analogous trigger in conditions). |
| `CPP-65p1-6` | `kind` | `contestable` | Encoded as applicationGate because s. 65.1(1) incorporates its circumstances as an eligibility condition, but its own operative text imposes a mandatory directive ('the assignment shall be made in respect of both retirement pensions and, in the case described in paragraph (b), in accordance with the agreement'), which also supports kind 'duty' (with actor 'the Minister'). |
| `CPP-65p1-7` | `kind` | `contestable` | Encoded as applicationGate because s. 65.1(1) incorporates its circumstances as an eligibility condition, but its own operative text imposes a mandatory restriction ('the assignment shall be made only in respect of the retirement pension of the contributor'), which also supports kind 'duty'. |
| `CPP-65p1-9` | `statement` | `missing` | The statement notes 'adjusted under s. 45' only for paragraph (a), omitting the statutory requirement that the paragraph (b) (s. 46(1)(b)) and paragraph (c) (s. 46(1)(c)) portions are also adjusted in accordance with section 45. |
| `CPP-65p1-11` | `overrides` | `missing` | Paragraph 65.1(11)(b) contains an explicit deeming/reading-as directive ('a reference to “persons subject to a division” shall be read as a reference to “spouses or common-law partners”'), which requires a deeming override edge under rule-shape.md, yet overrides is empty. |

## Bilingual escalations

1. **`CPP-55p3-1`** (`bilingual`):
   - Reading A: EN s. 55.3(1): incapacity of a divorced/annulled spouse to form or express an intention 'to provide the information to the Minister' (the prescribed information referred to in s. 55.1(1)(a)).
   - Reading B: FR s. 55.3(1): incapacity to form or express an intention 'd’informer le ministre du jugement visé à l’alinéa 55.1(1)a)' (to inform the Minister of the divorce or nullity judgment), a distinct element of s. 55.1(1)(a).
2. **`CPP-55p3-2`** (`bilingual`):
   - Reading A: EN s. 55.3(2): applies to an application for a division of unadjusted pensionable earnings, measures the cessation and filing window under s. 55.1(1)(a) from when 'the information was actually received by the Minister', allows filing 'not more than one month after the month' of cessation when the incapacity period is under 30 days, and backdates to the commencement of 'the person’s last relevant period of incapacity'.
   - Reading B: FR s. 55.3(2): refers in the chapeau to 'une demande de prestation' (benefit application), measures the cessation and filing window under s. 55.1(1)(a) from when 'le ministre a été informé du jugement', specifies 'au cours du mois qui suit celui' (literally only the following month) for periods under 30 days, and omits 'last relevant' ('la période d’incapacité').

## Gap calls

- Section 55(9) (Governor in Council regulation-making power for s. 55 division applications, withdrawals, approval procedures, and evidence) is present in section 55 but unencoded.
- Section 48(1) (base calculation of average monthly pensionable earnings for pensions commencing after December 1975) is present in section 48 and referenced by ss. 48(2)–(4), encoded externally in cpp-retirement.
- Sections 53, 53.1, and 53.2 (determination of base, first additional, and second additional unadjusted pensionable earnings) are referenced by ss. 53.3(1), 53.4(1), 53.5, 53.6, 54, 54.1, and 54.2 and are unencoded.
- Section 78 (method for determining total pensionable earnings attributable to contributions under the Act, referenced in s. 55(4)) is unencoded.
- Section 45 (referenced in s. 55(7), encoded in cpp-retirement) and Part II appeal provisions (referenced in s. 55(8), in cpp-admin-appeals) are outside this slice.
- Regulations delegated by ss. 55(1) (prescribed persons), 55(3) (prescribed manner of determining months of cohabitation), and 55(8) (prescribed manner of notification) are unencoded.
- Statutory definitions relied upon by rules 0..25 are not encoded in this chunk: 'family allowance recipient', 'basic number of contributory months', 'contributory period', 'first additional contributory period', 'second additional contributory period', 'Year's Basic Exemption', 'Year's Maximum Pensionable Earnings', 'Year's Additional Maximum Pensionable Earnings', 'unadjusted pensionable earnings', and 'provincial pension plan'.
- Canada Pension Plan Regulations prescribed matters referenced in ss. 55(9), 55.1(1)(a)–(c), 55.1(3), 55.1(4), 55.1(5), 55.2(4), 55.2(7), 55.2(10), 55.2(11), and 55.3(3) are not encoded (and the prescribed-period and prescribed-manner gaps are not explicitly marked in the statements of CPP-55p1-5, CPP-55p2-4, and CPP-55p2-10).
- External CPP computation and benefit-adjustment provisions referenced in this chunk are outside the slice: ss. 78, 78.1, and 78.2 (referenced in ss. 55.2(5), (5.1), (5.2)) and ss. 46 and 45(2) (referenced in s. 55.2(9)).
- Statutory definitions defined outside this chunk are not encoded here: 'unadjusted pensionable earnings', 'Year's Basic Exemption', 'provincial pension plan', 'contributory period', 'spouse', 'common-law partner', and 'estate or succession'.
- Provincial family law governing express opt-out agreements (s. 55.2(3)(b)) and substantially similar provincial pension plan division regimes (ss. 55.2(6)–(6.2) and 55.2(7)) live outside the federal Act and are not encoded.
- Typed Cond predicates are not yet encoded (prose conditions debt across the chunk, and several prohibition/duty rules leave the conditions list empty).
- Unencoded regulatory details not explicitly marked as gaps in their statements: the prescribed manner and form of a pension-sharing application (s. 65.1(1)) and the prescribed manner of spousal/partner notifications (ss. 65.1(5) and 65.1(12)), which reside in the Canada Pension Plan Regulations.
- Unencoded statutory definitions referenced in s. 59.1 and not linked in defLinks: Year's Maximum Pensionable Earnings (YMPE), Year's Additional Maximum Pensionable Earnings (YAMPE), and Maximum Pensionable Earnings Average (MPEA).
- Unencoded graph link between s. 65.1(1) (Minister's discretionary power to approve an assignment, 'subject to this section') and s. 65.1(4) (mandatory prohibition on approving an assignment when a qualifying opt-out agreement binds the Minister).

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 1): `CPP-55p1-3 [overrides/T1] trigger 'subject to' in the provision text is not covered by any override edge's words: ... cohabitation (3) for the purposes of this section, persons subject to a division of unadjusted pensionable earnings must have cohabited for...`
- `tools/check_design_rules.py` (exit 0): `design-rules: 77 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2024-12-17)
