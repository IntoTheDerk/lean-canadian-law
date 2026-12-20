# eta-admin-general: cross-family-judge run, 2026-12-15

- **Block:** `eta-admin-general` (Excise Tax Act (E-15))
- **Judge:** independent cross-family lawyer agent (Anthropic Claude Fable 5.2, judging Google Gemini 4 Neon draft; operated by @muzammilrahimi)
- **Layer:** `cross-family-judge` — Anthropic Claude Fable 5.2 judging Google Gemini 4 Neon draft
- **Date:** 2026-12-15
- **Source version:** Excise Tax Act (E-15), E-15.xml, English and French, lims:pit-date 2026-10-29, lims:current-date 2026-10-29, src-data/laws-lois-xml
- **Scope:** 19 of 19 rules, 152 of 152 fields (all 8 fields per rule), English and French bilingual pass on all 19 rules (checkout `c85757a`).
- **Raw verdicts:** `claude-fable-5-2-2026-12-15.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 147 |
| wrong | 0 |
| missing | 0 |
| contestable | 5 |

Rules right on all 8 fields: **14 of 19**. Verbatim XML anchor failures: **0**.

Defects by field: actor: 1 contestable; statement: 1 contestable; conditions: 2 contestable; overrides: 1 contestable.

Bilingual pass (19 rules): **13** agree, **6** diverge-shared-meaning, **0** diverge-escalate. Gap calls: **6**. Escalations: **0**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `ETA-275-2` | `actor` | `contestable` | The provision is passive in both languages and names no norm-bearer. 'The appointing authority authorized by law' is an inferred actor, not one the text states; a reader could equally treat the rule as a constraint on the manner of appointment with no identified actor. |
| `ETA-277.1-2` | `conditions` | `contestable` | The chapeau limits the whole power to regulations 'in relation to the transition by a province' to the system. The statement carries that limit but the conditions list is empty, although the rule shape puts extent limits in conditions and the same slice lists the purpose limit of s. 276(1) as a condition (ETA-276-1). |
| `ETA-277.1-3` | `statement` | `contestable` | The statement merges (c) and (d) as 'providing for and setting conditions on rebates, refunds, adjustments or credits'. Paragraph (d) in English reaches only the circumstances, terms and conditions for the payment of rebates, not refunds, adjustments or credits. The merged paraphrase widens (d) beyond the English text; French 'remboursements' is ambiguous between rebates and refunds, so the common meaning is the narrower English one. |
| `ETA-277.1-4` | `conditions` | `contestable` | The power is limited by an express purpose clause. The statement carries it but the conditions list is empty, although the rule shape puts extent limits in conditions and the same slice lists the comparable purpose limit of s. 276(1) as a condition (ETA-276-1). |
| `ETA-277.1-5` | `overrides` | `contestable` | The edge's quoted words ('despite any provision of this Part') describe what the regulation must state, which is a condition of the rule. The provision's own operative override words are the paramountcy clause. The edge kind and target are defensible, but a reader could require the edge to quote the paramountcy words instead. |

## Bilingual notes (divergences)

| Rule | Status | Note |
|---|---|---|
| `ETA-275-4` | `diverge-shared-meaning` | English says 'for the purposes of or incidental to' administration or enforcement; French says 'exigés pour' (required for) or accessory to it. English lists 'affidavits, declarations and affirmations'; French compresses to 'déclarations sous serment, solennelles ou autres'. The shared meaning is oaths and sworn or solemn statements for, or incidental to, administration or enforcement of the Part or its regulations, which the encoding carries. |
| `ETA-276-1` | `diverge-shared-meaning` | English 'for any purpose related to the administration or enforcement' against French 'pour l’application et l’exécution' (conjunctive, no 'any purpose related to'). The shared meaning is a purpose tied to administering or enforcing the Part; the encoding's purpose condition is consistent with both. |
| `ETA-276-2` | `diverge-shared-meaning` | English adds 'before whom the inquiry will be held' and cites subsection (1) expressly; French omits both and says only that the order names the président d’enquête. The role of the hearing officer is plain from subsections (3) and (4) in both languages, so the shared meaning matches the encoding. |
| `ETA-277-2` | `diverge-shared-meaning` | Three wording differences, none irreconcilable. (b): English 'objects of this Part or the regulations' against French 'un objet de la présente partie et de ses règlements'. (c): English 'is consequential on an amendment to this Part' against French 'met en oeuvre une disposition nouvelle ou modifiée'. Structure: French states retroactivity as a separate permissive sentence ('peut toutefois avoir un effet rétroactif'), English as an 'unless' clause. Both yield the rule encoded: no effect before Gazette publication unless the regulation so provides and falls in (a) to (d), with the announcement-date floor where only (d) applies. |
| `ETA-277.1-2` | `diverge-shared-meaning` | English (a) 'whether, how and when that system applies'; French gives the moment from which it applies and its 'modalités d’application', with no express 'whether'. The shared meaning (rules on the application of the system in relation to the province, with the same three included sub-items) matches the encoding. Other paragraphs correspond. |
| `ETA-277.1-3` | `diverge-shared-meaning` | French uses 'remboursements' for both English 'rebates' and 'refunds', so French (d) could be read to cover refunds where English (d) says only 'rebates'; the shared meaning under Daoust is the narrower English reading. French (a) again lacks an express 'whether'. Paragraph (f) names the same s. 123(1) definition ('teneur en taxe' for 'basic tax content'). |

## Escalations

None.

## Gaps

- Kind vocabulary: ETA-277-2 and ETA-277.1-5 use kind 'applicationGate'. docs/rule-shape.md lists seven kinds and says a gate is carried as 'definition' until a proposal adds the kind, while docs/error-patterns.md pattern 13 says such a provision must be kind applicationGate. I judged both kinds ok on substance; the two documents should be reconciled.
- s. 276(6): the hearing officer's power to order exclusion of the investigated person or counsel (a separate permissive sentence in French: 'le président d’enquête peut en décider autrement') is carried only as a condition of ETA-276-6, not as its own power rule.
- s. 276(4): the judge's certification role and discretion to shorten the 24-hour notice are carried only inside ETA-276-4-B's conditions, with no separate rule.
- Definitions used but outside the block and not named as gaps in the relevant statements: 'Tax Court' (ETA-276-2); 'participating province' (ETA-277.1-3); 'residential complex', 'real property', 'recipient', 'supply' (ETA-277.1-2); 'input tax credit' (ETA-277.1-1); 'person' and 'registration number' (ETA-277-1). Only 'Minister' and 'Commissioner' (s. 123(1)) are named as out-of-block.
- ETA-277-1 paragraph (e): the statement drops 'or of a prescribed part thereof' (French 'ou la copie d’un extrait visé par règlement'); minor compression, not judged wrong.
- ETA-277.1-1: the statement drops the closing words 'or any such amounts, paid or deemed to be paid'; minor compression, not judged wrong.
