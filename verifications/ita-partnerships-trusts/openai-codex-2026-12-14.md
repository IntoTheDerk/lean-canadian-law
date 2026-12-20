# Cross-family judge: `ita-partnerships-trusts`

- **Block:** `ita-partnerships-trusts` (Income Tax Act, `I-3.3`, ss. 96–108; extending the pilot’s s. 104(2))
- **Layer:** `cross-family-judge`
- **Reviewer of record:** independent cross-family lawyer agent, OpenAI Codex (GPT-6)
- **Date:** 2026-12-14
- **Drafter:** Google Gemini (Antigravity), recorded in the block’s `docs/rules-blocks.json` entry on main. This run is from a different model family.
- **Claim issue / statement hash:** source claim #93; `stmt-06a3479a` (verify in `docs/rules-blocks.json`)
- **Source version:** Income Tax Act (I-3.3), pit-date 2026-06-18, current-date 2026-10-29, Justice Canada laws-lois-xml snapshot `855cdfc` (2026-11-16), English and French.
- **Scope:** all 196 rules and 1,568 fields; every provision was checked against the official EN and FR XML in bounded sittings.
- **Packet:** [openai-codex-2026-12-14-packet.json](openai-codex-2026-12-14-packet.json)
- **Raw verdicts:** [openai-codex-2026-12-14.json](openai-codex-2026-12-14.json)

## Findings

The review records 47 non-`ok` field verdicts across 32 rules: 7 `wrong`, 15 `missing`, and 25 `contestable`. The raw file gives each field’s reason, statutory anchor, bilingual result, gap calls, and escalations.

| Field | Wrong | Missing | Contestable | Main rule IDs |
|---|---:|---:|---:|---|
| `kind` | 0 | 0 | 0 | — |
| `actor` | 1 | 0 | 0 | ITA-96-3 |
| `statement` | 3 | 0 | 13 | ITA-96-1, ITA-96-1.1, ITA-96-1.7, ITA-96-2.2, ITA-96-2.4, ITA-96-3, ITA-96-6-A/B, ITA-98-3-C, ITA-100-2, ITA-103-1.1, ITA-104-4-A, ITA-104-7.02, ITA-104-27, ITA-106-1, ITA-107-4.1 |
| `conditions` | 1 | 10 | 5 | ITA-96-1.1, ITA-96-2.4, ITA-96-3, ITA-96-6-A/B, ITA-98.1-1, ITA-100-1.2, ITA-104-1.1, ITA-104-4-A, ITA-104-18, ITA-104-27, ITA-106-2, ITA-107-2.2, ITA-107-3.1, ITA-107-4.1, ITA-107.3-QET-1 |
| `amounts` | 0 | 0 | 0 | — |
| `formula` | 0 | 0 | 4 | ITA-96-8, ITA-98-3-C, ITA-100-2, ITA-106-1 |
| `overrides` | 2 | 5 | 3 | ITA-96-1.5, ITA-96-3, ITA-96-9, ITA-98.1-1, ITA-104-13, ITA-104-13.3, ITA-107.3-QET-1, ITA-107.3-QET-4, ITA-107.4-QD-3-ATTR, ITA-108-6 |
| `defLinks` | 0 | 0 | 0 | — |

Issues include the s. 96(1) omission of the source/place alternative; missing gate or deeming edges in ss. 96, 104, and 107; omitted structured prerequisites in ss. 104 and 106–107; an overly broad discretionary-trust condition in s. 100(1.2); and unresolved bilingual scope questions in ss. 96, 98, 100, 103, 104, and 106. The quoted bases and field-level treatment are in the raw verdict file.

There are 12 gap calls and 14 escalations. The escalations chiefly concern differences between EN and FR on the scope of a successor-partnership membership test, the LLP liability exception, residual-interest and lower-tier partnership amounts, trust-related estate and beneficiary concepts, and whether “cost” means a price paid. The packet contains no case-law or administrative-guidance extracts, so those sources were not used to resolve the questions.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: passed, 0 faults.
- `python3 tools/check_counts.py`: passed.
- `tools/accounting.py`: 251 flags (227 D1, 18 T1, 1 T4, 5 N1). These fall within the false-positive classes already documented in the block’s registry notes; the N1 flags are fraction-matcher limitations, and the block has no accounting variables file.
- `tools/comparators.py` EN+FR: 5 C1 flags, the documented nil/zero and French cap/floor phrasing false positives.
- `tools/boundary.py`: generated 106 theorems over 50 formula rules. Four cap-discrimination gaps for ITA-96-6-A/B are disclosed in the attached report; existing golden/property theorems cover the cap points.
- **Lean status:** after the shared throttled slot became available, the single shim-submitted full `lake build CaLaw` and targeted Lean check completed without compiler diagnostics.

## Prior-run comparison

The prior run’s registry artifact is `2026-12-12-fable-5-2-cross-family-audit.md`; the repository does not contain its raw per-rule verdict JSON, so a complete field-by-field comparison is unavailable. The current record flags disagreements with prior recorded conclusions where the summary is specific: ITA-108-6’s internal `subjectTo` target, remaining s. 96(1.1)/85(3) carve-out edges in ITA-98.1-1, the continued bilingual contestability of ITA-98-3-C, ITA-103-1.1, ITA-104-7.02 and ITA-106-1, the s. 104(27) timing fields, and the s. 138.1(6) edge in ITA-107.4-QD-3-ATTR. The raw JSON records these comparisons and their limits.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The French version was checked for every rule. The s. 96(2.5) public-offering exceptions touch securities-law concepts; this review did not examine provincial Securities Acts or their prescribed rules. No direct CBCA rule appears in this block’s scope.
