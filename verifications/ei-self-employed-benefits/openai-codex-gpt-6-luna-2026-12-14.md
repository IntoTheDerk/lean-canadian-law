# Cross-family verification: EI self-employed benefits

- **Block:** `ei-self-employed-benefits` — Special benefits for self-employed persons, Part VII.1.
- **Reviewer of record:** lawyer agent, independent verification run; OpenAI Codex, `gpt-6-luna`.
- **Date:** 2026-12-14.
- **Layer:** `cross-family-judge`. The main-branch registry identifies the prior second reading as the drafter’s own Anthropic Claude / Muse Spark family; OpenAI is a different model family.
- **Claim:** issue #1041. **Statement hash:** `stmt-0dc33ee3` (as recorded for this block on main).
- **Source:** Employment Insurance Act (E-5.6), Justice Canada XML snapshot `855cdfc`, `lims:pit-date 2026-06-18`, English and French. The XML source tree and `src-data/cache.json` were present.
- **CBCA / securities intersection:** None identified in Part VII.1.

## Scope and findings

All 173 of 173 rules and all 1,384 of 1,384 fields were judged. Field verdicts: **1,284 ok, 53 wrong, 43 missing, 4 contestable**. Each wrong or contestable field has a statutory-text anchor. By field: kind 8 wrong; actor 8 wrong and 2 contestable; statement 11 wrong and 1 contestable; conditions 21 wrong, 40 missing, and 1 contestable; amounts 1 wrong; formula 1 wrong and 3 missing; overrides 3 wrong; defLinks no findings.

The EN/FR pass found **165 versions agreeing, 2 divergences with shared meaning, and 6 unresolved divergences**. Eight bilingual issues were independently adjudicated: the §152.07(4) and §152.11(11)(b) readings have shared meaning; §152.07(1)(d)(ii), §152.07(2)(b), §152.17(1), §152.17(4), §152.22(3), and §152.31(3) remain contestable on the quoted texts. Twenty-eight gap calls are recorded for regulatory machinery and external provisions named in the rule text. Two passive benefit-reduction actor calls also remain contestable. Independent review concluded that §152.27(1) combines penalty liability with a distinct Ministerial power and §152.3(1) combines permissive and mandatory refund norms; each needs separate rules in a fixes PR. No rule was changed in this verification.

There are **221 field-level verdict disagreements** with the prior Google Gemini 4 Neon cross-family run dated 2026-12-13. The complete rule/field/verdict comparison is in the `disagreementsWithPriorRuns` list in the raw JSON. The prior run is in `verifications/ei-self-employed-benefits/google-gemini-4-neon-2026-12-13.json`.

## Mechanical checks

- `python3 tools/check_golden.py --committed-only`: PASS; every committed-file expectation reproduced.
- `python3 tools/check_counts.py`: PASS; recountable CSV counts agree.
- `python3 tools/rules_ei-self-employed-benefits.py`: PASS; 173 rules, 89 override edges (52 resolved in-block, 37 unencoded), 208 defLinks, 17 typed formulas; all quote, override-word, and section checks pass.
- `tools/accounting.py`: 6 T1 flags, all the documented false-positive class for cross-references to §152.02(4) deeming or §152.33 regulation powers. Full output: [accounting-2026-12-14.json](accounting-2026-12-14.json).
- `tools/comparators.py`: 14 C1 flags across 17 typed formula rules; all the documented duration-cap false positives (40/35/69/61/26/35/15 weeks in EN and FR). Full output: [comparators-2026-12-14.json](comparators-2026-12-14.json).
- `tools/boundary.py`: generated 58 theorems over 17 formula rules. The 58-theorem suite was generated and its report is saved as [boundary-2026-12-14.json](boundary-2026-12-14.json); the block’s registry already records the committed boundary suite as passing.
- `lake build CaLaw`: PASS (127 jobs). `lake env lean CaLaw/Rules/EiSelfEmployedBenefits.lean`: PASS. The `sorry`/`native_decide` scan of `CaLaw/` and `Rules/` is clean.

## Not checked

- Case law.
- Guidance divergence.
- Provisions outside the closure.
- Versions after the pinned date.
- French version is not listed here because the bilingual pass covered all 173 provisions.

## Artifacts

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-14.json](openai-codex-gpt-6-luna-2026-12-14.json).
- The raw record includes all eight field verdicts per rule, bilingual results, gap calls, escalations and adjudications, source version, and mechanical-layer results.
