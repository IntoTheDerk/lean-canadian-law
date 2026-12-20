# ei-benefit-repayment: cross-family-judge run, 2026-12-13

- **Block:** `ei-benefit-repayment` (Employment Insurance Act (E-5.6))
- **Judge:** independent blind bilingual judge, Google Gemini (google/gemini-4-neon, via Antigravity under @muzammilrahimi); cross-family to the recorded Anthropic Claude drafter (claude-opus-5-5)
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Google Gemini 4 Neon judging an Anthropic Claude Opus 5.5 block from full Employment Insurance Act Body EN/FR packets and docs/rule-shape.md only (zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Employment Insurance Act (E-5.6), E-5.6.xml, English and French, lims:pit-date 2026-06-18, lims:current-date 2026-06-21, src-data/laws-lois-xml
- **Scope:** 22 of 22 rules, 176 of 176 fields (all 8 fields per rule), English and French bilingual pass on all 22 rules (checkout `6d5088d`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 165 |
| wrong | 6 |
| missing | 1 |
| contestable | 4 |

Rules right on all 8 fields: **14 of 22**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 2 wrong, 1 contestable; actor: 3 wrong, 1 contestable; conditions: 1 contestable; overrides: 1 missing, 1 contestable; defLinks: 1 wrong.

Bilingual pass (22 rules): **20** agree, **2** diverge-shared-meaning, **0** diverge-escalate. Gap calls: **6**. Escalations: **0**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `EIA-145-1` | `conditions` | `contestable` | Under rule-shape.md, conditions include carve-outs written inside the provision's own text. Paragraph 145(1)(a) contains the inline carve-out excluding special benefits and benefits under Part VII.1 from counted benefits, which is described in statement and folded into the opaque formula input totalBenefitsCounted rather than recorded in conditions. |
| `EIA-145-2` | `actor` | `contestable` | Under rule-shape.md, actor names who bears the norm and only definition rules are directed to carry 'the Act'. For an exemption rule relieving a class of claimants from s. 145(1), carrying 'the Act' rather than the exempt claimant class is contestable. |
| `EIA-145-2` | `defLinks` | `wrong` | defLinks includes EIA-145-3, which is not a defined term (as the rule's own statement admits) but an operational exclusion rule modifying how s. 145(2) counts regular benefits; that cross-provision interaction belongs on EIA-145-3 as an exception override edge targeting 145(2) (parallel to EIA-145-5's edge to 145(2)), not in EIA-145-2's defLinks. |
| `EIA-145-3` | `overrides` | `missing` | Subsection 145(3) expressly carves out regular benefits paid for weeks beginning before June 30, 1996 from the application of subsection 145(2). Under rule-shape.md, an exception override edge (target '145(2)', targetEncoded true) belongs on 145(3), where the exclusionary words appear, rather than being omitted here and represented via defLinks on EIA-145-2. |
| `EIA-145-4-A` | `kind` | `wrong` | Paragraph 145(4)(a) uses mandatory deontic language ('A repayment must be made ... within six months after the day of death') imposing a statutory deadline obligation, which is a duty (parallel to EIA-146-A), not a definition, computation, purpose, or scope provision; nor does the statement note any convention strain. |
| `EIA-145-4-A` | `actor` | `wrong` | Because s. 145(4)(a) imposes a payment-deadline duty rather than a definition, the actor is not 'the Act' but the person responsible for making the deceased claimant's repayment (the deceased claimant's estate or legal representative). |
| `EIA-145-4-B` | `kind` | `wrong` | Paragraph 145(4)(b) imposes a mandatory deadline obligation ('A repayment must be made ... on or before April 30 in the next year'), which is a duty rather than a definition, computation, purpose, or scope provision; nor does the statement note any convention strain. |
| `EIA-145-4-B` | `actor` | `wrong` | Because s. 145(4)(b) imposes a repayment-deadline duty rather than a definition, the actor is not 'the Act' but the claimant (or person liable to make the repayment). |
| `EIA-146-B` | `actor` | `wrong` | Paragraph 146(b) imposes the filing duty on the claimant OR, if the claimant is for any reason unable to file, on their guardian, curator, tutor, committee or other legal representative. Setting actor to only 'the claimant' omits the fallback duty-bearers who bear the norm when the claimant is unable to file (despite statement and conditions encoding them). |
| `EIA-149` | `overrides` | `contestable` | The five word-substitution deeming edges for paragraphs (a) to (e) are properly encoded, but s. 149 also contains two explicit 'except' carve-outs excluding ITA subsections 152(1.1) to (1.3) and (6) and ITA paragraph 160(1)(d) from incorporation. It is contestable whether those express statutory exclusions should also be carried as exception edges (targetEncoded false). |
| `EIA-150` | `kind` | `contestable` | Section 150 combines a legal-status characterization ('are debts due to Her Majesty', fitting definition) with an explicit enforcement/recovery power ('recoverable in the Federal Court or any other court of competent jurisdiction or in any other manner provided by the Income Tax Act'; FR 'dont le recouvrement peut être poursuivi'). Carrying the whole section solely as kind definition without noting the recovery-power strain is contestable. |

## Bilingual escalations

None.

## Gap calls

- External Employment Insurance Act definitions and cross-referenced provisions outside Part VII are not encoded: 'claimant', 'regular benefits', 'special benefits', and 'Commission' (s. 2(1)); 'maximum yearly insurable earnings' (s. 4, named gap in EIA-145-1); 'benefits under Part VII.1' (Part VII.1); and s. 43 (referenced in EIA-151-1).
- External Income Tax Act definitions and substantive rules referenced by Part VII are not encoded: 'person' (ITA s. 248(1)), 'taxation year' (ITA s. 248(1)/249), 'filing-due date' (ITA s. 248(1), used in EIA-146-B), the ITA income computation and excluded deductions/inclusions (ITA paras. 60(v.1), (w), (y), (z), s. 79, para. 56(1)(q.1), s. 56(6)), the Part I return of income (s. 146), all ITA assessment, interest, penalty, objection, collection, and offence provisions incorporated by reference in s. 149, ITA collection mechanisms referenced in s. 150, and ITA confidentiality/offence provisions ss. 239(2.2), 241(1), 241(2), and 241(10) referenced in s. 151(1)-(2).
- Implicit ministerial powers embedded in s. 146 are not encoded as separate power rules: the Minister's authority in the s. 146 chapeau to authorize the form and information of the benefit repayment return, and the Minister's power in s. 146(c) to require a person by notice in writing to file the return within a specified reasonable time.
- The Crown's recovery power in s. 150 ('recoverable in the Federal Court or any other court of competent jurisdiction or in any other manner provided by the Income Tax Act') is folded into a definition rule (EIA-150) rather than encoded as a separate power rule.
- Regulations made under s. 152 prescribing matters to be prescribed under Part VII live outside the statute and are not encoded.
- Conditions across all conditional rules in this block remain prose strings rather than typed Cond predicates (marked as Design Plan v2 prose-condition debt).

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 1): `EIA-144-PERSON [defLinks/D1] defined term 'income' is used in the provision text but its definition (EIA-144-INCOME) is not linked`
- `tools/check_design_rules.py` (exit 0): `design-rules: 77 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-06-18)
