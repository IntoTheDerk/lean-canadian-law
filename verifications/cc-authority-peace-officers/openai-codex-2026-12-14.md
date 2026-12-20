# cc-authority-peace-officers: cross-family judge run, 2026-12-14

- **Block:** `cc-authority-peace-officers` — Authority of peace officers and persons administering the law (Criminal Code (C-46))
- **Reviewer of record:** independent lawyer-agent run, OpenAI Codex (gpt-6-luna runner)
- **Layer:** `cross-family-judge` (Layer 4)
- **Drafter family:** Anthropic Claude (`claude-opus-5-5`), recorded in the block notes and prior registry entry on `upstream/main`; this run is cross-family.
- **Date:** 2026-12-14
- **Source version:** Criminal Code C-46 as consolidated 2026-07-22, English and French XML, `lims:pit-date` 2026-07-18, `lims:current-date` 2026-07-21, `laws-lois-xml` snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`
- **Statement hash:** `stmt-619e39ee` (verified in `docs/rules-blocks.json` on main)
- **Scope:** all 47 rules and all 8 fields (376 field verdicts), with an English/French pass for each rule. Three blind, bounded sittings covered 16, 16, and 15 rules. Three additional isolated current-runner readings independently covered those same bounded ranges; gpt-6.2-sol was unavailable.

## Result

| Class | Fields |
|---|---:|
| ok | 339 |
| wrong | 1 |
| missing | 25 |
| contestable | 11 |

Findings by field and class:

- `kind`: contestable 1 (`CC-26`)
- `actor`: contestable 2 (`CC-25.1-11`, `CC-28-2-b`)
- `statement`: missing 3 (`CC-25.1-9`, `CC-25.3-1`, `CC-25.4-2`); contestable 2 (`CC-25.1-6`, `CC-27.1-1`)
- `conditions`: missing 7 (`CC-25.1-3`, `CC-25.1-8`, `CC-25.1-9`, `CC-25.2-REPORT`, `CC-25.4-1`, `CC-27.1-1`, `CC-28-2-b`); contestable 1 (`CC-25.1-6`)
- `overrides`: wrong 1 (`CC-25.1-3.2`); missing 2 (`CC-25.1-9`, `CC-27.1-2`); contestable 4 (`CC-25.1-3.1`, `CC-28-1`, `CC-28-2-a`, `CC-33-3`)
- `defLinks`: missing 13; contestable 1 (`CC-25.1-6-NOTIFY`)
- `amounts`, `formula`: no findings

Every `wrong` and `contestable` verdict has an exact English or French statutory phrase in the raw JSON. The main findings include omitted proportionality factors and branch scope, external definition gaps, a missing application-gate edge, and inaccurate actor/qualifier wording.

## Disagreements with the prior cross-family run

Prior run: Google Gemini 4 Neon, 2026-12-13. The raw JSON lists all 12 field-verdict differences and 7 bilingual-status differences, with disposition for each. Field differences:

- `CC-25.1-3.1` overrides: prior `ok`; this run `contestable` because the prohibition can be represented as a limitation on the designation power or an exception edge.
- `CC-25.1-3` conditions: prior `ok`; this run `missing`; subsection (3.1)'s civilian-oversight prerequisite is mentioned in the statement but not represented in conditions.
- `CC-25.1-3.2` overrides: prior `ok`; this run `wrong`; conclusive evidence is not an express deeming.
- `CC-25.1-6` statement and conditions: prior `ok`; this run `contestable`; EN and FR differ on whether the emergency infeasibility test is subjective and on the threshold.
- `CC-25.1-9` statement: prior `contestable`; this run `missing`; the comparator and mandatory considerations are omitted.
- `CC-25.1-9` overrides: prior `ok`; this run `missing`; subsection (10)'s direction justification is not linked.
- `CC-25.3-1` statement: prior `contestable`; this run `missing`; paragraph (e)'s branch scope is omitted.
- `CC-25.4-2` statement: prior `wrong`; this run `missing`; the direction-and-control qualifier for covert actors is omitted.
- `CC-27.1-1` statement: prior `ok`; this run `contestable`; the wording may obscure the French distinction between bodily injury and aircraft/property damage.
- `CC-28-2-b` actor: prior `wrong`; this run `contestable`; the belief qualifier is preserved in conditions, but the actor wording may state the arrest as fact.
- `CC-28-1` and `CC-28-2-a` overrides: prior `ok`; this run `contestable`; “to the same extent as if” may describe protection extent rather than expressly deem identity.
- `CC-33-3` overrides: prior `ok`; this run `contestable`; “other” in the target may narrow the statutory “any powers”.

The seven bilingual-status differences cover ss. 25.1(3.2), 25.1(9), 25.1(13), 25.3(1), 27.1(2), 30, and 33(3); see `priorRunComparison.bilingualStatusDisagreements` in the raw record. The unresolved readings are in rule-specific escalation blocks.

## Gaps, escalations, and limits

The packet includes the block’s seven structural golden assertions and two worked fact-pattern assertions, mapped to every touched rule with expected `true` results. Rule-specific definition gaps, case-law standards, and external ss. 494–495 are recorded in the raw verdicts. Fourteen questions remain escalated, including the designation oversight edge, emergency standard, annual-report scope, property-notice trigger, aircraft flight status, force limits, and the French preservation of “duties.” Three isolated fallback readers examined bounded batches of 16, 16 and 15 rules without access to this run’s verdict reasoning. They confirmed most calls and prompted added attention to the missing condition deadlines in ss. 25.2 and 25.4(1), a contestable actor scope in s. 25.1(11), and the missing civilian-oversight prerequisite in s. 25.1(3). Other disagreements and their dispositions are recorded in the raw verdicts, including s. 25.1(8), s. 27.1, s. 28 and s. 33(3).

No CBCA or Securities Act intersection was identified in this Criminal Code block.

## Mechanical layers

- Block checker: **PASS** — 47 rules, 17 override edges (8 encoded, 9 unencoded), 38 definition links, 0 typed formulas; quote, override-word, section, defLink, amount, formula and golden-value checks passed.
- Targeted Lean check: **PASS** — `"$LEANLAWBAR_LAKE_SHIM" env lean CaLaw/Rules/AuthorityPeaceOfficers.lean` exited clean.
- Golden check: **PASS** — `python3 tools/check_golden.py --committed-only`; 0 faults moved to the table class; the block has 7 structural and 2 worked fact-pattern assertions embedded in the slice.
- Counts check: **PASS** — `python3 tools/check_counts.py`.
- Accounting: **1 documented false positive** — `tools/accounting.py` on the block rules and official English XML flagged “subject to” in CC-25.1-7. The registry notes adjudicate this as a designation condition, not an override.
- Comparators and boundary: not applicable; the block has no typed formulas.
- Full `lake build CaLaw`: **PASS** — the single full build completed successfully (127 jobs) through the LeanLawBar Lake shim.

## Not checked

- French version: checked against English for all 47 rules
- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date (2026-07-18)

## Raw verdicts

[openai-codex-2026-12-14.json](openai-codex-2026-12-14.json)
