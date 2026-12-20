# eta-rebates — Layer 5 adversarial and bilingual parity attempt

- **Agent role:** Layer 5 adversarial and bilingual EN/FR parity pass
- **Model family and version:** OpenAI Codex (GPT-6 Luna)
- **Date:** 2026-12-15
- **Jurisdiction:** Federal (Canada)
- **Status:** Blocked before rule judgment; no rule-field verdicts are issued.
- **Intended scope:** All 494 rules, all eight fields, and all 91 patterns in `docs/error-patterns.md`.

## Why the pass stopped

The registry pins Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`, while the checked-out `src-data/laws-lois-xml` submodule is `37bd482b1bbcff2da542853f6b14c7cf5b6f836f`. Both E-15 XML headers give a 2026-10-29 consolidation date, but the source commit does not match the block record. The procedure in `docs/lawyer-agent.md` requires refusing a run on a mismatched packet.

The deterministic pre-pass also failed its accounting gates:

- `check_golden.py`: passed.
- `check_counts.py`: passed.
- `accounting.py`: 763 unaccounted items across 494 rules. These are unadjudicated scanner flags, not asserted defects.
- `comparators.py`: 72 unaccounted items across 102 formula rules, in English and French. These are unadjudicated scanner flags, not asserted defects.
- Boundary suite: not completed. The LeanLawBar shim waited on the global Lake slot held by another worktree; the queued check was stopped.
- Full `lake build CaLaw`: not run.

Under the required pre-pass procedure, I stopped before judging any of the 3,952 rule-field slots. The 91 error patterns are all recorded as unchecked against the rules. No English/French shared-meaning conclusions, gap calls, escalations, or substantive verdicts are claimed. The existing registry notes 661 unresolved or unexamined accounting diagnostics; this run observed 763, without deciding which are substantive.

## Prior run comparison

The registry has one earlier targeted reading over 36 fields, with ledgers attached to PR #168, but no raw report exists in `verifications/eta-rebates/`. This blocked attempt therefore has no legal-verdict disagreements to report.

## Not checked

- French statutory judgment (the comparator scanner did read both language XML files)
- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date
- Error patterns 1–91 against encoded rules
- All rule fields; the field-by-field pass did not start
- Boundary suite and full Lake build

The machine-readable record is [openai-codex-gpt-6-luna-2026-12-15.json](openai-codex-gpt-6-luna-2026-12-15.json).
