# Independent verification: `clc-termination`

- **Agent role:** independent lawyer agent, verification run
- **Model family and version:** OpenAI Codex, GPT-6 Luna runner
- **Date:** 2026-12-15
- **Layer:** second-reading. The block entry on `main` has no drafter model family recorded, which requires this layer.
- **Source:** Canada Labour Code (L-2), Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; EN and FR consolidations dated 2026-10-30 (lims point-in-time date 2026-10-20; current-date 2026-10-29).
- **Statement hash:** `stmt-302b8f43` (as recorded in `docs/rules-blocks.json`).
- **Scope:** all four rules and all eight fields per rule (32 verdicts), with full English/French section 230 text checked.

The English source SHA-256 is `91159c8df7dadc1815582a3349893dbc4c01a5c56aaf665c67a331d6379ad73e`; the French source SHA-256 is `c46ef8c6be95a93f27050b9efca6ca62a8a55ccc92a18ce4264ec048ac8418e4`. The XML lists commencement dates of 2024-02-01 for subsections 230(1), (1.1), (2.2), and 2003-01-01 for subsection (3). This packet has no event date or facts to determine an individual termination's governing period; commencement instruments and savings were not independently checked.

## Findings

No wrong, missing, or contestable fields. Each rule's statement matches its encoded scope. In particular, `CLC-230-2.2` evaluates outer deadline compliance only; the pilot documentation expressly excludes the separate “as soon as possible” inquiry. The raw JSON records the quoted phrase accounting for each provision and each field.

Four gap calls are recorded: continuous-employment and coverage definitions beyond the closure; the statement's content and “as soon as possible” duties; the regulations that may except layoff deeming; and Division applicability to the target employment relationship. These prevent extending the semantic result to a particular employee or event without the missing evidence.

## Mechanical checks

- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- Accounting: no `clc-termination` accounting vars file exists; not applicable.
- Comparators and boundary suite: no typed formulas in the block; not applicable.
- `"$LEANLAWBAR_LAKE_SHIM" build CaLaw`: passed (151 jobs; existing linter warnings only).
- No earlier verification run is recorded on `main` for this block, so there are no prior disagreements.

French text was checked. Case law, guidance divergence, provisions outside the closure, and versions after the pinned date were not checked. No direct intersection with the priority ITA, ETA, BIA, Criminal Code, securities, or corporate-statute areas was identified.
