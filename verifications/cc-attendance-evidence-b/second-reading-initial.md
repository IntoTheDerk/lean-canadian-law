# Steward second reading, initial

Claim #1384, cc-attendance-evidence-b. Separate blind review by OpenAI Codex GPT-6 family, same family as drafter. The exact release variant is not exposed to this reviewer. Reviewed December 16, 2026 Toronto time. Initial evidence consisted of the draft rules, the statutory texts of C-46 ss. 714–714.8 including s. 714.41 in the pinned English and French Justice Canada XML (855cdfc65207a6906c414e09a77d7f93267c5356, point-in-time July 18, 2026) and the repository's rule-shape and error-pattern guide. Pre-draft golden expectations were withheld. Draft generator SHA-256: `142a226126385d859fe9dffce9d95b86d6ad2d2ed7756c67b0a0748548c53764`.

P = pass. IDs and scope checked separately, 11 rules for 10 statutory sections.

| Rule | Kind | Actor | Statement | Conditions | Overrides | Quote | Definition links |
|---|---|---|---|---|---|---|---|
| CC-714 | P | P | P | P | P | P | P |
| CC-714.1 | P | P | P | P | P | P | P |
| CC-714.2-1 | P | P | P | P | B1 | P | P |
| CC-714.2-2 | P | P | P | P | P | P | P |
| CC-714.3 | P | P | P | P | P | P | P |
| CC-714.4 | P | P | P | B2 | P | P | P |
| CC-714.41 | P | P | P | P | P | P | P |
| CC-714.5 | P | P | P | B3 | P | P | P |
| CC-714.6 | P | P | P | P | P | P | P |
| CC-714.7 | P | P | P | P | B1 | P | P |
| CC-714.8 | P | P | P | P | P | P | P |

73 pass and four corrections over 77 fields, seven rules initially clean on every field. No typed amounts, formulas or conditions are expected. Case law, court rules, complete procedural dependencies, application beyond the source pin and execution of the Lean or Python checks were outside this initial review.

- B1. The two exception edges mark 714.2(1) and 714.7 as in-slice encoded targets, but each resolves to its own record. The rule-shape contract says that targetEncoded denotes another rule in the same slice. Keep the internal carve-outs in their conditions and either represent the qualified reception/cost duty as an external-textual target, or represent and validate two distinct norms such that the exception actually resolves to a different rule. This correction must not turn a successful fundamental-justice objection into mandatory rejection or turn a different cost order into a presumed alternate payer.
- B2. Under 714.4, a decision declining an order under 714.1 or declining evidence under 714.2/714.3 triggers the duty. The French explicitly names a decision. Encode that a decision on the identified route was made, avoiding a reading that a court must state reasons merely because a hearing without a remote-evidence question ended with no order. Keep the two statutory branches.
- B3. Section 714.5's conditions say at least one of three routes applies and refer to oath/affirmation or residual route, but never define the Canadian-law and law-of-physical-location alternatives as alternatives in the condition list. Preserve the full A/B/C disjunction as one plain condition. Carry the French timing and same-instrument qualification on A and B only and keep the reserved divergence. This prevents the conditions view from accepting an oath or affirmation without one of the two legal bases or construing the residual route as a cumulative requirement.

Optional source precision, outside the verdict tally. For 714.2(2), the English states that notice is of the calling party's intention and measures at least 10 days before scheduled testimony. The rule's statement already preserves both; the French just says ten days' prior notice, and the shared source reading supports the English anchor. In 714.1(e), French procès and English hearing both carry the public/fair guarantee. In 714.6, consider using the complete shared deeming phrase in both edges for independent readability; the quote and legal effect currently align.

Independent boundary checks from the statutory text: conditional duty for foreign video, discretionary foreign audio with all the 714.1 factors, minimum of ten days for foreign video notice, residual truth-obligation route distinct from both oath paths, two limited-scope deemings, ordinary use costs falling on the calling party absent a court order, and consent preserving court discretion without compelling reception.
