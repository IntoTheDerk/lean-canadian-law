# Verification: `eta-imported-taxable-supplies`

- **Reviewer:** Independent lawyer agent, OpenAI Codex (`gpt-6-luna`)
- **Date:** 2026-12-14
- **Layer:** Cross-family judge. `main` records the drafter as Anthropic Claude / Muse Spark in the block notes and prior verification record; this reviewer is a different model family.
- **Claim:** #883
- **Statement hash:** `stmt-4f0fd5bf`
- **Source version:** Excise Tax Act (E-15), Justice Canada `laws-lois-xml` snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; EN and FR `E-15.xml`; `lims:pit-date` and `lims:current-date` 2026-10-29.
- **Scope:** 57/57 rules and all 8 fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks), with an EN/FR comparison for each provision. Three bounded independent sittings covered 19 rules each. Source authority was the rules data, official EN/FR text, `docs/rule-shape.md`, `docs/error-patterns.md`, linked definitions and override neighbourhoods, and golden cases.

## Mechanical checks

- Golden: **PASS** — `python3 tools/check_golden.py --committed-only`.
- Counts: **PASS** — `python3 tools/check_counts.py`.
- Accounting: 8 flags, all matching the residual, adjudicated cases explicitly documented in the block notes; no unexplained flag. These are the documented `deemed`/branch-test phrase matching cases for ITS-217-ITS, ITS-217-PD, ITS-217.1-4, ITS-220-4 and ITS-220-5.
- Comparators: **PASS** — 6 formula rules, 0 unaccounted items in EN/FR.
- Boundary generation: 12 theorems over the 6 formula rules. The formulas have no literal thresholds or comparator nodes, so the generated cases are all-zero/all-rich environments. Lean evaluation was **not run**: LeanLawBar’s single shared Lake slot was occupied by a build in another worktree for the duration of this run. No concurrent Lake command was launched.

## Findings

The raw verdict file contains all 456 field verdicts. Counts by field and verdict:

| Field | Wrong | Missing | Contestable |
|---|---:|---:|---:|
| kind | 5 | 0 | 2 |
| actor | 1 | 0 | 0 |
| statement | 7 | 2 | 19 |
| conditions | 2 | 15 | 0 |
| amounts | 0 | 0 | 3 |
| formula | 3 | 0 | 1 |
| overrides | 0 | 6 | 1 |
| defLinks | 5 | 27 | 0 |
| **Total** | **23** | **50** | **26** |

Principal defect classes are omitted statutory scope, triggers, carve-outs and timing in statements/conditions (statement 28; conditions 17); missing or surplus definition links (32); rule-kind misclassification (7); missing or incomplete deeming/exception edges (7); typed formula semantics or uncovered branches (4); amounts metadata (3); and actor scope (1). Relevant existing error-pattern classes include patterns 17–19, 31–32, 42 and 45.

Material examples with direct statutory anchors are recorded in the JSON: §§217 and 217.1 scope/condition limits; §217.1(7)’s fourth deeming and §217.1(8)’s reading substitutions; the election and subsequent-election validity conditions in §217.2; §218.1 offshore-area exceptions and tax bases; and the distinct taxing/deeming rules and definition closure in §220. The formulas for ITS-217-EC and ITS-217-QC encode `excess(A,B)` although the Act states “A – B”; the excess operator adds a zero floor.

## Bilingual pass, gaps and escalations

EN and FR were read for each rule. The material scope divergence is §217: EN says “The following definitions apply in this Division”; FR says “Les définitions qui suivent s’appliquent à la présente section.” The shared scope is escalated. Other identified cross-language passages support the same conclusions in both texts.

Gap calls cover the unresolved §217 scope divergence; the nested sums and prescribed inputs incorporated by §§218.01 and 218.1 and their referenced Schedules/Regulations; and matters outside the block’s stated definition closure. Escalations: (1) resolve the §217 Division/section scope difference; (2) decide whether the conditional deeming bundles in §§217.1(5), 220(4) and 220(5) fit `definition` or `applicationGate` under the rule-shape convention. No case-law or guidance conclusion is made.

## Against the prior run

After writing this run, I compared it field by field with the 2026-12-13 Google Gemini 4 Neon cross-family run. Disagreements remaining after review:

- ITS-217-CA statement: Codex contestable; Gemini ok.
- ITS-217-PD amounts: Codex contestable; Gemini ok.
- ITS-217-SDS statement: Codex wrong; Gemini contestable. Conditions: Codex wrong; Gemini ok.
- ITS-217.1-1 statement: Codex wrong; Gemini contestable. Conditions: Codex wrong; Gemini ok.
- ITS-217.1-2 statement: Codex contestable; Gemini ok.
- ITS-217.1-4 statement: Codex contestable; Gemini ok. Conditions: Codex missing; Gemini ok.
- ITS-217.1-5 overrides: Codex contestable; Gemini ok.
- ITS-217.1-6 amounts: Codex contestable; Gemini ok.
- ITS-217.1-8 kind: Codex wrong; Gemini contestable. Statement: Codex wrong; Gemini ok.
- ITS-217.2-1 kind: Codex contestable; Gemini ok.
- ITS-217.2-5 kind: Codex contestable; Gemini ok. Amounts: Codex contestable; Gemini ok.
- ITS-217.2-6 kind: Codex wrong; Gemini ok.
- ITS-218.01-1 statement: Codex contestable; Gemini ok. Formula: Codex contestable; Gemini wrong.
- ITS-218.1-1B statement: Codex missing; Gemini contestable. Formula: Codex wrong; Gemini ok.
- ITS-218.1-1.1 statement: Codex contestable; Gemini ok.
- ITS-218.1-1.2 statement: Codex missing; Gemini contestable.

Other earlier findings were rechecked against the provision wording and definition/override graph and are reflected in this run, including numerous missing defLinks and conditions that the bounded batch reviews had initially missed. The prior raw artifact was consulted only after this run’s initial verdicts were written.

## Not checked

- French version: checked for every rule.
- Case law.
- Guidance divergence.
- Provisions outside the closure.
- Versions after the pinned date (2026-10-29).
- Lean compilation: not run because the shared Lake build slot was occupied by another worktree; golden and formula boundary generation did run.

**Corporate/securities intersection:** Division IV concerns ETA tax on imported taxable supplies and dealings between permanent establishments. The provisions reviewed do not themselves involve the CBCA or a provincial Securities Act. Corporate actors and business activities appear in the tax rules, but no separate corporate/securities statutory issue is raised by this run.

**Bottom line:** The block has substantial field-level omissions and mismatches documented in the raw verdicts. This is verification only; no judged rules were modified.
