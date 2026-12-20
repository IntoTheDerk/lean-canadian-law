# Blind second reading: cc-alternative-measures-a

- Claim: #1299
- Drafter: rule drafter; OpenAI Codex (gpt-6-luna); 2026-12-16.
- Reader: independent blind second reader; OpenAI Codex (gpt-6-luna); 2026-12-16. Same model family as the drafter. Requested gpt-6.2-sol was unavailable.
- Source: Justice Canada Criminal Code (C-46), laws-lois-xml commit `855cdfc65207a6906c414e09a77d7f93267c5356`, point-in-time 2026-07-18, EN/FR. XML SHA-256: EN `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.
- Scope: 16 rules; all fields judged against the full in-scope bilingual provisions and `docs/rule-shape.md`.

## Final verdict

All 16 rules pass every reviewed field after the correction cycle. The JSON artifact contains the per-rule verdict list and per-field tallies derived from that list. The closure count reconciles to 11: 3 terms encoded in this block, 4 linked to earlier rules, and 4 named definition gaps.

The initial first-round all-fields pass count is not derivable: that response did not include a per-rule verdict matrix and its field tallies were internally inconsistent. The final corrected verdict is complete and gives 16/16.

## Corrections applied

- Reclassified the validity and no-bar provisions as savings; corrected their exception edges and the subsection 715.52(2) subject-to edge.
- Replaced malformed definition links, linked to the available Criminal Code definitions, and recorded the remaining closure gaps.
- Scoped quotes to the English operative provisions, excluding marginal notes and French parentheticals.
- Corrected statements and conditions for referral options, admissions/confessions/statements, and the total and partial compliance branches.
- Added canonical `sectionLabel` fields and corrected the actors on the purpose and principles rules.
- Recorded the English/French wording differences for ss. 715.47, 715.48, 715.49(c), and 715.52(1)(b) separately from operative statements and conditions.

The final focused re-judgment confirmed the last correction to CC-715-52-3: partial compliance is with the terms and conditions of the alternative measures.

Full field-level verdicts and the tallies derived from them are in [blind-second-reading.json](blind-second-reading.json).

## Fresh isolated re-judgment

A fresh isolated same-family reader flagged the retained decimal separators in all 16 IDs under the rule-shape flattening instruction. The IDs and in-block definition references were normalized; provision and section labels were unchanged. Targeted re-judgment passed all 16 corrected IDs and references with no remaining corrections. This pass did not re-adjudicate substantive fields. The additional bilingual wording difference in s. 715.51 (English “admission, confession or statement”; French “aveux de culpabilité ou déclarations”) is recorded in the JSON artifact.
