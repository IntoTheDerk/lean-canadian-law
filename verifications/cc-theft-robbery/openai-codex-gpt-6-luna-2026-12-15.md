# Cross-family verification: `cc-theft-robbery`

- **Block:** `cc-theft-robbery` — Criminal Code (C-46), ss. 321, 322, 333.1, 334, 343, 344, 346, 348, 349, 350, 354 and 355.
- **Layer:** `cross-family-judge` (Layer 4).
- **Reviewer of record:** independent lawyer agent, OpenAI Codex, model version `gpt-6-luna`.
- **Drafter family on `upstream/main`:** Anthropic Claude / Muse Spark, recorded in the same-family second-reading entry and the cross-family judge's description.
- **Date:** 2026-12-15.
- **Source version:** Justice Canada Criminal Code `C-46.xml`, consolidation 2026-07-22; `lims:pit-date` 2026-07-18 and `lims:current-date` 2026-07-21; English and French in `src-data/laws-lois-xml`.
- **Claim:** #976. **Statement hash from `docs/rules-blocks.json` on main:** `stmt-6f9f8b01`.
- **Scope:** 43/43 rules and 344/344 fields (kind, actor, statement, conditions, amounts, formula, overrides and defLinks); bilingual pass for all 43 provisions.
- **Packet:** [assembled EN/FR packets, definition and override closure, goldens and error-pattern library](openai-codex-gpt-6-luna-2026-12-15-packets.json).

The block page brief supplied `stmt-ab962c5c`; the registry on `upstream/main` records `stmt-6f9f8b01`. This run uses the registry hash as instructed. The block is a Criminal Code slice; no CBCA or provincial securities-law intersection was identified.

## Mechanical layers

- Block checker: 43 rules, 15 override edges (10 encoded, 5 unencoded), 17 defLinks; quote, override-word, section and defLink checks pass.
- `check_golden.py --committed-only`: passed; every committed-file expectation reproduced.
- `check_counts.py`: passed.
- `accounting.py`: 43 rules, four `in the absence of` flags in CC-348-2 (two), CC-349-2 and CC-354-2. The registry documents these as false positives: the rebuttable presumption is the rule itself, not an override.
- Comparators and boundary: not applicable; there are no typed formula rules.
- `lake env lean CaLaw/Rules/TheftRobbery.lean`: passed before rebasing to the latest main. A post-rebase attempt remained queued behind another worktree build and was stopped before execution.
- `lake build CaLaw`: passed before the latest-main rebase (137 jobs).

## Results

Of 344 fields: **312 ok, 15 missing, 0 wrong, 17 contestable**.

- **Missing conditions (6):** CC-322-1; CC-333_1-1; CC-346-1_2; CC-348-2; CC-349-2; CC-354-2. These omit, respectively, a use element, the third-offence/indictment limits on a minimum, prior-offence counting limits, or the statutory rebuttal qualification.
- **Missing defLinks (9):** CC-322-1 → CC-322-5; CC-333_1-1 → CC-333_1-2; CC-344-1 → CC-344-2; CC-344-2 → CC-344-3; CC-346-1_1 → CC-346-1_2; CC-346-1_2 → CC-346-1_3; CC-348-1 → CC-350-A/CC-350-B; CC-348-2 → CC-350-A/CC-350-B; CC-350-B → CC-350-A.
- **Contestable kinds (6):** CC-322-1 (offence definition versus prohibition); CC-346-1_2 (recidivist-counting rule); CC-346-2 (saving versus interpretive exclusion); CC-348-2, CC-349-2 and CC-354-2 (evidentiary presumptions have no dedicated kind in the current taxonomy).
- **Other contestable fields (11):** statement and conditions of CC-346-1 (EN/FR means and target-person qualifier); statement and overrides of CC-346-1_2 (EN/FR ten-year boundary and exception-edge target); overrides of CC-322-3, CC-344-2 and CC-354-4; defLinks of CC-348-1D, CC-348-1E, CC-349-1 and CC-349-2.

