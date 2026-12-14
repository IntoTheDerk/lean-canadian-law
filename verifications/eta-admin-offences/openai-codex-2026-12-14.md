# Cross-family verification: eta-admin-offences

- **Agent role:** independent lawyer agent / cross-family judge
- **Model family and version:** OpenAI Codex (GPT-6 Luna runner)
- **Date:** 2026-12-14
- **Source version:** Excise Tax Act (E-15), Justice Canada XML, `lims:pit-date="2026-10-29"`, English and French
- **Drafter family:** Google Gemini, recorded in the `eta-admin-offences` registry notes on `upstream/main`; this run is cross-family.
- **Claim and statement hash:** claim issue #1092; `stmt-4f0fd5bf` as recorded in the block entry on `upstream/main`.

## Scope and findings

All 24 rules and all eight fields were judged against the official EN/FR XML, the rule-shape contract, and the error-pattern library: 192 field verdicts total.

- Wrong: 0
- Missing: 0
- Contestable: 2 fields on `ETA-332-2` (actor and statement)
- Escalations: 1, the granularity/actor question for `ETA-332-2`, referred for Layer 6 adjudication
- Gap calls: meanings depending on case law or on ETA provisions outside this block remain expressly identified in the raw record.

`ETA-332-2` permits an information or complaint for one or more offences, and then separately says that no information, complaint, warrant, conviction or other proceeding is objectionable or insufficient on that ground. The rule's actor fits the first clause but may not fit the wider second clause. The statement combines both consequences. This is contestable as a rule-shape issue, not a confirmed substantive error.

## Mechanical checks

- `python3 tools/check_golden.py --committed-only`: PASS; no faults moved to the table class.
- `python3 tools/check_counts.py`: PASS.
- `python3 tools/accounting.py --rules results/eta-admin-offences-rules.json --xml src-data/laws-lois-xml/eng/acts/E-15.xml`: PASS; 24 rules, 0 unaccounted items.
- `python3 tools/comparators.py --rules results/eta-admin-offences-rules.json --xml-en src-data/laws-lois-xml/eng/acts/E-15.xml --xml-fr src-data/laws-lois-xml/fra/lois/E-15.xml`: PASS; 0 formula rules, 0 unaccounted items. Boundary checking is not applicable because this block has no typed formulas.
- `lake build CaLaw` via the LeanLawBar shim: PASS; build completed successfully (127 jobs), with existing warnings.

## Earlier run comparison

The prior same-family second reading summarized no final defects on its second pass. This independent reading concurs on the other 23 rules and raises the `ETA-332-2` actor/statement contestability for adjudication. The earlier run had not recorded the drafter's family as cross-family work; the registry now records Google Gemini as the drafter.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure, apart from the express gap calls in the raw record
- Versions after the pinned date

The French version was checked for all 24 rules. There is no CBCA or provincial securities statute intersection identified in this ETA offences block.

## Artifacts

- Raw verdicts: [openai-codex-2026-12-14.json](openai-codex-2026-12-14.json)
- Official text packet: [packet-2026-12-14.json](packet-2026-12-14.json)
