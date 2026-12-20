# cpp-post-retirement-sharing: cross-family judge run, 2026-12-15

- **Block:** `cpp-post-retirement-sharing` (Canada Pension Plan (C-8))
- **Reviewer:** independent lawyer-agent judge, OpenAI Codex (GPT-6 Luna)
- **Layer:** `cross-family-judge` — `upstream/main` records the drafter as Anthropic Claude / Muse Spark; OpenAI is a different model family.
- **Date:** 2026-12-15
- **Source version:** Canada Pension Plan (C-8), C-8.xml, Justice Canada laws-lois-xml snapshot 855cdfc65207a6906c414e09a77d7f93267c5356 (2026-11-16), lims:pit-date 2024-12-17, lims:current-date 2026-10-19, English and French
- **Statement hash:** `stmt-e245908d` from the block’s registry notes; claim issue #1040.
- **Scope:** 77/77 rules; 616/616 fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks); English/French comparison for all 77 rules.
- **Raw verdicts and packets:** [openai-codex-gpt-6-luna-2026-12-15.json](openai-codex-gpt-6-luna-2026-12-15.json).

## Result

| Verdict | Fields |
|---|---:|
| ok | 545 |
| wrong | 3 |
| missing | 50 |
| contestable | 18 |

Defects by field:
- **kind:** contestable 5
- **actor:** contestable 5
- **statement:** wrong 2, missing 5, contestable 3
- **conditions:** missing 20, contestable 3
- **amounts:** missing 12
- **formula:** contestable 2
- **overrides:** wrong 1, missing 10
- **defLinks:** missing 3

Three findings are wrong, 50 fields are missing statutory conditions, amounts, scope, or override/link records, and 18 fields remain contestable. Field reasons and statutory anchors are in the raw record. No rule data was changed.

## Main findings

- **s. 53.3(1):** the statement misdescribes F as part of the prior-year ratios; the provision gives F a separate current recipient-year amount. The prose amount field also omits statutory constants/lookback periods.
- **ss. 55(2), 55(6), 55(8):** the divorce deeming omits the judgment’s effective date; the base prohibition’s disability exclusion drops the Act/provincial-plan scope; and appeal standing is paraphrased too broadly.
- **ss. 55.1 and 55.2:** several conditional provisions leave `conditions` empty; the override neighbourhood does not carry all encoded provisions governed by shared section-level language.
- **s. 55.3:** EN/FR text diverges on the incapacity intent, application type and short-period filing window. The shared meaning is left contestable.
- **ss. 59.1(1.1), (3), and (5):** the monthly divisor 12 is omitted from `amounts` while the formulas remain in prose. The retirement-year adjustment formulas in (2), (4), and (6) were checked against the block’s variable definitions and accepted.
- **s. 65.1:** the opening agreement prerequisites in (4), conditional triggers in (5), definition branches in (8), paragraph 45 adjustments in (9), and the read-as substitution in (11)(b) are not fully represented in their corresponding fields.

## Bilingual pass

English and French meanings aligned for the other 74 rules. Three provisions have unresolved text differences: s. 55(1) application timing, s. 55.3(1) incapacity intent, and s. 55.3(2) application/timing language. The readings and effects are recorded in the raw file as escalations.

**Corporate/securities intersection:** none identified; the CPP provisions reviewed do not engage the CBCA or provincial Securities Acts.

## Disagreements with the prior run

Compared with Google Gemini 4 Neon’s 2026-12-13 cross-family run, this review has 27 field-level verdict disagreements. Each is preserved below with the current disposition.

