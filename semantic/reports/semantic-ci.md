# Semantic checks in CI

Date: 2026-12-13. Branch: `steward/semantic-ci`, built on top of
`steward/oas-rebind`, so this branch also carries the OAS rebind
commits and should merge after or together with that branch.
Local commits only at the time of writing: nothing pushed, no
pull request opened.

## What runs

`.github/workflows/semantic-checks.yml` runs the reusable
Semantica action (richardsondx/semantica,
`.github/actions/semantica-check`) over every binding in
`semantic/bindings.json`. The action installs the pinned
Semantica, runs its doctor, runs `semantica check --changed`,
and writes a JSON report.

Before the action, the workflow builds the semantics library
with the repo's pinned toolchain, using the same
leanprover/lean-action setup (and its caching) as lean.yml. The
build comes first because the checker's own step builds the
project's default target (CaLaw) and then elaborates checker
modules that import CaLaw.Semantics, so the semantics library's
object files have to exist before the check starts.

Pinned Semantica ref, for both the action reference and the
action's `semantica-ref` input:
`8b25b04ff58705045480408d93278ff66557d966`, the commit where
the universal semantic layer merged into Semantica's main. It
carries the same frozen version 1 protocols that semantica.toml
records. It is newer than the freeze commit semantica.toml pins
(37958a6), on purpose: the merged commit also carries the fix
that classifies a missing module or declaration as an
operational error, never as REFUTED. The freeze commit predates
that fix and would report the unbound homicide binding below as
REFUTED. The action file's contents were read and matched
against this clone's copy at the pull request branch tip
(5006266, the head that was merged); the merge commit itself was
not in the local clone to diff against.

A fresh checkout carries no stored envelopes under
`semantic/envelopes/`, so `check --changed` verifies every
binding in full on every run. Nothing is skipped as fresh.

## When it triggers

- push, when files under `CaLaw/Rules/`, `CaLaw/Semantics/`, or
  `semantic/` change
- pull_request, with the same path filter
- workflow_dispatch, by hand

## What a red check means

The action's check exits 1 when a binding is REFUTED and 2 when
a binding lands in an error state (INSUFFICIENT, UNSUPPORTED).
One exit code per event is not a job policy, and one binding in
this repo is knowingly unbound today, so the action step runs
with continue-on-error and `tools/semantic_ci_verdict.py` reads
the check JSON and decides:

- REFUTED, for any binding: red. A meaning proof broke; the
  code and the recorded interpretation disagree, and the check
  output names the case.
- A binding that semantic/coverage.json counts as bound and
  verified (today: the Canada Workers Benefit arithmetic and
  the Old Age Security s. 7(3) floor) comes back in any other
  state than VERIFIED: red, reported as an ERROR. The check
  could not be carried out. An error is never reported as a
  refutation.
- The homicide binding (calaw-cc-222-1-homicide) is recorded in
  semantic/coverage.json as unbound: no s. 222 rule exists in
  the Criminal Code rules slice yet, so its checker run ends in
  an operational error state on every run today. The verdict
  script reports it and does not fail the job while it stays
  unbound. A REFUTED verdict for it would fail the job under
  the first rule. When its target lands, it leaves the
  EXPECTED_UNBOUND list in tools/semantic_ci_verdict.py and
  coverage.json is updated in the same change.
- No readable check JSON at all: red, as an error. The run
  broke before or during the check (install, doctor, or the
  check itself), which says nothing about any meaning.

The check output (doctor, check, and report JSON) is uploaded
as a build artifact on every run, pass or fail.

## The badge

Added to README.md, on the line under the existing lean badge,
in the same style:

[![semantic-checks](https://github.com/richardsondx/lean-canadian-law/actions/workflows/semantic-checks.yml/badge.svg)](https://github.com/richardsondx/lean-canadian-law/actions/workflows/semantic-checks.yml)

The badge shows "no status" until the workflow's first run on
GitHub. That first run happens only after this branch is pushed
and merged, or on a pull request opened from it. The badge is
not live before then, and this note does not claim it is.

## Checked locally

- The workflow file parses as YAML. Its triggers, path filters,
  permissions (contents: read), and concurrency block were read
  back from the parsed file.
- The inputs passed to the action (semantica-ref, project-dir,
  bindings-path) were checked programmatically against the real
  action.yml in the Semantica checkout: all three are inputs the
  action declares, with the values the repo layout needs.
- tools/semantic_ci_verdict.py was run against five fabricated
  check payloads shaped like the CLI's JSON: both bound bindings
  verified with the unbound one in an error state (pass, exit
  0); a bound binding REFUTED (fail, reported as REFUTED); a
  bound binding in an operational error state (fail, reported
  as an error, with no refutation wording); the unbound binding
  REFUTED (fail, reported as REFUTED); and no check JSON at all
  (fail, reported as an error). All five behaved as the policy
  above states.
- `lake build CaLawSemantics` passes on this branch (12 jobs).
  The branch changes no Lean files, so the build ran from the
  cache the OAS rebind run left; it proves the tree still
  builds, and says nothing about cold build time.

## What only a real GitHub run can prove

- That GitHub resolves the cross-repository action reference at
  the pinned commit and runs the composite action as written.
- That pip installs Semantica from git at the pinned commit on
  a clean runner.
- The end-to-end check on a GitHub runner, including the
  checker's own first step, a full default-target `lake build`.
  This machine cannot finish that build (four modules each need
  about 5,500 MB compiled alone, against about 6 GB of memory
  shared with everything else on the VM), so no local run of
  the action was possible. The first true run is the first CI
  run.
- Cold build time on the runner, and whether the 60 minute job
  timeout is the right size.
- The badge rendering, which follows from the first run.
