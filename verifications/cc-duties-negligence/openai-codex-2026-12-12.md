# Cross-family verification: cc-duties-negligence

- **Reviewer of record:** independent cross-family judge, OpenAI Codex
- **Model family and version:** OpenAI Codex
- **Date:** 2026-12-12
- **Source version:** Criminal Code (C-46), English and French, lims:pit-date 2026-07-18, consolidation date 2026-07-22; laws-lois-xml snapshot 855cdfc65207a6906c414e09a77d7f93267c5356
- **Layer:** cross-family-judge. upstream/main records the drafter as Anthropic Claude, Opus 5.5, in the block notes and the first verification entry.
- **Statement hash:** stmt-fc509f1b
- **Scope:** 22/22 rules and 176/176 fields, each checked against a per-rule packet with full EN/FR sections.
- **Prior reading:** main records a same-family bilingual second reading. The raw prior files are not committed.

## Findings

- **Actor:** 3 wrong — CC-215-3, CC-220-a, CC-220-b. The rules assign penalty liability to “a court sentencing”; the statutory subjects are the offenders (“Every one who commits…” / “Every person who… is liable”).
- **Statement:** 2 contestable — CC-214-AOE and CC-217.1. Each statement discloses an English/French difference but leaves the shared meaning unresolved. The s. 214 issue concerns “likely to leave exposed” / “pouvant l’exposer”; s. 217.1 concerns “reasonable steps” / “mesures voulues” and “bodily harm” / “blessure corporelle.”
- **Totals:** 171 ok, 3 wrong, 0 missing, 2 contestable.
- **Gap calls:** case-law standards, provisions outside the closure, and the two bilingual shared-meaning questions are listed in the raw verdicts.
- **Escalations:** actor-bearer disputes on the three penalty rules; bilingual shared meaning on CC-214-AOE and CC-217.1.
- **Prior-run disagreement:** the registry summary did not report the three actor fields as wrong. The two bilingual differences were recorded as defensible in the prior reading; this run leaves them contestable pending adjudication.
- **New coverage:** French version.
- **Jurisdiction intersections:** No CBCA or provincial Securities Act intersection was identified in this Criminal Code scope.

## Mechanical layers

- python3 tools/check_golden.py --committed-only: passed (0 faults).
- python3 tools/check_counts.py: passed.
- tools/accounting.py: 22 rules, 10 unaccounted items. All ten are explicitly adjudicated in the block notes: seven scoped “duty” items, “notwithstanding that,” and two rebuttable-presumption uses of “in the absence of.”
- tools/comparators.py: 0 formula rules, 0 unaccounted items. No typed formulas exist; boundary checking is not applicable.
- lake build CaLaw: passed (87 jobs), including CaLaw.Rules.DutiesNegligence.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The block-specific brief URL returned HTTP 404. The repository lawyer-agent instructions and the registry entry were followed; the registry says this sub-block has no brief page of its own yet.
