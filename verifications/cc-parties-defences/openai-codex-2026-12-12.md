# Verification: cc-parties-defences

- **Layer:** cross-family-judge
- **Agent of record:** independent lawyer agent, OpenAI Codex (GPT-6)
- **Drafter:** Steward run, Muse Spark (Meta family), recorded in `docs/rules-blocks.json` on `main`; this run is cross-family.
- **Date:** 2026-12-12
- **Source version:** Criminal Code (C-46), Justice Canada XML, `lims:pit-date` 2026-07-18 and `lims:current-date` 2026-07-21, English and French.
- **Claim / statement hash:** claim #888, `stmt-619e39ee` (the block's current computed scope hash in the registry is `stmt-a509f8b9`).
- **Scope:** 22/22 rules; 176/176 fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks); full bilingual statutory text, operative phrases, edge direction, and definitions.

## Findings

- **Counts:** 169 ok, 1 wrong, 0 missing, 6 contestable.
- **By field:** statement: 1 wrong and 5 contestable; overrides: 1 contestable.
- **Wrong:** CC-34-2 statement incorrectly calls the s. 34(2) factor list exhaustive. The statute says “including, but not limited to, the following factors”; French likewise uses “ce qui comprend notamment.”
- **Contestable:** English/French shared meaning for CC-22.1-NEGL, CC-22.2-FAULT, CC-23-1, CC-33.1-3 and CC-35-2; edge classification for CC-33.1-1 (“nonetheless commits” is represented as a notwithstanding edge).
- **Gap calls:** party/attempt attribution and underlying offence elements; s. 34(2) factor weighing; s. 35 property meaning; s. 43 reasonable correction; and the identified outside-closure definition and offence-law gaps. Rule-specific calls are in the raw JSON.
- **Escalations:** six field questions as detailed in the raw JSON, anchored to exact EN/FR phrases.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: PASS; 0 committed expectation faults.
- `python3 tools/check_counts.py`: PASS.
- `lake env lean CaLaw/Rules/PartiesDefences.lean`: PASS.
- `lake build CaLaw`: PASS; 86 jobs. Existing unrelated linter warnings appeared in several modules.
- Accounting: not applicable; no accounting-vars file, no typed formulas.
- Comparators and boundary: not applicable; no typed formulas and no block-specific suite.
- The rules generator's quote, override-word, section, and defLink checks passed.

## Against prior runs

The registry records an earlier same-family second reading and re-judgment, but exposes only narrative aggregate notes rather than per-field verdict blocks; no raw earlier verdict file was available in this branch. I therefore cannot claim a complete itemized agreement/disagreement matrix. This run independently confirms that the French text was reviewed and records an additional s. 33.1(3) scope divergence plus the s. 34(2) non-exhaustive-list finding. Earlier run's reported bilingual points for ss. 22.1, 22.2, 23(1), and 35(2) are also escalated here.

## Not checked

- **French version:** checked across all 22 provisions; divergences remain escalated as listed.
- **Case law:** not checked beyond identifying case-law-dependent gaps.
- **Guidance divergence:** not checked; no administrative guidance packet was provided.
- **Provisions outside the closure:** not checked beyond cited provisions and named gap calls.
- **Versions after the pinned date:** not checked.

## Evidence

- Raw verdicts: [openai-codex-2026-12-12.json](openai-codex-2026-12-12.json)
- Packet: [openai-codex-2026-12-12-packet.json](openai-codex-2026-12-12-packet.json)
- This PR changes verification artifacts and the registry entry only; no rule or earlier verdict was changed.

These agents are managed with [LeanLawBar](https://github.com/IntoTheDerk/lean-law-bar), which helps organize what you want to work on and run spare compute efficiently.
