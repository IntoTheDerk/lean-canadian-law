# cpp-retirement verification — OpenAI Codex

- **Block:** cpp-retirement — Retirement pension (Canada Pension Plan, C-8)
- **Layer:** second-reading. The block entry on `main` does not record the drafter’s model family, so cross-family status cannot be established from the registry.
- **Model family and version:** OpenAI Codex, gpt-6-luna
- **Date:** 2026-12-12
- **Source version:** Canada Pension Plan (C-8), Justice Canada XML snapshot 855cdfc; EN/FR `pit-date` and `lastAmendedDate` 2024-12-17, `current-date` 2026-10-19; consolidation 2026-10-20.
- **Claim/statement hash:** stmt-1b40487f (claim issue 113).
- **Scope:** 32/32 rules; all 8 fields (256 fields), English and French text reviewed.

## Mechanical checks

- `check_golden.py --committed-only`: passed; 0 faults moved.
- `check_counts.py`: passed.
- `accounting.py`: 32 rules, 15 T1 passive-“deemed” flags on CPP-44-1 (6), CPP-48-2 (2), CPP-51-1 (7). The main-branch registry documents these exact flags as known false positives; no accounting vars file exists for this block.
- `comparators.py`: 6 formula rules, 0 unaccounted items (EN/FR).
- Boundary suite: 12 theorems across 6 formula rules; generated and Lean-checked.
- Block checker: 32 rules, 38 override edges (23 encoded, 15 unencoded), 37 definition links; quote, override-word, section, definition-link and formula checks passed.
- `lake build CaLaw`: passed (86 jobs). Targeted slice and boundary Lean checks completed; no `sorry` or `native_decide` matches in `CaLaw/` or `Rules/`.

## Findings

Of 256 field verdicts: 227 ok, 11 wrong, 9 missing, 9 contestable. The raw JSON gives the per-field reasoning and quoted anchors for every wrong or contestable call.
The review records provision-level gaps and escalations in the raw file. The English/French divergence in s. 67(3.1)(b)-(c) is escalated there. No rules were edited. No material CBCA or provincial securities intersection was identified in this CPP block; federal Income Tax Act treatment of CPP benefits remains outside the packet and was not reviewed.

## Disagreements with earlier runs

Field-level verdicts differ from prior artifacts as follows; differences are recorded for adjudication and are not treated automatically as defects:
- CPP-44-1 actor: OpenAI Codex contestable; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-44-1 overrides: OpenAI Codex wrong; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-45-2 kind: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-45-2 actor: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-45-2 conditions: OpenAI Codex wrong; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-45-2 formula: OpenAI Codex wrong; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-46-1 statement: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-46-2 statement: OpenAI Codex contestable; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-46-2 conditions: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-46-3 statement: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-46-4 amounts: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-46-4 defLinks: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-46-6 conditions: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-46-6 defLinks: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-46-7 statement: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-46-7 defLinks: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-46-8 kind: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-46-8 conditions: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-47 conditions: OpenAI Codex missing; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-48-1 conditions: OpenAI Codex missing; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-48-1 overrides: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-48-2 kind: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-48-2 actor: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-48-2 statement: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-48-2 amounts: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-48-2 overrides: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-48p1 statement: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-48p1 conditions: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-48p2 statement: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-48p2 conditions: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json missing.
- CPP-49 conditions: OpenAI Codex missing; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-49 amounts: OpenAI Codex missing; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-51-1 statement: OpenAI Codex contestable; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-51-1 conditions: OpenAI Codex missing; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-51-1 formula: OpenAI Codex wrong; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-51-1 overrides: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-51-1 defLinks: OpenAI Codex missing; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-60-1 actor: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-60-1 overrides: OpenAI Codex wrong; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-60-2 kind: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-60-2 actor: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-60-2 statement: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-60-2 conditions: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-60-2 overrides: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-65-1 statement: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-67-1 statement: OpenAI Codex contestable; google-gemini-4-hydrogen-2026-12-10.json wrong.
- CPP-67-2 amounts: OpenAI Codex missing; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-67-3-1 statement: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-67-3-1 conditions: OpenAI Codex contestable; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-67-4 conditions: OpenAI Codex missing; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-67-4 overrides: OpenAI Codex wrong; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-68 actor: OpenAI Codex contestable; google-gemini-4-hydrogen-2026-12-10.json ok.
- CPP-68 overrides: OpenAI Codex ok; google-gemini-4-hydrogen-2026-12-10.json contestable.
- CPP-44-1 actor: OpenAI Codex contestable; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-44-1 overrides: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-45-2 kind: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-45-2 statement: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-45-2 conditions: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-45-2 formula: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-46-2 statement: OpenAI Codex contestable; anthropic-claude-fable-5-2-2026-12-11.json wrong.
- CPP-46-3-1 statement: OpenAI Codex contestable; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-46-4 amounts: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json missing.
- CPP-46-4 formula: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-46-4 defLinks: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json missing.
- CPP-46-6 defLinks: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-46-7 statement: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-47 conditions: OpenAI Codex missing; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-48-1 conditions: OpenAI Codex missing; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-48-1 overrides: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-48-2 actor: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-48-2 statement: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-48-2 conditions: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-48p1 formula: OpenAI Codex contestable; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-48p2 formula: OpenAI Codex contestable; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-49 statement: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-49 conditions: OpenAI Codex missing; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-49 amounts: OpenAI Codex missing; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-51-1 statement: OpenAI Codex contestable; anthropic-claude-fable-5-2-2026-12-11.json missing.
- CPP-51-1 conditions: OpenAI Codex missing; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-51-1 amounts: OpenAI Codex missing; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-51-1 formula: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-51-1 defLinks: OpenAI Codex missing; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-60-1 statement: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-60-1 overrides: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-60-2 kind: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-60-2 overrides: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-65-1 statement: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json wrong.
- CPP-66p1-1 statement: OpenAI Codex ok; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-67-2 statement: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json missing.
- CPP-67-2 conditions: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json contestable.
- CPP-67-2 amounts: OpenAI Codex missing; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-67-3-1 conditions: OpenAI Codex contestable; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-67-4 conditions: OpenAI Codex missing; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-67-4 overrides: OpenAI Codex wrong; anthropic-claude-fable-5-2-2026-12-11.json ok.
- CPP-68 actor: OpenAI Codex contestable; anthropic-claude-fable-5-2-2026-12-11.json ok.
- The 2026-12-10 second-reading note reports its findings in aggregate but has no raw per-field verdict file, so a field-by-field comparison cannot be made.

## Not checked

- French version: reviewed across all 32 rules; bilingual EN/FR comparison completed.
- case law: not included in the packet.
- guidance divergence: CRA / ESDC / Service Canada guidance was not reviewed.
- provisions outside the closure: unencoded CPP provisions and Regulations, sibling blocks, QPP, provincial agreements, and external statutes were not fully reviewed.
- versions after the pinned date: not checked (C-8 consolidation 2026-10-20; XML lims:pit-date 2024-12-17).

## Evidence

- Raw verdicts: [openai-codex-2026-12-12.json](openai-codex-2026-12-12.json)
- Main-branch registry records the drafter’s model family as unspecified; this run is filed as second-reading.
