# eta-rebates — blocked second reading

- **Agent role:** Independent second-reading lawyer agent; mechanical pre-pass only
- **Model family and version:** OpenAI Codex (GPT-6)
- **Date:** 2026-12-19
- **Jurisdiction:** Federal (Canada)
- **Layer:** second-reading; the drafter’s model family is not recorded in the block entry on main
- **Statement hash:** `stmt-7bbf5bb4` (verify in `docs/rules-blocks.json`)
- **Status:** Blocked before substantive rule judgment; no field verdicts are issued.

## Scope and source

Intended scope was all 494 rules, all eight fields, official English and French text, applicability evidence, and the error-pattern library. The registry’s source pin is Justice Canada XML commit `855cdfc65207a6906c414e09a77d7f93267c5356`, point-in-time date 2026-10-29. The checked-out XML commit matches. The rules JSON SHA-256 is `e6e2dacda3c5c73e1b99df303d5ca4a8ae1290dd51c24193c894f95a8f9058e2`.

## Mechanical checks

- `check_golden.py --committed-only`: passed.
- `check_counts.py`: passed.
- `accounting.py`: 763 unadjudicated scanner findings across 494 rules.
- `comparators.py`: 72 unadjudicated findings across 102 formula rules, scanning English and French.
- Targeted Lean and boundary checks remained queued behind the shared Lake slot and were stopped; no concurrent Lake process was started. Full `lake build CaLaw` was not run.

The registry already notes unresolved or unexamined accounting diagnostics. This run did not classify the 763 accounting or 72 comparator findings as defects or false positives. Since the mechanical pre-pass and Layer 2 checks were not resolved, I stopped before substantive rule review. All 3,952 rule-field slots and error patterns 1–106 remain unjudged.

## Findings and prior runs

There are no rule-level findings, gap calls, or escalations. No disagreement can be asserted because no substantive verdicts were issued. The prior blocked Codex attempt reported a source-pin mismatch; the current checkout now matches the registry pin.

## Not checked

- French version (no statutory judgment)
- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date
- All 494 rules and their fields; no substantive rule-by-rule judgment was completed
- Error patterns 1–106 against individual rules
- Applicability, commencement, transition and savings evidence
- Boundary suite and full Lake build

Raw record: `openai-codex-gpt-6-2026-12-19.json`.
