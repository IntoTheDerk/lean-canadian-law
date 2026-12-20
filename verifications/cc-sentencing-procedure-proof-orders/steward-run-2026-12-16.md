# Steward run · sentencing proof and contact orders

Claim #1310. Statement hash `stmt-c0c70f5a`. The entire registered scope is Criminal Code ss. 727–729.2.

[Pre-draft golden cases](golden.md) · [Initial bilingual reading](steward-second-reading-initial-2026-12-16.json) · [Final bilingual reading](steward-second-reading-final-2026-12-16.json)

A separate OpenAI Codex GPT-6 family reader reviewed 216 draft fields against the bilingual source and checked all seven golden cases. The same reader rechecked the corrected export. Both runs identify their frozen export by SHA-256.

- Initial 201 ok, 4 wrong, 6 missing, 5 contestable. 15 of 27 rules were right on every field.
- Initial flags by field: kind 0, actor 0, statement 7, conditions 4, overrides 0, quote 0, formula 0, defLinks 4.
- Final 216 ok, 0 wrong, 0 missing, 0 contestable across 27 rules. All seven pre-draft golden cases passed the final reading.

- Clarified that s. 785 supplies the specific summary conviction court definition, and recorded the difference between the English authority to inquire and hear evidence for an absent organization and the French requirement of prior inquiry before an increase.
- Distinguished admissibility from a command to admit, and required the apparent signing analyst to report their own analysis or examination and the result. The bodily-substance regime expressly requires a sample of a bodily substance. Clarified who gives notice and a copy, the content of the notice, and the French timing wording for s. 729(3).
- Recorded both individual and class designations for s. 729.1 and the designation saving in S.C. 2018, c. 21, s. 38. Its former-designation route is a dependency of the definition.
- Recorded the placement of “at any time” in the two language versions of s. 729.2(3), while preserving the separate tests for appearance and variation. Named the unencoded s. 2 intimate-partner and superior criminal court definitions and preserved the Chief Military Judge condition under the National Defence Act.
- Applied each initial field finding. The independently checked export contains the same five live sections and excludes the two repealed subsection labels.

## Checks

- Generator: `C-46 cc-sentencing-procedure-proof-orders: 27 rules {'applicationGate': 3, 'definition': 5, 'duty': 3, 'penalty': 2, 'permission': 5, 'power': 8, 'prohibition': 1}; 12 edges (12 resolved, 0 marked unencoded); 31 definition links; 60 prose conditions; 5 combinations; 7 golden kind theorems` and `all quote, override-words and section checks pass`.
- `lake build CaLaw`: `Build completed successfully (164 jobs).` Targeted Lean slice and Income Tax Act pilot exited clean.
- Full and committed-only corpus goldens, counts and legislative-history tests passed.
- Forbidden proof placeholder scan is clean. Design rules report zero errors. The slice has all six kernel closing theorems.
- Comparator accounting: `0 formula rules, 0 unaccounted items`. Boundary and property scans are not applicable.

- English accounting printed `accounting: 27 rules, 8 unaccounted items`. Four T1 flags are the phrase “in the absence of evidence to the contrary” shared by two records in each certificate subsection. In both, this is a condition of the rebuttable proof effect. The admission and notice rules are separately recorded. The four D1 flags on s. 729.1 records come from the scanner assigning s. 729(2)'s English headword to all uses of “analyst”. Section 729.1 expressly imports a different definition. Its admission, proof and cross-examination records link that scope-specific record. The s. 729.1 definition itself cites s. 320.11 and the applicable designation and saving rules.
- French accounting with the English export printed `accounting: 27 rules, 1 unaccounted items`. The only T0 flag is the standalone s. 728 quote lookup. A projection of its exact French anchor “elle est valable si l’un des chefs l’eût justifiée” yielded `accounting: 27 rules, 0 unaccounted items`. The export keeps its verbatim English quote.

Layer 4 is deferred for this landing. The separate reading supports the landing and the tracked source limits constrain its claims. Keep the block in the cross-family judging queue.
