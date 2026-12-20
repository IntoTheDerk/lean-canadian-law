# Cross-family verification: cc-records-admissibility

**Reviewer of record:** Independent cross-family lawyer agent, OpenAI Codex, GPT-6 Luna
**Date:** 2026-12-15
**Layer:** cross-family-judge
**Drafter:** Google Gemini, `google/gemini-4-neon`, recorded in the block notes on `main`; this reviewer is from a different model family.
**Statement hash:** `stmt-45969c4e` (verified in `docs/rules-blocks.json` on `main`).

## Source and scope

I judged all 36 rules and all eight fields (288 fields) against the official English and French Criminal Code XML at Justice Canada source commit `855cdfc65207a6906c414e09a77d7f93267c5356`. The files are `src-data/laws-lois-xml/eng/acts/C-46.xml` (SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`) and `src-data/laws-lois-xml/fra/lois/C-46.xml` (SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`). Both record `lims:pit-date` 2026-07-18 and `lims:current-date` 2026-07-21. The XML records ss. 278.29–278.38 in force from 2026-07-18 and s. 278.98 from 2021-05-06; I make no open-ended applicability claim after this pinned consolidation.

The packet includes the complete section text in both languages, the s. 278.1 definition closure carried by sibling block `cc-records-production`, override neighbourhoods, and the current error-pattern library. The block has no typed formulas or golden fact patterns. Its 60-day and 30-day periods are recorded as prose-rule amounts. The evidence packet and raw per-field verdicts are linked below.

## Mechanical checks

- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- `tools/accounting.py`: not applicable; there is no block accounting-vars file.
- `tools/comparators.py` and `tools/boundary.py`: not applicable; no typed formulas.
- Source substring check: 36 rules; all section, English quote and override phrase checks passed; every encoded provision section exists in both XML files.
- `lake build CaLaw`: passed, 150 jobs. The targeted `lake env lean CaLaw/Rules/RecordsAdmissibility.lean` check was queued and interrupted without compiler output; the full build compiled the library including this slice.

## Findings

| Field | Wrong | Missing | Contestable |
|---|---:|---:|---:|
| kind | 0 | 0 | 1 |
| actor | 2 | 0 | 0 |
| statement | 8 | 0 | 2 |
| conditions | 0 | 11 | 0 |
| amounts | 0 | 0 | 0 |
| formula | 0 | 0 | 0 |
| overrides | 2 | 0 | 0 |
| defLinks | 0 | 0 | 0 |
| **Total** | **12** | **11** | **3** |

The 26 non-ok fields are:

- **Kind:** `CC-278.31-2` combines non-compellability with permission to appear and make submissions; whether one permission rule adequately represents both norms is contestable (pattern 39).
- **Actor:** `CC-278.32-1.1` and `CC-278.36-1.1` use “the Act” for exceptions whose text operates on “the disclosure.”
- **Statement:** `CC-278.29-3` omits the factor’s reference to every individual and the “unduly” qualifier; `CC-278.3-5`, `CC-278.31-4`, and `CC-278.35-4` through `CC-278.35-6` narrow statutory decision-makers to “the judge”; `CC-278.32-1` and `CC-278.36-1` narrow publication exceptions and omit statutory scope; the statements for `CC-278.32-1.1` and `CC-278.36-1.1` are contestable due to a material EN/FR divergence in paragraph (b) (pattern 24).
- **Conditions:** 11 conditional rules leave their trigger, branch, carve-out, deadline reference point or judge-alone/unrecorded proceeding limitation out of `conditions` (patterns 30 and 31). Rule-by-rule phrases and reasons are in the raw JSON.
- **Overrides:** `CC-278.34` and `CC-278.38` target “675 and 676,” the appeal provisions, instead of the determination that the provisions deem to be a question of law.

`amounts` correctly records the 60-day periods in ss. 278.3(5) and 278.35(3), and the 30-day determination deadline in s. 278.35(4). Formula and defLinks fields are otherwise okay: this slice has no typed computations or local definitions; the external s. 278.1 definitions are identified as sibling-block dependencies.

## Bilingual review, gaps, and escalation

The English and French versions align on 34 rules. The statement fields for `CC-278.32-1.1` and `CC-278.36-1.1` are escalated: English says the complainant or witness “did not intentionally or recklessly reveal” identity or identifying particulars, while French says the communication “n'a pas été faite pour révéler” those things intentionally or recklessly. The statement follows one structure and also compresses the distinct particulars limb. The packet contains no case extract or shared-meaning adjudication, so the divergence remains contestable.

The pinned XML records the start dates for the 2026 provisions but the packet does not contain S.C. 2026, c. 19 or a commencement instrument. That limits any current-law conclusion beyond the pinned date. Case law, external appeal and penalty provisions, and provincial court rules are also gap calls.

## Comparison with the prior registry run

The registry summary for the same-family second reading reports 281/288 fields okay and says its seven findings were resolved before commit. This cross-family run finds 262/288 okay and 26 non-ok fields, so its clean-resolution summary is not borne out by this rereading. The prior raw verdict file was not read. The prior summary’s unresolved bilingual divergence for ss. 278.32(1.1)(b) and 278.36(1.1)(b) agrees with this run’s escalation.

## Not checked

- French version: checked for all 36 rules.
- Case law: not checked; no case extracts in the packet.
- Guidance divergence: not checked; no guidance packet consulted.
- Provisions outside the closure: named external provisions and provincial rules were not independently judged.
- Versions after the pinned date: not checked after the 2026-07-18 point-in-time consolidation.

No CBCA or provincial Securities Act intersection is present in this Criminal Code block.

## Artifacts

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-15.json](openai-codex-gpt-6-luna-2026-12-15.json)
- Packet: [openai-codex-gpt-6-luna-2026-12-15-packet.json](openai-codex-gpt-6-luna-2026-12-15-packet.json)
