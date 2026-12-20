# Verification Preflight — `ita-registered-plans` (OpenAI Codex GPT-6, 2026-12-15)

- **Block:** `ita-registered-plans` (Registered plans)
- **Layer:** Adversarial Layer 5 attempt; **blocked before judgment**
- **Reviewer of record:** lawyer agent, OpenAI Codex, model version GPT-6
- **Date:** 2026-12-15
- **Source version:** Income Tax Act (I-3.3), consolidation 2026-10-30, `lims:pit-date` 2026-06-18, `lims:current-date` 2026-10-29; XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; English and French
- **Statement hash:** `stmt-c7efa553`

## Scope and outcome

The planned scope was all 400 rules and all eight fields, with an adversarial screen against all 94 entries in `docs/error-patterns.md`. No rule fields or patterns received a verdict: the mandatory mechanical pre-pass stopped at accounting. This report records an incomplete attempt, not a completed Layer 5 review.

## Mechanical pre-pass

- `tools/check_golden.py ita-registered-plans`: passed.
- `tools/check_counts.py ita-registered-plans`: passed.
- `tools/accounting.py` over the 400 rules: 648 unaccounted items — 624 D1 definition-link flags, 14 T1 override-trigger flags, 9 N1 amount flags, and 1 T4 formula-floor flag. The prior Gemini record reports 647 raw flags adjudicated. The current run did not reconcile the one-item delta. Under `docs/lawyer-agent.md`, judgment stops here.
- `tools/comparators.py` over English and French: 4 raw flags over 60 typed formulas (EN/FR pairs for `ITA-146-1-RDL` C3 and `ITA-207.01-1-EFA-A` C2). These were not adjudicated after the stop.
- `tools/boundary.py` generated 120 theorems over 60 formula rules. This run did not evaluate the generated Lean file.
- Full `lake build CaLaw`: not run after the preflight stop.

## Prior-run disagreements

Not adjudicated. The two earlier verifications disagree on many fields, but the lawyer-agent procedure requires returning the unaccounted mechanical items before spending judgment on those disagreements.

## Not checked

- French statutory text was located in the pinned XML pair, but no field-by-field *R. v. Daoust* pass was completed.
- Case law; guidance divergence; provisions outside the closure; versions after the pinned date.
- All 94 error-pattern checks and all 3,200 rule fields.
- Boundary Lean evaluation and full `lake build CaLaw`.
- Potential securities-law intersection through qualified-investment and designated-stock-exchange terms; CBCA and provincial Securities Act texts were not reviewed.

## Raw record

Machine-readable preflight data: [openai-codex-gpt-6-2026-12-15.json](openai-codex-gpt-6-2026-12-15.json).
