# Verification: eta-admin-return-interest

- **Layer:** cross-family-judge. `main` records the drafter family as Grok in the notes (“Independent second reading … same model family as the drafter, Grok”). OpenAI Codex is a different family.
- **Reviewer of record:** independent cross-family lawyer agent, OpenAI Codex, gpt-6-luna; 2026-12-15.
- **Source:** Excise Tax Act (E-15), Justice Canada XML snapshot 855cdfc65207a6906c414e09a77d7f93267c5356; English and French lims:pit-date 2026-10-29 (consolidation 2026-10-30).
- **Scope:** 22/22 rules, 176/176 fields. English and French statutory provisions read for every rule; operative phrase accounting, edges, definition links, formulas and bilingual meaning reviewed.
- **Packet:** `verifications/eta-admin-return-interest/packets-openai-codex-gpt-6-luna-2026-12-14.json` (pinned source snapshot).

## Findings

137 fields were judged ok; 39 were non-ok: 4 wrong, 4 missing, 31 contestable.

| Field | Non-ok verdicts |
|---|---:|
| statement | 2 wrong, 8 contestable |
| overrides | 7 contestable |
| defLinks | 3 contestable, 1 wrong, 2 missing |
| kind | 2 contestable |
| conditions | 8 contestable, 2 missing |
| actor | 2 contestable |
| formula | 1 contestable |
| amounts | 1 wrong |

Wrong findings: ETA-278-1.statement includes the commentary “For the manner of filing a form, s. 123(1) ‘prescribed’ means authorized by the Minister” (pattern 46); ETA-279-B.defLinks points to the electronic-filing definition although s. 279 concerns deemed signatories; ETA-280p2.amounts calls the statutory “not more than $25” threshold a minimum; ETA-280p3-2.statement drops “applicable” from the interest that must be paid.

Missing fields: ETA-280-11.defLinks and ETA-280-401.defLinks omit the linked selected-listed-financial-institution definition; ETA-280p3-1.conditions and ETA-280p3-2.conditions omit statutory triggers/payment limits. Other contested condition findings track patterns 42 and 45. Every wrong/contestable verdict is anchored to statutory text in the raw file.

## Mechanical checks

- Golden: PASS; committed expectations reproduced.
- Counts: PASS.
- Accounting: 5 flags. The registry documents these as false positives (s. 278(3) Bank Act restriction is not an ETA override; the remaining triggers are sibling clauses or hypothetical text).
- Comparators: 2 flags, both the s. 280.1 twelve-month count cap in EN and FR; documented scanner limitation because the cap is a month count, not a dollar cap.
- Boundary: 10 theorems generated for both typed formulas; `lake env lean tests/boundary/BoundaryEtaAdminReturnInterest.lean` exited 0.
- Full `lake build CaLaw`: queued on the shared throttled Lake slot behind another worktree build; result pending at filing preparation.

These Layer 1 scanner flags match the block’s documented false positives and do not invalidate the mechanical layer.

## Gaps and escalations

- Gaps include external s. 221 collection, Bank Act s. 524(2), prescribed filing criteria/manner/rates, ss. 237(1), 228(2.1), 238(2.1), s. 264, FAA s. 155.1, and the Interest and Administrative Charges Regulations. Rule-level gap calls are in the raw record.
- Escalations: whether the rule taxonomy should represent the two s. 280.3 operative clauses separately; s. 280(4.01)’s English “specified in that paragraph” versus French “dans le délai imparti” (shared allotted-time meaning, but the textual anomaly is preserved); and the s. 280.3 EN “paid” / FR “versés” extinguishment wording. An isolated same-runner adjudication found the last distinction unresolved on the supplied text.

## Disagreements with prior runs

The raw file itemizes every field-level status difference from the four earlier Codex raw runs available in this branch (122 prior-run/field comparisons; repeated field differences across separate prior runs are retained). The main-branch Gemini run is recorded only by summary in the registry and its referenced raw artifact is absent here, so item-level comparison to that run was not possible.

### openai-codex-gpt-6-luna-2026-12-13.json

