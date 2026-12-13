# ita-losses verification

- **Model:** gpt-6.2-sol
- **Date:** 2026-12-12
- **Layer:** second-reading. The registry identifies an earlier judge as a “same-family Gemini 4 Neon subagent, blind to tools/rules_ita-losses.py and drafting context” in verifications[0].who. That is reviewer metadata and implies a Gemini drafting family. The entry contains no explicit drafter attribution, so this run is filed as second-reading and same-family status is unconfirmed.
- **Source:** Income Tax Act (I-3.3), EN and FR, lims:pit-date 2026-06-18, lims:current-date 2026-10-29, Laws Site Update 2026-11-16, snapshot 855cdfc65207a6906c414e09a77d7f93267c5356
- **Scope:** 27 of 27 rules and 216 of 216 fields in English and French (kind, actor, statement, conditions, amounts, formula, overrides, defLinks).

## Findings

176 ok, 18 wrong, 21 missing, and 1 contestable. There were 21 gap calls and 1 escalation. The French pass recorded 24 agreements, two shared-meaning readings and one escalation.

| Field | Wrong | Missing | Contestable |
|---|---:|---:|---:|
| kind | 0 | 0 | 0 |
| actor | 0 | 0 | 0 |
| statement | 8 | 6 | 1 |
| conditions | 3 | 9 | 0 |
| amounts | 0 | 1 | 0 |
| formula | 4 | 1 | 0 |
| overrides | 3 | 1 | 0 |
| defLinks | 0 | 3 | 0 |

