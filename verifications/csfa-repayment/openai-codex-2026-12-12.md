# Verification run: `csfa-repayment` — OpenAI Codex

- **Block:** `csfa-repayment` (Repayment: interest and deferral)
- **Statement hash:** `stmt-76d3d9af`
- **Layer:** `cross-family-judge`
- **Reviewer of record:** independent lawyer agent, OpenAI Codex, GPT-6 Luna
- **Same family as drafter?:** no
- **Drafter's family on upstream/main:** Cursor Grok 4.7 (xAI), recorded in the block's `notes` field in `docs/rules-blocks.json`
- **Date:** 2026-12-12
- **Source version:** laws-lois-xml snapshot `855cdfc`; Canada Student Financial Assistance Act (S-22.7), EN/FR `lims:pit-date 2026-03-26`

## Scope

- **Rules judged:** 39 of 39
- **Fields judged:** 312 of 312 (kind, actor, statement, conditions, amounts, formula, overrides, defLinks)
- Each packet includes the full host-section text in both languages, the encoded rule, linked definition records, the block override neighbourhood, golden lookup, rule-shape contract, and error-pattern library. Cross-referenced s. 8 and s. 20.1 texts are attached to the full-time-student definition packet because its usage list names those sections.

## Mechanical layers

- `tools/rules_csfa-repayment.py`: 39 rules, 22 defined terms, 4 override edges (0 resolved inside block, 4 marked unencoded); quote, override-words, and section checks pass.
- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- `tools/accounting.py`: 39 rules, 0 unaccounted items.
- `tools/comparators.py`: 0 formula rules, 0 unaccounted items.
- `tools/boundary.py`: not applicable; no typed formulas.
- `lake build CaLaw`: succeeded (89 jobs).
- `lake env lean CaLaw/Rules/CsfaRepayment.lean`: succeeded.
- `sorry` / `native_decide` scan in `CaLaw/` and `Rules/`: clean.

## Findings

- **Counts:** 299 ok, 5 wrong, 0 missing, 8 contestable fields; 0 anchor failures.
- **Wrong:** `CSFA-D-FT-STUDENT.statement` omits its uses in ss. 8(2) and 20.1(2); `CSFA-7-1.1.kind` uses unsupported `saving`; `CSFA-9-2.conditions` omits the regulated borrower class and adds a tautology; `CSFA-9.2-2.kind` uses unsupported `applicationGate`; `CSFA-9.2-2.overrides` omits the `subjectTo` gate edge to s. 9.2(1).
- **Contestable:** `CSFA-D-MINISTER.statement` (EN/FR criterion), `CSFA-D-PRESCRIBED.statement` (no corresponding French local definition), `CSFA-8-1.conditions` and `CSFA-8-2.conditions` (last-day boundary), and `CSFA-9.1.kind`, `.actor`, `.statement`, `.conditions` (English institution-side duty versus French Minister-side access right).
- **Escalations:** three bilingual issues: the Minister definition, the French treatment of “prescribed”, and s. 9.1's access right/duty formulation. Each carries both readings and quoted bases in the raw record. The two payment-deferral endpoint questions are also recorded with both textual readings.
- **Gap calls:** regulations and prescribed meanings; Canada Student Loans Act meanings for pre-commencement loan years; CSFA s. 15(1)(j)/(k.1)-(k.3); Privacy Act s. 3; historical s. 7 paragraphs and BIA 2019 s. 325 commencement; and the forgiveness amount are identified rule-by-rule in the raw record.

## Against prior runs

- `CSFA-7-1.1.kind`: this run finds the unsupported kind wrong; an earlier cross-family run recorded it as contestable.
- `CSFA-8-1.conditions` and `CSFA-8-2.conditions`: this run records the final-day boundary as contestable; earlier runs differed on whether the inclusive condition is acceptable.
- `CSFA-9.2-2.kind` / `.overrides`: this run finds the unsupported gate kind wrong and the gate edge missing; earlier runs described the kind as contestable and differed on the edge.
- The full-time-student usage-list defect and the s. 9.2(1) borrower-class issue were also found in prior readings; those findings agree.

## Not checked

- **French version:** checked on all 39 rules; three bilingual questions escalated.
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date

## Evidence

- **Raw verdict file:** [openai-codex-2026-12-12.json](openai-codex-2026-12-12.json)
- **Rule packets:** [openai-codex-2026-12-12-packets.json](openai-codex-2026-12-12-packets.json)
- **Registry entry added:** yes

This run judges only. It does not modify the encoded rules. No CBCA or provincial securities statute intersection arises in this federal student-assistance block.
