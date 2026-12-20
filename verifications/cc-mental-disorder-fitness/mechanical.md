# Fitness to stand trial mechanical record

Claim #1435. Drafter: OpenAI Codex, 2026-12-16. Source: Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, point-in-time 2026-07-18. All rule quotes and provisions were checked against both source files.

- `python3 tools/rules_cc-mental-disorder-fitness.py`: `C-46 cc-mental-disorder-fitness: 27 rules {'definition': 4, 'duty': 12, 'permission': 2, 'power': 8, 'prohibition': 1}; 1 edges (1 resolved, 0 marked unencoded); 43 definition links; 44 prose conditions; 1 combinations; 5 golden theorems`; `all bilingual provision, quote and section checks pass`.
- `python3 tools/accounting.py --rules results/cc-mental-disorder-fitness-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: `accounting: 27 rules, 0 unaccounted items`.
- `python3 tools/check_golden.py --committed-only`: `GOLDEN CHECK PASSED: every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`.
- `python3 tools/check_counts.py`: `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`.
- `python3 tools/check_design_rules.py`: `design-rules: 87 warning(s), 0 error(s)`. No warning names this block or its generator. Warnings concern existing repository entries.
- `rg -n '\b(sorry|native_decide)\b' CaLaw` and the corresponding scan of `Rules/`: no hits.
- `"$LEANLAWBAR_LAKE_SHIM" env lean CaLaw/Rules/CcMentalDisorderFitness.lean`: exit 0, no output.
- `"$LEANLAWBAR_LAKE_SHIM" build CaLaw`: `Build completed successfully (196 jobs).` Existing deprecation/linter warnings appeared in core and unrelated property modules; the build exited 0.
- No typed formulas are present. Comparator, boundary-suite and formula-property checks are therefore `not-applicable`; there is no comparator or arithmetic output to claim.
