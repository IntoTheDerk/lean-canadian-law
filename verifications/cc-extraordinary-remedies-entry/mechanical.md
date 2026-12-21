# Extraordinary remedies entry mechanical record

Retained claim #1403, draft base `049f79313460fc25c3cd5daed8a041bc765c9170`. Final generator and export hashes are pinned in Steward's independent reread.

- `python3 tools/rules_cc-extraordinary-remedies-entry.py` passed. Six rules (one definition kind for scope, one duty, two powers, two prohibitions), one priority edge (marked unencoded), zero definition links, 16 prose conditions, one combination and nine golden theorems. All quote, override-words and section checks passed. Operative Body selection requires the exact four section labels in both languages.
- `python3 tools/accounting.py --rules results/cc-extraordinary-remedies-entry-rules.json --xml <operative English scope packet>` reported six rules and zero unaccounted items at both readings.
- `lake env lean CaLaw/Rules/ExtraordinaryRemediesEntry.lean` passed for both drafts with Lean 4.23.0. Its core dependency and toolchain pin matched the trusted local `law-layer2-steward` build byte for byte. The matching `Rules.olean` was copied to this worktree's Lake directory for the focused run. The full build on the pull-request head is a distinct CI gate.
- `python3 tools/check_golden.py --committed-only` reproduced all committed-file expectations. `python3 tools/check_counts.py` agreed with all recountable CSVs. `python3 tools/check_design_rules.py` reported 87 baseline warnings and zero errors. The generated slice has all six closing theorems and no `sorry` or `native_decide`.
- The five pre-draft expectations and chronology were sealed by SHA-256 before drafting. The checksum still matches the pre-draft record: `4a4331c1ddd2e525cb07e59f3f67bca994ae2cf934248dfedfda89f83c744566`.
