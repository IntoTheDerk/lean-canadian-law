# Cross-family verification: eta-admin-penalty-special-regimes

- **Reviewer of record:** independent cross-family lawyer agent, OpenAI Codex
- **Date:** 2026-12-16
- **Layer:** cross-family-judge (the main registry records the drafter family as Anthropic Claude)
- **Claim:** issue #1250; statement hash `stmt-d394c393` (verify in `docs/rules-blocks.json`)
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; Excise Tax Act E-15, EN and FR `lims:pit-date` / `lims:current-date` 2026-10-29. SHA-256 hashes and paths are in the raw record and packet.
- **Applicable interval:** provisions reviewed as in force through 2026-10-29; section in-force starts are 285.01 (2014-01-01), 285.02 (2021-06-29), 285.03 (2022-12-15), and 285.1 (2003-01-01). The source says application provisions are omitted from consolidated text; no earlier historical fact pattern was supplied.
- **Scope:** all 54 rules; all eight fields per rule (432 fields); English and French. The full section text, rule record, definition links, edge neighborhood, and source hashes are in [the packet](packets-openai-codex-2026-12-16.json).

## Findings

Five fields are wrong: `ETA-285.01-6.kind` (prohibition misclassified as definition) and four `overrides` fields, covering six deeming edges: `ETA-285.1-8-a`, `ETA-285.1-10` (two edges), `ETA-285.1-12-a` (two edges), and `ETA-285.1-13`. For the latter edges, the recorded targets are provisions, while the statute deems statements, assessments, notices, or legal status; rule-shape requires deeming edges to target the subject matter. Exact bilingual anchors are in the raw verdicts.

No wrong findings on actor, statement, conditions, amounts, formula, or defLinks. All five typed formulas were reviewed against their statutory measures. No escalation remained unresolved.

Mechanical checks: committed golden check passed; counts check passed; accounting produced four registry-documented cross-section term false positives; comparators produced five registry-documented phrase/cap false positives; the generated boundary suite passed; `lake build CaLaw` completed successfully (158 jobs).

## Prior-run differences

- `ETA-285.01-6.kind`: this run says wrong; same-family round 1 called it defensible.
- `ETA-285.1-8-a.overrides`: this run says wrong; same-family round 3 called it defensible.
- `ETA-285.1-10.overrides`: this run says wrong; same-family round 1 called it defensible.

Earlier rounds' wrong findings were already applied. The present review read the full English and French provisions and covered French, which earlier records listed as unchecked only where applicable.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

## Artifacts

- Raw verdicts: [openai-codex-2026-12-16.json](openai-codex-2026-12-16.json)
- Source packet: [packets-openai-codex-2026-12-16.json](packets-openai-codex-2026-12-16.json)
