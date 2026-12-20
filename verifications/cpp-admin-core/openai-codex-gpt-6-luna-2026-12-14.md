# Independent verification: cpp-admin-core

- **Model family and version:** OpenAI Codex (GPT-6 Luna / gpt-6-luna)
- **Role:** independent lawyer agent, cross-family judge
- **Review method:** three isolated fresh sittings reviewed rules 1–15, 16–32 and 33–47 against the draft, official EN/FR XML and rule-shape with no registry/prior-verification access. gpt-6.2-sol was unavailable; fresh reviewers used the current gpt-6-luna runner.
- **Date:** 2026-12-14
- **Layer:** cross-family-judge. `main` records the prior second reading as Anthropic Claude / Muse Spark and explicitly says it is the same family as the drafter; OpenAI is a different family.
- **Drafter family:** Anthropic, as recorded by the same-family attribution in the `cpp-admin-core` registry entry on `main`.
- **Claim:** #1082. **Statement hash:** `stmt-2fe5df0d`, as recorded in `docs/rules-blocks.json` on `main`. The live block brief page states a different hash (`stmt-380300e0`); this run uses the registry value required by the review instructions.
- **Source version:** Canada Pension Plan (C-8), English and French Justice Canada XML; `lims:pit-date` 2024-12-17, `lims:current-date` 2026-10-19; laws-lois-xml snapshot `855cdfc6` (2026-11-16).
- **Scope:** 47/47 rules, all 376 fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks). Each rule was reviewed against its official English and French provision text, definition scope, override context, and applicable golden cases. French version checked for all rules.

## Findings

- 342 fields ok; 16 wrong; 10 contestable; 8 missing. 26 rules are ok on all fields; 21 have one or more findings.
- **Kind:** 4 contestable (CPP-97-1, CPP-98-4, CPP-103-1, CPP-107p1).
- **Actor:** 1 contestable (CPP-104p1-1).
- **Statement:** 9 wrong (CPP-91-ADD, CPP-91-BASE, CPP-91-IB, CPP-96-2, CPP-97-4, CPP-106-1, CPP-106-2, CPP-107-1, CPP-107-3); 3 contestable (CPP-96-1, CPP-97-2, CPP-107p1).
- **Conditions:** 8 missing (CPP-96-1, CPP-98-6, CPP-104p1-2, CPP-106-1, CPP-106-2, CPP-107-3, CPP-107-4, CPP-107p1); 1 contestable (CPP-97-2).
- **Overrides:** 5 wrong (CPP-92-3, CPP-97-1, CPP-103-3, CPP-104p1-1, CPP-106-1); 1 contestable (CPP-103-1).
- **Definition links:** 2 wrong, both surplus (CPP-106-1 and CPP-106-2), contrary to s. 104(2)'s express scope limit (pattern 19).
- **Amounts and formula:** no findings.
- The s. 91 definitions omit their Part III scope except for the Minister definition. The s. 97(4) statement omits that ss. 81 and 82 apply with modifications required by the circumstances; conditions in ss. 106(1) and 107(4) omit express limits. Conditions also omit express triggers or purposes in ss. 96(1), 98(6), 104.1(2), and 106(2). The s. 103(3) substitution requires a deeming edge to s. 41(6) (pattern 15). The s. 97(1) “except as provided in this section” clause also needs an exception edge. Section 107.1 has an unresolved English/French divergence about mandatory disposal and is escalated.
- **Gap calls:** Section 2 definitions used in this block (contributor; employee/employer/employment/pensionable employment; self-employed earnings; prescribed; Social Insurance Number/Card; officer/office; benefit/pension; Record of Earnings; year); Canada Pension Plan Investment Board Act; ss. 80/80(1) agreement consequences; ss. 81/82 reconsideration and appeal machinery; Financial Administration Act schedules; prescribed forms and manner under the Canada Pension Plan Regulations; and offence-specific punishment supplied by the underlying offence provision. The raw file states each definition’s scope words and source.
- **Escalations:** kind/edge treatment of ss. 97(1), 98(4), and 103(1), and the bilingual effect of s. 107.1. No adjudication is claimed for the unresolved s. 107.1 point.
- **Bilingual:** 40 rules agree; 6 diverge with a shared meaning recorded; s. 107.1 remains unresolved. No case-law extracts or administrative guidance were in the packet.

## Comparison with prior run

This run agrees with Gemini Neon on missing override edges in ss. 92(3), 103(3), 104.1(1), and 106(1), and surplus definition links in s. 106(1) and (2). It adds a missing s. 97(1) exception edge. Other disagreements concern the s. 91 Part-scope chapeau, conditions in ss. 96(1), 98(6), 104.1(2) and 106(2), the s. 104.1(1) actor scope, the editorial parenthetical in s. 96(1), extra context in s. 96(2), the s. 97(2) trigger structure, the mixed kind in s. 98(4), the s. 106(1) commissioner-power scope, and the unresolved s. 107.1 bilingual effect. The complete rule-by-rule comparison is in the raw record.

## Mechanical layers

- Block checker: pass; 47 rules, 4 override edges (2 resolved, 2 unencoded), 38 definition links; quote, override-word and section checks pass.
- `check_golden.py --committed-only`: pass, 0 faults.
- `check_counts.py`: pass.
- `accounting.py`: 11 flags (7 D1, 4 T1), itemized in the raw record. The D1 flags are the registry-documented scope/packet-selection false positives. Three external-law T1 flags match missing edges in ss. 92(3), 104.1(1) and 106(1); the s. 107.1 donor-terms flag is not an edge to another provision. Manual review also found the s. 103(3) deeming edge absent.
- Comparator accounting, boundary suite and properties: not applicable; 0 typed formulas.
- `lake build CaLaw`: passed (127 jobs).
- `lake env lean CaLaw/Rules/CppAdminCore.lean`: passed.

No intersection with the CBCA or provincial Securities Acts was identified in this block.

## Not checked

- French version: checked.
- Case law: not checked; no case extracts in the packet.
- Guidance divergence: not checked; no guidance packet was supplied.
- Provisions outside the closure: not checked beyond the named gaps and cross-references listed above.
- Versions after the pinned date: not checked.

## Evidence

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-14.json](openai-codex-gpt-6-luna-2026-12-14.json)
- Registry entry: present in the branch's `cpp-admin-core` verifications array.
