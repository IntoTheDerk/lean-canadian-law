# Independent verification: eta-admin-return-interest

- **Layer:** cross-family-judge (Layer 4)
- **Reviewer of record:** independent cross-family lawyer agent — OpenAI Codex, gpt-6-luna
- **Date:** 2026-12-15
- **Drafter family:** Grok, recorded in the block notes on `main`; this judge is from a different model family.
- **Source:** Excise Tax Act (E-15), Justice Canada snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; English and French, LIMS pit date 2026-10-29, consolidation 2026-10-30. EN SHA-1 `aaef44c075d96b0eb23dd94224b85d05810ee29f`; FR SHA-1 `8f9648c7cb56c75e11700c73fab7296c20a39784`.
- **Statement hash:** `stmt-4f0fd5bf` (verify in `docs/rules-blocks.json`).

## Scope and method

Judged all 22 rules and all eight fields (176 field judgments), reading the official English and French provision text for every rule. The separate isolated reading was performed by a fresh subagent on the same runner family because gpt-6.2-sol was unavailable; it saw only the draft data, EN/FR statutory text, and `docs/rule-shape.md`. The packet hashes match the pinned official checkout.

The block is federal ETA administration. No intersection with the CBCA or provincial Securities Acts was identified.

## Findings


| Field | Findings |
|---|---:|
| statement | 20 wrong, 2 contestable |
| defLinks | 4 missing, 1 wrong, 1 contestable |
| overrides | 1 wrong, 6 contestable |
| conditions | 3 missing, 4 contestable |
| actor | 2 contestable |
| amounts | 1 wrong |
| kind | 1 contestable |

The main statement defect is reviewer commentary embedded in the encoded proposition, including “Prose conditions marked debt,” outside-block dependency notes, and explanations of the formula implementation. This conflicts with the statutory words and matches error-pattern 46 on reviewer commentary embedded in statements. ETA-278-01 and ETA-278.1(1) carry bilingual scope questions. Other findings include the unrelated electronic-filing link on ETA-279-B, missing links to in-closure definitions used by ETA-280(1.1) and ETA-280(4.01), incomplete s. 280 override/deeming edges, absent conditions for the triggers in s. 280(3) and s. 280.3, and the $25 ceiling mislabeled as a minimum in ETA-280.2.

### Gap calls and escalations

External dependencies include ETA ss. 123, 221, 225, 228(2.1), 237(1), 238(2.1), 264 and 281; Bank Act s. 524(2); prescribed rates and classes; FAA s. 155.1; and Part II of the Interest and Administrative Charges Regulations. The raw record identifies which judgments those gaps limit.

Escalations concern the s. 280(1) “Subject to this section” self-target; the bilingual wording of s. 280(4.01); the scope/definition treatment of “prescribed” in ETA-278-1; the compound s. 280.3 kind; and the full trigger and timing carried by the s. 280.3 edges. Exact readings and statutory anchors appear in the JSON.

## Disagreements with earlier filed reads

Comparison was made after this run was written. There are 139 field-status differences against the four earlier item-level OpenAI Codex verdict files present in this worktree; the raw JSON itemizes each as prior artifact, rule, field, prior verdict, and this verdict. The main difference is that this read finds reviewer or implementation commentary embedded in the statement for 20 rules. It also finds several missing conditions and definition links, and distinguishes the s. 280 self-target escalation from the incomplete s. 281 override edge.

This run agrees with prior reads that ETA-280.2.amounts mislabels the $25 ceiling as a minimum and that ETA-279-B.defLinks points to an unrelated electronic-filing definition. It records a contestable reading instead of the earlier `wrong` for ETA-278-01.statement (“any” versus “a”), while the bilingual and scope anchors for the remaining differences are itemized in the raw verdict file. The aggregate Gemini summary recorded on `main` has no item-level verdict file in this checkout, so a field-by-field comparison to that run was not possible.

## Not checked

- French version: checked for all 22 rules; ETA-278.1(1) and ETA-280(4.01) bilingual points are escalated.
- Case law.
- Guidance divergence.
- Provisions outside the closure, beyond identifying the named dependencies above.
- Versions after the pinned date.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: passed; 0 faults moved to the table class.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/rules_eta-admin-return-interest.py`: 22 rules, 14 override edges (3 resolved inside, 11 marked unencoded), 6 defLinks, 2 formulas; quote, override-words and section checks passed.
- `python3 tools/accounting.py --rules results/eta-admin-return-interest-rules.json --xml src-data/laws-lois-xml/eng/acts/E-15.xml`: 5 unaccounted items, all already adjudicated in the registry notes (the s. 278(3) Bank Act “subject to” wording and same-section sibling triggers/deemings).
- `python3 tools/comparators.py ... E-15.xml`: 2 flags, both known scanner limitations for the 12-complete-month cap in s. 280.1 (English and French); registry note records the adjudication.
- `python3 tools/boundary.py ...`: generated 10 theorems over both formula rules; targeted `lake env lean tests/boundary/BoundaryEtaAdminReturnInterest.lean` passed.
- `lake env lean CaLaw/Rules/EtaAdminReturnInterest.lean`: passed.
- `lake build CaLaw`: passed through the LeanLawBar shim; all 113 jobs completed successfully.
- `tools/fetch-source.sh` was attempted; its fast-forward update declined because the checkout diverged. The available checkout matched pinned commit `855cdfc65207a6906c414e09a77d7f93267c5356` and both pinned XML SHA-1 hashes.

## Artifacts

- Raw field verdicts: [openai-codex-gpt-6-luna-r3-2026-12-15.json](openai-codex-gpt-6-luna-r3-2026-12-15.json)
- Fresh bilingual packets: [packets-openai-codex-gpt-6-luna-r3-2026-12-15.json](packets-openai-codex-gpt-6-luna-r3-2026-12-15.json)