- ETA-278-2.overrides: prior wrong → this run contestable.
- ETA-278-3.statement: prior wrong → this run ok.
- ETA-278-3.conditions: prior wrong → this run ok.
- ETA-278-3.overrides: prior wrong → this run ok.
- ETA-278p1-2.statement: prior wrong → this run ok.
- ETA-278p1-21.statement: prior wrong → this run ok.
- ETA-278p1-3.statement: prior wrong → this run ok.
- ETA-278p1-3.overrides: prior wrong → this run ok.
- ETA-279-A.statement: prior wrong → this run ok.
- ETA-279-A.defLinks: prior ok → this run contestable.
- ETA-279-B.statement: prior wrong → this run ok.
- ETA-279-B.conditions: prior ok → this run contestable.
- ETA-280-1.actor: prior ok → this run contestable.
- ETA-280-1.statement: prior wrong → this run ok.
- ETA-280-1.conditions: prior ok → this run contestable.
- ETA-280-1.overrides: prior ok → this run contestable.
- ETA-280-11.conditions: prior wrong → this run ok.
- ETA-280-11.defLinks: prior ok → this run missing.
- ETA-280-2.conditions: prior wrong → this run contestable.
- ETA-280-3.statement: prior ok → this run contestable.
- ETA-280-3.conditions: prior wrong → this run contestable.
- ETA-280-3.formula: prior ok → this run contestable.
- ETA-280-4.statement: prior ok → this run contestable.
- ETA-280-4.overrides: prior ok → this run contestable.
- ETA-280-401.statement: prior ok → this run contestable.
- ETA-280-401.conditions: prior wrong → this run contestable.
- ETA-280-401.overrides: prior ok → this run contestable.
- ETA-280-401.defLinks: prior ok → this run missing.
- ETA-280-41.statement: prior ok → this run contestable.
- ETA-280-41.conditions: prior wrong → this run contestable.
- ETA-280-41.overrides: prior ok → this run contestable.
- ETA-280-7.statement: prior wrong → this run contestable.
- ETA-280p1.actor: prior ok → this run contestable.
- ETA-280p1.statement: prior ok → this run contestable.
- ETA-280p1.conditions: prior wrong → this run contestable.
- ETA-280p1.defLinks: prior ok → this run contestable.
- ETA-280p2.statement: prior ok → this run contestable.
- ETA-280p2.conditions: prior ok → this run contestable.
- ETA-280p2.defLinks: prior ok → this run contestable.
- ETA-280p3-1.statement: prior ok → this run contestable.
- ETA-280p3-1.conditions: prior wrong → this run missing.
- ETA-280p3-1.overrides: prior ok → this run contestable.
- ETA-280p3-2.kind: prior ok → this run contestable.
- ETA-280p3-2.statement: prior ok → this run wrong.
- ETA-280p3-2.conditions: prior wrong → this run missing.
- ETA-280p3-2.overrides: prior ok → this run contestable.

### openai-codex-gpt-6-luna-2026-12-14.json

