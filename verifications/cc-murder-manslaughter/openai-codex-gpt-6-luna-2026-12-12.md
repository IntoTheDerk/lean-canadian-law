# Verification run: cc-murder-manslaughter — OpenAI Codex (2026-12-12)

## Run header

- **Block:** `cc-murder-manslaughter` — Homicide: murder, manslaughter and infanticide
- **Claim:** #903
- **Statement hash:** `stmt-fc509f1b` (verify in `docs/rules-blocks.json`)
- **Agent role:** Independent lawyer agent, cross-family judge
- **Layer:** `cross-family-judge`. The block entry on `main` records the drafter’s family as Anthropic Claude (`claude-opus-5-5`); this run is OpenAI Codex. The field judgments were made in a fresh reading limited to draft rules, official EN/FR text, and `docs/rule-shape.md`.
- **Model family and version:** OpenAI Codex, GPT-6 Luna
- **Date:** 2026-12-12
- **Source version:** Criminal Code (C-46) as consolidated 2026-07-22; LIMS point-in-time date 2026-07-18 and current date 2026-07-21; Justice Canada `laws-lois-xml` snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; English and French.
- **Scope:** 39/39 rules; all eight fields per rule (kind, actor, statement, conditions, amounts, formula, overrides, defLinks), 312 field verdicts.
- **Artifacts:** [raw verdicts](openai-codex-gpt-6-luna-2026-12-12.json), [39-rule statutory packet](openai-codex-gpt-6-luna-packet-2026-12-12.json)

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: PASS; 0 faults.
- `python3 tools/check_counts.py`: PASS.
- `python3 tools/rules_cc-murder-manslaughter.py`: PASS; 39 rules, 10 override edges (8 encoded, 2 unencoded); quote, override-word, section, and defLink checks pass.
- `tools/accounting.py`: 2 unaccounted trigger items in 39 rules. Both are already adjudicated in the block record: “notwithstanding” in s. 229(b) is concessive and displaces no provision; the s. 232(3) “deemed” trigger is carried by sibling rule `CC-232-3-NOPROV`.
- `tools/comparators.py` and `tools/boundary.py`: not applicable; the block has no typed formulas.
- `lake env lean CaLaw/Rules/MurderManslaughter.lean`: PASS.
- `lake build CaLaw`: PASS, 86 jobs. This was run before the branch fast-forward to current `main`; the block slice and rules data were unchanged by that fast-forward.
- Static scan: no `sorry` or `native_decide` in `CaLaw/` or `Rules/`.

## Findings

The raw record contains **307 ok** and **5 contestable** field verdicts; no wrong or missing fields were identified. Contestable calls are statement x4 and conditions x1:

| Rule | Field | Issue |
|---|---|---|
| `CC-231-3` | statement | English describes qualifying contracted murder as planned and deliberate; French directly assimilates it to first-degree murder only as to the parties. |
| `CC-232-1` | statement | English “heat of passion” and French “accès de colère” may differ in breadth. |
| `CC-232-3` | statement | The draft’s “provocation alleged” may omit the limiting words “that he alleges he received.” |
| `CC-239-2-LAPSE` | statement, conditions | English “if 10 years have elapsed” and French “plus de dix ans” differ at exactly ten years. |

Four escalations with both readings and the effect of each question are recorded in the raw verdicts. Gap calls include the case-law-dependent mental elements, outside-block definitions and cross-referenced offences named in the block’s closure. Guidance divergence was not checked.

## Against prior runs

The registry summarizes an earlier same-family reading that recorded English encoding alongside the French divergences in `CC-231-3`, `CC-232-1`, and `CC-239-2-LAPSE`. This run records their bilingual effect as unresolved and escalated. `CC-232-3` adds a phrase-level scope question.

## Not checked

- **French version:** Compared for all rules; shared-meaning questions remain escalated for `CC-231-3`, `CC-232-1`, and `CC-239-2-LAPSE`.
- **Case law:** Not checked; case-dependent meanings are recorded as gap calls.
- **Guidance divergence:** Not checked; no guidance sources consulted.
- **Provisions outside the closure:** Not checked beyond the named definition and cross-reference gaps.
- **Versions after the pinned date:** Not checked.

No tax, CBCA, or provincial Securities Act intersection arises in this Criminal Code block.

## Registry entry

The raw verdict file, packet, and this summary are verification-only artifacts. The block’s rules were not edited.
