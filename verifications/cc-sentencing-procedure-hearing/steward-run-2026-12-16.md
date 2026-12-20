# Steward run · sentencing hearings and endorsements

Claim #1300. Statement hash `stmt-ecbed150`. The entire registered scope is Criminal Code ss. 723–726.3.

[Pre-draft golden cases](golden.md) · [Initial bilingual reading](steward-second-reading-initial-2026-12-16.json) · [Final bilingual reading](steward-second-reading-final-2026-12-16.json)

A separate OpenAI Codex GPT-6 family reader reviewed 272 draft fields against the bilingual source and checked all six golden cases. The same reader rechecked the corrected export. Both runs identify their frozen export by SHA-256.

- Initial 256 ok, 6 wrong, 2 missing, 8 contestable. 22 of 34 rules were right on every field.
- Initial flags by field: kind 1, actor 4, statement 5, conditions 6, overrides 0, quote 0, formula 0, defLinks 0.
- Final 288 ok, 0 wrong, 0 missing, 0 contestable across 36 rules. All six pre-draft golden cases passed the final reading.

- Integrated the French reference to counsel in s. 723(1). Made the sentencing court the actor for hearsay admissibility and expressly limited the separate compulsory-testimony power to sentencing proceedings.
- Classified the balance-of-probabilities requirement as a duty and preserved the express edge to the beyond-reasonable-doubt requirement. Split each repeated consideration and sentence-determination duty in ss. 725(1)(a) and (b) while preserving shared conditions. Made the public-interest carve-out part of each s. 725(1)(b) duty and aligned the bar in s. 725(2) with the two statutory noting streams.
- Used `the Act` as the actor for each statement of evidentiary effect. Specified the fact endorsed and proved by the s. 726.21 endorsement and added the s. 3.01(1) inclusive rule, intimate-partner connection and s. 3.01(2)(e) reference. Added its July 18 effect on the s. 263.1(1) reference in s. 726.11, which already operates on July 17. Recorded the deferred commencement of the s. 264.01 limb.
- Sustained and applied each field finding, including the contestable points addressed by clearer drafting and two new sibling records. The initial verdict covers 34 rules and the final verdict covers 36. Added one applicability case to the existing endorsement scenario and recorded the dependencies outside Part XXIII.

The youth source at the same pin uses July 18, 2026 point-in-time and July 21 current-to dates. Its paths and SHA-256 digests are `eng/acts/Y-1.5.xml` (`1316b66c4de3b0417e043506b2e1e1c4f522e437389591b7d505cad69981f3e4`) and `fra/lois/Y-1.5.xml` (`20e2f333bd1038d458f79248c0a5c47130be8f53edeaa9a66a3867e2bd9caf3d`). The Interpretation Act source used for the commencement method has a November 27, 2024 point-in-time and July 24, 2025 current-to date in both languages. Its paths and digests are `eng/acts/I-21.xml` (`1e0d75e708e8f79751c982ba2ba48a1da3215885ee74adc41d5601ec87df0097`) and `fra/lois/I-21.xml` (`775b35dd6f631b5164181c817d8df0beba833a17b95f22a4a2662eaf17a0402b`).

## Checks

- Generator: `C-46 cc-sentencing-procedure-hearing: 36 rules {'definition': 3, 'duty': 24, 'permission': 2, 'power': 6, 'prohibition': 1}; 1 edges (1 resolved, 0 marked unencoded); 34 definition links; 94 prose conditions; 1 combinations; 9 golden kind theorems` and `all quote, override-words and section checks pass`.
- `lake build CaLaw`: `Build completed successfully (162 jobs).` Targeted Lean slice and Income Tax Act pilot exited clean.
- Full and committed-only corpus goldens, counts and legislative-history tests passed.
- Forbidden proof placeholder scan is clean. Design rules report zero errors. The slice has all six kernel closing theorems.
- Comparator accounting: `0 formula rules, 0 unaccounted items`. Boundary and property scans are not applicable.

- English accounting output: `accounting: 36 rules, 7 unaccounted items`. All seven are adjudicated. The tool flags `subject to` in s. 725(1)(b.1), where the five conditions qualify the same duty and are all encoded in its condition list. It flags `in the absence of evidence to the contrary` twice for each of ss. 726.11, 726.21 and 726.22 because two sibling rules share one source packet. The qualification is encoded on each proof-effect rule. Each endorsement duty operates independently of that qualification. These phrases create no override edge to a different provision. The express relation between ss. 724(3)(d) and (e) is linked by a `subjectTo` edge.
- Raw French accounting output: `accounting: 36 rules, 12 unaccounted items`. These are quote-lookup flags for the standalone sections when the scan is given English anchors. Rerun using the French operative quote in each standalone record and the French edge words in s. 724(3)(d) yielded `accounting: 36 rules, 0 unaccounted items`. The export retains the verbatim English anchors.

Layer 4 is deferred for this landing. The separate reading supports the landing and the tracked source limits constrain its claims. Keep the block in the cross-family judging queue.
