# Cross-family verification: cc-jury-verdicts

- **Block:** `cc-jury-verdicts`, Criminal Code Part XX, ss. 660 to 663 (claim #1571)
- **Statement hash:** `stmt-a7d095f6`, the hash in the block's registry entry
- **Layer:** cross-family-judge
- **Judge of record:** Anthropic Claude Opus 5.6 (`claude-opus-5-6`), Claude Code, local, for FileBay. One blind reader (all 18 rules), a fresh agent working from the packet, then adjudicated by the run agent. The operator's project notes, which load automatically, describe how earlier runs by this judge graded some recurring points; they say nothing about this block's verdicts.
- **Drafter's family:** OpenAI Codex GPT-6, recorded in the block's registry entry on main, in the first 17 December second-reading `verifications` entry ("Separate Steward reviewer, OpenAI Codex GPT-6, same model family"). The artifact that entry names, `second-reading-final.md`, says "separate reader from the drafting agent, same model family". The entry has no separate drafter field, and OpenAI's 21 December run read it as not recording the drafter's family, so a maintainer who agrees with that can relabel this run as a second reading. Different family.
- **Date:** 23 December 2026
- **Source version:** Justice Canada laws-lois-xml `855cdfc65207a6906c414e09a77d7f93267c5356`, C-46 English and French.
- **Raw verdicts:** `anthropic-claude-opus-5-6-2026-12-23.json` (18 rules x 8 fields, with bilingual pass, gap calls and patterns per rule).

## Result

144 fields judged: **123 ok, 0 wrong, 16 missing, 5 contestable**. 1 escalation.

### Defects that change what a reader would take from the record

- **CC-663, conditions (missing; patterns 34, 35):** the first trigger, "Where a female person is charged with infanticide" / "Lorsqu’une personne du sexe féminin est accusée d’infanticide", is only in the actor field. The rules for ss. 661(1) and 662(2) to (7) all list the charge as a condition.
- **CC-662-5, 662-5.1 and 662-7, overrides (missing x3; pattern 19):** each subsection opens with "For greater certainty" / "Il est entendu que", and no field carries those words. A `forGreaterCertainty` edge to 662(1), which is encoded in this block, is missing. CC-662-2 has that edge. The three subsections do not name subsection (1), so the target is inferred: each confirms a conviction for an offence other than the one charged. Without the edge, the record does not show that these rules clarify and do not add.
- **CC-662-3-BAR, statement (contestable; pattern 80, the second entry with that number):** "the jury cannot find guilt of another offence on that count" does not say other than what. The text is "guilty of manslaughter or infanticide, but shall not on that count find the accused guilty of any other offence". Read alone, the statement could bar manslaughter and infanticide too; read with the third condition, it is clear enough.
- **CC-662-3-BAR, overrides (contestable; pattern 124):** the bar cuts back the permission in s. 662(1) to convict of an included offence, which would call for an exception edge. But it never names subsection (1), so it can also be read as needing none. The edge to 662(4) is right.

### Other defects

- **Definition links (missing x12; pattern 18):** all twelve s. 662 rules turn on a "count" / "chef d’accusation". Section 2 defines count, and it is encoded as CC-2-COUNT in `cc-jury-qualifications-empanelling`, but none of the twelve links it. CC-662-2 also leaves out the nine rules that say when murder is first degree murder (CC-231-2, 231-3, 231-4, 231-5, 231-5.1, 231-6, 231-6.01, 231-6.1 and 231-6.2); it links only the classification and the second degree remainder.
- **CC-661-2, actor (contestable):** the record names "the prosecution". The text names only the accused: "is not liable to be tried again" / "ne peut pas être poursuivi de nouveau". The inference is reasonable but not marked.
- **CC-662-1, actor (contestable):** the record names "the court". docs/rule-shape.md says definition rules carry "the Act", and "A count in an indictment is divisible" names no one. The court is the one that applies it, and nothing in the result turns on the choice.
- **CC-661-1-VERDICT, definition links (contestable; pattern 18):** the carve-out uses "directs that the accused be indicted for the complete offence". CC-661-1-DIRECT links CC-2-IND for the same words and this rule does not. The text uses only the verb, so the link may not be required.

### Escalations (questions about what the law means)

- **CC-662-3-BAR:** on a murder count, does the bar on convicting of any other offence apply only where the evidence proves manslaughter or infanticide, or whenever murder is not proved? English: one sentence, "where a count charges murder and the evidence proves manslaughter or infanticide but does not prove murder", ending "but shall not on that count find the accused guilty of any other offence". French: the bar is a sentence of its own, "Cependant, il ne peut sur ce chef d’accusation le déclarer coupable d’une autre infraction." If the evidence proves only some other included offence, the first reading leaves s. 662(1)(a) open and the second closes it. The record follows the first reading and does not note the difference.

### Bilingual pass

18 of 18 rules read in both languages: 11 rules agree, 6 differ in wording with a shared meaning, 1 is escalated (CC-662-3-BAR).

### Gap calls

Which offences are included in a given charge, by the enactment or by the wording of the count; how courts have applied the s. 662(3) bar to other included offences; and the meaning of conveyance and operate, which s. 320.11 defines for its own Part and which no block encodes. The clauses of the two 2026 Acts that amended s. 662 (2026, c. 12 and c. 15) put no timing limit on it, so no transitional limit is missing.

## Against prior runs

Compared after adjudication. No verdict here was changed after the comparison.

- **OpenAI Codex GPT-6, 21 December (same family as the drafter):** all 144 fields ok, so the 21 verdicts here that are not ok all differ from it. It raised no escalation.
- **OpenAI Codex GPT-6 (Steward), 17 December (same family as the drafter):** all 18 rules passed after corrections, with four edges and 35 definition links. It checked that the existing links resolve; this run finds links that are not there. It read the French of s. 662(5.1) ("l’infraction incluse") as consistent with the English, as this run does.
- **OpenAI Codex GPT-6 (Steward), 17 December, reread of s. 662(4):** corrected the condition that the evidence prove neither murder nor infanticide. This run passes that condition.

Changed in adjudication, to grade like cases alike: the actor of CC-662-1 went from wrong to contestable, as on the s. 667 definition rules in `cc-jury-prior-convictions-jurisdiction`, and the actor of CC-661-2 went from ok to contestable, as on other inferred actors.

## Mechanical layers (run on main `af1ab316`)

- Block tool: 18 rules, 4 override edges (3 internal), 35 definition links, 39 prose conditions, 0 typed formulas; all designation, commencement, repeal, quote, override-words and section checks pass.
- `lake build CaLaw.Rules.CcJuryVerdicts` succeeded; `lake env lean` on the slice exited 0. No `sorry` or `native_decide`.
- `tools/check_golden.py --committed-only`: passed. `tools/check_counts.py`: passed. `tools/comparators.py`: 0 formula rules, 0 unaccounted items.
- `tools/accounting.py`: 1 item, adjudicated: "notwithstanding" is in paragraph 662(1)(a), whose own rule carries the edge; the flag is on the rule for the opening words of subsection (1).

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

No rule was edited by this run.
