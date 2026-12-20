# cc-sentencing-dispositions-surcharges: adversarial re-reading, 16 Dec 2026

## Run record

- **Agent role:** Layer 5 adversarial bilingual verifier
- **Model family and version:** OpenAI Codex, GPT-6 Luna runner
- **Date:** 2026-12-16
- **Source version:** Criminal Code (C-46), Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `eng/acts/C-46.xml` and `fra/lois/C-46.xml`; `lims:pit-date=2026-07-18`, `lims:current-date=2026-07-21`.
- **Scope:** all 33 rules in the block; ss. 735, 736, 737 and 737.1, including complete EN/FR text for each subsection. The source root identifies each language and the instrument as in force. The block and both source files agree on the pinned commit and dates.
- **Layer:** adversarial (Layer 5); the drafter and prior readers are recorded as Anthropic Claude, so this is a different model family.

## Adversarial results

No new wrong or missing field was established. The specific high-risk error patterns applicable to this rules layer were checked against each rule's statutory limbs: kind/modality (13, 14, 93), separate deemings (15), floors and formula/amount boundaries (16, 20–22), definition closure and surplus links (17, 19), override presence, direction, and target (18, 41, 94), bilingual disjoint meaning (24 and related bilingual patterns), scope and carve-out paraphrases (23 and 25 onward), and multi-limb actors, thresholds, and timing limits (patterns 32, 42, 48, 52, 54, 65, 66 and later applicable patterns). No other pattern in the library's rules layer described a defect supported by these provisions. Structural patterns 1–12 and instrument-specific tax, securities and insolvency instances were screened as inapplicable to this Criminal Code rules-layer block.

The encoded material reviewed includes the s. 735 organization fine branches and mandatory fine-order particulars; s. 736's two-year maximum, two program routes and agreement conditions, program duty and permission, deemed payment, and federal-provincial route; the s. 737 surcharge branches, waiver/reduction and increase powers, reasons duty, payment timing, allocation, notice deeming and temporal gate; and each s. 737.1 restitution consideration, adjournment, indication/form, readily-ascertainable loss, and reasons branch. No formula is needed beyond 737(2)(a); the bilingual text gives 30% / « trente pour cent », and the recorded 30/100 formula is directionally and numerically consistent. The $100, $200, $100,000, and two-year amounts and their conditions remain consistent with the text.

### Accounting flag adjudication

`tools/accounting.py` reports one T1 item: “deemed” in the shared s. 737(7) text is not covered by an edge. The English paragraph (7)(b) says “the notice provided under subsection (6) is deemed to be an order made under section 734.1”; French says the notice “est réputé constituer une ordonnance rendue en vertu de l’article 734.1.” CC-737-7-b carries the deeming edge with words “is deemed to be an order made under section 734.1” and the target describes the notice under s. 737(6). That is the right edge, on the provision containing the deeming, with the right subject matter. The tool selected the shared subsection text, including both (a) and (b), and its occurrence-level scan does not attribute the existing edge to only (b). As the prior readers also observed, this is an accounted item, not a missing second deeming or a defect. The s. 737(7)(a) read-as clause is separately covered by CC-737-7-a.

### Bilingual questions retained

- **s. 737(5), actor/beneficiary scope:** English “victims of offences” and French “victimes d’actes criminels.” The prior readers identify the French phrase as potentially invoking the Code's technical “indictable offence” term (s. 735(1)(a)); their alternative is that the phrase is the ordinary expression for crime victims and shares the English scope. The subsection allocates surcharge proceeds to victim assistance; no text in this subsection resolves whether « actes criminels » is technical or ordinary. The narrower shared meaning cannot be established from these quoted phrases alone. Retain this as an escalation; do not treat the English wording as adjudicated. The English and French source pair both directs provincial allocation under the lieutenant governor in council's instructions.
- **s. 737(3):** EN “able to pay the higher amount”; FR “a la capacité de payer.” The English expressly ties ability to the higher amount, and the French does not repeat that object. The encoded condition uses the narrower English expression; no widening is introduced.
- **s. 737(8):** EN “committed after the day on which those subsections come into force”; FR “commise après l’entrée en vigueur de ces paragraphes.” The English is explicit that the offence must be after the coming-into-force day; the French can be read as after the coming into force. The encoded temporal gate takes the narrower English boundary, so it does not extend application beyond the shared minimum.
- **s. 735(1):** EN places “except where otherwise provided by law” after “to be fined in an amount”; FR begins « Sauf disposition contraire de la loi ». The shared minimum is that other law may govern the fine; the existing subject-to edges and condition preserve that effect. The English and French also agree on imprisonment being replaced by a fine and on the summary-conviction cap.
- **s. 737(2.1)(b):** FR reverses the factors and uses « ne serait pas proportionnelle ... ou ... »; read with « dans le cas contraire » and the English disjunction, the encoded “gravity ... or degree of responsibility” is supported. The French order does not change the two factors.
- **s. 737.1(4):** EN “the court is exercising its jurisdiction”; FR « le tribunal a compétence ». Both identify the province whose approved form may be used. Other noted phrasing differences at ss. 736(1), 736(4), 737(2.2), 737(4), and 737(7) do not alter the encoded operative conditions.

## Coverage and gaps

The block covers the registry scope of ss. 735 to 737.1. External definitions and dependencies remain as listed in the block notes: ss. 734 to 734.8 and 730, restitution ss. 738–739, Form 34.1, and the named external terms and statutes. These are outside the slice and were not independently re-encoded here. No additional gap call is required for this pass.

No intersection with the stated priority sectors Corporate & Business Tax, Securities & Corporate Statutes, GST/HST & Excise Tax, or Bankruptcy & Insolvency was found. This is a Criminal Code sentencing block.

## Deterministic checks

- Golden corpus: passed.
- Counts: passed.
- Accounting: 33 rules; one T1 item, adjudicated above as covered by CC-737-7-b.
- Comparator accounting (English and French): one typed formula, zero unaccounted comparator items.
- Boundary: the registry records the generated two-theorem suite as passing.
- Combination properties: the registry records the s. 737(2)(a) properties proved over the full input range.
- `lake build CaLaw`: completed successfully (167 jobs).

## Against prior runs

Prior readings: same-family Anthropic Claude, 2026-12-16. I reviewed their quoted grounds on s. 737(5), s. 737(7)(b), and the bilingual notes above. No prior wrong finding remains unapplied. The s. 737(5) issue remains unresolved in both readings and this pass; it is not a disagreement that can be settled solely by reusing one side's conclusion. The accounting flag on the s. 737(7) deeming is resolved by the quoted edge and statutory words.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date
