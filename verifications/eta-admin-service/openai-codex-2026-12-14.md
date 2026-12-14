# Verification: eta-admin-service

- **Role:** Independent lawyer agent
- **Model family and version:** OpenAI Codex
- **Date:** 2026-12-14
- **Layer:** second-reading. The entry on `upstream/main` records no drafter model family; it identifies the claim holder, but not their model family.
- **Source version:** Excise Tax Act (E-15), Justice Canada laws-lois-xml snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`, `lims:pit-date` 2026-10-29, English and French.
- **Claim and statement hash:** Claim #1096; `stmt-4f0fd5bf`.

## Scope

All 23 rules and all eight fields per rule: kind, actor, statement, conditions, amounts, formula, overrides, and defLinks. Read ss. 333–335 in both official language XML texts, checked the operative phrases and override directions, and reviewed definition gaps and available golden cases.

## Findings

Four field verdicts are contestable: statement and conditions on `ETA-335-8` and `ETA-335-8.1`. English says “over the name in writing”; French says “au nom ou sous l’autorité.” The French may cover documents made under an official’s authority without the official’s written name. Layer 6 adjudication found the difference cannot be resolved from these clauses alone; the rules should retain a contestable point until the shared meaning is determined. No wrong or missing fields found. Gap calls retained for “adult person” (provincial age threshold), first-class mail equivalence, Minister-specified secure-account and opt-out procedures, and the external s. 278.1 filing mechanism.

Accounting reported one item on `ETA-335-12.1` (“in the absence of”), already documented in the main registry as a non-operative evidentiary qualifier rather than an override trigger. This is the block’s known false positive.

## Prior runs

No disagreement identified from the registry summary; prior raw verdicts were not part of the packet. This review agrees with the recorded fixed result for `ETA-335-12.1` and does not count that as a disagreement.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

## Mechanical layers

- Golden: PASS, `python3 tools/check_golden.py --committed-only`; every committed-file expectation reproduced, 0 faults moved to the table class.
- Counts: PASS, `python3 tools/check_counts.py`.
- Accounting: one documented known false positive, described above.
- Comparators and boundary: not applicable; no typed formulas.
- Full build: PASS, `lake build CaLaw` (127 jobs).

Raw verdicts: [openai-codex-2026-12-14.json](openai-codex-2026-12-14.json).
