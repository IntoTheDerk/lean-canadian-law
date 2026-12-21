# Layer 5 adversarial bilingual parity review

Reviewer of record: Layer 5 adversarial bilingual EN/FR parity reviewer, OpenAI Codex GPT-6 Luna, 2026-12-20. Source: Justice Canada paired Criminal Code XML, `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, point-in-time 2026-07-18. Reviewed export SHA-256: `a65bf7b3a732922d83add1abc8dce61e48ee02977d5ecb331b913815ac0dec3d`; paired source extracts: EN `70ba9fd981b10c85c32029cae10b58e31c4c6b49db955830d0bb6d8c6f2b58ec`, FR `cd9f2a46ac2598074dfba860d1209647861248c50cddb4cde70341211f43ede7`.

## Scope and verdict

I reviewed the current 40-rule export (including linked s. 2 definition) against paired English and French text, `docs/rule-shape.md`, and every entry in `docs/error-patterns.md` through Pattern 106. All eight required fields were considered for each rule: kind, actor, statement, conditions, amounts, formula, overrides, and defLinks. No typed formulas occur in this block, so formula is not applicable for all 40 rules. The remaining 280 fields comprise 279 supported fields and one contestable field: `CC-656.kind`. No wrong or missing field was sustained.

The current `definition` kind for s. 656 remains a disclosed taxonomy limitation. The provision makes a rebuttable evidentiary presumption, and the nine-kind guide has no presumption kind. This review does not claim that the presumption is a definition.

## Adversarial and bilingual findings

The principal disagreement concerned whether s. 656 needs a deeming edge. The English text says “the person is presumed, in the absence of evidence raising a reasonable doubt to the contrary, to have stolen or unlawfully possessed the valuable mineral.” The French says “elle est réputée, en l’absence de preuve contraire soulevant un doute raisonnable, les avoir volés ou possédés illégalement.” An edge reading treats *est réputée* as a deemed treatment. The no-edge reading gives effect to both versions’ express rebuttable-evidence qualification. Rule-shape defines `deeming` as an instruction that one thing be treated as another. On balance I retain no edge: the shared operative meaning is an evidentiary presumption, and the text names no provision target being overridden. A fresh isolated adjudicator reached the same result with moderate confidence after seeing only the draft rule, paired s. 656 text, and rule-shape guide. The French wording keeps the alternative plausible, and both bases are preserved in the JSON record.

The Layer 1 scan flagged seven instances of “in the absence of.” Against both languages, these phrases describe rebuttal conditions for the presumptions in ss. 656, 657.1(1), 657.2(1)-(2), and 657.4(1), or evidentiary eligibility boundaries in ss. 658(4)-(5). They do not direct that one provision override or displace another, so the flags are not missing override edges.

The bilingual pass found no silent single-language encoding. The rules preserve the differences in s. 656’s mine-work qualification; s. 657.1(2)(c.1)’s annulment and no-card-issued alternatives; s. 657.4’s identity-information and non-consent wording; and ss. 658(2)-(3)’s parent, certificate-copy, and control/care wording. The records do not choose legal effects for those divergences. In particular, the s. 657.1(2)(c.1) legal effect remains reserved.

I checked all rule-layer patterns, including misclassified gates/savings, omitted or surplus links, omitted triggers, branch and chapeau conditions, actor and relationship swaps, compressed norms, and bilingual divergences. No additional sustained defect was found. Structural extraction Patterns 1-12 do not apply to this rule-layer judgment.

## Mechanical checks

- Generator: paired designation, quote, override-word, and section checks passed; 40 rules.
- Golden and counts checks passed.
- Accounting: seven T1 flags, all “in the absence of,” reviewed and determined not to be override/deeming triggers as explained above.
- Comparator accounting and boundary suite: zero formula rules; both not applicable.
- A targeted Lean check was queued by the LeanLawBar shim for its single build slot. I stopped it before completion; no clean Lean result is claimed. No full build was run.

No CBCA or provincial Securities Act intersection applies to this Criminal Code evidence block. Case law, guidance divergence, provisions outside the closure, and versions after the pinned date were not checked.

## Prior-review reconciliation

The prior Gemini full review proposed a deeming edge for s. 656; its final disposition retained no edge because the provision is a rebuttable evidentiary presumption. The prior Codex full review reported no sustained defect in the final fields but left `CC-656.kind` unresolved. This run independently adjudicates the edge disagreement as no edge while retaining the kind limitation. Earlier disagreement about s. 657.1(2)(c.1)’s bilingual wording is not a defect: the current statement preserves both alternatives and leaves their legal effect unresolved.

Machine-readable verdicts and exact quoted bases: [JSON report](openai-codex-gpt-6-luna-2026-12-20.json).
