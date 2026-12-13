# cpp-disability verification — OpenAI Codex (GPT-6 Luna)

- **Date:** 2026-12-12  
- **Layer:** second-reading. The `cpp-disability` entry on `upstream/main` does not record the drafter’s model family, so this run is not labelled cross-family.  
- **Statement hash:** `stmt-207a56b5` (verified in `docs/rules-blocks.json`).  
- **Source version:** Canada Pension Plan (C-8), Justice Canada XML snapshot `855cdfc`, consolidation dated 2026-10-20, lims point-in-time date 2024-12-17; EN and FR.

## Scope and checks

Judged all 26 rules and all 208 fields. Two isolated readings reviewed the rules in bounded batches against the rule data, official English and French C-8 XML, and `docs/rule-shape.md`; the primary run also used `docs/error-patterns.md`. Earlier verdict rationales were not consulted until these judgments were written.

- Source checker: 26 rules; 31 override edges (13 encoded, 18 unencoded); 22 definition links; quote, override-word, section, defLink and formula checks pass.
- Golden check: pass, committed-only.
- Counts check: pass.
- Accounting: seven T1 triggers (six deemed-onset phrases in CPP-44-1-DIS and one “in the absence of” phrase in CPP-44-2-2). The prior run recorded these same flags as false positives. No accounting vars file exists for this block.
- Comparator accounting: seven typed formula rules, zero unaccounted items in EN and FR.
- Boundary: generated and Lean-checked 14 theorems over seven formula rules from `tests/boundary/BoundaryCppDisability.lean`.
- `lake build CaLaw`: pass (86 jobs). No `sorry` or `native_decide` occurrence in `CaLaw/` or `Rules/`.

## Verdict counts

| Field | Counts |
|---|---|
| kind | ok: 26 |
| actor | ok: 24, contestable: 1, wrong: 1 |
| statement | contestable: 5, ok: 19, wrong: 2 |
| conditions | contestable: 2, ok: 23, wrong: 1 |
| amounts | ok: 25, wrong: 1 |
| formula | ok: 26 |
| overrides | ok: 23, contestable: 3 |
| defLinks | ok: 25, contestable: 1 |

Total non-ok fields: 17. Findings are anchored in the raw record. The principal wrong findings are CPP-59-1 statement/amounts (the statutory indexed 1992 addition under para. (c)(ii) is omitted) and CPP-75-1 actor/statement/conditions (orphan benefits are omitted). Contestable calls include CPP-42-2, CPP-44-1-DIS, CPP-44-2, CPP-56-1, CPP-56-5, CPP-69, CPP-70p01, CPP-70p1-2, and CPP-76-1; each has its bilingual quote and reasoning in the JSON.

## Disagreements with prior runs

Compared field verdicts with the Google Gemini 4 Hydrogen run (2026-12-10) and Anthropic Claude Fable 5.2 run (2026-12-11), after writing this run. Every status disagreement is listed below; disagreement alone is not a defect.

- `google-gemini-4-hydrogen-2026-12-10`: CPP-42-2.statement: this run **contestable**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-42-2.conditions: this run **contestable**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-44-1-DIS.actor: this run **contestable**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-44-1-DIS.statement: this run **contestable**, prior run **wrong**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-44-1-DIS.conditions: this run **contestable**, prior run **wrong**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-44-1-DIS.overrides: this run **ok**, prior run **missing**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-44-1-DIS.defLinks: this run **ok**, prior run **missing**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-44-2.statement: this run **contestable**, prior run **wrong**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-44-2-2.statement: this run **ok**, prior run **missing**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-44-4.statement: this run **ok**, prior run **missing**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-56-1.defLinks: this run **contestable**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-56-5.statement: this run **contestable**, prior run **wrong**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-59-1.statement: this run **wrong**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-59-1.amounts: this run **wrong**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-69.kind: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-69.actor: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-69.statement: this run **ok**, prior run **wrong**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-69.overrides: this run **contestable**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70-1.kind: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70-1.actor: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70-2.defLinks: this run **ok**, prior run **missing**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70p01.kind: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70p01.actor: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70p01.statement: this run **ok**, prior run **wrong**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70p01.overrides: this run **contestable**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70p02.kind: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70p02.actor: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70p1-1.kind: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70p1-1.actor: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-70p1-2.overrides: this run **contestable**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-74-2.kind: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-74-2.actor: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-75-1.actor: this run **wrong**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-75-1.statement: this run **wrong**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-75-1.conditions: this run **wrong**, prior run **ok**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-76-1.kind: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-76-1.actor: this run **ok**, prior run **contestable**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-76-1.statement: this run **contestable**, prior run **wrong**.
- `google-gemini-4-hydrogen-2026-12-10`: CPP-76-1.defLinks: this run **ok**, prior run **missing**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-42-2.statement: this run **contestable**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-42-2.conditions: this run **contestable**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-44-1-DIS.actor: this run **contestable**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-44-1-DIS.statement: this run **contestable**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-44-1-DIS.conditions: this run **contestable**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-44-1-DIS.overrides: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-44-1-DIS.defLinks: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-44-2.conditions: this run **ok**, prior run **missing**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-44-2.defLinks: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-44-4.statement: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-44-4.defLinks: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-56-1.defLinks: this run **contestable**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-56-2.statement: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-56-3.statement: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-56-5.statement: this run **contestable**, prior run **wrong**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-59-1.statement: this run **wrong**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-59-1.amounts: this run **wrong**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-69.conditions: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-69.amounts: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-69.overrides: this run **contestable**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-70-2.defLinks: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-70p01.conditions: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-70p01.amounts: this run **ok**, prior run **contestable**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-70p01.overrides: this run **contestable**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-74-2.defLinks: this run **ok**, prior run **missing**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-75-1.actor: this run **wrong**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-75-1.statement: this run **wrong**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-75-1.conditions: this run **wrong**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-76-1.statement: this run **contestable**, prior run **ok**.
- `anthropic-claude-fable-5-2-2026-12-11`: CPP-76-1.defLinks: this run **ok**, prior run **missing**.

Earlier runs’ limits: this run read the French provisions for all 26 rules; case law, guidance divergence, provisions outside the closure, and versions after the pinned date remain unchecked.

## Files and limits

Raw verdicts: `verifications/cpp-disability/openai-codex-gpt-6-luna-2026-12-12.json`. The run records four applicable not-checked menu items: case law, guidance divergence, provisions outside the closure, and versions after the pinned date. No rule or generated file was changed.
