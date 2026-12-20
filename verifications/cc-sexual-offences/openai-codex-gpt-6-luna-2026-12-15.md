# Layer 5 adversarial re-reading: cc-sexual-offences

- **Block:** cc-sexual-offences
- **Claim:** #1129; statement hash `stmt-fc509f1b`
- **Layer:** adversarial
- **Reviewer of record:** lawyer agent, OpenAI Codex GPT-6 Luna
- **Date:** 2026-12-15
- **Source version:** Criminal Code (C-46), EN and FR, Justice Canada `laws-lois-xml` snapshot `37bd482b1bbcff2da542853f6b14c7cf5b6f836f`; `lims:pit-date` 2026-07-18; `lims:current-date` 2026-07-21. English SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; French SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.
- **Drafter's family:** not recorded in the registry or claim issue; this is not labelled a cross-family judgment.

## Scope and applicability

I read both official language texts of ss. 271–275 and checked the block's 30 records against the error-pattern library. I judged all eight fields on eleven pattern-sensitive rules (88 field slots); I inspected the other 19 rules for pattern applicability but did not complete a fresh field-by-field second reading of those rules.

The pinned EN and FR files have matching hashes in the audited `37bd482…` candidate and the checked-out source. Their metadata gives point-in-time date 2026-07-18 and current-to date 2026-07-21. The sections are in force in both languages: ss. 271 and 272 from 2015-07-17, s. 273 from 2012-08-09, ss. 273.1 and 273.2 from 2018-12-13, s. 273.3 from 2015-07-17, and ss. 274 and 275 from 2019-06-21. The English and French s. 271 historical notes include 2026, c. 19, s. 29; the official amendment text changes the summary maximum to two years less a day, which the encoded rule carries. No specific offence date was supplied, so this run assesses the text represented by the pinned consolidation only. Later versions and saved proceedings are not assessed.

## Findings

- **CC-272-3 and CC-273-3, statement wrong:** English says an earlier conviction is excluded “if 10 years have elapsed”; French says “précédant de plus de dix ans.” The shared narrower threshold is more than ten years, so an earlier conviction exactly ten years old remains countable after excluding custody time. The rule statements preserve this as unresolved and should record the shared reading.
- **Structured conditions missing:** CC-272-4 and CC-273-4 omit the “For the purposes of subsection (3)” scope from `conditions`; CC-273.1-1 omits the purpose scope to ss. 271–273; CC-273.1-1.1 omits the contemporaneous timing requirement; CC-273.1-1.2 omits the specified subsections to which its question-of-law rule applies; and CC-275 omits its listed-offence scope. Each limit appears in statement or statutory text, but not in the separate conditions field.
- **CC-273.1-2, override missing:** this application gate says it operates “For the purpose of subsection (1)” / “Pour l’application du paragraphe (1)” but has no edge to the encoded consent definition. The subject-to edge from subsection (1) to subsection (2) does not record this separately stated relationship.
- **CC-273.1-3, override missing:** English says “Nothing in subsection (2) shall be construed as limiting” the no-consent circumstances; French says “Le paragraphe (2) n’a pas pour effet de limiter” them. The saving has no exception edge to subsection (2), the provision whose limiting effect it disclaims.
- **CC-274, statement wrong under pattern 39:** one record combines the rule that corroboration is unnecessary with the judge’s prohibition against a particular jury instruction. The clauses have distinct effects and parties. The prior Kimi review marked all fields as passing; an isolated adjudication on the quoted evidence found the prior pass does not stand. A separate record is required for the first evidentiary proposition.
- **CC-275, kind wrong:** “rules relating to evidence of recent complaint are hereby abrogated” / “Les règles de preuve qui concernent la plainte spontanée sont abolies” describes abrogation, not a saving that preserves a right, power, status or liability.
- **Accounting flag adjudicated:** `tools/accounting.py` reports “in the absence of” in s. 274 as an uncovered trigger. It is part of the jury-instruction prohibition, not an override; no override edge is present, so this is a false positive.

### Escalations and adjudication

The ten-year boundary, prior s. 274 pass, structured conditions issues, and s. 273.1(2) and (3) edges were escalated with both readings and quoted bases in the JSON report. `gpt-6.2-sol` was unavailable in the available model list; an isolated fresh subagent on the current runner performed the fallback readings. It adopted the French threshold as the narrower shared meaning, found s. 274's propositions should be represented separately, confirmed the listed scope and timing belong in conditions, and found both s. 273.1 edges warranted.

Defects by field: statement wrong ×3, kind wrong ×1, conditions missing ×6, overrides missing ×2. Gap calls: the separate s. 274 evidentiary rule; case law and constitutional enforceability of minimum penalties; external definitions and cross-Act firearm classifications. No guidance was consulted.

## Mechanical layers

- `python3 tools/rules_cc-sexual-offences.py`: 30 rules, 4 override edges (1 resolved inside the block, 3 unencoded), 21 definition links; quote, override-word and section checks pass.
- `python3 tools/check_golden.py --committed-only`: pass.
- `python3 tools/check_counts.py`: pass.
- A normalized quoted-anchor substring check against the EN and FR XML files found every cited statutory anchor.
- `python3 tools/accounting.py --rules results/cc-sexual-offences-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: one flag on s. 274, adjudicated false positive as above.
- `python3 tools/comparators.py ...`: zero formula rules, not applicable; the block has prose formulas only. Boundary suite is likewise not applicable.
- The forbidden-token scan found no `sorry` or `native_decide` in `CaLaw/` or `Rules/`.
- `$LEANLAWBAR_LAKE_SHIM build CaLaw`: passed, 150 jobs. Existing deprecation and linter warnings only.
- `$LEANLAWBAR_LAKE_SHIM env lean CaLaw/Rules/CcSexualOffences.lean`: exited cleanly with no output.
- `grep -R -n -E '\\b(sorry|native_decide)\\b' CaLaw Rules`: no matches.

## Against prior runs

The registry's Kimi K3 review reports a bilingual pass and records the unresolved ten-year boundary. Its PR review table marks the affected rules all okay, with no corrections listed for these fields. This run disagrees on the s. 272 and s. 273 ten-year statements; the s. 272(4), s. 273(4), s. 273.1(1), (1.1), (1.2), (2), and (3) fields; s. 274's combined statement; and s. 275's kind and conditions. Evidence and adjudications are recorded in the JSON file.

## Not checked

- Full fresh field-by-field re-reading of all 30 rules (this Layer 5 pass judged eleven pattern-sensitive rules field by field and screened the remainder for pattern applicability).
- Case law and constitutional enforceability.
- Guidance divergence.
- Provisions outside the block closure, including external definitions and firearm classifications.
- Versions after the pinned consolidation date.

## Evidence

- Raw verdict file: `verifications/cc-sexual-offences/openai-codex-gpt-6-luna-2026-12-15.json`
- Evidence packet: `verifications/cc-sexual-offences/openai-codex-gpt-6-luna-2026-12-15-packet.json`
- This PR contains verdicts and the registry run entry only; no rule files are changed.
- Reviewer of record is the agent run; no human sign-off or credential is recorded.
