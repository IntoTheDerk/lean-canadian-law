# Independent verification: ei-special-benefits

**Reviewer:** lawyer agent, independent verification run — OpenAI Codex (GPT-6).  **Date:** 2026-12-12.  **Layer:** second-reading; `upstream/main` does not record the drafter’s model family.

**Source:** Employment Insurance Act (E-5.6), Justice Canada XML snapshot 855cdfc (pit date 2026-06-18), English and French. **Statement hash:** `stmt-c065f679`.

## Scope

Reviewed all 35 rules and 280 fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks). The English and French text was compared for each rule. The statutory packets were limited to the pinned E-5.6 XML, the encoded rules and closure, the block dependency, the golden cases, docs/rule-shape.md, and docs/error-patterns.md.

## Mechanical layers

- Block checker: 35 rules; 44 override edges (33 encoded, 11 unencoded); quote, override-word, section, defLink, and formula checks pass.
- Golden corpus: PASS (committed-only). Counts: PASS.
- Accounting: 35 rules, 0 unaccounted items. No block-specific accounting vars file exists.
- Comparator scan: 5 typed formula rules, 14 C1 flags (EN/FR). These are the documented week-count cap false positives for this block.
- Boundary suite: 34 theorems passed. Targeted slice Lean check passed.
- Full `lake build CaLaw`: PASS (91 jobs) at revision `de8a872`; the worktree was subsequently fast-forwarded to current `upstream/main` while assembling the verification. The EI slice built in that run. No `sorry` or `native_decide` found in `CaLaw/` or `Rules/`.

## Findings

Field verdicts: 239 ok, 4 wrong, 16 missing, 21 contestable.

Wrong fields: EIA-23.2-3 statement and EIA-23.3-3 statement (the period descriptions compress the alternative start trigger and exhaustion endpoint); EIA-23.2-8 formula and EIA-23.3-6 formula (the statute governs remaining weeks and agreement or prescribed allocation, not the encoded two-claimant lesser-sum expression). Missing fields include EIA-21-1/EIA-22-1/EIA-22-2/EIA-23-1/EIA-23.1-2/EIA-23.2-1/EIA-23.3-1 definition links, the EIA-22-1 subsection 22(4) edge, and omitted certificate/period conditions in ss. 23.2(1), (3), (6), and 23.3(1), (3). Full field results and anchors are in the [raw verdict JSON](openai-codex-gpt-6-2026-12-12.json).

Gap calls identify the unencoded companion subsections and regulations, the 78-week parental extension conditions, and the Part VII.1 cross-references. The formulas for shared weeks in ss. 23(4) and 23.1(8)–23.3(6) are contestable where they project multiple-claimant allocation onto two input variables; the 3+ claimant limit is disclosed.

No CBCA or provincial Securities Act intersection was identified in this federal EI block.

## Disagreements with prior runs

After completing this run, I compared its verdict statuses with the prior raw records. The full list of rule-field status differences is recorded in `priorDisagreements` in the JSON:

