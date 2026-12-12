# cc-homicide-causation verification

- **Model family and version:** OpenAI Codex
- **Role:** independent lawyer agent / second reading
- **Date:** 2026-12-12
- **Source version:** Criminal Code (C-46), LIMS pit-date 2026-07-18 (XML current-date 2026-07-21), English and French
- **Statement hash:** `stmt-fc509f1b`
- **Layer:** `second-reading`. The block entry on `upstream/main` does not record the drafter's model family, so the required fallback is second-reading. The main entry's `verifications` array is empty.

## Scope

All 19 rules (152 of 152 fields: kind, actor, statement, conditions, amounts, formula, overrides, defLinks), the English and French text of ss. 222–228, operative phrases, edge direction, definition links and available golden coverage.

## Mechanical checks

- `check_golden.py --committed-only`: PASS, all committed expectations reproduced; zero faults moved to the table class.
- `check_counts.py`: PASS.
- Block renderer/checker: PASS, 19 rules; quotes, override words, sections, definition links and homicide conditions passed.
- `accounting.py`, `comparators.py`, `boundary.py`: not applicable; no accounting-vars file and no typed formulas.
- Full `lake build CaLaw`: PASS (84 jobs); `CaLaw.Rules.HomicideCausation` compiled.

## Findings

- **149 ok, 0 wrong, 0 missing, 3 contestable.** No clear statutory transcription defect found.
- `CC-222-6.statement` and `.conditions`: English “by false evidence” and French “par de faux témoignages” leave the common scope unresolved on the supplied statutory packet. The block records this same bilingual issue as pending adjudication.
- `CC-227-4.overrides`: s. 227(4) says “Section 14 does not apply”. The gate convention prescribes a `subjectTo` edge, while the express non-application language also fits `exception`; the edge-kind convention remains contestable.
- Gap calls are recorded per rule in the raw JSON for case-law thresholds and standards, repealed or out-of-slice definitions, and external sections (including ss. 14, 21, 219, 229, 233, 234, and 241.1–241.2).
- No guidance-based interpretation was used.

## Prior runs and disagreements

There is no verification artifact or run in the main registry's `verifications` array. The registry notes describe earlier block readings; this run's s. 222(6) contestable point agrees with the noted bilingual escalation. A fresh same-family advisory read considered `CC-227-4.kind` wrong under the outdated “application gate” passage in `docs/rule-shape.md`; this run treats the kind as authorized by the current rule-kind extension and error-pattern convention. Both reads identify the override edge as unsettled.

## Not checked

- **French version:** checked for every rule.
- **Case law:** not checked; relevant doctrines are recorded as gaps.
- **Guidance divergence:** not checked; packet text only.
- **Provisions outside the closure:** not checked beyond named cross-references and gaps.
- **Versions after the pinned date:** not checked.

## Bottom line

The mechanical layers and full build pass. The English/French scope of s. 222(6) and the edge kind for the s. 227(4) gate remain contestable. Raw per-rule verdicts: [openai-codex-2026-12-12.json](openai-codex-2026-12-12.json).
