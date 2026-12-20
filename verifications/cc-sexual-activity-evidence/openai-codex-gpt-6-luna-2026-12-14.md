# Verification: cc-sexual-activity-evidence

- **Layer:** cross-family-judge
- **Reviewer of record:** independent lawyer agent; OpenAI Codex, GPT-6 Luna
- **Date:** 2026-12-14
- **Drafter family recorded on main:** google/gemini-4-neon (registry notes for `cc-sexual-activity-evidence`)
- **Statement hash:** `stmt-51087ba1`
- **Source version:** Criminal Code (C-46) consolidated 2026-07-22; Justice Canada `laws-lois-xml` snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; `lims:pit-date 2026-07-18`; `lims:current-date 2026-07-21`; English and French

## Scope

All 47 rules and all eight fields (376 field verdicts), with an EN/FR comparison. Each rule was checked against its complete official provision text; the packet also includes definition links and named gaps, override neighborhoods, available kernel rule assertions, and the error-pattern library. No case extracts are included in the project packet.

## Findings

- **370 ok, 5 wrong, 1 contestable; 0 missing.**
- **Defect classes:** statement repetition (1), merged distinct norms (1; error pattern 39), omitted disclosure scope limit (2), mixed-kind scope (1 contestable), omitted spouse/offence conditions (1).
- **Statement, wrong (2):** `CC-276-2` repeats “is relevant to an issue” in the statement; `CC-276.02-2` combines non-compellability with a separate permission to appear and make submissions.
- **Conditions, wrong (3):** `CC-276.03-1.1` and `CC-276.07-1.1` omit the separate limit on revealing particulars that could identify another person; `CC-278` omits its offence and spouse limits.
- **Kind, contestable (1):** `CC-276.02-2` encodes both an exemption and a permission in one rule.
- **DefLinks, ok after adjudication (2):** `CC-276.1-5` and `CC-276.1-6` link to s. 276 definitions through the express reference in s. 276.1(5) to admissibility “under subsection 276(2).” The definitions retain their s. 276 scope.
- **Conditions, wrong (1):** `CC-278` leaves `conditions` empty despite the express limit to offences under ss. 271–273 “in respect of his or her spouse.”

The block’s off-slice definition closure includes Criminal Code s. 2 terms complainant, prosecutor, justice, provincial court judge and counsel, plus the other named gaps recorded in the packet. These are gap calls, not in-block links to definitions that the block does not encode. The packet also carries the cited s. 675, 676 and 787 text. The packet provides the source context; no broader appeal or penalty rules were judged.

## Prior-run comparison

The registry entry on main has no raw verification artifact in its `verifications` array. Its notes report a same-family bilingual second reading (369 ok, 0 wrong, 0 missing, 7 contestable) but do not identify the seven fields. Field-level disagreements therefore cannot be itemized. The aggregate classification differs: this run finds five wrong and one contestable field. The bilingual notes in the registry are retained as context, not treated as prior field verdicts. This run’s bilingual pass recorded 38 versions-agree findings, nine shared-meaning divergences, and no unresolved bilingual escalation.

## Adjudication

An isolated second reading on the current runner model adjudicated all four escalated fields because GPT-6.2-Sol was unavailable. It confirmed both definition links through s. 276.1(5)'s express reference to s. 276(2), retained `CC-276.02-2` kind as contestable because “is not a compellable witness” and “may appear and make submissions” are distinct norms, and found `CC-278` conditions wrong because the spouse and offence limits belong in `conditions`. One kind question remains contestable; the other three escalations are resolved.

## Not checked

- French version: full independent French-only encoding audit (the bilingual comparison was completed)
- Case law beyond the named gaps in the packet
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

## Mechanical layers

- Block checker on an isolated copy: **47 rules (6 definitions), 9 override edges (6 resolved inside the block, 3 marked unencoded), 8 defLinks, 9 combination theorems; all quote, override-word, section, and defLink checks pass.**
- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- `rg` scan for `sorry` and `native_decide` under `CaLaw/Rules` and `CaLaw`: no matches.
- No block accounting-vars file; no typed formulas; comparator and boundary checks are not applicable.
- Full `lake build CaLaw`: passed (130 jobs).

## Artifact

Raw rule verdicts: [`openai-codex-gpt-6-luna-2026-12-14.json`](openai-codex-gpt-6-luna-2026-12-14.json). Per-rule packet: [`openai-codex-gpt-6-luna-2026-12-14-packet.json`](openai-codex-gpt-6-luna-2026-12-14-packet.json).

No CBCA or provincial Securities Act intersection was identified in this Criminal Code block.
