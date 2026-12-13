# cc-homicide-causation: cross-family-judge run, 2026-12-13

- **Block:** `cc-homicide-causation` (Criminal Code (C-46))
- **Judge:** @muzammilrahimi (Anthropic Claude Fable 5.2, independent blind bilingual cross-family judge)
- **Layer:** `cross-family-judge` — The block's registry entry on main explicitly records 'same family as drafter Google Gemini 4 Hydrogen High'; this judge is Anthropic Claude Fable 5.2 (different family).
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 19 of 19 rules, 152 of 152 fields (all 8 fields per rule), English and French bilingual pass on all 19 rules (checkout `d876e6a`).
- **Raw verdicts:** `anthropic-claude-fable-5-2-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 146 |
| wrong | 0 |
| missing | 0 |
| contestable | 6 |

Rules right on all 8 fields: **15 of 19**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 1 contestable; actor: 1 contestable; statement: 1 contestable; conditions: 1 contestable; overrides: 1 contestable; defLinks: 1 contestable.

Bilingual pass (19 rules): **17** agree, **1** diverge-shared-meaning, **1** diverge-escalate. Gap calls: **8**. Escalations: **2**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-222-1` | `defLinks` | `contestable` | Links only CC-223-1 ('human being'). The operative term 'causes the death' is fixed in-block by CC-224, CC-225 and CC-226 (all kind definition), and none is linked. Defensible if defLinks is confined to noun terms, but the closure of 'causes the death' is then unrecorded. |
| `CC-222-6` | `kind` | `contestable` | The structurally identical carve-out in s. 228 ('No person commits culpable homicide where') is encoded as exemption in this same block, while this one is definition. 'within the meaning of this Act' supports definition, but the block is inconsistent across the two; pick one and say why. |
| `CC-222-6` | `statement` | `contestable` | The statement says the Daoust step 1 shared meaning is the narrower French ('false testimony only') and then encodes the broader English ('false evidence'). That is internally inconsistent: if the narrower French is the shared meaning, it is the meaning to encode; if the English is kept, the claim of a settled shared meaning must go. The honest status is unresolved. |
| `CC-222-6` | `conditions` | `contestable` | Same problem as the statement: the condition carries the English breadth against the French 'par de faux témoignages'. It also embeds bracketed editorial commentary in the condition string, which belongs in the statement, not in a condition. |
| `CC-227-2` | `actor` | `contestable` | The actor 'a person aiding a medical practitioner or nurse practitioner' implies actual aid. The text exempts any person who does anything for the purpose of aiding (French 'en vue d’aider'), a purpose test that does not require that aid result. The statement and conditions get this right; only the actor label narrows it. |
| `CC-228` | `overrides` | `contestable` | The first edge targets '228', the rule's own provision: a self-edge. The contract puts carve-outs written inside the provision's own text in conditions (where this one already is), and an override edge names another rule that is overridden. The self-edge resolves trivially and makes overrides_resolve say nothing. The second edge (target 222(5), a saving recorded as an exception edge under the CC-9 convention) is sound. Moving the full note to it and dropping the self-edge is the cleaner encoding. |

## Bilingual escalations

1. **`CC-222-6`** (`statement`):
   - Reading A: English 'by false evidence': the exclusion covers procuring a conviction and execution by any false evidence, including fabricated documents or physical evidence as well as false testimony. This is the reading encoded. It is the broader exclusion and the one more favourable to the accused.
   - Reading B: French 'par de faux témoignages' in its ordinary sense: the exclusion covers false testimony only. This is the narrower common meaning at Daoust step 1, so procuring an execution by fabricated non-testimonial evidence would remain homicide under s. 222(1). The adjudicator must also decide whether 'témoignages' is used here in the older Code sense as the equivalent of 'evidence', in which case the versions agree and reading A stands.
2. **`CC-222-6`** (`conditions`):
   - Reading A: The condition is 'by procuring, by false evidence' (English breadth), as encoded.
   - Reading B: The condition is limited to procuring by false testimony ('par de faux témoignages'). If this is the shared meaning, the condition string and the fact solelyByProcuringExecutionViaFalseEvidence are too wide.

## Gap calls

- All 19 rules have empty amounts and a null formula. This is correct: ss. 222 to 228 contain no amount, rate, threshold, day count or computation.
- The causation rules CC-224, CC-225 and CC-226 fix the meaning of 'causes the death', but no rule that uses the phrase (CC-222-1, CC-222-5, CC-222-6, CC-228) links to them in defLinks. Flagged once on CC-222-1 as contestable; applies to the others.
- Kind inconsistency across the block: s. 222(6) ('does not commit homicide') is definition, while s. 228 ('No person commits culpable homicide') and s. 227(1)-(2) are exemption. The block should state one convention.
- The typed homicideCond trees are outside the 8 judged fields and were not judged. Two observations for the drafter: CC-227-2 flattens the purpose test ('for the purpose of aiding') into a fact named aidsPractitionerProvidingMaidUnderS241_2; CC-227-3 introduces a fact allExemptionFactsTrue that the text does not state.
- Claims about text outside the packet could not be verified: that the s. 214 definition of 'child' is repealed, that 'person' is defined in s. 2, that 'party to' is s. 21, the content of ss. 14, 241.1 and 241.2, and the named sibling blocks (cc-foundations, cc-duties-negligence, cc-maid-suicide-organs, cc-murder-manslaughter).
- Mental elements and causation thresholds set by case law (the significant contributing cause test, objective dangerousness of the unlawful act, the meaning of 'wilfully') are named as gaps in the statements, not encoded. That is the right treatment under Marked gaps.
- Quote and edge-word substring checks were done by reading, not by the checker tool. No mismatch was seen.
- 'child' and 'sick person' / 'enfant' and 'personne malade' are undefined in both languages in ss. 222(5)(d), 223 and 228. 'sick person' is not named as a gap in any statement, though 'child' is.

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 0): `accounting: 19 rules, 0 unaccounted items`
- `tools/check_design_rules.py` (exit 0): `design-rules: 76 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- comparator accounting, boundary suites, and combination properties: not applicable (block has 0 typed formulas)
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-07-18)
