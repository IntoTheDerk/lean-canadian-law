#!/usr/bin/env python3
"""Decide the semantic-checks CI job result from the Semantica
check output.

The reusable Semantica action runs `semantica check --changed`,
which exits nonzero when any binding is REFUTED (its exit 1) or
when any binding lands in an error state such as INSUFFICIENT or
UNSUPPORTED (its exit 2). One exit code for two different events
is not a job policy, so the workflow runs the action with
continue-on-error and this script reads the JSON the check wrote
(semantica-check.json, tee'd into the workspace by the action)
and applies the policy:

  - REFUTED, for any binding: fail. A meaning proof broke; the
    code and the recorded interpretation disagree.
  - A binding that semantic/coverage.json counts as bound and
    verified at declared scope returns anything other than
    VERIFIED: fail as an ERROR. The check could not be carried
    out. An error is never a refutation, and this script never
    reports one as REFUTED.
  - The bindings named in EXPECTED_UNBOUND are recorded in
    semantic/coverage.json as unbound: their target declarations
    do not exist in the repository yet, so a non-verified state
    is the expected result today. It is reported in the summary
    and does not fail the job. A REFUTED verdict for one of them
    still fails the job, under the first rule.
  - No readable check JSON at all: fail as an ERROR. The run
    broke before or during the check (install, doctor, or the
    check itself), which says nothing about any meaning.

Exit code 0 means every bound binding verified and nothing was
refuted.
"""

import json
import os
import sys

CHECK_JSON = "semantica-check.json"

# Bindings recorded as unbound in semantic/coverage.json (the
# cc-homicide-causation block: no s. 222 rule exists in the
# Criminal Code rules slice yet). Keep this list in step with
# that file: a binding leaves this list when its target
# declaration lands and the binding verifies.
EXPECTED_UNBOUND = {
    "calaw-cc-222-1-homicide",
}


def main() -> int:
    lines = []

    def emit(text=""):
        lines.append(text)
        print(text)

    def finish(code):
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a", encoding="utf-8") as fh:
                fh.write("\n".join(lines) + "\n")
        return code

    emit("## Semantic checks")
    emit("")

    try:
        with open(CHECK_JSON, encoding="utf-8") as fh:
            payload = json.load(fh)
        outcomes = payload["bindings"]
    except Exception as exc:  # missing file, bad JSON, wrong shape
        emit(f"ERROR: no readable check output at {CHECK_JSON} ({exc}).")
        emit("The run broke before or during the check. This is an")
        emit("operational error, not a refutation of any binding.")
        return finish(1)

    if not outcomes:
        emit("ERROR: the check reported no bindings at all.")
        emit("semantic/bindings.json should have produced outcomes;")
        emit("treat this as an operational error, not a refutation.")
        return finish(1)

    refuted = []
    errors = []
    for outcome in outcomes:
        semantic_id = outcome.get("semantic_id")
        state = outcome.get("state")
        emit(f"- {semantic_id}: {state} ({outcome.get('action')})")
        if state == "REFUTED":
            refuted.append(semantic_id)
        elif semantic_id in EXPECTED_UNBOUND:
            if state == "VERIFIED":
                emit("  Note: this binding is recorded as unbound in")
                emit("  semantic/coverage.json but now verifies.")
                emit("  Update semantic/coverage.json and this script's")
                emit("  EXPECTED_UNBOUND list.")
            else:
                emit(f"  Expected while unbound: state {state} does not")
                emit("  fail this job. See semantic/coverage.json.")
        elif state != "VERIFIED":
            errors.append((semantic_id, state))
        if state != "VERIFIED":
            for reason in outcome.get("reasons") or []:
                emit(f"  - {str(reason)[:500]}")

    emit("")
    if refuted:
        emit(f"FAIL: REFUTED: {', '.join(refuted)}.")
        emit("A meaning proof broke: the code and the recorded")
        emit("interpretation disagree. The reasons above name the case.")
        return finish(1)
    if errors:
        detail = ", ".join(f"{sid} ({state})" for sid, state in errors)
        emit(f"FAIL (error, not a refutation): {detail}.")
        emit("These bindings are recorded as bound and verified in")
        emit("semantic/coverage.json, and the check could not carry")
        emit("that verdict out this run. The reasons above say why.")
        return finish(1)
    emit("PASS: every bound binding verified; nothing was refuted.")
    return finish(0)


if __name__ == "__main__":
    sys.exit(main())
