# cc-extraterritorial-jurisdiction: cross-family-judge run, 2026-12-13

- **Block:** `cc-extraterritorial-jurisdiction` (Criminal Code (C-46))
- **Judge:** independent blind bilingual judge, Anthropic Claude (claude-fable-5-2, two blind sittings via Claude Code CLI under @muzammilrahimi); cross-family to the recorded Google Gemini drafter (google/gemini-4-neon)
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Anthropic Claude Fable 5.2 judging a Google Gemini 4 Neon block from full Criminal Code Body s. 7 EN/FR packets and docs/rule-shape.md only (two blind sittings, zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 49 of 49 rules, 392 of 392 fields (all 8 fields per rule), English and French bilingual pass on all 49 rules (checkout `08e6405`).
- **Raw verdicts:** `claude-fable-5-2-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 382 |
| wrong | 1 |
| missing | 0 |
| contestable | 9 |

Rules right on all 8 fields: **40 of 49**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 2 contestable; conditions: 4 contestable; overrides: 1 wrong, 3 contestable.

Bilingual pass (49 rules): **30** agree, **16** diverge-shared-meaning, **3** diverge-escalate. Gap calls: **22**. Escalations: **3**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-7-2` | `conditions` | `contestable` | The paragraph (a) condition drops the double-criminality test and its second hypothetical: the act must be one that would be an offence if committed in Canada OR on an aircraft registered in Canada. The condition only says 's. 76 or 77(a) on an aircraft in flight'. The 'if committed in Canada would be an offence' test is likewise compressed away for paragraphs (b) to (e). |
| `CC-7-2.31` | `conditions` | `contestable` | Condition (a) follows the English 'threatens the life or security'. The French says the act 'porte atteinte à' (impairs or harms) life or security, which on its face requires an actual effect and not a mere threat. If the narrower French reading is the shared meaning, the encoded condition is too broad. |
| `CC-7-2.33` | `overrides` | `contestable` | The two subjectTo edges rest on a plain cross-reference, not on override words: the provision contains no 'subject to'. A consent requirement gates prosecution, not the reach of the deeming rules, so the gate convention fits loosely. As drawn, the edges read as if (2.33) were subject to (2.3) and (2.31), when it is proceedings under those subsections that depend on (2.33). |
| `CC-7-2.36` | `conditions` | `contestable` | Condition (a) follows the English 'threatens the life or security'. The French says the act 'porte atteinte à' (impairs or harms) life or security, which on its face requires an actual effect and not a mere threat. If the narrower French reading is the shared meaning, the encoded condition is too broad. |
| `CC-7-2.37` | `overrides` | `contestable` | Same issue as CC-7-2.33: the subjectTo edges rest on a cross-reference with no override words, and they point from the consent bar to the deeming rules. Both edge notes are also empty, while the rule shape puts the full note on the first edge of a shared phrase. |
| `CC-7-3.73` | `overrides` | `wrong` | The deeming edge's words are 'is deemed to commit that act or omission in Canada', but subsection (3.73) reads 'the act or omission'. The words pass the section-level substring check only because other subsections of s. 7 use 'that'; they are not verbatim from the provision the edge sits on. |
| `CC-7-4.3` | `overrides` | `contestable` | Two subjectTo edges rest on the cross-reference words 'under subsection (4.1) or (4.2)'. Those words identify which proceedings need consent; they are not override words, and (4.3) is not made subject to (4.1) or (4.2). If the consent rule is treated as a gate on prosecuting those offences the edges are defensible, but then the edge notes should say so; they are empty. |
| `CC-7-10` | `kind` | `contestable` | An evidentiary admissibility and proof rule fits none of the seven kinds; it is carried as definition, which the contract reserves for definitions, computations, purpose and scope provisions, and the statement does not record the strain as Marked gaps (3) requires. |
| `CC-7-11` | `kind` | `contestable` | An evidentiary admissibility and proof rule fits none of the seven kinds; it is carried as definition, which the contract reserves for definitions, computations, purpose and scope provisions, and the statement does not record the strain as Marked gaps (3) requires. |
| `CC-7-11` | `conditions` | `contestable` | Paragraph (c) is limited to an armed conflict in which Canada was involved; the condition and the statement say only 'in an armed conflict'. |

## Bilingual escalations

1. **`CC-7-2.31`** (`bilingual`):
   - Reading A: English ('threatens the life or security of a Canadian crew member'): an act that endangers a Canadian crew member's life or security is enough, even if no harm results.
   - Reading B: French ('le fait porte atteinte à la vie ou à la sécurité d'un membre d'équipage canadien'): the act must actually impair or affect the crew member's life or security. If this narrower reading is the shared meaning, an unrealised threat is outside the provision and the encoded condition is too broad.
2. **`CC-7-2.36`** (`bilingual`):
   - Reading A: English ('threatens the life or security of a Canadian crew member'): an act that endangers a Canadian crew member's life or security is enough, even if no harm results.
   - Reading B: French ('le fait porte atteinte à la vie ou à la sécurité d'un membre d'équipage canadien'): the act must actually impair or affect the crew member's life or security. If this narrower reading is the shared meaning, an unrealised threat is outside the provision and the encoded condition is too broad.
3. **`CC-7-3.73`** (`bilingual`):
   - Reading A: English 7(3.73)(f): the financing act or omission is committed for the purpose of committing an act referred to in paragraph 83.02(a) or (b) against a Canadian government or public facility located outside Canada. The facility is the target of the intended terrorist act.
   - Reading B: French 7(3.73)f): the financing act itself is committed against a Canadian government or public facility located abroad, with a view to committing an act referred to in paragraph 83.02a) or b). The facility is the target of the financing act, a narrower and nearly empty class. The encoding adopts the English reading without recording the divergence.

