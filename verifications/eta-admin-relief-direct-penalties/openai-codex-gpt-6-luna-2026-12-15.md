# Independent second reading: ETA administration relief and direct penalties

- **Block:** `eta-admin-relief-direct-penalties`
- **Reviewer of record:** independent lawyer agent, OpenAI Codex (GPT-6 Luna)
- **Date:** 2026-12-15
- **Layer:** second-reading. The entry on `upstream/main` does not record the drafter's model family. The branch's data-source comment identifies OpenAI Codex (GPT-6) as drafter, the same family as this judge; that branch comment does not change the layer chosen from `main`.
- **Statement hash:** `stmt-cb1b0747` (verify in `docs/rules-blocks.json`).
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; E-15 English and French consolidations current to 2026-10-29. English SHA-256 `a7177f17c66f30b37dc47c9bc38f672540840dd3fb86714b90cecaf49c9fbbac`; French SHA-256 `442c23e426c2eba8989870e11078136c0960f623043de1c950cb065cbe192c61`.
- **Packet:** [full packet](packets/openai-codex-gpt-6-luna-2026-12-15.json), with all 21 rule records, the complete EN/FR section texts, section in-force metadata, variable mappings, override neighbourhoods, definition gaps, goldens, and the error-pattern library.

## Scope and findings

Judged all 21 rules and all eight fields per rule (168 field verdicts): kind, actor, statement, conditions, amounts, formula, overrides, and defLinks. Read each in-scope provision in both official languages. The statutory-text judgment is limited to the consolidated version; commencement and application evidence from amending Acts was not in the packet.

| Field and class | Count | Rules |
| --- | ---: | --- |
| conditions, contestable | 1 | ETA-RP-284.01 |

The s. 284.01 condition treats nonfiling as relevant where it causes the specified reporting failure. The text requires failure to report or provide prescribed material in a prescribed return, but does not expressly name nonfiling as an independent trigger. I recorded the broader gloss as contestable pending the prescribed-return context. An isolated second reading of the EN/FR text reached the same distinction: nonfiling may cause the stated failure, but is not a separately named trigger; the text alone does not settle every wholly absent-return scenario.

For s. 284.1(1), the two directional excesses calculate the absolute difference. The packet's accounting variable map defines `reportedAmountOrZero` as zero on a reporting failure or the reported amount on a misstatement, matching paragraphs (a) and (b); the formula verdict is ok.

For s. 285(a), both official texts state the component as `A - B`. The packet also includes s. 125 in both languages: it deems a negative amount computed under an algebraic formula to be nil, unless otherwise provided. That supports the nil floor in the statement and the formula's `excess` node. The other components use the statutory “amount, if any, by which” language and are also represented as excesses.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: **PASS**, all committed-file golden expectations reproduced.
- `python3 tools/check_counts.py`: **PASS**, recountable CSV totals agree.
- `tools/accounting.py`: **PASS**, 21 rules and zero unaccounted items.
- `tools/comparators.py`: three French C1 parser notices on the $1,000 cap in both s. 284.1 formulas and the $250 floor in s. 285. The registry already documents these French pattern gaps as adjudicated; the bilingual source text confirms the operator directions.
- `tools/boundary.py`: six theorems over three formula rules. The generated suite does not discriminate an s. 284.1(1) cap shift; the slice's targeted cap-edge cases and existing boundary-discrimination artifact cover that gap.
- Targeted Lean check of `tests/boundary/BoundaryEtaAdminReliefDirectPenalties.lean`: **PASS**. Full `lake build CaLaw`: **PASS**, 148 jobs completed. Existing unrelated linter warnings were emitted in previously established modules.

## Prior readings

The block has no verification run recorded on `upstream/main`. I compared this run with the pre-existing summary at `verifications/eta-admin-relief-direct-penalties/second-reading-2026-12-15.md` after writing these verdicts. Comparison:

- **ETA-RP-284.1-1 formula and ETA-RP-285 statement/formula:** the earlier summary's conclusions are supported by the packet's variable map and s. 125 text, both checked in this run.
- **ETA-RP-284.01 conditions:** this run records the earlier summary's nonfiling gloss as contestable because the text does not expressly name nonfiling as an independent trigger. The readings are compatible if nonfiling must cause the stated reporting failure.

This reading covered the French text and typed formulas. Prior notes about the comparator scan, the boundary suite, the waiver window, and the directed s. 284.1 cap readings agree with this run.

## Gaps and limits

- **Not checked:** case law; guidance divergence; provisions outside the closure; versions after the pinned date. The French version was checked.
- Regulations supplying prescribed amounts, returns, and the prescribed calculation for s. 284.01 are outside the packet. Section 273.2(3) and (5), which supply reporting-institution, actual-amount, and estimate context for s. 284.1, are also outside the block.
- The consolidated XML's historical notes state that application provisions are not included. I did not assemble the relevant amending Acts, commencement evidence, savings, or transition provisions, so this run makes no period-specific applicability finding beyond the 2026-10-29 consolidation.
- No direct CBCA or Securities Act intersection was identified in this ETA block. Corporate reporting institutions may be affected as actors, but corporate status rules are outside this review. No direct BIA intersection was identified.

The verification PR carries verdicts and registry metadata only. Any rule corrections must be filed separately.
