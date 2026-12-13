# Verification: bia-surplus-income

- **Layer:** cross-family-judge
- **Reviewer of record:** lawyer agent, independent cross-family judge; OpenAI Codex (GPT-6 Luna)
- **Date:** 2026-12-12
- **Drafter family:** Anthropic Claude (claude-opus-5-5), recorded in `main`'s `docs/rules-blocks.json` entry for `bia-surplus-income`.
- **Statement hash:** `stmt-2b126e6f`
- **Source:** Bankruptcy and Insolvency Act (B-3), Justice Canada XML snapshot `855cdfc` (2026-11-16), lims point-in-time date 2026-06-20, current-date 2026-06-21; English and French.

## Scope and checks

Judged all 28 rules and all 8 fields (224 field verdicts) against one packet per rule. The auditable packet bundle is `verifications/bia-surplus-income/packets-2026-12-12.json`. Its 28 rule packets include the encoded record, full EN/FR s. 2 or s. 68 XML, definitions closure and named gaps, override neighborhoods, available boundary cases, and `docs/error-patterns.md`.

- `check_golden.py --committed-only`: passed, 0 faults.
- `check_counts.py`: passed.
- `accounting.py`: no block accounting-vars file exists, so not applicable.
- Comparator accounting: passed, 1 formula rule, 0 unaccounted, 0 flags; the other 27 prose rules are out of scope.
- Boundary generator: passed and its generated Lean file typechecked, 2 theorems for the single formula. It generated no literal threshold points because `standardAmount` is an input variable. The formula was checked one unit below, at, and one unit above that input; the existing property proof covers the full input range.
- `lake build CaLaw`: passed (84 jobs).

## Findings

208 fields are `ok`; 16 are non-`ok`:

- **Conditions:** 2 missing, 1 wrong, 5 contestable.
- **Statement:** 1 wrong, 5 contestable.
- **Actor:** 1 contestable.
- **Overrides:** 1 contestable.

The wrong fields are the s. 68(11) statement and conditions, which incorrectly say the related-person condition's reach is unresolved despite the French plural “si ces personnes sont liées au failli”; The missing conditions are the s. 68(2) section-only scope on both definitions. The remaining contestable fields concern standards force in both language versions (ss. 68(3), 68(4)(a)(i), 68(5.1), and 68(10)); the proper actor for the impersonal mediation procedure (s. 68(8)); the service-recipient reach (s. 68(13)); the targets of the cessation edges (s. 68(16)); and the scope of the saved court power (s. 68(16)).

## Disagreements with earlier runs

Both earlier judges found the two s. 68(11) fields wrong and the s. 68(8) actor contestable, and escalated the standards-force differences in ss. 68(3), 68(4)(a)(i), 68(5.1), and 68(10). This run agrees on those points.

The 2026-12-11 judge also found the missing s. 68(2) scope conditions; the 2026-12-10 judge called them contestable. This run finds them missing because the enacted chapeau expressly says “The following definitions apply in this section.” The 2026-12-10 judge marked the s. 68(5.1) kind contestable; this run reads “may fix” as permission. The 2026-12-11 judge marked s. 68(15)'s definition kind contestable; this run reads it as a scope rule, consistent with the definition convention in `docs/rule-shape.md`. Both prior runs found s. 68(16)'s override targets contestable; this run agrees on target uncertainty but does not find an omitted s. 68(11) edge because that subsection orders a third-party payment to the trustee, not a bankrupt payment obligation. The 2026-12-10 judge also marked the s. 68(16) saving statement contestable; this run agrees and finds its unsupported `saving` kind wrong. This run additionally flags the placement of the court's relief standard in s. 68(10)'s conditions and the bilingual service-recipient scope in s. 68(13).

## Not checked

- French version: read for all 28 rules; no French source beyond the pinned XML was checked.
- Case law.
- Guidance divergence, including Superintendent directives and annual standards tables.
- Provisions outside the closure, including the BIA sections and General Rules named in the raw verdicts.
- Versions after the pinned date.

## Bottom line

The mechanical layers passed. The bilingual judge found anchored field-level defects and unresolved interpretations. No rule was modified in this verification run.
