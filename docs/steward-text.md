# Steward Text reviews

The central repository scans the registered regional repositories and its own open PRs every 15 minutes. Run **Steward Text review** manually on main to start a scan sooner. Use the existing regional claim line for a contribution, or start the PR title with `Text:` for a source index check. Keep the diff to one file. Only the trusted default branch supplies the verifier and policy. The job reads candidate bytes through GitHub and never executes a contribution.

Steward uses a pinned Handover process verifier. It runs on GitHub Actions with no model, Codex login, AI credits or model API key. An audit PASS is evidence for this repository's narrow Text policy. It does not create a GitHub review, satisfy required branch reviews, merge a PR, certify legal interpretations or authorize deployment.

## Evidence

* The NBC verifier downloads the two pinned first-printing PDFs and checks their hashes before extraction. It checks every registered article start, table and continuation in English and French. The scope is 3.2.3 and 9.10.14–15. A fingerprint freezes the non-locator text of the two reviewed reports. Changes to the commentary or scope require a new independent assessment. Never update this fingerprint just to pass a PR.
* Federal, provincial and municipal source checks compare one file to an independently protected baseline in `docs/steward-text.json`. These integrity checks alone confer no claim credit. Federal indexing and its normal regeneration process remain separate. New editions, new prose, missing references or multiple changed files require independent review. No generic legal judgment is inferred from the presence of an index.
* To support an additional deterministic Text report, register its full destination repository and path in a separate trusted policy change. Specify the independently reproduced reference repository, immutable revision, path and SHA-256. Never use the submission as its own reference. Until that evidence exists, keep the existing human approval path. A new source format needs its own verification rules.

## Merge policy

A successful review emits a 30-day Actions artifact tied to the exact repository, PR, account, claim, head, file, content and verifier policy. Check the review job for the verdict and artifact. A successful scan with no receipt grants nothing. The regional workflow verifies the issuing workflow, event, branch, conclusion and timestamp. It rechecks the claim, prerequisites and merged bytes before recording a single Text receipt. A changed head needs another review. Wait for the receipt before merging. Blocking or dismissed reviews require independent human resolution.

The only retrospective exception is the exact head and merge of central PR 1739. It still needs the full source replay. Remove this exception after the Text receipt lands. PR 1738 follows the ordinary pre-merge path. Both NBC tasks advance to independent Rules review. The original drafts stay reserved or complete. Existing claims, later layers and dependent municipal tasks keep their normal gates.

To disable automated acceptance, remove the Steward fallback in `regional_merges.py` and disable the scan. Disabling the scan alone leaves previously issued artifacts valid until expiry. Preserve the ledger.

## Read-only local replay

Use Python 3.11+, authenticated read-only GitHub CLI access, Git, curl and Poppler. Place trusted Git clones of `richardsondx/steward` and `richardsondx/handover` under a common directory with their repository names. Both pinned commits in the workflow must be available. Optionally set `STEWARD_PDFS` to a directory containing `en.pdf` and `fr.pdf`. Without it the replay downloads the official files.

```sh
python3 -m unittest discover -s tests -p 'test_steward*.py'
STEWARD_REPLAY_DIR=/path/to/bridges python3 -m unittest discover -s tests -p test_steward_nbc_replay.py
```

The optional integration replay targets the launch snapshot with Part 3 open and Part 9 already merged. It uses actual GitHub data, simulates the Actions transport and Part 3 merge in memory, and checks the registry and public feed. After the live state advances, use the offline policy fixtures instead.

## Registered NBC scope for Rules

For [claim #1678](https://github.com/richardsondx/lean-canadian-law/issues/1678), the Text and ensuing Rules review cover NBC 2020 first printing, Division B, Subsection 3.2.3, Articles 1 through 22 only. The remainder of Section 3.2 and Part 3 needs separate evidence. For [claim #1677](https://github.com/richardsondx/lean-canadian-law/issues/1677), review only Subsections 9.10.14 and 9.10.15, Articles 1 through 5 in each. Neither receipt covers provincial amendments or certifies a draft implementation.
