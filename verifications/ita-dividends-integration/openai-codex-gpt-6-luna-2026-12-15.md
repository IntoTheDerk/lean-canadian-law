# Layer 5 adversarial scan: ita-dividends-integration

- **Reviewer of record:** lawyer agent, Layer 5 adversarial re-reading; OpenAI Codex GPT-6 Luna; 2026-12-15.
- **Source:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; Income Tax Act I-3.3, EN/FR `pit-date` 2026-06-18 and `current-date` 2026-10-29. SHA-256 digests are in the JSON artifact.
- **Scope:** Pattern-oriented scan of 223 rule records against the 96 numbered entries in `docs/error-patterns.md`; field verdicts for the 11 Pattern 94 override edges below, based on English rule-packet wording. This is not a complete eight-field review of all 223 rules, and it does not complete the requested provision-by-provision Daoust pass.

## Findings

Pattern 94 applies to 11 `exception` edges. Their words set hypothetical calculations or qualification tests and do not alter the referenced provision. Under `docs/rule-shape.md`, a cross-reference used only as a counterfactual yardstick belongs in the statement or conditions, not `overrides`.

- `DIV-248-DRA` → `112(2.3)`: “if this Act were read without reference to subsection 112(2.3)”
- `DIV-89-1-GRIP` → `123.4(1)`: “if that definition were read without reference to its subparagraphs (a)(i) to (iii)”
- `DIV-89-7` → `89(11)`: “but for an election under subsection (11)”
- `DIV-89-7` → `123.4(1)`: “if that definition were read without reference to its subparagraphs (a)(i) and (ii)”
- `DIV-89-7` → `89(7)`: “if this subsection applied to the payer corporation would be”
- `DIV-129-1B` → `152(4)`: “if that subsection were read without reference to paragraph 152(4)(a)”
- `DIV-186-1` → `111(3)(a)(ii)`: “if subparagraph 111(3)(a)(ii) were read without reference to the words”
- `DIV-186-1` → `111(1)`: “if the corporation had sufficient income for the year”
- `DIV-129-4-FII` → `129(4)`: “every amount of its income, loss, capital gain or capital loss for the year that can reasonably be regarded as being from a source in Canada were nil”
- `DIV-129-4-FII` → `111(1)(b)`: “no amount were deducted under paragraph 111(1)(b) in computing its taxable income for the year”
- `DIV-129-4-FII` → `129(4)`: “this Act were read without reference to paragraph (a) of the definition income or loss in this subsection.”

These are reported as edge-level findings only. Their French wording was not independently checked in this pass. No rule files were changed. No new case-law or guidance authority was used.

**Corporate and securities intersection:** this block concerns corporate status, shares, amalgamations and winding-ups, which may intersect the CBCA and provincial corporate statutes. This pass did not analyze those instruments or provincial Securities Acts.

## Mechanical checks

- `check_golden.py --committed-only`: passed.
- `check_counts.py`: passed.
- `accounting.py`: 223 rules, 510 unaccounted items; the existing registry notes identify these as 492 definition-link lexical/ordinary-language/self-referential/out-of-block items, 9 override triggers, 1 formula item, and 8 fractional-number items, with 0 genuine omissions. This run did not clear those flags.
- `comparators.py` EN/FR: 37 formula rules, 8 unaccounted items; same known nil-floor/comparator phrase flags identified in the registry. Not cleared by this run.
- Boundary generator: 81 theorems over 37 formulas; generated for review, not executed here.
- `lake build CaLaw`: succeeded (151 jobs).
- `lake env lean CaLaw/Rules/DividendsIntegration.lean`: exited 0 with no output.
- `rg` found no `sorry` or `native_decide` in `CaLaw/` or `Rules/`.

## Not checked

French wording for the 11 edge findings; case law; guidance divergence; provisions outside the closure; versions after the pinned date; complete field-by-field review of every rule; full provision-by-provision English/French shared-meaning analysis under *R. v. Daoust*.

This artifact records a bounded adversarial pass. It does not establish that the block is fully re-verified.
