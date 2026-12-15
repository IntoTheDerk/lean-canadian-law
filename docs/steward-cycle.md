# Steward verified queue

The queue inspects the open PRs against main hourly at minute 17, oldest PR numbers first.
Run **Steward verified queue** manually on main with a PR number for a single check.
Read the job summary and download the seven-day queue artifact. Each row shows the first
decision needed. A historical finding heading is a routing hint only.

## Review and promotion

The [finding protocol](finding-protocol.md) still applies. Keep draft fixes separate
from determinations. The automatic path covers a single generated rule block with its
generator, JSON and Lean module, optionally the registry and pattern catalogue.
Include a single unambiguous finding link such as `Fixes #51` and a catalogue
entry that mentions `Finding #51`. Other changes go to maintainer review.

The independent reproducer posts the sample, counts, source and worked examples
on the finding. Include the recorded family and a line reading `Verdict: Confirmed`.
A separate reader and a cross-family judge each record their review in PR conversation
comments with the full head SHA. Include `Second reading: PASS` and `Judgment: APPROVED`
on separate lines in their respective comments. The judgment must name its family.
The PR author cannot supply these evidence comments.

The repository owner checks the full evidence, including independence, disputed
findings, scope, pattern and current CI, then posts a new PR conversation comment.
Use the three numeric issue-comment IDs from the permalinks and replace both SHAs.
The owner certifies these reviews for this exact revision and base.

```text
/steward verified {"head":"FULL_PR_SHA","base":"FULL_MAIN_SHA","finding":51,"reporter":"Google","reproducer":"OpenAI","fixer":"Google","judge":"OpenAI","determination":1001,"second_reading":1002,"judgment":1003,"verdict":"approved"}
```

Recognized families are OpenAI, Google, Anthropic, xAI and human. A new owner
comment beginning with `/steward hold` supersedes the sign-off. Editing the sign-off,
editing evidence after approval or moving either commit requires a fresh sign-off.
Owner-authored changes need separate manual review. The script verifies references
and recorded decisions. It cannot establish a reviewer's actual model or assess
the quality of legal reasoning.

On an enabled run a verified draft becomes ready. A later pass repeats the checks
and requests a normal merge pinned to the head SHA. Required jobs include build,
generated-files, publish, design-rules and semantic-checks for rule modules. Each
must be a successful PR workflow on the reviewed SHA. Pending, skipped, cancelled,
missing or failed checks, change requests and blocked states stop the transition.
At most one merge occurs per pass. Recheck other PRs on the new base.

## Conflicts

The resolver simulates a three-way merge using Git objects. It never runs a PR's
generators or checks out the PR in the write job. It can combine independent registry
records, append-only imports and a single appended pattern with one finding ID.
Use stable headings such as `### F-51. Boundary mismatch` for new findings.
Existing headings retain their numbers. Source conflicts, overlapping registry edits,
duplicate pattern IDs and ambiguous changes require review. Regenerate files and
rerun CI on the resulting PR before approval.

On same-repository `fix/` branches the enabled workflow can push a normal merge
commit for a safe repair. A fork receives a proposed Git bundle in the artifact.
For example, after fetching main and PR 386 at the recorded revisions, inspect
the bundle in a clean repository with those commits available.

```sh
git bundle verify 386.bundle
git fetch ./386.bundle refs/steward/repair-386
git show --pretty=fuller --stat -m FETCH_HEAD
git diff FETCH_HEAD^2 FETCH_HEAD
```

Confirm parent one is still the contributor head and parent two is main. Only
a maintainer with permission to edit that branch should push the reviewed commit
to that fork. Never force push. Any repair invalidates previous verification.

## Deployment

After merge, scheduled runs are read-only by default. To enable writes use
a dedicated, non-admin, repository-scoped automation account with no bypass
rights. Store its token as `STEWARD_TOKEN` with contents and pull requests write,
and issues, Actions, statuses and checks read access. Keep credentials out of PR
workflows. Run a targeted dispatch with Apply enabled before setting repository
variable `STEWARD_APPLY` to `true` for scheduled writes. Clear that variable and
cancel any active run to pause. Missing write credentials fail an apply request.

For a local preview in a trusted checkout with GitHub CLI authenticated, run
`python3 -I tools/steward_cycle.py --pr 386`. Omit the number and flag for the
whole queue. The command refreshes local Git refs and replaces generated bundles
in steward-output. Run tests with
`python3 -m unittest discover -s tests -p test_steward_cycle.py`.
