# eta-admin-general: independent verification

- **Block:** eta-admin-general — Administration: general provisions
- **Layer:** cross-family-judge
- **Model family and version:** OpenAI Codex (gpt-6-luna)
- **Same family as drafter?:** No. The `main` registry notes identify Google Gemini as the drafter's family (same family as the recorded second reader).
- **Date:** 2026-12-14
- **Source version:** Excise Tax Act (E-15), Justice Canada XML, lims:pit-date 2026-10-29, English and French; XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`.
- **Statement hash:** `stmt-4f0fd5bf` (verified in the `eta-admin-general` entry in `docs/rules-blocks.json`).

## Scope

All 19 rules and all eight fields per rule (152 field verdicts), judged from the encoded rule records and the complete official EN/FR text for ETA ss. 275, 276, 277 and 277.1. The source packet is [openai-codex-2026-12-14-packet.json](openai-codex-2026-12-14-packet.json).

## Findings

- **Statement — wrong x2:** ETA-277-1 omits the regulation power for matters to be “determined” by regulation and the option to require a prescribed part of a return. ETA-277.1-1 drops “paid as” and “paid or deemed to be paid” qualifications from the defined system.
- **Actor — contestable x1:** ETA-275-2 assigns “the appointing authority authorized by law” to a passive duty that does not identify that actor.
- **Statement — contestable x1:** ETA-275-4 may encode a broader oath/affidavit purpose than the French “exigés” permits; escalated for bilingual resolution.
- **Other fields:** 148 ok; no missing-field verdicts.
- **Gap calls:** Open-textured purposes in ETA-276-1, incorporated Inquiries Act powers, prejudice to effective conduct under ETA-276-6, the four named gaps for ETA-277-2, and the s. 275(4) bilingual scope issue. The raw record states each gap and affected field.
- **Escalations:** (1) ETA-275-2 implied duty bearer; (2) ETA-275-4 shared EN/FR scope. Both include competing readings and quoted bases in the raw file.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: PASS, 0 faults.
- `python3 tools/check_counts.py`: PASS.
- Block quote/override/section/definition-link check run read-only against the source and committed data: 19 rules, 2 override edges (1 encoded, 1 unencoded), 4 definition links; all checks pass.
- `tools/accounting.py`: two unaccounted items, matching the two known false positives documented in the main registry: “deemed” inside ETA-277.1-1's definition and “does not apply” inside ETA-277.1-4's regulation-making power. No accounting vars file exists.
- Comparators and boundary: not applicable; no typed formulas.
- `lake build CaLaw`: PASS (127 jobs, including the block slice). A separate targeted `lake env lean CaLaw/Rules/EtaAdminGeneral.lean` was not completed because the shared LeanLawBar slot remained occupied by another worktree; the full build compiled the slice.

## Against prior runs

The main registry provides aggregate counts for the prior second reading but does not commit its raw field verdicts, so a complete field-level disagreement comparison is unavailable. The prior round-one correction to ETA-277.1-3 is incorporated in the final rule; this run finds its final statement adequate.

## Not checked

- **French version:** checked for all four sections; s. 275(4) divergence escalated.
- **Case law:** not checked; no case extracts were in the packet.
- **Guidance divergence:** not checked; no administrative guidance was in the packet.
- **Provisions outside the closure:** Inquiries Act ss. 4, 5 and 11; ETA s. 123(1) terms; and matters listed as the block's named gaps were not independently read beyond the packet references.
- **Versions after the pinned date:** not checked.

The slice concerns federal GST/HST administration and has no direct CBCA, provincial securities statute, or insolvency provision in its scope.