| Rule | Field | Verdict | Finding |
|---|---|---|---|
| ITA-111-1-E | statement | missing | “the taxpayer’s share of any losses of the partnership for that fiscal period” supports the comparison. Specified deductions conceals three statutory offset classes, including the partnership losses and resource expenses that reduce the cap. |
| ITA-111-1-E | conditions | missing | “at the end of the last fiscal period of the partnership ending in the taxation year” supports the comparison. The net at-risk condition leaves out the required measurement time and the inputs used to decide the typed cap fact. |
| ITA-111-1-1 | statement | wrong | “would be required to be claimed under paragraph 111(1)(b)” supports the comparison. The individual third limb uses a floored excess of the amount claimed over the gross claims needed to generate paragraph (a), rather than the unclaimed portion of paragraph (a). The Minister must also consider the four provisions in their pre-November-2011 versions. |
| ITA-111-1-1 | conditions | missing | “where the taxpayer is an individual” supports the comparison. The individual-only gate and the historical consultation requirement belong in the conditions as well as the statement. |
| ITA-111-2 | statement | missing | “except to the extent that, where the particular year is the year in which the taxpayer died” supports the comparison. The special adjustment for the year of death omits the preceding-year comparison and the resulting reduction of the prior-exemption offset. |
| ITA-111-2 | conditions | missing | “the amount so determined under subparagraph (ii)” supports the comparison. The two-year eligibility predicate is accurate but the conditions omit the separate year-of-death computation limit. |
| ITA-111-3 | statement | missing | “subsection 18.2(2) denied a deduction” supports the comparison. The statement omits the prior limited partnership claims denied by EIFEL and RIFE deducted when computing a non-capital loss. |
| ITA-111-3 | conditions | wrong | “the deductible non-capital losses” supports the comparison. The FIFO condition describes all earlier losses of the same class. The statute qualifies the listed loss classes by deductibility and separately lists RIFE. |
| ITA-111-4 | statement | wrong | “for the purposes of the definition capital dividend account in subsection 89(1)” supports the comparison. Paragraph (f) establishes special CDA timing. The statement groups it with the elective disposition and omits that separate timing rule. |
| ITA-111-4 | conditions | missing | “other than a property in respect of which an amount would, but for this paragraph” supports the comparison. The designation eligibility exclusions, notice alternatives and separate limits on the statutory limbs are absent from conditions. The lifted event fact alone cannot distinguish a prohibited cross-event claim from a permitted same-side claim. |
| ITA-111-4 | formula | missing | “for proceeds of disposition equal to the lesser of” supports the comparison. The nested lesser-of/greater-of proceeds calculation has no typed formula and the prose offers no equivalent computation. |
| ITA-111-4 | overrides | wrong | “immediately before the time that is immediately before that time” supports the comparison. The designation disposition edge gives the wrong time, and the paragraph (f) edge compresses the distinct earlier CDA time into immediate-before-event timing. |
| ITA-111-4 | defLinks | missing | “For the purposes of subsection (4)” supports the comparison. The foreign-currency debt deemed property under s. 111(12) feeds the property computation without a link. |
| ITA-111-5 | statement | wrong | “throughout the taxation year and in the particular year” supports the comparison. Calling the carryback symmetric omits the distinct business-continuity timing and loss classes in paragraph (b). The income cap also totals the original and qualifying similar-business incomes. |
| ITA-111-5 | conditions | wrong | “non-capital loss or farm loss for a taxation year that ends after that time” supports the comparison. The typed prohibition accepts RIFE in either direction and uses one continuity fact for both statutory branches. The prose conditions also omit the pre-event activity gateway for similar-business income. |
| ITA-111-5-1 | statement | wrong | “otherwise allowed under regulations made under paragraph 20(1)(a) or deductible under subsection 20(16)” supports the comparison. Otherwise claimed substitutes actual claiming for the applicable allowed or deductible amount. |
| ITA-111-5-1 | conditions | missing | “Subject to subsection (5.5)” supports the comparison. The prose names this limit, while the lifted condition evaluates true for an otherwise matching event excluded by subsection (5.5). |
| ITA-111-5-3 | statement | missing | “but for this subsection and subsection 26(2) of this Act” supports the comparison. The maximum reserve uses a counterfactual excluding this subsection, s. 26(2), and the specified 1952 Act provision. |
| ITA-111-5-3 | conditions | missing | “Subject to subsection (5.5)” supports the comparison. Only prose carries the carve-out. The lifted event fact alone evaluates true even when subsection (5.5) disapplies the rule. |
| ITA-111-5-5 | conditions | missing | “if that provision is paragraph (4)(d), paragraph (4)(c)” supports the comparison. The single purpose fact does not distinguish the targeted provision and the resulting scope of disapplication. |
| ITA-111-5-5 | overrides | wrong | “paragraphs (4)(c) to (f) and subsections (5.1) to (5.3)” supports the comparison. The whole-subsection 111(4) exception overstates the carve-out by reaching (a) and (b). Subsection (5.2) is named by the statute but absent as an unencoded target. |
| ITA-111-8-FL | formula | wrong | “it shall be deemed to be nil” supports the comparison. Section 257 floors the final algebraic result. With A = 1 and C = 2 the AST returns −1; it has no statutory nil floor. |
| ITA-111-8-NCL | statement | missing | “if the taxpayer was subject to a loss restriction event before the end of the year” supports the comparison. The description of C omits the lesser-of balance comparison and the zero limb on an intervening restriction event. |
| ITA-111-8-NCL | formula | wrong | “it shall be deemed to be nil” supports the comparison. The AST accepts a negative final result. Section 257 supplies a final nil floor. |
| ITA-111-8-NONCL | statement | wrong | “the total of all amounts deducted under subsection 111(10)” supports the comparison. D.1 is the subsection (10) amount and D.2 is the section 80 reduction. D is a counterfactual farm loss with B zero. The E summary also loses the deducted versus deductible distinctions. |
| ITA-111-8-NONCL | formula | wrong | “it shall be deemed to be nil” supports the comparison. Section 257 applies to the separately specified E - F calculation and the final result. For E=0, F=1, B=2 and total reductions=0 the AST gives 1, while flooring A gives 2. A final negative is also possible. |
| ITA-111-8-ER | statement | wrong | “on the day that immediately precedes that day” supports the comparison. The business-day test applies to the initial day only. The fallback is the immediately preceding day, also expressed by French “la veille de ce jour”. |
| ITA-111-9 | conditions | missing | “throughout the year, in any other case” supports the comparison. The typed non-resident fact does not distinguish the subsection 114 part-year gateway from the whole-year alternative. |
| ITA-111-12 | statement | missing | “that is reasonably attributable to the amount described in A” supports the comparison. The description omits attribution of B and C to principal and prior recognition because of this section. |
| ITA-111-12 | formula | wrong | “it shall be deemed to be nil” supports the comparison. The final algebraic result is unfloored. With A+B=1 and C=2 it returns −1 instead of applying the general floor. |
| ITA-251.2-2 | defLinks | missing | “control of the corporation is acquired” supports the comparison. The encoded acquisition-of-control rules in ss. 256(7) and (8) supply inputs to the corporate branch but have no definition links here. |
| ITA-251.2-3 | statement | wrong | “the individual was affiliated with the particular person immediately before the death” supports the comparison. Related-person shorthand substitutes a different test and misses the distinct direct acquisition by the estate. The general equity-acquisition label also fails to describe variations, exercises, dispositions, and qualifying contracts. |
| ITA-251.2-3 | conditions | missing | “other than a transaction one or more of the parties to which may be excused” supports the comparison. The six aggregate case facts do not encode the actual qualifications. Paragraph (e), for instance, requires a pre-cutoff written agreement and excludes transactions excusable due to changes in the Act. |
| ITA-251.2-3 | defLinks | missing | “paragraph (b) of the definition investment fund” supports the comparison. Section 256(8) expressly governs certain control determinations made under paragraphs (c) and (d) and the investment fund definition. This link is absent. |
| ITA-256-7 | statement | wrong | “two or more persons acquire shares of a corporation” supports the comparison. Paragraph (c.1) reaches SIFT and REIT transactions and (c.2) reaches partnerships as well as trusts. The reverse-takeover and trust-only labels give an incomplete account of the mechanisms. |
| ITA-256-7 | amounts | missing | “where 2 or more persons” supports the comparison. The 50% and 95% values match. The minimum participant thresholds in (b), (c), (c.1), (c.2) and (g) are absent. |
| ITA-256-7 | overrides | wrong | “For the purposes of this subsection, of section 55” supports the comparison. The scope edge is marked as an exception to all of s. 251.2(2), while the chapeau invokes its corporate limb (a) and supplies deemings in both directions. |
| ITA-256-8 | statement | contestable | “and 256(7)(i)” supports the comparison. English expressly includes the trustee-change test in the closing controlled-by inquiry. The French list ends at paragraphs 251.2(3)(c) and (d), leaving the application to s. 256(7)(i) unresolved. The statement also omits this separate existing-control inquiry and the distinct purpose of affecting s. 80. |
| ITA-256-8 | conditions | wrong | “to affect the application of section 80” supports the comparison. The lifted final purpose fact captures affecting section 80. The prose conditions limit the triggers to avoidance, omitting the broader purpose. |
| ITA-256-8 | overrides | missing | “for the purposes of subsections 10(10) and 13(24)” supports the comparison. The deeming edge stops at acquisition of control and omits the further inquiry whether a corporation is controlled for the listed provisions. |