The compound summary maximum in CC-333_1-1 (“two years less a day”) is present in its statement and quote; the amounts field does not drop that legal effect. The $5,000 thresholds in ss. 334 and 355 likewise remain in the statements and conditions of these prose rules.

## Bilingual findings and escalations

- **CC-321-CREDIT-CARD:** EN has “any card, plate, coupon book or other device issued or otherwise distributed”; FR says “notamment les cartes, plaquettes ou coupons délivrés.” The listed device classes and open-ended purposes substantially agree; the wording difference is recorded.
- **CC-346-1:** EN lists “threats, accusations, menaces or violence”; FR lists “menaces, accusations ou violence.” Whether English “threats” and “menaces” are distinct means remains contestable.
- **CC-344-2 and CC-346-1_2:** EN excludes a prior conviction when “10 years have elapsed”; FR excludes convictions “précédant de plus de dix ans.” The texts differ at exactly ten years, excluding custody time. Both are escalated; no case-law text resolving the issue was in the packet.
- **CC-354-2:** the EN part branch expressly requires a part bearing the obliterated VIN; the FR wording may be read more broadly. The encoded statement follows the narrower common reading.
- **CC-354-4:** EN refers to the peace officer’s duties; FR “ses autres fonctions” has an ambiguous antecedent. The statement follows the narrower officer-duty reading.
- **CC-322-3:** the “notwithstanding” edge targets a fact (absence of secrecy), not a provision; whether the edge fits the current target model is contestable.
- **CC-344-2 and CC-346-1_2:** exception edges point to the downstream punishment subsection; an alternative reading is that the edge should point to the subsection’s own counting rule. Both target questions are escalated.
- **CC-354-4:** the edge targets s. 354(1), but its `words` omit “for the purposes of an investigation or otherwise in the execution of the peace officer’s duties.”

## Disagreements with prior runs

- **Muse Spark second reading:** it marked CC-349-1.kind contestable because the offence and penalty share one subsection; this run finds `prohibition` plausible under the available offence-rule convention. Both runs mark CC-346-1.statement contestable; this run escalates the bilingual issue.
- **Google Gemini cross-family judge:** disagreements (this run / Gemini): CC-322-1.kind (contestable / ok); CC-322-3.overrides (contestable / ok); CC-334-A.amounts and CC-334-B.amounts (ok / missing); CC-344-2.overrides (contestable / ok); CC-346-1.statement, CC-346-1.conditions, CC-346-1_2.kind, CC-346-1_2.overrides and CC-346-2.kind (contestable / ok); CC-346-1_2.statement (contestable / wrong); CC-348-1D.defLinks and CC-348-1E.defLinks (contestable / wrong); CC-348-2.kind, CC-349-2.kind and CC-354-2.kind (contestable / ok); CC-349-1.defLinks and CC-349-2.defLinks (contestable / ok); CC-354-4.overrides (contestable / ok); CC-355-A.amounts and CC-355-B.amounts (ok / missing). Other Gemini missing-field findings are sustained.

## Not checked

- **French version:** checked for all 43 provisions; divergences are recorded above and per rule in the raw JSON.
- **Case law:** not checked; colour of right, fraudulent intent, reasonable justification or excuse, and lawful excuse remain gaps.
- **Guidance divergence:** not checked; no administrative guidance was consulted.
- **Provisions outside the closure:** not checked beyond named gaps and cross-references in the registry scope manifest.
- **Versions after the pinned date:** not checked.

## Evidence

- Raw field verdicts: [openai-codex-gpt-6-luna-2026-12-15.json](openai-codex-gpt-6-luna-2026-12-15.json).
- Packet: [openai-codex-gpt-6-luna-2026-12-15-packets.json](openai-codex-gpt-6-luna-2026-12-15-packets.json).
- Registry: this run is appended to the `cc-theft-robbery` verifications array.
