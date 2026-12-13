# Verification: ita-cwb

- **Role:** independent lawyer agent
- **Model family and version:** OpenAI Codex, GPT-6 Luna runner
- **Date:** 2026-12-12
- **Layer:** second-reading. The `ita-cwb` entry on `main` records a machine-drafted first pass but does not record the drafter's model family, so the required rule does not permit a cross-family-judge label.
- **Statement hash:** `stmt-c09dde7a`, from the ita-cwb block agent brief. It was not present in the registry entry before this run; the hash is now recorded in that entry's notes.
- **Source:** Justice Canada Income Tax Act (I-3.3), EN and FR, consolidation 2026-10-30, `lims:pit-date` 2026-06-18, `laws-lois-xml` snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`.
- **Scope:** 42/42 rules and all eight fields per rule (336 field verdicts), with full EN and FR section text, linked definitions, override neighbours, golden evidence, and the current error-pattern library assembled in the packet file. This federal personal-tax block has no CBCA or provincial Securities Act intersection.

## Findings

41 fields are wrong: `kind` 7, `actor` 23, `statement` 3, `conditions` 1, and `overrides` 7. There are no missing or contestable field verdicts; all 41 non-ok verdicts have quoted statutory anchors.

The 23 actor findings concern definition rules that name an individual or other actor, contrary to the rule-shape convention that definition rules carry actor “the Act.” Seven computed deemed-payment provisions use `duty`; the rule-shape carries computations as `definition`, and these clauses require no act from the individual. Three statements omit or broaden operative text: the scope limit in each s. 118.6(1) definition and the shared bilingual student-duration limit in s. 122.7(1). One conditions field repeats the student-duration problem. Seven override findings concern unsupported deeming treatment of a hypothetical calculation, or edge kinds and targets that do not match their application gates or the operative conditions.

Bilingual pass: 32 provisions agree; 10 diverge with a shared meaning; none remains escalated. The s. 122.7(1) full-time-student test uses “for a total of more than 13 weeks” in EN and “pendant une période de plus de treize semaines” in FR. The shared meaning is one continuous period longer than 13 weeks; the rule's broader aggregate wording is wrong in its statement and conditions.

Nine gap calls record provisions or amounts outside this block, including income-computation and return-filing provisions, the two named education-program definitions in s. 118.6(1), the disability deduction in s. 118.3(1), and amounts set by provincial agreements. Two focused questions received fresh isolated adjudications on the current runner because `gpt-6.2-sol` was unavailable: the s. 122.7(1.1) computation edge is wrong as a deeming edge, and the bilingual student-duration divergence has a shared meaning. Both are resolved in this run.

## Mechanical layers

- Layer 0: `tools/rules_cwb.py` passed: 42 rules, 36 override edges, 91 definition links, 6 lifted conditions; quotes, override words, sections, links, formulas, and conditions pass.
- Golden check: `python3 tools/check_golden.py --committed-only` passed; every committed-file expectation reproduced.
- Counts: `python3 tools/check_counts.py` passed.
- Accounting: 2 flags, both documented false positives: ordinary-sense “parent” in `CWB-D-CHILD-252`, and “eligible dependant” from other branches of the shared s. 122.7(3) text in `CWB-122.7-3c`.
- Comparator accounting: 8 formula rules, 0 unaccounted items in EN and FR.
- Boundary suite: 312 theorems over 8 formula rules; generated suite Lean check passed. Five excess-3000 flips are value-inert in the suite's reported sample, as documented.
- `lake env lean CaLaw/Rules/CanadaWorkersBenefit.lean` passed.
- `lake build CaLaw` passed (88 jobs).
- No `sorry` or `native_decide` occurs in `CaLaw/` or `Rules/`.

## Disagreements with the prior complete run

Compared with `claude-fable-5-2-2026-12-11.json`, there are 46 differences. The detailed machine-readable list is in the raw verdict file.

- **Actor:** this run says wrong / prior says ok for `CWB-D-ANI`, `CWB-D-COHAB`, `CWB-D-DEI`, `CWB-D-EDEP`, `CWB-D-EIND`, `CWB-D-ESPOUSE`, `CWB-D-IIND`, `CWB-D-ROI`, `CWB-D-WI`, `CWB-D-COHAB-1226`, `CWB-D-DEI-1186`, `CWB-D-QSTUD-1186`, `CWB-D-CHILD-252`, `CWB-D-PARENT-252`, `CWB-122.7-1.3a`, `CWB-122.7-1.3b`, `CWB-122.7-11a`, `CWB-122.7-11b`, `CWB-122.7-12a`, `CWB-122.7-12b`, `CWB-122.7-12c`, `CWB-122.7-12d`, and `CWB-122.72-4`.
- **Statement:** `CWB-D-ANI` ok / prior wrong; `CWB-D-IIND` wrong / prior contestable; `CWB-D-DEI-1186` and `CWB-D-QSTUD-1186` wrong / prior ok.
- **Conditions:** `CWB-D-ANI` ok / prior wrong; `CWB-D-IIND` wrong / prior ok.
- **Kind:** `CWB-122.7-2-single`, `CWB-122.7-2-family`, `CWB-122.7-3a`, `CWB-122.7-3b`, `CWB-122.7-3c`, `CWB-122.72-1`, and `CWB-122.72-3a` wrong / prior contestable; `CWB-122.72-3b` ok / prior wrong.
- **Formula:** `CWB-122.7-3c` ok / prior contestable.
- **Overrides:** `CWB-D-WI`, `CWB-122.7-1.1`, `CWB-122.7-5a`, `CWB-122.7-5b`, `CWB-122.7-10a`, `CWB-122.7-10b`, and `CWB-122.72-5` wrong / prior ok.
- **Bilingual outcome:** `CWB-D-IIND` diverge-shared-meaning / prior diverge-escalate.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The French version was checked for every rule.

## Artifacts

- Raw verdicts: [`openai-codex-gpt-6-luna-2026-12-12.json`](openai-codex-gpt-6-luna-2026-12-12.json)
- Rule packets: [`openai-codex-gpt-6-packets-2026-12-12.json`](openai-codex-gpt-6-packets-2026-12-12.json)
