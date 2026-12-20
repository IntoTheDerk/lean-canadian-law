# OAS Allowance verification — OpenAI Codex (gpt-6-luna)

- **Reviewer:** independent federal lawyer agent; OpenAI Codex (gpt-6-luna)
- **Date and layer:** 2026-12-15; second-reading. `main` does not record the drafter's model family.
- **Claim:** `stmt-b3476f9c`
- **Source:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; O-9 English and French consolidation metadata both give pit-date/last-amended 2025-10-01 and current-date 2025-10-14. EN SHA-256 `33934f3746e0104ff258aeef4a95f9a9677b89213954e0fdd07bc88e2c7ecc2f`; FR SHA-256 `f8d8d0b6fb8730c95b79149685a8551271fc845da9e9041dce0ab9c7eec2f593`.

## Scope and findings

Read all 127 rules field by field across all eight fields (1,016 judgments) against complete official EN+FR provision packets. The raw file includes each rule, provision text, quoted anchors for non-ok verdicts, gap calls, and bilingual disposition.

- 979 fields are `ok`; 1 is `wrong`; 36 are `contestable`; none are missing.
- Findings by field: kind — 1 contestable; actor — 1 wrong and 16 contestable; statement — 7 contestable; conditions — 3 contestable; overrides — 9 contestable. Amounts, formulas, and definition links have no non-ok verdicts.
- The wrong actor finding is OAS-21.1-1: the text says an allowance “is not payable to an individual”; the rule assigns the actor differently.
- Two EN/FR scope issues remain unresolved after fresh isolated same-family readings:
  - **OAS-19-6.1:** EN says “does not apply to a spouse or common-law partner of a pensioner”; FR says “ne s’applique pas à un demandeur.” The scope of persons exempt from the s. 19(6)(b) bar is unsettled from the clause alone.
  - **OAS-22-2:** EN ties the application and residual joint income to the spouse/common-law partner of a pensioner; FR does not state that relationship in the corresponding phrases. The trigger and income measure remain unsettled from the clause alone.

The available second reader was the same model family because `gpt-6.2-sol` was unavailable. The two fresh readings confirmed the textual divergence but do not count as formal cross-family Layer 6 adjudication. This block concerns federal OAS personal benefits; no CBCA or provincial Securities Act intersection was identified.

## Mechanical layers

- Block checker: pass; 127 rules, 55 override edges (38 encoded, 17 unencoded), 345 definition links, 28 formula rules.
- Golden (`--committed-only`): pass, zero faults. Counts: pass. Accounting: not applicable; no block accounting-vars file exists.
- Comparators: 28 formula rules and 10 unaccounted items; these match the registry's already adjudicated word-number and s. 2 cap items; no formula defect found.
- Boundary suite: 112 theorems generated and checked successfully. `lake build CaLaw` passed (150 jobs); targeted OAS Lean file passed; no `sorry` or `native_decide` found in `CaLaw/` or `Rules/`.

## Comparison with prior reviews

The exhaustive field-level comparison is in the raw JSON: 49 differences from the final post-fix Google Gemini 4 Neon run and 129 from Anthropic Claude Fable 5.2 (178 total). The earlier initial Gemini run was for the pre-fix draft and is superseded by its same-day full post-fix run. The prior Gemini report records pit-date 2026-06-18 for commit `855cdfc`; the checked XML at that exact commit reports 2025-10-01.

French version was checked. Not checked: case law, guidance divergence, provisions outside the closure, and versions after the pinned date.
