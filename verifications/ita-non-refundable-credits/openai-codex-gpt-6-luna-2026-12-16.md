# Layer 5 adversarial review: ita-non-refundable-credits

- **Block:** `ita-non-refundable-credits` (`Non-refundable credits`, ITA ss. 118–118.95 and 117.1)
- **Layer:** adversarial (Layer 5), with third-family review of prior quoted disagreements
- **Reviewer role:** adversarial lawyer-agent
- **Model family and version:** OpenAI Codex, GPT-6 Luna
- **Drafter's family:** Anthropic Claude Sonnet 5.5 (`claude-sonnet-5-5`), per the registry
- **Date:** 2026-12-16
- **Source version:** `src-data/laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; registry consolidation date 2026-10-30; both XML files report LIMS `pit-date=2026-06-18` and `current-date=2026-10-29`. EN SHA-256 `3d5e4fc578c3784e0fc3793c8ad483258d68db528f3954c89fd68365de11bfec`; FR SHA-256 `ee681d8b267f8a4d0c42d2fb6d5d5991b847a50844096e5b8fc21c8d9b328b9d`.

## Scope

This is a pattern-directed adversarial sample, not a full recertification of all 194 rules and all eight fields. I inspected targeted formula, definition-link, mixed-norm, condition, and override fields, with EN/FR side-by-side readings for the cited provisions. The full 1–98 error-pattern-by-pattern audit and per-field review of every rule remain incomplete; the raw record states this limitation.

## Findings

Twenty-two field findings are recorded in the raw file:

- **Formula / statement, Pattern 22:** `ITA-118.1-13.2-A`, `ITA-118.1-16`, `ITA-118.1-17`. Their fair-market-value reductions use unfloored subtraction although ITA s. 257 deems negative algebraic-formula amounts nil. Section 118.1(13.2)(a) also says no nil floor applies. The comparator in s. 118.1(13.2)(b)(ii) correctly uses a floor.
- **Definition closure, Pattern 17:** `ITA-118.2-2-L8` uses the related-person class (s. 251(2)); `ITA-118.2-2-Q` uses “private health services plan” (s. 248(1)). Both external definitions are absent from the block's named gaps.
- **Kind / actor / conditions, Pattern 93:** `ITA-118.02-3`, `ITA-118.04-5`, and `ITA-118.05-4` combine the aggregate deduction cap with the Minister's distinct discretionary power to fix portions when claimants cannot agree.
- **Conditions, Pattern 32:** `ITA-118.06-1` and `ITA-118.07-1-SERV` omit their provision chapeau scope from the `conditions` field, despite it appearing in the quote and statement.
- **Conditions / bilingual scope, Pattern 66:** `ITA-118.1-1-TECO` delegates distinct trust/death limbs to the charitable-gifts definition and omits the ecological-gift branch details. EN says the property is “held by the trust”; FR says “détenu par la succession”. This language difference is escalated.
- **Conditions, Pattern 66:** `ITA-118.2-2-B1-DEATH` imports all conditions of the sibling non-death rule, including that the individual does not die in the year, while requiring death in the year.
- **Overrides, Patterns 15 and 52:** `ITA-118.91-B1` omits the deeming edge for the “computed as though” clause and leaves encoded provisions inside a range target marked unencoded. `ITA-118.94` and `ITA-118.95-A` likewise use unencoded range targets that cover provisions encoded in this slice.

No rules were changed. These verdicts belong in a separate verification PR from any fixes.

## Bilingual review

The EN/FR differences in ss. 118.06(1) and 118.07(1) are disclosed in the statements; they are not silent single-language encodings. The English department/organization exclusion is narrower than the French service-level wording. The s. 118.1(1) trust/estate wording in the ecological-gift definition remains escalated. Other previously recorded bilingual discrepancies were not re-certified rule by rule in this sample.

## Prior runs

The two Dec 10 Gemini-family files disagree on 183 field verdicts; 16 have statutory anchors on both sides. I compared those quoted anchors only. Where they support distinct rather than opposing issues, both issues remain in the record. Actor-convention disputes are unresolved where the quoted statutory text does not identify an actor. The remaining 167 disagreements have only one side with a statutory anchor and are retained as unresolved rather than assigned an unsupported outcome.

The older records predate current rule data changes, including commit `6842f5a8` on Dec 11, which applied s. 257 floors to ten formulas. Current findings above are checked against the present data and pinned XML.

## Mechanical checks

- `check_golden.py --committed-only`: pass
- `check_counts.py`: pass
- Block checker: pass (194 rules; all quote, edge-word, section, defLink, formula, and condition checks clean)
- Accounting: 102 unaccounted items (99 D1, 3 T1), versus 101 in the Dec 10 artifact; the changed flags need reconciliation
- Comparator accounting: 28 unaccounted items across 53 formulas (18 FR, 10 EN), versus 29 in the Dec 10 artifact; the changed flags need reconciliation
- Boundary generator: 1,082 cases over 53 typed formulas; five comparator-discrimination notes. The new suite and block files were queued for `lake env lean` behind the shared single build slot and returned no compiler result before this report was written. No full `lake build CaLaw` was started.

## Gap calls and escalation

- Add s. 251(2) and s. 248(1) as external definition gaps for the medical-expense rules named above.
- Resolve whether the ecological-gift property must be held by the trust or the estate under s. 118.1(1)(c)(ii)(C), using the applicable trust/estate context.

## Not checked

- French version: full per-rule Daoust reconciliation remains incomplete
- Case law
- Guidance divergence
- Provisions outside the closure, except the cited s. 257, s. 248(1), and s. 251(2) text
- Versions after the pinned date

## Project intersection note

The reviewed scope is personal tax credits. No CBCA or provincial Securities Act intersection was identified in the sampled provisions. Corporate donation rules under s. 110.1 and related corporate-tax provisions are outside this block and were not reviewed.

## Artifacts

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-16.json](openai-codex-gpt-6-luna-2026-12-16.json)
- The registry entry is added in this verification-only PR.
