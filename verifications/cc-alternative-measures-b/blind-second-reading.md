# Blind second reading — cc-alternative-measures-b

- Reader role: independent blind second reader. Model family/version: OpenAI Codex, gpt-6-luna. Date: 2026-12-16. Requested gpt-6.2-sol was unavailable; this same-family run receives no cross-family credit.
- Isolation: fresh subagent saw only draft rules data, full English and French provisions, and `docs/rule-shape.md`.
- Source: Justice Canada Criminal Code C-46, laws-lois-xml commit `855cdfc65207a6906c414e09a77d7f93267c5356`, point-in-time 2026-07-18; EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.

## Reconciled tallies

- Initial pass: 163 sustained, 33 not sustained, 0 missing across 196 fields; 7/28 rules right on every field.
- Applied corrections by unique rule-field pair: kind 1, actor 6, statement 14, conditions 10, overrides 1, quote 9, defLinks 3; total 44.
- Not sustained: 2 override flags (ss. 715.54(3) and 715.6(6)); both were already correctly encoded.
- Final corrected pass: 196/196 fields sustained; 28/28 rules right on every field. The corrected s. 715.53 quote was separately re-judged and sustained after its final update.

The JSON file beside this one contains full field verdicts and correction dispositions used for these totals.
