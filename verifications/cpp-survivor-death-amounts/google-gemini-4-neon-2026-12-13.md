# cpp-survivor-death-amounts: cross-family-judge run, 2026-12-13

- **Block:** `cpp-survivor-death-amounts` (Canada Pension Plan (C-8))
- **Judge:** independent blind bilingual judge, Google Gemini (google/gemini-4-neon, two blind sittings via Antigravity under @muzammilrahimi); cross-family to the recorded Anthropic Claude drafter (claude-opus-5-5)
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Google Gemini 4 Neon judging an Anthropic Claude Opus 5.5 block from statutory EN/FR packets and docs/rule-shape.md only (two blind sittings, zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Canada Pension Plan (C-8), C-8.xml, English and French, lims:pit-date 2024-12-17, lims:current-date 2026-10-19, src-data/laws-lois-xml
- **Scope:** 38 of 38 rules, 304 of 304 fields (all 8 fields per rule), English and French bilingual pass on all 38 rules (checkout `08e6405`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 273 |
| wrong | 0 |
| missing | 18 |
| contestable | 13 |

Rules right on all 8 fields: **18 of 38**. Verbatim XML anchor failures: **0**.

Defects by field: statement: 1 missing, 1 contestable; conditions: 1 contestable; formula: 10 contestable; overrides: 15 missing; defLinks: 2 missing, 1 contestable.

Bilingual pass (38 rules): **33** agree, **5** diverge-shared-meaning, **0** diverge-escalate. Gap calls: **8**. Escalations: **0**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CPP-46-5` | `formula` | `contestable` | The formula floors the adjusted base at zero via `excess` relying on the English phrase 'the amount remaining when', but neither the English nor the French version ('au montant obtenu par la soustraction') contains express floor-at-zero wording. |
| `CPP-46-5` | `overrides` | `missing` | Encodes the s. 80 exception edge but omits `exception` override edges modifying how downward adjustment factors under subsections 46(3), 46(3.1), and 46(4) apply (disapplying them to the full basic monthly amount). |
| `CPP-57-1.1` | `defLinks` | `contestable` | The formula directly takes `deathBenefit57_1_a` ('the lump sum referred to in that paragraph') as an input, but `defLinks` omits `CPP-57-1-A` (though `57(1)(a)` is already referenced in `overrides`). |
| `CPP-57-2-C-ii` | `overrides` | `missing` | The provision contains an express deeming/disapplication clause ('calculated ... as if the Pension Index for that year had not been subject to the limitation referred to in paragraph 43.1(2)(a) of the Canada Pension Plan, chapter C-5 of the Revised Statutes of Canada, 1970'), which requires a `deeming` (or `exception`) override edge with `targetEncoded: false`. |
| `CPP-57-3` | `overrides` | `missing` | Paragraph 57(3)(b) directs that section 51 'shall be read as a reference to the year in which the contributor died', an express read-as deeming modification of s. 51 (encoded as a `deeming` edge in CPP-57-2-B) that is missing from `overrides` here. |
| `CPP-58-1-A` | `conditions` | `contestable` | The fourth condition defines `monthsUnder45` by summing both reduction clauses cumulatively ('the total of the months counted by each reduction that applies'), whereas the first clause's present-tense exemption ('unless he is disabled') and the structure of the post-death clause also admit a non-cumulative/displacing reading. |
| `CPP-58-1-A` | `formula` | `contestable` | The formula makes two contestable interpretive choices not compelled by the statutory text: (1) adding the two 1/120 reductions cumulatively against the unreduced base via a summed `monthsUnder45` variable rather than treating them as mutually exclusive/displacing or successive multiplicative reductions, and (2) flooring the result at zero via `excess` despite no express floor-at-zero words in the statute. |
| `CPP-58-2-A` | `formula` | `contestable` | Encodes clause (i)(B)(II) ('an amount that, when added to ... is equal to ...') using `excess` (floored at zero) without express statutory floor words in EN or FR, as the statement itself acknowledges. |
| `CPP-58-2-A` | `overrides` | `missing` | Leaves `overrides` empty despite express statutory disapplications ('without regard to subsections 46(3) to (6)' and 'without regard to subsections 46(3.1) to (6)' — which include `46(5)`, encoded in this slice as CPP-46-5!) and an express deeming clause ('as if the benefit had commenced to be payable in the later of ...') for s. 45(2) adjustment. |
| `CPP-58-2-B` | `formula` | `contestable` | Encodes clause (ii)(B) ('an amount that, when added to ... is equal to ...') using `excess` (floored at zero) despite no express statutory floor words in EN or FR. |
| `CPP-58-2-B` | `overrides` | `missing` | Leaves `overrides` empty despite the express disapplication 'without regard to subsections 46(3) to (6)' (which includes `46(5)`, encoded in this slice as CPP-46-5) and the express deeming clause 'as if the benefit had commenced to be payable in the later of ...' for s. 45(2) adjustment. |
| `CPP-58-2-C` | `formula` | `contestable` | Encodes clause (i)(B) ('an amount that, when added to ... is equal to ...') using `excess` (floored at zero) despite no express statutory floor words in EN or FR. |
| `CPP-58-2-C` | `overrides` | `missing` | Leaves `overrides` empty despite express disapplications ('without regard to subsections 46(3) to (6)' and 'without regard to subsections 46(3.1) to (6)' — including `46(5)`, encoded in this slice as CPP-46-5) and the express deeming clause ('as if the benefit had commenced to be payable in the later of ...') for s. 45(2) adjustment. |
| `CPP-58-2-D` | `statement` | `missing` | The statement omits that the 25% of 1/12 three-year YMPE benchmark benefit in clause (i)(B) must be adjusted in accordance with subsection 45(2) as if it had commenced in the later of the qualification year and retirement-pension commencement year (included in CPP-58-2-B's statement and in the formula variable name, but missing from this statement). |
| `CPP-58-2-D` | `formula` | `contestable` | Encodes clause (i)(B) ('an amount that, when added to ... is equal to ...') using `excess` (floored at zero) despite no express statutory floor words in EN or FR. |
| `CPP-58-2-D` | `overrides` | `missing` | Leaves `overrides` empty despite the express disapplication 'without regard to subsections 46(3) to (6)' (which includes `46(5)`, encoded in this slice as CPP-46-5) and the express deeming clause 'as if the benefit had commenced to be payable in the later of ...' for s. 45(2) adjustment. |
| `CPP-58-3` | `statement` | `contestable` | The parenthetical summary of paragraph 58(3)(b) states 'the survivor reaching 65', omitting the statutory negative precondition 'not having reached that age at the time of the death of the contributor' (which prevents a pre-death 65th birthday from triggering paragraph (b)). |
| `CPP-58-3.1` | `defLinks` | `missing` | Subsection 58(3.1) directly incorporates the five triggering events enumerated in paragraphs 58(3)(a) to (e) (encoded as CPP-58-3 in this block), yet CPP-58-3 is omitted from defLinks. |
| `CPP-58-3.3` | `overrides` | `missing` | Paragraph 58(3.3)(b) directs that a statutory reference in section 51 ('the year in which a benefit becomes payable to the contributor') be read as a reference to the year of the contributor's death (FR: 'doit se lire comme si ... était'). Under docs/rule-shape.md, a directive that one thing be treated or read as another requires a deeming override edge (targetEncoded = false). |
| `CPP-58-3.4` | `defLinks` | `missing` | Subsection 58(3.4) directly incorporates the five triggering events enumerated in paragraphs 58(3)(a) to (e) (encoded as CPP-58-3 in this block), yet CPP-58-3 is omitted from defLinks. |
| `CPP-58-3.6` | `overrides` | `missing` | Paragraph 58(3.6)(b) directs that the reference in section 51 to the year in which a benefit becomes payable to the contributor is to be read as a reference to the year of death (FR: 'doit se lire comme si ... était'). Under docs/rule-shape.md, this requires a deeming override edge (targetEncoded = false). |
| `CPP-58-4` | `overrides` | `missing` | Subsection 58(4) directs that the s. 58(3) Pension Index ratio 'shall be calculated as if' (FR: 'comme si') the Pension Index for the year of death had not been subject to the 1.02x cap in former s. 43.1(2)(a), R.S.C. 1970, c. C-5. Under docs/rule-shape.md, this statutory counterfactual requires a deeming override edge (targetEncoded = false). |
| `CPP-58-5` | `overrides` | `missing` | Subsection 58(5) directs that the survivor's retirement pension be calculated 'without regard to any provision of the provincial pension plan referred to in that subsection' that reduces or precludes pensions at age 65+ due to employment earnings. Under docs/rule-shape.md, disapplying external statutory provisions requires an exception or notwithstanding override edge with targetEncoded = false. |
| `CPP-58-6` | `formula` | `contestable` | The algebraic combination of parts (a), (b), and (c) matches the text, but encoding 'an amount that, when added to [survivor's pension] ... equals the aggregate of' as excess (floored at zero) introduces a zero-floor not expressly stated in the statutory text (as the statement itself notes). |
| `CPP-58-6` | `overrides` | `missing` | While 'Subject to subsection (6.1)' is encoded, clause 58(6)(a)(ii)(B) also directs that the notional 25% of 1/12 MPEA benefit be adjusted under s. 45(2) 'as if the benefit had commenced to be payable in the later of' the qualification and disability-commencement years (FR: 'comme si la prestation avait commencé à être payable'). Under docs/rule-shape.md ('every deeming in it needs its own edge'), this requires a deeming override edge (targetEncoded = false). |
| `CPP-58-6.2` | `formula` | `contestable` | The algebraic combination of paragraphs (a) and (b) matches the text, but encoding 'an amount that, when added to [survivor's pension] ... equals the aggregate of' as excess (floored at zero) adds an implicit zero-floor not stated in the statutory text (acknowledged in the statement). |
| `CPP-58-6.2` | `overrides` | `missing` | While the exception edge for 'subsection (6) does not apply' is encoded, subparagraph 58(6.2)(b)(ii) also directs adjustment under s. 45(2) 'as if the benefit had commenced to be payable in the later of' the qualification and disability-commencement years. Under docs/rule-shape.md, this requires a deeming override edge (targetEncoded = false). |
| `CPP-58-8` | `formula` | `contestable` | The algebraic combination of parts (a), (b), and (c) matches the text, but encoding 'an amount that, when added to [provincial disability pension] ... equals the aggregate of' as excess (floored at zero) introduces a zero-floor not stated in the statutory text (acknowledged in the statement). |
| `CPP-58-8` | `overrides` | `missing` | While the exception edge for s. 80 agreements is encoded, clause 58(8)(a)(ii)(B) also directs adjustment under s. 45(2) 'as if the benefit had commenced to be payable in the later of' the qualification and disability-commencement years. Under docs/rule-shape.md, this requires a deeming override edge (targetEncoded = false). |
| `CPP-58-8.1` | `formula` | `contestable` | The algebraic combination of paragraphs (a) and (b) matches the text, but encoding 'an amount that, when added to [provincial disability pension] ... equals the aggregate of' as excess (floored at zero) adds an implicit zero-floor not stated in the statutory text (acknowledged in the statement). |
| `CPP-58-8.1` | `overrides` | `missing` | While the exception edges for s. 80 agreements and 'subsection (8) does not apply' are encoded, subparagraph 58(8.1)(b)(ii) also directs adjustment under s. 45(2) 'as if the benefit had commenced to be payable in the later of' the qualification and disability-commencement years. Under docs/rule-shape.md, this requires a deeming override edge (targetEncoded = false). |

## Bilingual escalations

None.

## Gap calls

- Intra-slice and external override edges are missing across multiple rules in Part A: CPP-46-5 omits `exception` edges targeting ss. 46(3), 46(3.1), and 46(4); CPP-57-2-C-ii omits a `deeming`/`exception` edge for the pre-1974 Pension Index limitation under former s. 43.1(2)(a), R.S.C. 1970, c. C-5; CPP-57-3 omits the `deeming` read-as edge targeting s. 51 in paragraph (b); and CPP-58-2-A through CPP-58-2-D omit both the `exception` edges for 'without regard to subsections 46(3) to (6)' / '46(3.1) to (6)' (which include intra-slice rule CPP-46-5!) and the `deeming` edges ('as if the benefit had commenced to be payable...') modifying s. 45(2).
- CPP-58-1.1-A carries a prose condition ('the year is 1986') without the Design Plan v2 prose-conditions debt marker present on the other 18 rules in Part A.
- CPP-57-3 has prose formula debt (`formula: null`, properly marked in its statement) because `CaLaw.Rules.Expr` lacks division by a variable for `totalPensionableEarnings / max(contributoryPeriodMonths, 36)`.
- External statutory definitions and referenced provisions relied on by Part A remain outside this slice: Pension Index, Year's Maximum Pensionable Earnings, Maximum Pensionable Earnings Average, basic number of contributory months, contributory period, survivor with dependent children, disabled, post-retirement disability benefit, provincial pension plan, and ss. 44(1)(c)-(d), 45(2), 46(1)-(4), 46(6), 47, 48(1)-(4), 51, 80, and former R.S.C. 1970, c. C-5, s. 43.1(2)(a).
- External CPP provisions relied upon by rules 19..37 but unencoded in this slice: s. 44(1) (survivor's pension qualification criteria, cited in CPP-58-9); s. 45(2) (annual Pension Index adjustment formula, cited in CPP-58-6, CPP-58-6.2, CPP-58-8, CPP-58-8.1, CPP-70.1-9); ss. 48.1, 48.2, and 51 (first and second additional monthly pensionable earnings calculations, cited in CPP-58-3.3 and CPP-58-3.6); ss. 55 to 55.3 including ss. 55(7) and 55.2(9) (division of unadjusted pensionable earnings / credit splitting, cited in CPP-58-3 and CPP-70.1-9); s. 56(1)(a) and (b) (disability pension flat rate and earnings-related amounts, cited in CPP-58-6 and CPP-58-6.2); s. 70.1(7) and the remaining subsections of s. 70.1 (reinstatement regime outside this block, cited in CPP-70.1-9); s. 80 (federal-provincial agreements, cited in CPP-58-8 and CPP-58-8.1); and former s. 43.1(2)(a) of the Canada Pension Plan, R.S.C. 1970, c. C-5 (historical 1.02x Pension Index limitation, cited in CPP-58-4).
- Core statutory definitions used across rules 19..37 are outside this chunk and unlinked in defLinks: 'Pension Index', 'Year's Maximum Pensionable Earnings', 'Maximum Pensionable Earnings Average', 'provincial pension plan', 'contributor', 'survivor', and the deemed date of disability under s. 42(2)(b).
- Delegated legislation and provincial law outside the Act: 'prescribed circumstances' in CPP-58-7 (fixed by the Canada Pension Plan Regulations), and provincial pension plan earnings-reduction and disability-benefit rules referenced by CPP-58-5, CPP-58-8, and CPP-58-8.1.
- Prose formula debt on CPP-58-7 (computation specified only as 'in a manner similar to' s. 58(6), not expressible as a typed Expr) and Design Plan v2 prose-condition debt across conditional rules in this chunk (note also that CPP-58-5 omits the explicit 'Prose conditions marked debt (Design Plan v2)' notice carried by the other conditional rules).

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 1): `CPP-57-2-C-ii [overrides/T1] trigger 'subject to' in the provision text is not covered by any override edge's words: ...to 1974, as if the pension index for that year had not been subject to the limitation referred to in paragraph 43.1(2)(a) of the canada pens...`
- `tools/check_design_rules.py` (exit 0): `design-rules: 76 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2024-12-17)