- ETA-278-2.overrides: prior wrong → this run contestable.
- ETA-278-3.statement: prior wrong → this run ok.
- ETA-278-3.conditions: prior wrong → this run ok.
- ETA-278-3.overrides: prior missing → this run ok.
- ETA-278p1-2.statement: prior wrong → this run ok.
- ETA-278p1-21.statement: prior wrong → this run ok.
- ETA-278p1-3.statement: prior wrong → this run ok.
- ETA-278p1-3.overrides: prior wrong → this run ok.
- ETA-279-A.statement: prior wrong → this run ok.
- ETA-279-A.overrides: prior missing → this run ok.
- ETA-279-A.defLinks: prior ok → this run contestable.
- ETA-279-B.statement: prior wrong → this run ok.
- ETA-279-B.conditions: prior ok → this run contestable.
- ETA-280-1.actor: prior ok → this run contestable.
- ETA-280-1.statement: prior wrong → this run ok.
- ETA-280-1.conditions: prior ok → this run contestable.
- ETA-280-1.overrides: prior ok → this run contestable.
- ETA-280-11.conditions: prior missing → this run ok.
- ETA-280-11.defLinks: prior ok → this run missing.
- ETA-280-2.conditions: prior missing → this run contestable.
- ETA-280-3.statement: prior ok → this run contestable.
- ETA-280-3.conditions: prior missing → this run contestable.
- ETA-280-3.formula: prior ok → this run contestable.
- ETA-280-4.statement: prior ok → this run contestable.
- ETA-280-4.overrides: prior ok → this run contestable.
- ETA-280-401.statement: prior ok → this run contestable.
- ETA-280-401.conditions: prior missing → this run contestable.
- ETA-280-401.overrides: prior ok → this run contestable.
- ETA-280-401.defLinks: prior ok → this run missing.
- ETA-280-41.statement: prior ok → this run contestable.
- ETA-280-41.conditions: prior missing → this run contestable.
- ETA-280-41.overrides: prior ok → this run contestable.
- ETA-280-7.statement: prior wrong → this run contestable.
- ETA-280p1.actor: prior ok → this run contestable.
- ETA-280p1.statement: prior ok → this run contestable.
- ETA-280p1.conditions: prior missing → this run contestable.
- ETA-280p1.defLinks: prior ok → this run contestable.
- ETA-280p2.statement: prior ok → this run contestable.
- ETA-280p2.conditions: prior ok → this run contestable.
- ETA-280p2.defLinks: prior ok → this run contestable.
- ETA-280p3-1.statement: prior ok → this run contestable.
- ETA-280p3-1.overrides: prior ok → this run contestable.
- ETA-280p3-2.statement: prior contestable → this run wrong.
- ETA-280p3-2.overrides: prior ok → this run contestable.

### openai-codex-gpt-6-luna-cross-family-2026-12-14.json

- ETA-278-2.overrides: prior ok → this run contestable.
- ETA-279-A.actor: prior contestable → this run ok.
- ETA-279-A.defLinks: prior ok → this run contestable.
- ETA-279-B.conditions: prior ok → this run contestable.
- ETA-279-B.defLinks: prior ok → this run wrong.
- ETA-280-1.actor: prior ok → this run contestable.
- ETA-280-1.conditions: prior ok → this run contestable.
- ETA-280-1.overrides: prior ok → this run contestable.
- ETA-280-2.conditions: prior ok → this run contestable.
- ETA-280-3.statement: prior ok → this run contestable.
- ETA-280-3.conditions: prior missing → this run contestable.
- ETA-280-3.formula: prior ok → this run contestable.
- ETA-280-4.statement: prior ok → this run contestable.
- ETA-280-4.overrides: prior ok → this run contestable.
- ETA-280-401.statement: prior ok → this run contestable.
- ETA-280-401.conditions: prior ok → this run contestable.
- ETA-280-401.overrides: prior ok → this run contestable.
- ETA-280-41.statement: prior ok → this run contestable.
- ETA-280-41.conditions: prior ok → this run contestable.
- ETA-280-41.overrides: prior ok → this run contestable.
- ETA-280-7.statement: prior ok → this run contestable.
- ETA-280p1.actor: prior ok → this run contestable.
- ETA-280p1.statement: prior ok → this run contestable.
- ETA-280p1.conditions: prior ok → this run contestable.
- ETA-280p1.defLinks: prior ok → this run contestable.
- ETA-280p2.statement: prior ok → this run contestable.
- ETA-280p2.conditions: prior ok → this run contestable.
- ETA-280p2.defLinks: prior ok → this run contestable.
- ETA-280p3-1.statement: prior ok → this run contestable.
- ETA-280p3-1.conditions: prior ok → this run missing.
- ETA-280p3-1.overrides: prior ok → this run contestable.
- ETA-280p3-2.overrides: prior ok → this run contestable.

The main-branch Gemini aggregate reports 3 wrong, 1 missing and 3 contestable fields across its 176-field read, with 5 gap calls and 1 escalation. Its referenced item-level artifact is absent from this worktree, so no per-field comparison could be made.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date
- French version was checked for all 22 provisions.

## Artifacts

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-15.json](</Users/jessefederkiewicz/Library/Application Support/LeanLawBar/worktrees/codex-judge-eta-admin-return-interest-codex/verifications/eta-admin-return-interest/openai-codex-gpt-6-luna-2026-12-15.json>)
- Registry entry appended to `docs/rules-blocks.json`; statement hash `stmt-4f0fd5bf`.
- No rules, generated files, or earlier verification files were edited.