- **google-gemini-4-hydrogen-2026-12-10: 76 field-level status differences.**
  - EIA-12-3: statement (contestable → ok)
  - EIA-12-4: defLinks (missing → ok)
  - EIA-12-4-01: defLinks (missing → ok)
  - EIA-12-4-1: statement (contestable → ok), defLinks (missing → ok)
  - EIA-21-1: defLinks (ok → missing)
  - EIA-22-1: defLinks (ok → missing)
  - EIA-22-2: overrides (missing → ok), defLinks (ok → missing)
  - EIA-22-6: kind (ok → contestable), overrides (contestable → ok), defLinks (missing → ok)
  - EIA-23-1: conditions (contestable → ok), overrides (missing → ok), defLinks (ok → missing)
  - EIA-23-ELECT: statement (ok → contestable), defLinks (missing → ok)
  - EIA-23-FIRST: kind (wrong → ok), actor (wrong → contestable), conditions (contestable → ok), overrides (contestable → ok)
  - EIA-23-2: statement (ok → contestable), amounts (ok → contestable), overrides (missing → ok)
  - EIA-23-4-STD: kind (contestable → ok), actor (contestable → ok), conditions (contestable → ok), amounts (contestable → ok), defLinks (missing → ok)
  - EIA-23-4-EXT: kind (contestable → ok), actor (contestable → ok), conditions (contestable → ok), amounts (contestable → ok), defLinks (missing → ok)
  - EIA-23.1-2: statement (wrong → ok), overrides (missing → ok), defLinks (ok → missing)
  - EIA-23.1-4: statement (contestable → ok), overrides (missing → ok)
  - EIA-23.1-5: kind (wrong → ok), overrides (wrong → ok), defLinks (missing → ok)
  - EIA-23.1-8: statement (wrong → ok), overrides (contestable → ok)
  - EIA-23.2-1: statement (ok → contestable), conditions (contestable → missing), overrides (missing → contestable), defLinks (ok → missing)
  - EIA-23.2-3: statement (contestable → wrong), conditions (ok → missing), overrides (missing → contestable)
  - EIA-23.2-6: conditions (contestable → missing), overrides (ok → contestable), defLinks (missing → ok)
  - EIA-23.2-8: kind (contestable → ok), statement (ok → contestable), conditions (contestable → missing), formula (contestable → wrong)
  - EIA-23.3-1: conditions (contestable → missing), overrides (missing → contestable), defLinks (ok → missing)
  - EIA-23.3-3: statement (contestable → wrong), conditions (ok → missing), overrides (missing → contestable)
  - EIA-23.3-6: kind (contestable → ok), statement (ok → contestable), conditions (contestable → missing), formula (contestable → wrong)
  - EIA-23.3-8: actor (wrong → contestable), overrides (ok → contestable), defLinks (missing → ok)
  - EIA-24-1: statement (ok → missing), conditions (contestable → ok)
  - EIA-153.1-1: statement (ok → contestable), conditions (contestable → ok), overrides (ok → contestable)

- **anthropic-claude-fable-5-2-2026-12-11: 56 field-level status differences.**
  - EIA-12-4: conditions (contestable → ok), defLinks (missing → ok)
  - EIA-12-4-01: defLinks (missing → ok)
  - EIA-12-4-1: overrides (contestable → ok), defLinks (missing → ok)
  - EIA-21-1: conditions (contestable → ok), defLinks (ok → missing)
  - EIA-22-1: conditions (contestable → ok), overrides (ok → missing), defLinks (ok → missing)
  - EIA-22-2: defLinks (ok → missing)
  - EIA-22-6: kind (ok → contestable), overrides (contestable → ok), defLinks (missing → ok)
  - EIA-23-1: conditions (contestable → ok), defLinks (ok → missing)
  - EIA-23-ELECT: defLinks (missing → ok)
  - EIA-23-FIRST: kind (contestable → ok), actor (ok → contestable)
  - EIA-23-2: amounts (ok → contestable)
  - EIA-23-4-STD: amounts (contestable → ok), formula (ok → contestable), defLinks (missing → ok)
  - EIA-23-4-EXT: amounts (contestable → ok), formula (ok → contestable), defLinks (missing → ok)
  - EIA-23.1-2: defLinks (ok → missing)
  - EIA-23.1-5: kind (contestable → ok)
  - EIA-23.1-8: statement (wrong → ok), formula (ok → contestable)
  - EIA-23.2-1: statement (ok → contestable), conditions (ok → missing), overrides (ok → contestable), defLinks (ok → missing)
  - EIA-23.2-3: statement (ok → wrong), conditions (ok → missing)
  - EIA-23.2-6: conditions (ok → missing), defLinks (missing → ok)
  - EIA-23.2-8: statement (ok → contestable), conditions (ok → missing), formula (ok → wrong)
  - EIA-23.3-1: statement (ok → contestable), conditions (ok → missing), overrides (ok → contestable), defLinks (ok → missing)
  - EIA-23.3-3: statement (ok → wrong), conditions (ok → missing)
  - EIA-23.3-6: statement (ok → contestable), conditions (ok → missing), formula (ok → wrong)
  - EIA-23.3-8: actor (ok → contestable), overrides (ok → contestable), defLinks (missing → ok)
  - EIA-24-1: statement (ok → missing)
  - EIA-153.1-1: statement (ok → contestable), overrides (ok → contestable)

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

French version was reviewed for all 35 encoded rules.

## Reviewer of record

Agent role: lawyer agent, independent verification run. Model family and version: OpenAI Codex (GPT-6). Date: 2026-12-12. Source version: Employment Insurance Act (E-5.6), Justice Canada XML snapshot 855cdfc (pit date 2026-06-18), English and French.
