# Evidence B mechanical checks

Claim #1384. Baseline federal revision `91875a2fd98a393ef79634d9cdd722c8b5236468`. All commands below examined the worktree with the independently reviewed rules export. The separate bilingual readings are in [initial review](second-reading-initial.md) and [final review](second-reading-final.md).

- `python3 tools/rules_cc-attendance-evidence-b.py` passed with 11 rules, 7 edges (0 resolved to another record, 7 marked unencoded), 0 definition links, 37 prose conditions, 6 combinations and 10 golden theorems. All quote, override-words and section checks passed.
- `python3 tools/accounting.py --rules results/cc-attendance-evidence-b-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml` passed with 11 rules and 0 unaccounted items.
- `lake env lean CaLaw/Rules/AttendanceEvidenceB.lean` passed with Lean 4.23.0. For the local targeted check, `CaLaw/Rules.lean` and `lean-toolchain` were compared byte for byte with the trusted local build at worktree `meaning-pilot-cc`. Its matching `Rules.olean` was copied into this worktree's untracked Lake build directory. The slice also passed with the same module supplied through a process-local Lean search path.
- `python3 tools/check_golden.py --committed-only` passed all committed-file expectations. `python3 tools/check_counts.py` passed all recountable CSV totals.
- `python3 tools/check_design_rules.py` reported 81 baseline warnings and 0 errors. The new slice includes all six closing theorems and contains no `sorry` or `native_decide`.
- The [federal baseline build](https://github.com/richardsondx/lean-canadian-law/actions/runs/49939047590) passed. The full pull-request build is a separate CI gate. No typed formula or typed boundary result is claimed.
