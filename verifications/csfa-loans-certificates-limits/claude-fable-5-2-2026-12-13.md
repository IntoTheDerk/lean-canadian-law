# csfa-loans-certificates-limits: cross-family-judge run, 2026-12-13

- **Block:** `csfa-loans-certificates-limits` (Canada Student Financial Assistance Act (S-22.7))
- **Judge:** independent blind bilingual judge, Anthropic Claude (claude-fable-5-2, two blind sittings via Claude Code CLI under @muzammilrahimi); cross-family to the recorded Meta Muse Spark drafter
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Anthropic Claude Fable 5.2 judging a Meta Muse Spark block from full CSFA Body EN/FR packets and docs/rule-shape.md only (two blind sittings, zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Canada Student Financial Assistance Act (S-22.7), S-22.7.xml, English and French, lims:pit-date 2026-03-26, lims:current-date 2026-03-31, src-data/laws-lois-xml
- **Scope:** 35 of 35 rules, 280 of 280 fields (all 8 fields per rule), English and French bilingual pass on all 35 rules (checkout `08e6405`).
- **Raw verdicts:** `claude-fable-5-2-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 258 |
| wrong | 1 |
| missing | 4 |
| contestable | 17 |

Rules right on all 8 fields: **19 of 35**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 2 contestable; actor: 1 wrong, 1 contestable; statement: 2 contestable; conditions: 1 missing, 4 contestable; amounts: 2 contestable; formula: 1 contestable; overrides: 3 contestable; defLinks: 3 missing, 2 contestable.

Bilingual pass (35 rules): **18** agree, **15** diverge-shared-meaning, **2** diverge-escalate. Gap calls: **23**. Escalations: **2**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CSFA-D-DESIGNATED-INSTITUTION` | `conditions` | `contestable` | The second string is an inclusion, not a condition. Read conjunctively with the first, the list would require an institution to be both designated under subsection 3(1) and a specified educational institution under the Canada Student Loans Act. The text makes these two alternative routes into the class (EN 'means ... and includes'; FR 'ou'). |
| `CSFA-D-SERVICE-PROVIDER` | `statement` | `contestable` | The statement limits the term to 'the purposes of section 6.2'. The text has no such limit: the parenthetical simply names the term, and FR uses 'ci-après' (hereinafter), which carries the label forward through the Act. The section-only scope is the encoder's addition. |
| `CSFA-D-SERVICE-PROVIDER` | `conditions` | `contestable` | The first condition follows EN ('incorporated under the laws of Canada or a province'). FR reads 'constituée par une loi fédérale ou provinciale', which is literally narrower: constituted by an Act, not under general incorporation laws. The encoded class depends on which version governs. See the escalation. |
| `CSFA-D-SERVICE-PROVIDER` | `defLinks` | `contestable` | The link to CSFA-D-MINISTER is not supported by the definitional words the rule quotes or by its statement; neither mentions the Minister. The Minister appears only in the surrounding power to enter into an agreement, which this rule does not encode. |
| `CSFA-12-2` | `statement` | `contestable` | The statement gives the three considerations as a bare list, which a formaliser would read as closed. FR says the amount takes them into account 'notamment' (in particular), so the list is not exhaustive. EN 'taking into consideration' is silent on exhaustiveness, so the shared meaning is three mandatory but non-exhaustive considerations. The statement should say so. |
| `CSFA-12-2` | `defLinks` | `contestable` | Paragraph (b) uses 'course-related supplies', and 'course' is a term subsection 2(2) assigns to the regulations. No CSFA-D-COURSE rule or link exists, and the 2(2) rules say sections 12 to 14 do not use 'course'. FR weighs against treating this as the defined term: it says 'fournitures scolaires' and does not use 'cours'. Separately, the first condition string imports 'financial assistance' from 12(1)(b) but CSFA-D-FINANCIAL-ASSISTANCE is not linked. |
| `CSFA-12-4` | `conditions` | `contestable` | The rule reaches only a student loan prescribed by regulations made under paragraph 15(1)(j) (the marginal note says 'certain' full-time students). That extent limit appears in the statement but not in the conditions list, which carries the other two limits (full-time student, certificate issued). The conditions list alone overstates the rule's reach to every full-time student loan. |
| `CSFA-12-5` | `kind` | `contestable` | The text is permissive ('may be adjusted'), not a fixing of what an amount means. It reads as a power or permission to adjust the prescribed cap, held by an unnamed regulation-maker. Carrying it as a definition under the computation convention is defensible, but the statement does not record the strain as the rule-shape requires for provisions carried under a convention. |
| `CSFA-12-7` | `conditions` | `missing` | The provision has an in-text carve-out (loans under subsections (4) and (6)) and an extent limit (assistance in respect of which a certificate is issued). The rule-shape puts carve-outs written inside the provision's own text in the conditions. The conditions list is empty, while sibling rules CSFA-12-4 and CSFA-12-6 do list their certificate condition. |
| `CSFA-12-8` | `conditions` | `contestable` | The rule reaches only financial assistance for which no certificate of eligibility is required. That limit is in the statement, but the conditions list is empty, which is inconsistent with CSFA-12-4 and CSFA-12-6, where the certificate limit is a condition. |
| `CSFA-13` | `actor` | `wrong` | The actor field must name who bears the norm. 'The aggregate of student loans made under this Act' is the thing capped, not a bearer. The provision is drafted in the passive and names no bearer. The actor should be whoever makes loans under the Act (the Minister or lenders), or the rule should say that the text names none. |
| `CSFA-14-1` | `amounts` | `contestable` | The provision has two numeric periods: twelve months of notice ('at least', inclusive) and a six-month payment deadline ('not later than', inclusive). The amounts list is empty, while CSFA-14-4 records its numeric bounds (18, 25) in amounts. The periods are in the conditions prose, so this is an inconsistency of recording, not a lost fact. |
| `CSFA-14-2` | `overrides` | `contestable` | The rule-shape says a deeming edge's target is a subject matter, not a provision (here: the province, deemed to have given the subsection (1) notice for the loan year of coming into force). The edge names the provision '14(1)' as target. That provision is encoded in this slice (CSFA-14-1), yet the edge is marked targetEncoded false. The flag follows the never-encoded convention for deeming edges, but the target should then be the subject matter. |
| `CSFA-14-3` | `amounts` | `contestable` | The six-month notice period ('at least', inclusive, shortenable by the Minister) is a numeric threshold that is not recorded in amounts, while CSFA-14-4 records its numeric bounds there. It is in the conditions prose. |
| `CSFA-14-4` | `actor` | `contestable` | The rule-shape says definition rules carry "the Act" as actor. This definition-kind rule carries "the Minister". The Minister's role as determiner is already in the conditions, so the actor departs from the contract without adding information. If the Minister is meant to bear a duty to determine, the kind is the field to revisit. |
| `CSFA-14-4` | `formula` | `contestable` | The single variable 'escalatorProduct' reads 'for each loan year in the period' as a cumulative product of the yearly escalators from 1991-92 to the current loan year. That is the sensible reading (it telescopes the 1990 base cost to the current year), but it is an interpretive choice. Neither language states the compounding outright, and the statement does not say what the variable stands for. The bare subtraction with no floor is correct: subsection (8) floors only the subsection (6) formula. |
| `CSFA-D-NET-COSTS` | `defLinks` | `missing` | Element B(d) uses 'financial assistance', a term this block encodes as CSFA-D-FINANCIAL-ASSISTANCE (linked from CSFA-12-3, 12-7 and 12-8). The rule's defLinks omit it. |
| `CSFA-D-TOTAL-PROG-NET-COSTS` | `defLinks` | `missing` | Element B(d) uses 'financial assistance', which the block encodes as CSFA-D-FINANCIAL-ASSISTANCE. The rule's defLinks omit it. |
| `CSFA-14-7` | `kind` | `contestable` | The rule-shape lists seven kinds and says the application-gate kind does not exist yet; until a proposal adds it, a gate is carried as a definition with the strain recorded in the statement. This rule uses kind 'applicationGate'. If a later proposal added the kind (not visible to this blind review), the kind is right; against the contract as supplied it is not a valid kind. |
| `CSFA-14-7` | `overrides` | `contestable` | The rule-shape says a gate's edge to the gated rule is a 'subjectTo' edge sitting on the gate provision. The edge here is kind 'exception'. The marginal note 'Exception' supports the encoder's choice, and the operative words are 'only if', which are neither 'subject to' nor 'except'. The edge kind departs from the contract's worked convention and the note does not say why. |
| `CSFA-14-7` | `defLinks` | `missing` | Paragraph (c) uses 'student loans', which the block encodes as CSFA-D-STUDENT-LOAN (linked from CSFA-D-NET-COSTS and others). The rule's defLinks omit it while linking borrower from the same paragraph. |
| `CSFA-14-8` | `overrides` | `contestable` | Same point as CSFA-14-2: the rule-shape says a deeming edge targets a subject matter (here: a negative result of the formula, deemed to be zero), not a provision. The edge names the provision '14(6)', which is encoded in this slice, and marks it targetEncoded false. CSFA-14-7's edge to the same '14(6)' target is marked true, so the slice treats one target two ways. |

## Bilingual escalations

1. **`CSFA-D-SERVICE-PROVIDER`** (`bilingual`):
   - Reading A: English: 'any corporation incorporated under the laws of Canada or a province and carrying on business in Canada'. Any corporation formed under general federal or provincial corporate law qualifies. This is the reading encoded.
   - Reading B: French: 'une personne morale constituée par une loi fédérale ou provinciale faisant affaire au Canada'. Read literally, only a corporation constituted by a federal or provincial Act qualifies, a narrower class. Daoust step one favours this narrower common meaning; step two (legislative intent) appears to favour reading A. The conflict between the two steps is unresolved.
2. **`CSFA-D-NET-PER-CAPITA-COSTS`** (`bilingual`):
   - Reading A: EN: the numerator is 'the amount by which the total program net costs for that loan year exceed the aggregate of the net costs for that loan year for all provinces that are not participating provinces in that loan year'. This is an excess, nil when the total does not exceed the aggregate, so net per capita costs can never be negative.
   - Reading B: FR: 'le numérateur est la différence entre le coût net total du programme pour l’année en question et le total des coûts nets pendant celle-ci pour les provinces non participantes'. This is a plain difference with no floor, so the numerator, net per capita costs and the escalators built on them can be negative when the non-participating provinces' net costs exceed the total program net costs.

## Gap calls

- Subsection 2(3) is not encoded in rules 0..17. For loan years before the section came into force, words and expressions take the meanings assigned by the Canada Student Loans Act. This qualifies every section 2 definition rule here, and none of them records it.
- Subsection 2(4) (electronic documents and communications) is not encoded in rules 0..17.
- Section 6.2 is encoded only as the term 'service provider'. Not encoded in this chunk: the Minister's power in 6.2(1) to enter into agreements and its listed matters (a) to (g), the two-business-day deposit duty in 6.2(2) with its 'Despite section 3 of the Receipt and Deposit of Public Money Regulations, 1997' override, and the definition of 'business day' in 6.2(3). The service provider rule's statement does not name these omissions.
- The designation provision, subsection 3(1) including paragraph 3(1)(a), is relied on by rules 0, 1, 16 and 17 but is not in the packet and has no rule in this chunk.
- Usage cross-references to s. 13 and s. 14 in the statements of CSFA-D-BORROWER, CSFA-D-LOAN-YEAR and CSFA-D-STUDENT-LOAN, and the claim in all ten 2(2) rules that 19 further terms are not used by 'sections 12 to 14', could be verified only for s. 12. Sections 13 and 14 are not in the packet.
- The claim that 'course' is unused in sections 12 to 14 is open to question on the EN text: paragraph 12(2)(b) says 'course-related supplies'. FR ('fournitures scolaires') does not use the defined term 'cours', which supports the encoder's position. The point should be recorded, not left silent.
- All ten subsection 2(2) rules carry the string 'The regulatory text itself is a named gap' in conditions. That is a gap note, not a condition the provision attaches. Under the rule shape, gaps belong in the statement, where these rules already record it.
- The usage notes for full-time student, part-time student and period of studies cite only s. 12. All three are also used in the definition of qualifying student in subsection 2(1), paragraphs (b) and (c).
- CSFA-D-QUALIFYING-STUDENT: the third condition string says 'for that period of studies', while the statement and the EN text say 'a period of studies described in paragraph (b)'. The condition follows the FR ('cette période d'études'). The internal inconsistency should be reconciled in the rule.
- CSFA-12-2: the FR 'notamment' (non-exhaustive considerations) is not reflected anywhere in the rule.
- Subsections 12(3) to 12(8) are outside rules 0..17 and were not judged here.
- External definitions that the rules themselves name as unencoded: 'specified educational institution' (Canada Student Loans Act), 'financial institution' (Bank Act), 'permanent resident' and 'protected person' (Immigration and Refugee Protection Act), registration under the Indian Act, and the regulations that give the nine encoded 2(2) terms and the 19 unencoded 2(2) terms their meanings.
- CSFA-12-3, 12-4, 12-6, 12-7, 12-8, CSFA-D-NET-COSTS and CSFA-D-TOTAL-PROG-NET-COSTS all rely on 'certificate of eligibility', but no rule in this chunk links a definition for it. If the Act defines the term (not checkable from the packet), it belongs in the definition closure or should be named as a gap.
- CSFA-14-4, CSFA-14-5, CSFA-D-NET-PER-CAPITA-COSTS and CSFA-D-TOTAL-PROG-NET-COSTS rely on 'participating province(s)' and 'provinces that are not participating provinces'. No defLink or stated gap covers the term, and the packet does not show whether the Act defines it.
- CSFA-D-NET-COSTS and CSFA-D-TOTAL-PROG-NET-COSTS omit a defLink to CSFA-D-FINANCIAL-ASSISTANCE for 'restrictions to financial assistance' in element B(d). CSFA-14-7 omits a defLink to CSFA-D-STUDENT-LOAN for paragraph (c).
- CSFA-12-7 carries the carve-out 'other than a loan to which subsection (4) or (6) applies' and the certificate limit only in the statement; the conditions list is empty. CSFA-12-8 likewise leaves its certificate-not-required limit out of conditions.
- CSFA-14-4: the variable 'escalatorProduct' stands for a cumulative product of yearly subsection (5) escalators from the 1991-92 loan year to the current loan year. That reading is not stated in the rule, and neither language states the compounding expressly.
- CSFA-14-1 and CSFA-14-3: the month thresholds (twelve months of notice, six-month payment deadline, six-month opt-in notice) are not in amounts, though CSFA-14-4 records its numeric bounds there. The fixed dates in subsection 14(4) (August 1, 1990, August 1, 1991, July 31) are also outside amounts.
- CSFA-14-7 uses kind 'applicationGate' and an 'exception' edge. The rule-shape supplied says that kind does not exist yet and that a gate is carried as a definition with a 'subjectTo' edge. Either the contract document is stale or the rule departs from it.
- CSFA-14-2 and CSFA-14-8: the deeming edges target provisions ('14(1)', '14(6)') instead of subject matters. '14(6)' is marked targetEncoded false on the CSFA-14-8 edge and true on the CSFA-14-7 edge.
- CSFA-13 names no real bearer of the cap. The provision is passive, and the rule should say that the text names no actor instead of naming the aggregate amount.
- The repealed paragraph 14(7)(d) ('[Repealed, 2022, c. 19, s. 159]') is correctly not encoded, but the rule does not mention it.
- CSFA-D-NET-PER-CAPITA-COSTS: the numerator is an excess in EN and a difference in FR. The prose encoding follows EN without recording the floor question, which a later typed formula will have to settle.

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 0): `accounting: 35 rules, 0 unaccounted items`
- `tools/check_design_rules.py` (exit 0): `design-rules: 76 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-03-26)