## Gap calls

- CC-7-2: the paragraph (a) alternative hypothetical ('or on an aircraft registered in Canada under regulations made under the Aeronautics Act') appears only in the quote, not in the statement or conditions, and the Aeronautics Act regulations are not named as an external gap as they are in CC-7-1.
- CC-7-2.1 and CC-7-2.2: the statements say 'a ship navigating beyond the territorial sea' and drop 'or scheduled to navigate'; only the conditions carry it.
- CC-7-2.1, CC-7-2.2 and CC-7-2.21: the ship nexus depends on registration, licensing or an identification number under 'any Act of Parliament', and CC-7-2.21(b) depends on Aeronautics Act regulations. Neither external dependency is named as a gap in the statements.
- CC-7-2.2: the 1988 Rome Convention and Protocol, and which states are party to them, are external instruments not named as gaps.
- CC-7-2.2: the incorporation of paragraphs (2.1)(b) to (g) is carried only in prose; nothing links it to CC-7-2.1.
- CC-7-2.1 and CC-7-2.2: 'fixed platform' and 'ship' have no definition link. Any definition would sit outside section 7 and outside this packet, so it could not be checked here.
- CC-7-2.01, CC-7-2.1 and CC-7-2.21: 'Canadian citizen' and 'ordinarily resides in Canada' are not traced to a definition. Only the IRPA permanent resident reference is named as external.
- CC-7-2.3, CC-7-2.31, CC-7-2.35 and CC-7-2.36: 'indictable offence' is not traced to a definition, and the treatment of hybrid offences is outside the packet and not named as a gap.
- CC-7-2.34-PS: article 25 of the Agreement (entry into force) is an external instrument. CC-7-2.34-AGR and CC-7-2.38-AGR define by reference to implementation Acts outside the slice.
- CC-7-2.33 and CC-7-2.37: the legal effect of proceedings begun without consent is not stated in the text and not encoded.
- CC-7-3.73: the deeming edge words differ from the subsection's own text ('the act or omission', not 'that act or omission'); the mechanical check passes only at section level.
- CC-7-3, CC-7-3.71, CC-7-3.74, CC-7-3.75, CC-7-10: defined terms relied on but not linked in defLinks and not in this chunk: 'internationally protected person', 'United Nations personnel', 'associated personnel', 'terrorism offence', 'Attorney General' (s. 2) and 'terrorist activity' (s. 83.01(1)). They should be named as definition gaps.
- CC-7-3.72, CC-7-3.73, CC-7-3.75: 'Canadian government or public facility' is used as a nexus and is neither defined nor linked in the chunk.
- CC-7-3.74, CC-7-4.1, CC-7-4.11, CC-7-4.2: 'permanent resident' is defined outside the Code (Immigration and Refugee Protection Act, s. 2(1)); recorded only in prose.
- CC-7-10 and CC-7-11: evidentiary rules carried as kind definition with no strain recorded; the seven kinds have no evidence kind.
- CC-7-11: the limit 'in which Canada was involved' in paragraph (c) is not in the conditions or the statement.
- CC-7-10 and CC-7-11: the difference between rebuttable proof in (10) ('in the absence of evidence to the contrary') and unqualified proof in (11) is carried only in prose; no edge or note marks it.
- CC-7-4.3: consent is required only for (4.1) and (4.2); (4.11) trafficking is outside the consent rule. The encoding is right but nothing marks the omission of (4.11) as deliberate.
- CC-7-5.1: the forGreaterCertainty edge has no French counterpart; the edge note is empty.
- CC-7-2.38-SF: 'crew member' of the Lunar Gateway is used but has no stand-alone definition; only the composite terms are defined.
- All deeming rules shorten the ship nexus to 'Canadian ship'; the text is a ship registered or licensed, or issued an identification number, under an Act of Parliament.
- Repealed subsections (3.2) to (3.6) and (3.76) and (3.77) carry no rule; correct, noted for completeness.

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 1): `CC-7-2.2 [defLinks/D1] defined term 'convention' is used in the provision text but its definition (CC-7-2.02-CONV) is not linked`
- `tools/check_design_rules.py` (exit 0): `design-rules: 76 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- comparator accounting, boundary suites, and combination properties: not applicable (block has 0 typed formulas)
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-07-18)
