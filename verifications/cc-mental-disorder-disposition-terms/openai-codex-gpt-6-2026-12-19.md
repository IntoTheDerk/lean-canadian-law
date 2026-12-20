# Independent verification · Disposition terms

- **Block:** `cc-mental-disorder-disposition-terms`
- **Reviewer of record:** Independent lawyer agent, OpenAI Codex GPT-6
- **Date:** 2026-12-19 (America/Edmonton)
- **Layer:** `second-reading`. `docs/rules-blocks.json` on main does not record the drafter's model family, so the registry rule requires second-reading.
- **Statement hash:** `stmt-1ef89170`, as recorded in the block registry on main (claim #1446).
- **Source version:** Criminal Code (C-46), Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`, EN/FR, lims point-in-time date 2026-07-18, current-date 2026-07-21. EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.
- **Scope:** 22 rules × 8 fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks), bilingual source comparison.

## Findings

No clear statutory defect identified: 176/176 fields sustained. No gap calls. Two bilingual application questions remain reserved: combinations under s. 672.542 (“or” / « tout ou partie »), and the reach of s. 672.56(1.1) to increase-only directions (“any direction” / the narrower French relaxation wording). Neither was resolved by assuming one language controls.

The second-reading advisor independently found no clear statutory misstatement and cautioned that s. 672.542 remains a duty to consider protective terms, not a freestanding authority to impose them. I agree.

## Mechanical layers

- Golden check: passed (`python3 tools/check_golden.py --committed-only`).
- Counts check: passed (`python3 tools/check_counts.py`).
- Accounting: four T1 hits for “subject to” in s. 672.54(b) and (c), duplicated across chapeau and branch samples. They describe terms within each disposition, not an omitted override edge; the block's existing mechanical analysis records this explanation.
- Comparator accounting and boundary suite: not applicable; there are no typed formula rules (zero rules/theorems).

## Prior-run comparison

The registry has one prior same-family second reading. My independent statutory review found no disagreement with its final outcome. Its exact field verdict file was encountered in the relay checkpoint before my fresh reading; therefore this is not represented as a blind cross-family review. I did not reuse its rule-by-rule reasoning as statutory authority.

## Not checked

- French version as a complete independent legal-language review (operative language differences noted above were compared).
- Case law.
- Guidance divergence.
- Provisions outside this block's definition and override closure.
- Versions after the pinned date.
- Fact-specific savings, youth and military application.
- Full Lean build in this run; prior block mechanical record reports a targeted slice kernel check.