The subsection 256(8) escalation concerns the English inclusion of “and 256(7)(i)” in the controlled-by inquiry. French ends that list at “des alinéas 251.2(3)c) et d)”. The two readings would change whether rights are treated as exercised in applying the trustee-change rule.

## Mechanical results

The committed-only repository golden check and counts check passed. Python evaluation reproduced the 11 encoded slice golden outcomes and four interaction outcomes. The supplemental accounting run had no block-specific vars file and reported nine flags. Its findings are reproduced separately in the raw verdicts and run report.

## Disagreements

47 field verdict and 14 bilingual classification differences with Claude Fable 5.2. The Gemini 4 Neon summary describes a pre-fix draft and provides no raw verdicts. The table includes 53 reconstructable label differences, with the six actor identities inferred from the current actor fields. Differences across draft revisions cannot by themselves establish a disagreement on identical text.

| Prior run | Rule | Field | This run | Prior run |
|---|---|---|---|---|
| Claude Fable 5.2 | ITA-111-1-A | conditions | ok | contestable |
| Claude Fable 5.2 | ITA-111-1-A | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-111-1-A-1 | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-111-1-B | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-111-1-C | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-111-1-D | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-111-1-E | statement | missing | contestable |
| Claude Fable 5.2 | ITA-111-1-E | conditions | missing | ok |
| Claude Fable 5.2 | ITA-111-1-E | formula | ok | contestable |
| Claude Fable 5.2 | ITA-111-1-E | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-111-1-1 | statement | wrong | contestable |
| Claude Fable 5.2 | ITA-111-1-1 | conditions | missing | ok |
| Claude Fable 5.2 | ITA-111-1-1 | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-111-2 | actor | ok | contestable |
| Claude Fable 5.2 | ITA-111-2 | statement | missing | ok |
| Claude Fable 5.2 | ITA-111-3 | statement | missing | ok |
| Claude Fable 5.2 | ITA-111-3 | conditions | wrong | ok |
| Claude Fable 5.2 | ITA-111-4 | statement | wrong | ok |
| Claude Fable 5.2 | ITA-111-4 | conditions | missing | ok |
| Claude Fable 5.2 | ITA-111-4 | formula | missing | contestable |
| Claude Fable 5.2 | ITA-111-4 | overrides | wrong | ok |
| Claude Fable 5.2 | ITA-111-4 | bilingual pass | diverge-shared-meaning | agree |
| Claude Fable 5.2 | ITA-111-5 | statement | wrong | contestable |
| Claude Fable 5.2 | ITA-111-5 | conditions | wrong | ok |
| Claude Fable 5.2 | ITA-111-5 | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-111-5-1 | actor | ok | contestable |
| Claude Fable 5.2 | ITA-111-5-1 | statement | wrong | ok |
| Claude Fable 5.2 | ITA-111-5-1 | conditions | missing | ok |
| Claude Fable 5.2 | ITA-111-5-3 | kind | ok | contestable |
| Claude Fable 5.2 | ITA-111-5-3 | statement | missing | ok |
| Claude Fable 5.2 | ITA-111-5-3 | conditions | missing | ok |
| Claude Fable 5.2 | ITA-111-5-5 | kind | ok | contestable |
| Claude Fable 5.2 | ITA-111-5-5 | conditions | missing | ok |
| Claude Fable 5.2 | ITA-111-5-5 | overrides | wrong | ok |
| Claude Fable 5.2 | ITA-111-8-FL | formula | wrong | ok |
| Claude Fable 5.2 | ITA-111-8-NCL | statement | missing | contestable |
| Claude Fable 5.2 | ITA-111-8-NCL | formula | wrong | ok |
| Claude Fable 5.2 | ITA-111-8-NONCL | statement | wrong | contestable |
| Claude Fable 5.2 | ITA-111-8-NONCL | formula | wrong | contestable |
| Claude Fable 5.2 | ITA-111-8-NONCL | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-111-9 | actor | ok | contestable |
| Claude Fable 5.2 | ITA-111-9 | conditions | missing | ok |
| Claude Fable 5.2 | ITA-111-12 | actor | ok | contestable |
| Claude Fable 5.2 | ITA-111-12 | statement | missing | ok |
| Claude Fable 5.2 | ITA-111-12 | formula | wrong | ok |
| Claude Fable 5.2 | ITA-111.1-1-ORD | kind | ok | contestable |
| Claude Fable 5.2 | ITA-111.1-2-NODUP | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-251.2-2 | bilingual pass | diverge-shared-meaning | agree |
| Claude Fable 5.2 | ITA-251.2-3 | kind | ok | contestable |
| Claude Fable 5.2 | ITA-251.2-3 | statement | wrong | contestable |
| Claude Fable 5.2 | ITA-251.2-3 | conditions | missing | contestable |
| Claude Fable 5.2 | ITA-251.2-3 | overrides | ok | contestable |
| Claude Fable 5.2 | ITA-251.2-3 | defLinks | missing | ok |
| Claude Fable 5.2 | ITA-251.2-3 | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-256-7 | statement | wrong | ok |
| Claude Fable 5.2 | ITA-256-7 | amounts | missing | contestable |
| Claude Fable 5.2 | ITA-256-7 | overrides | wrong | contestable |
| Claude Fable 5.2 | ITA-256-7 | bilingual pass | agree | diverge-shared-meaning |
| Claude Fable 5.2 | ITA-256-8 | actor | ok | contestable |
| Claude Fable 5.2 | ITA-256-8 | conditions | wrong | ok |
| Claude Fable 5.2 | ITA-256-8 | overrides | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-256-7 | overrides | wrong | missing |
| Gemini 4 Neon pre-fix draft | ITA-256-7 | defLinks | ok | missing |
| Gemini 4 Neon pre-fix draft | ITA-111-3 | overrides | ok | missing |
| Gemini 4 Neon pre-fix draft | ITA-111-4 | overrides | wrong | missing |
| Gemini 4 Neon pre-fix draft | ITA-111-4 | amounts | ok | missing |
| Gemini 4 Neon pre-fix draft | ITA-111-8-NCL | amounts | ok | missing |
| Gemini 4 Neon pre-fix draft | ITA-111-8-NCL | defLinks | ok | missing |
| Gemini 4 Neon pre-fix draft | ITA-111-8-NONCL | amounts | ok | missing |
| Gemini 4 Neon pre-fix draft | ITA-111-8-NONCL | defLinks | ok | missing |
| Gemini 4 Neon pre-fix draft | ITA-111-12 | overrides | ok | missing |
| Gemini 4 Neon pre-fix draft | ITA-111-12 | actor | ok | contestable |
| Gemini 4 Neon pre-fix draft | ITA-111-2 | actor | ok | contestable |
| Gemini 4 Neon pre-fix draft | ITA-111-5-1 | actor | ok | contestable |
| Gemini 4 Neon pre-fix draft | ITA-111-5-3 | actor | ok | contestable |
| Gemini 4 Neon pre-fix draft | ITA-111-9 | actor | ok | contestable |
| Gemini 4 Neon pre-fix draft | ITA-256-8 | actor | ok | contestable |
| Gemini 4 Neon pre-fix draft | ITA-111-9 | overrides | ok | contestable |
| Gemini 4 Neon pre-fix draft | ITA-111-1-E | statement | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-1-E | conditions | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-1-1 | statement | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-1-1 | conditions | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-2 | statement | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-2 | conditions | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-3 | statement | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-3 | conditions | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-4 | statement | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-4 | conditions | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-4 | formula | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-4 | defLinks | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-5 | statement | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-5 | conditions | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-5-1 | statement | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-5-1 | conditions | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-5-3 | statement | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-5-3 | conditions | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-5-5 | conditions | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-5-5 | overrides | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-8-FL | formula | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-8-NCL | statement | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-8-NCL | formula | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-8-NONCL | statement | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-8-NONCL | formula | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-8-ER | statement | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-9 | conditions | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-12 | statement | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-111-12 | formula | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-251.2-2 | defLinks | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-251.2-3 | statement | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-251.2-3 | conditions | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-251.2-3 | defLinks | missing | ok |
| Gemini 4 Neon pre-fix draft | ITA-256-8 | statement | contestable | ok |
| Gemini 4 Neon pre-fix draft | ITA-256-8 | conditions | wrong | ok |
| Gemini 4 Neon pre-fix draft | ITA-256-8 | overrides | missing | ok |

## Not checked

- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date
- lake build CaLaw was not run in this environment (operator skipped it because the host was too small)
- Block-specific Lean golden, boundary and property theorems were inspected but not executed in Lean
- Accounting checks that require a block-specific vars file (no ita-losses vars file)

## Bottom line

The review found errors in loss-streaming branches, calendar wording, input definitions and statutory formula floors. The scope of the trustee-change deeming remains open for bilingual adjudication.
