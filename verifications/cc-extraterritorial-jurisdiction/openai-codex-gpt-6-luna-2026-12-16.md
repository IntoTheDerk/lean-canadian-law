# cc-extraterritorial-jurisdiction: adversarial bilingual verification, 2026-12-16

- **Block:** `cc-extraterritorial-jurisdiction` (Criminal Code (C-46))
- **Reviewer of record:** Layer 5 adversarial bilingual EN/FR verifier; OpenAI Codex GPT-6 Luna
- **Date:** 2026-12-16
- **Source version:** Criminal Code (C-46), C-46.xml, English and French; `lims:pit-date` 2026-07-18, `lims:current-date` 2026-07-21; `src-data/laws-lois-xml`
- **Scope:** all 49 rules and 392 fields, with English/French comparison for every provision; every numbered error pattern currently in `docs/error-patterns.md` (1–98) screened.
- **Raw verdicts:** [openai-codex-gpt-6-luna-2026-12-16.json](openai-codex-gpt-6-luna-2026-12-16.json)

## Result

| Verdict | Fields |
|---|---:|
| ok | 335 |
| wrong | 46 |
| missing | 5 |
| contestable | 6 |

The wrong verdicts include the repeated Pattern 95 defect: 37 statements append the non-operative phrase `Prose conditions marked debt (Design Plan v2).` The remaining findings include omitted statutory prerequisites, branch limits and defined-term links; surplus links; and three backwards `subjectTo` edges. Four bilingual scope questions are escalated. The complete per-rule/per-field verdicts and quote anchors are in the JSON artifact.

## Substantive findings

- **CC-7-2:** conditions omit the repeated double-criminality test in paragraphs (b)–(e) and the alternative Canadian-registered-aircraft test in (a).
- **CC-7-2.1:** surplus links to aircraft-flight and aircraft-service definitions.
- **CC-7-2.2:** statement omits ships “scheduled to navigate,” broadening its scope; the conditions retain this limit.
- **CC-7-2.31 and CC-7-2.36:** EN “threatens” and FR “porte atteinte” leave the actual-effect question unresolved.
- **CC-7-2.33, CC-7-2.37 and CC-7-4.3:** the consent rules make prosecution conditional on consent; their `subjectTo` edges point backwards to offence provisions.
- **CC-7-2.34-AGR and CC-7-2.38-AGR:** missing in-block links to the Space Station and Lunar Gateway definition rules.
- **CC-7-2.38-FE:** statement omits that the MOU or implementing arrangement must be entered into to carry out the Agreement.
- **CC-7-3 and CC-7-3.71:** missing links or named gaps for Criminal Code defined terms.
- **CC-7-3.1:** statement and conditions omit the act or omission the actor intends to cause under paragraph (d).
- **CC-7-3.72 and CC-7-3.73:** statement/conditions compress the ship and aircraft nexuses and omit branch-specific limits on compulsion. Paragraph 7(3.73)(f) also diverges materially between EN and FR as to which act is against the facility.
- **CC-7-3.74 and CC-7-3.75:** external definition dependencies should be recorded as gaps.
- **CC-7-6:** EN is conjunctive (“tried and dealt with”), FR is disjunctive; the narrower shared scope is both, which the encoding states.
- **CC-7-8-INFLIGHT:** missing link to the in-block definition of “flight.”
- **CC-7-10 and CC-7-11:** evidentiary effect does not fit a listed rule kind cleanly. CC-7-11 also omits the paragraph (c) limit that Canada be involved in the armed conflict. Paragraph (b)’s certificate scope differs between EN and FR.

## Bilingual escalations

1. **CC-7-2.31 and CC-7-2.36:** whether French “porte atteinte” requires actual impairment beyond an English threat.
2. **CC-7-3.73(f):** EN places the Canadian facility as the target of the intended 83.02 act; FR makes the financing act itself against the facility.
3. **CC-7-11(b):** EN concerns whether the agreement was in force and Canada was a party; FR concerns application in Canada and Canadian participation.

CC-7-6 is recorded as diverge/shared meaning (both tried and dealt with), not escalated. The earlier Claude report marked the CC-7-3.73 override phrase wrong. The current checkout contains the corrected subsection-local wording from commit `ff9c87ff`, matching the XML.

## Error-pattern sweep

All 98 numbered library entries were screened. Applicable findings: **17** (definition-link closure), **19** (surplus link), **24** (bilingual alert), **32/49** (omitted statutory prerequisites), **50** (branch-specific limits), **59** (compressed ship class), **63** (historical quote mismatch, fixed in current data), **75** (edge direction), **86** (branch tests compressed), **89** (operative qualifier), and **95** (editorial commentary in 37 statements). Pattern 94 is only a borderline analogy for using plain cross-references as override words. Patterns 1–12 are structural-ingestion checks; formula patterns are not applicable because the block has no typed formulas. Other screened patterns had no additional instance in this slice; detailed grouping is in the JSON.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/accounting.py --rules results/cc-extraterritorial-jurisdiction-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: 20 unaccounted items. The report separates confirmed in-block gaps and surplus links from external/transitive mentions.
- `python3 tools/comparators.py ...`: 0 typed-formula rules; not applicable.
- `python3 tools/boundary.py ...`: 0 theorems over 0 formula rules; not applicable.
- `lake build CaLaw`: queued under the LeanLawBar shared build throttle; no competing build was started at report preparation.

## Gap calls and not checked

Definition dependencies outside this slice include C-46 ss. 2 and 83.01(1), the s. 431 property class, Aeronautics Act and other Acts of Parliament registration/qualification rules, and the separate crew-member definition. The effect of proceedings instituted without Attorney General consent is not specified in s. 7.

Not checked: case law, guidance divergence, provisions outside the definition closure, and versions after the pinned date (`lims:pit-date` 2026-07-18). Comparator accounting, boundary suites and properties are not applicable because this block has no typed formulas.

No CBCA or provincial Securities Act intersection was identified. This Criminal Code slice has no corporate tax, securities, GST/HST or insolvency rule content.