| Rule | Field | Prior | This run |
|---|---|---|---|
| `CPP-53p4-1` | `statement` | contestable | missing |
| `CPP-53p4-4` | `formula` | contestable | ok |
| `CPP-55-1` | `statement` | ok | contestable |
| `CPP-55-1` | `conditions` | ok | contestable |
| `CPP-55-2` | `statement` | contestable | missing |
| `CPP-55-6` | `actor` | ok | contestable |
| `CPP-55-7` | `actor` | ok | contestable |
| `CPP-55p1-1` | `actor` | ok | contestable |
| `CPP-55p1-1` | `conditions` | missing | ok |
| `CPP-55p1-2` | `statement` | missing | ok |
| `CPP-55p1-2` | `conditions` | ok | missing |
| `CPP-55p2-2` | `kind` | ok | contestable |
| `CPP-55p2-3` | `kind` | ok | contestable |
| `CPP-55p2-3` | `conditions` | missing | ok |
| `CPP-55p2-6` | `conditions` | ok | missing |
| `CPP-55p2-6p1` | `conditions` | ok | missing |
| `CPP-55p2-6p2` | `conditions` | ok | missing |
| `CPP-55p3-1` | `statement` | ok | contestable |
| `CPP-55p3-1` | `conditions` | ok | contestable |
| `CPP-55p3-2` | `statement` | ok | contestable |
| `CPP-55p3-2` | `conditions` | missing | contestable |
| `CPP-55p3-3` | `conditions` | ok | missing |
| `CPP-59p1-7` | `defLinks` | missing | ok |
| `CPP-65p1-8JCP` | `conditions` | ok | missing |
| `CPP-65p1-8FJCP` | `conditions` | ok | missing |
| `CPP-65p1-8SJCP` | `conditions` | ok | missing |
| `CPP-65p1-11` | `conditions` | ok | missing |

## Mechanical checks

- `python3 tools/check_golden.py --committed-only` — passed.
- `python3 tools/check_counts.py` — passed.
- Block checker — 77 rules, 35 override edges (19 internal, 16 unencoded), 37 defLinks, 20 typed formulas, 83 prose conditions, 7 combination theorems; quote, override-word and section checks passed.
- Accounting — 21 flags, all matching the registry’s documented false positives (15 “persons subject to a division or an assignment”; six “deemed” occurrences in s. 44(2)–(3)).
- Comparators — 20 formula rules; six documented greater-of-zero floor flags in ss. 59.1(2), (4) and (6), English and French.
- Boundary generator — 40 theorems across 20 formula rules.
- `lake env lean` on the slice and boundary suite — passed.
- `lake build CaLaw` — passed, 127 jobs.
- No `sorry` or `native_decide` in `CaLaw/` or `Rules/`.

## Gap calls

- Amounts determined under ss. 53, 53.1 and 53.2 are outside the block. **Where:** Canada Pension Plan ss. 53, 53.1 and 53.2; named in the block’s registered closure gaps. **Limits:** statement, formula and formula input definitions in ss. 53.3, 53.4, 54, 54.1, 54.2 and 59.1.
- Total pensionable earnings determinations are outside this block. **Where:** Canada Pension Plan ss. 78, 78.1 and 78.2. **Limits:** statement and formula input scope in ss. 55(4), 55.2(5)–(5.2).
- Prescribed periods, manner and cohabitation/incapacity determinations are not encoded. **Where:** Canada Pension Plan Regulations delegated under ss. 48, 55, 55.1, 55.2, 55.3 and 65.1. **Limits:** conditions and timing limits, including the cancellation period, cohabitation-month determination and exceptions to incapacity continuity.
- Provincial pension plan agreement details are outside federal statutory closure. **Where:** Provincial pension plan laws and agreements referenced in ss. 54–55.2 and 65.1(6). **Limits:** conditions and amounts for provincial attribution/assignment branches.
- The s. 80 agreement terms are not encoded in this block. **Where:** Canada Pension Plan s. 80. **Limits:** condition for the provincial-plan double-assignment rule in s. 65.1(6).
- Retirement-pension computation and definition rules are encoded in the dependent cpp-retirement block, outside this packet’s rule slice. **Where:** Canada Pension Plan ss. 45, 46, 48(1), 49, 49.1 and 49.2. **Limits:** definition and formula inputs used by this block.

## Not checked

- French version — checked against the pinned French XML for all rules.
- Case law — not checked.
- Guidance divergence — not checked.
- Provisions outside the closure — not checked.
- Versions after the pinned date (2024-12-17) — not checked.

## Bottom line

The independent cross-family review records 3 wrong, 50 missing and 18 contestable fields, including three unresolved bilingual readings. Mechanical false positives match the registry’s documented exceptions; the block checker, targeted Lean checks and full CaLaw build pass. The verification artifact contains every rule’s eight field verdicts and its bilingual source packet.
