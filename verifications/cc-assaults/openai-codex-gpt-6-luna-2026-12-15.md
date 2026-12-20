# Verification: cc-assaults

- **Layer:** second-reading. The `cc-assaults` entry on `main` does not record the drafter’s model family, so this run cannot be classified as cross-family.
- **Reviewer of record:** independent lawyer agent; OpenAI Codex, GPT-6 Luna.
- **Date:** 2026-12-15.
- **Statement hash:** `stmt-fc509f1b`, as recorded in `docs/rules-blocks.json` on `main` for claim #974. The block webpage has a different hash; the registry is authoritative for this filing.
- **Source version:** Criminal Code (C-46), consolidated 2026-07-22; Justice Canada `laws-lois-xml` commit `37bd482b1bbcff2da542853f6b14c7cf5b6f836f`; LIMS point-in-time 2026-07-18; current-to 2026-07-21; English and French. EN SHA-256: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`. FR SHA-256: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.

## Scope

All 40 rules and all eight required fields (320 field verdicts), with an English/French comparison for each rule. The per-rule packet contains the rule data, full official section text in both languages, LIMS section metadata, direct definition links and their dependency rules, override neighborhood, six golden assertions, named gaps, and the current error-pattern library. No case extracts are available in this block packet.

The source snapshot is current to 2026-07-21. The XML shows s. 268.1(1)-(2) in force from 2026-06-15 and current s. 269.01(1) in force from 2026-07-15. The packet records both sides of those boundaries; it makes no claim for conduct before either commencement date. It does not decide event-specific savings, transitional applications, or the earlier wording of s. 269.01(1). Later versions are not reviewed.

## Findings

- **293 ok, 14 missing, 11 contestable, 2 wrong** across the 320 required fields.
- **Actor:** one wrong (`CC-270.03`, court named instead of the person who must serve the sentence); two contestable (the English/French actor scope in `CC-269.1-1` and its penalty rule `CC-269.1-1P`).
- **Statement:** five contestable: the s. 2 French gloss note, s. 269.1(4) evidence exception, s. 270.02 description, consecutive-sentence scope in s. 270.03, and weapon definition in s. 270.1(2). The s. 269.1 actor-language issue is recorded under actor and escalated separately for the substantive and penalty rules.
- **Conditions:** 14 missing scope or trigger entries (`CC-2-PO`, `CC-2-PUBO`, `CC-265-3`, `CC-268-3`, `CC-268-4`, `CC-268.1-1`, `CC-268.1-2`, `CC-269.01-EMPLOYEE`, `CC-269.01-VEHICLE`, `CC-269.1-OFFICIAL`, `CC-269.1-TORTURE`, `CC-270.02`, `CC-270.03`, `CC-270.1-2`; patterns 30, 32 and 42); two contestable (`CC-269.1-4`, `CC-270-1`).
- **Overrides:** two contestable edge targets (ss. 268(4) and 269.1(3)).
- **Definition links:** one wrong surplus-link set on the penalty-only `CC-270.02-P` (pattern 19).
- **Quote span:** eight additional source-coverage findings, recorded separately because `quote` is not one of the eight verdict fields. These include quotes that stop before operative alternatives or conditions restated in the rule.
- **Bilingual escalations:** seven bilingual escalations across six distinct scope questions: actor scope in s. 269.1(1) (recorded for both the offence and penalty rules); the purpose-list structure in the torture definition; the evidence exception in s. 269.1(4); the rescue limb in s. 270(1)(c); “same event or series of events” versus “les mêmes faits” in s. 270.03; and the weapon definition in s. 270.1(2). Two further escalations concern override target scope in ss. 268(4) and 269.1(3).

The record does not treat absent definitions from `cc-assaults`’ own JSON as missing links where the target resolves in a declared dependency slice. The s. 2 external-legislation, s. 445.01(4), and case-law gaps are recorded against affected rules.

## Prior run comparison

The registry records one earlier Kimi K3 cross-family run and summarizes its corrections, but contains no raw field verdict artifact. Its field-by-field disagreements cannot be reconstructed. This run’s comparative English/French pass covers an item that earlier run listed as not checked; case law, guidance divergence, referenced provisions outside the closure, and versions after the pinned date remain unchecked.

## Not checked

- French version: a full independent French-only encoding audit (the rule-by-rule EN/FR comparison was completed).
- Case law beyond the named gap calls; the packet contains no case extracts.
- Guidance divergence.
- Provisions outside the closure, including external Acts referenced by s. 2.
- Versions after the pinned date.

## Mechanical layers

- `python3 tools/rules_cc-assaults.py`: **40 rules (15 definitions), 6 override edges (4 resolved inside the block, 2 marked unencoded), 39 defLinks, 3 combination theorems; all quote, override-word and section checks pass.**
- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- No `tools/accounting-vars-cc-assaults.json` exists; no typed formulas. Accounting variables, comparator checks, boundary suites and formula properties are not applicable. The registry’s four documented weapon-link accounting flags are known false positives because they infer s. 270.1(2)’s local weapon definition outside its scope.
- `lake build CaLaw`: running under the LeanLawBar single-build throttle; result will be added before filing.

No CBCA or provincial Securities Act intersection was identified in this Criminal Code block.

## Artifacts

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-15.json](openai-codex-gpt-6-luna-2026-12-15.json).
- Per-rule packet: [openai-codex-gpt-6-luna-2026-12-15-packet.json](openai-codex-gpt-6-luna-2026-12-15-packet.json).


The available model list did not include `gpt-6.2-sol`, so an isolated second reader on the same runner model reviewed the disputed packets using draft data, statutory text and the rule-shape contract only. The second reader confirmed the s. 269.1 actor-language asymmetry, confirmed the s. 270.03 actor finding and its bilingual condition difference, and found the CC-2-PO link surplus on CC-270.02-P. On s. 268(4), the corrected text “For the purposes of this section and section 265” leaves the 268(1) target contestable unless the edge convention treats it as a section-level proxy. Outcomes and quoted bases are recorded in the raw JSON.
