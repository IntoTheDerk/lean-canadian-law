# eta-import-goods: cross-family-judge run, 2026-12-13

- **Block:** `eta-import-goods` (Excise Tax Act (E-15))
- **Judge:** independent blind bilingual judge, Google Gemini (google/gemini-4-neon, via Antigravity under @muzammilrahimi); cross-family to the recorded Anthropic Claude / Muse Spark drafter
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Google Gemini 4 Neon judging an Anthropic Claude / Muse Spark block from full Excise Tax Act Body EN/FR packets and docs/rule-shape.md only (zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Excise Tax Act (E-15), E-15.xml, English and French, lims:pit-date 2026-10-29, lims:current-date 2026-10-29, src-data/laws-lois-xml
- **Scope:** 28 of 28 rules, 224 of 224 fields (all 8 fields per rule), English and French bilingual pass on all 28 rules (checkout `6d5088d`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 209 |
| wrong | 2 |
| missing | 7 |
| contestable | 6 |

Rules right on all 8 fields: **17 of 28**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 4 contestable; actor: 2 wrong; conditions: 2 missing, 2 contestable; amounts: 1 missing; overrides: 1 missing; defLinks: 3 missing.

Bilingual pass (28 rules): **22** agree, **6** diverge-shared-meaning, **0** diverge-escalate. Gap calls: **7**. Escalations: **0**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `IMP-212.1-3` | `conditions` | `missing` | The conditions list contains only the generic precondition ('The goods would otherwise be taxed under the paragraph 212.1(2)(b) route') and omits the three statutory classes of goods that trigger the exemption (goods accounted for as commercial goods under s. 32 of the Customs Act, specified motor vehicles, and a mobile home or floating home that has been used or occupied in Canada by any individual). |
| `IMP-212.1-4` | `conditions` | `contestable` | Condition 1 states 'The person is resident in the Nova Scotia offshore area or the Newfoundland offshore area', omitting the statutory 'imported by or on behalf of' link (present in statement) that allows an agent or importer of record acting on behalf of an offshore resident to fall within the exemption. |
| `IMP-213.2-1` | `kind` | `contestable` | Subsection 213.2(1) contains both a discretionary power ('The Minister may ... issue') and a distinct mandatory consequential duty ('in which event the Minister shall assign to the registrant a number to be disclosed when the goods are accounted for under section 32 of the Customs Act', set out as a separate sentence in FR); encoding the whole subsection as a single 'power' rule conflates the discretionary power with the mandatory duty. |
| `IMP-213.2-3` | `kind` | `contestable` | Subsection 213.2(3) contains both a discretionary cancellation power ('The Minister may ... cancel') and a distinct mandatory consequential duty upon cancellation ('where the Minister cancels the import certificate of a person, the Minister shall notify the person in writing of the cancellation and the effective date of the cancellation', a standalone sentence in FR); encoding the whole subsection as a single 'power' rule conflates the power with the mandatory notice duty. |
| `IMP-214-1` | `kind` | `contestable` | Section 214 combines payment, collection, and interest/penalty-imposition machinery with an explicit application gate ('the Customs Act, with such modifications as the circumstances require, applies subject to this Division', a separate sentence in FR), whereas parallel Customs Act application clauses in ss. 215.1(3) and 216(2), (3), (5), (7) are encoded as 'applicationGate'. |
| `IMP-214-1` | `actor` | `wrong` | Assigning 'every person who pays tax under this Division' as the sole actor captures only the payer and fails to cover tax collection ('collected'), the imposition and calculation of interest and penalties ('interest and penalties shall be imposed, calculated, paid and collected'), and the statutory application of the Customs Act, which are borne by customs authorities / the Crown and 'the Act', not by the taxpayer. |
| `IMP-215.1-3` | `amounts` | `missing` | Paragraph 215.1(3)(d) imposes the same two-year rebate application window ('within two years after the day on which the amount was paid as tax under this Division') that is encoded as ['applicationWindowYears', 2, 1] in IMP-215.1-1 and IMP-215.1-2, but amounts is empty ([]) on IMP-215.1-3. |
| `IMP-216-2` | `overrides` | `missing` | The overrides array captures the three subjectTo edges and the deeming edge, but omits an exception override edge (targetEncoded: false) for the explicit statutory carve-out excluding subsections 67(2) and (3) and sections 68 and 70 of the Customs Act (FR: 'sauf les paragraphes 67(2) et (3) et les articles 68 et 70'). |
| `IMP-216-3` | `defLinks` | `missing` | Subsection 216(3) expressly relies on 'the value of goods for the purposes of this Division' (defined by s. 215(1), IMP-215-1), yet defLinks is empty ([]), inconsistent with IMP-212-1 and IMP-212.1-2 which link 'the value of the goods' to IMP-215-1. |
| `IMP-216-4` | `conditions` | `contestable` | Conditions is empty ([]) despite the essential scoping condition 'In applying the Customs Act to a determination of the tax status of goods', which limits the Tax Court of Canada substitution strictly to tax-status determinations (leaving valuation appeals under s. 216(3) with the CITT); while noted in statement and the edge note, it is omitted from structured conditions. |
| `IMP-216-6` | `kind` | `contestable` | Subsection 216(6) combines a mandatory rebate obligation ('a rebate of the excess shall, subject to section 263, be paid') with a separate application gate for Customs Act refund and interest provisions ('and the provisions of the Customs Act that relate to the payment of such refunds and interest on such refunds apply... as if the rebate of the excess were a refund of duty', a standalone second sentence in FR); encoding the whole subsection solely as 'duty' bundles the application gate into the duty rule. |
| `IMP-216-6` | `actor` | `wrong` | Unlike ss. 215.1(1) and (2) which expressly name 'the Minister' (Minister of National Revenue), s. 216(6) deliberately uses passive voice ('a rebate of the excess shall, subject to section 263, be paid' / 'l’excédent est remboursé') without naming 'the Minister' and routes payment and interest through the Customs Act refund machinery (ss. 59(3)(b) and 65(1)(b), administered by CBSA / Minister of Public Safety and Emergency Preparedness); assigning 'the Minister' injects an actor absent from the text. |
| `IMP-216-6` | `defLinks` | `missing` | Subsection 216(6) turns on an appraisal, re-appraisal, or further re-appraisal of 'the value of goods' for Division III purposes, yet defLinks links only IMP-216-DTS and omits IMP-215-1, inconsistent with IMP-212-1 and IMP-212.1-2. |
| `IMP-216-7` | `conditions` | `missing` | Conditions is empty ([]), omitting the explicit statutory 'where' gating condition (FR: 'dans le cas où') that an appeal in respect of the value of goods or a determination of tax status is taken for the purpose of determining whether Division III tax is payable or determining its amount. |
| `IMP-216-7` | `defLinks` | `missing` | Subsection 216(7) refers to an appeal in respect of 'the value of goods' for Division III tax purposes, yet defLinks links only IMP-216-DTS and omits IMP-215-1, inconsistent with IMP-212-1 and IMP-212.1-2. |

## Bilingual escalations

None.

## Gap calls

- Unencoded Part IX definitions from outside Division III (principally s. 123(1) and Schedule VIII) relied upon across ss. 212–216: 'prescribed' (materially distinguishing Ministerial forms/information/manner in ss. 213.2(2) and 215.1(1)–(3) from regulatory prescription in ss. 212.1(2), 214.1, and 215(2)), 'tax rate for a participating province', 'participating province', 'registrant', 'commercial activity', 'small supplier', 'specified motor vehicle', 'mobile home', 'floating home', 'Nova Scotia offshore area', 'Newfoundland offshore area', 'offshore activity', 'Minister', 'release', and 'supply'.
- Unencoded Schedule VII (non-taxable importations) referenced throughout the block, including specifically sections 5, 8.1, and 11 of Schedule VII (ss. 213, 213.2(1), 213.2(3)(c), 215(3)(b), 215.1(2)(c), 215.1(3)(c), 216(1)).
- Unencoded external Excise Tax Act provisions cross-referenced by Division III: s. 263 (rebate duplication restriction, ss. 215.1(1)–(3) and 216(6)–(7)), s. 234(3) (prescribed provincial tax deduction, s. 214.1), Subdivision D of Division V (registration, s. 215.1(2)(a)(ii) and (3)(a)(ii)), and ss. 301(1.1), 301(3)–(4), and 302 (objections and Tax Court appeals, s. 216(5)).
- Unencoded regulatory instruments incorporated by reference: prescribed goods under s. 212.1(2)(a), prescribed amounts for s. 234(3) under s. 214.1, prescribed circumstances and valuation manner under s. 215(2), and ss. 2(1) and 13 of the Value of Imported Goods (GST/HST) Regulations under s. 215(3).
- Unencoded external statutory regimes incorporated or referenced: Customs Act (ss. 32, 58(2), 59–61, 59(3)(b), 65(1)(b), 67–70, 73, 74, 76), Customs Tariff, Excise Act, 2001, Special Import Measures Act, and Tax Court of Canada Act.
- Prose-only formula in IMP-215.1-2: the statutory rebate formula (A × B) + [A × (B/C) × D] divides one variable by another (B/C), which CaLaw.Rules.Expr cannot currently represent; properly marked as a gap in statement.
- Bundled secondary norms not split into standalone rules: IMP-213.2-1 (Minister's mandatory duty to assign a number and registrant disclosure upon Customs Act s. 32 accounting), IMP-213.2-3 (Minister's mandatory written notice of cancellation and effective date), IMP-214-1 (Customs Act application gate), and IMP-216-6 (Customs Act refund and interest application gate).

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 1): `IMP-213.1-1 [overrides/T1] trigger 'subject to' in the provision text is not covered by any override edge's words: ...ovide security, in an amount determined by the minister and subject to such terms and conditions as the minister may specify, for the paymen...`
- `tools/check_design_rules.py` (exit 0): `design-rules: 77 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-10-29)
