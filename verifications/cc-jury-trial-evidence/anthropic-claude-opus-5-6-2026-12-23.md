# Cross-family verification: cc-jury-trial-evidence

- **Block:** `cc-jury-trial-evidence`, Criminal Code Part XX, ss. 655 to 659, with the s. 2 definition of valuable mineral (claim #1556)
- **Statement hash:** `stmt-098ae638`, the hash in the block's registry entry
- **Layer:** cross-family-judge
- **Judge of record:** Anthropic Claude Opus 5.6 (`claude-opus-5-6`), Claude Code, local, for FileBay. Two blind readers (A: 19 rules, ss. 655 to 657.3(3); B: 21 rules, ss. 657.3(4) to 659), each a fresh agent working from the packet, then adjudicated by the run agent. The operator's project notes, which load automatically, describe how earlier runs by this judge graded some recurring points; they say nothing about this block's verdicts.
- **Drafter's family:** OpenAI Codex (GPT-6 Luna), recorded in the block's registry entry on main, in the first two 19 December second-reading `verifications` entries ("same model family as drafter", with model "OpenAI Codex GPT-6 Luna"). The entry has no separate drafter field, so a maintainer who finds that too indirect can relabel this run as a second reading. Different family.
- **Date:** 23 December 2026
- **Source version:** Justice Canada laws-lois-xml `855cdfc65207a6906c414e09a77d7f93267c5356`, C-46 English and French.
- **Raw verdicts:** `anthropic-claude-opus-5-6-2026-12-23.json` (40 rules x 8 fields, with bilingual pass, gap calls and patterns per rule).

## Result

320 fields judged: **282 ok, 2 wrong, 22 missing, 14 contestable**. 11 escalations.

### Defects that change what a reader would take from the record

- **CC-658-4 and CC-658-5, statement (wrong x2; pattern 97):** both say "French refers to prosecutions under the Act". Subsections 658(4) and (5) do not mention prosecutions in French. Subsection (4) reads "Un jury, un juge, un juge de la cour provinciale ou un juge de paix peut, soit à défaut des documents mentionnés au paragraphe (3)"; subsection (5) opens "À défaut d’autre preuve, ou sous forme de corroboration d’autre preuve". The words "dans les poursuites intentées sous le régime de la présente loi" are in subsections (1) to (3) only. The record reports a language difference that is not there.
- **CC-657.1-3 and CC-657.4-3, overrides (missing x2; pattern 124):** each bars an affidavit from being received "pursuant to subsection (1) unless" (s. 657.4(3): "under subsection (1) unless") the prosecutor has given a copy and notice. That limits the permission encoded in this block as CC-657.1-1 and CC-657.4-1, but there is no exception edge to either.
- **CC-656, conditions (missing; pattern 35):** the presumption works only "in the absence of evidence raising a reasonable doubt to the contrary". That is in the statement and not in the conditions. The third condition is a note on the two languages, not a test.
- **CC-657.3-3-a, statement (missing; pattern 89):** the description of the expert's field must be "sufficient to permit the other parties to inform themselves about that area of expertise". The record says only "a sufficient description of the expertise", so the measure of sufficiency is lost.
- **CC-658-3-b, statement (missing; pattern 65):** it leaves out the opening limit, "In any proceedings to which this Act applies", and does not record the narrower French, which its sibling rules do record.
- **CC-658-1, 658-2 and 658-3-a, statement (contestable x3; pattern 24):** "In proceedings under the Criminal Code" for "In any proceedings to which this Act applies". The Code can apply to proceedings that are not brought under it.

### Other defects

- **Amounts (missing x2; pattern 38):** "at least thirty days" on CC-657.3-3-a, and "at least $100 per kilogram" on CC-2-VALUABLE-MINERAL. Both numbers are in the statements only.
- **CC-657.1-2-c, conditions (missing; pattern 31):** "For the purposes of subsection (1)" is on the sibling rules for paragraphs (a), (b), (c.1) and (d), but not on this one.
- **Definition links (missing x14; pattern 18):** CC-2-PROP on five rules about property (CC-657.1-1, 657.1-2-a, 657.1-2-b, 657.1-2-c, 657.2-1); CC-2-JUSTICE on CC-657, 657.3-3-a, 658-4 and 658-5; CC-2-PROVINCIAL-COURT-JUDGE on 658-4 and 658-5; CC-2-COUNSEL on CC-655 and 657.3-3-c; CC-4-3 (possession) on CC-656 and 657.2-1; CC-23-1 (accessory after the fact) on CC-657.2-2; and CC-402.1-IDENTITY-INFORMATION on the s. 657.4(5) definition, which borrows its meaning. All are encoded in other blocks.
- **CC-656, overrides (contestable; pattern 16):** "is presumed" / "est réputée". Either the French deeming verb calls for a deeming edge, or a presumption that yields to contrary evidence is not a deeming.
- **CC-657.3-7, statement (contestable; pattern 25):** "The French also says" can suggest that the French limits use too. It limits only later communication.
- **CC-657.4-2-a and 657.4-2-b, statement (contestable x2; pattern 112):** the record says the French "additionally covers" information obtained or possessed with intent. The English "used or intended to be used", read with subsection (1), may already cover that. "must state, in English" also reads like a language rule for the affidavit.
- **CC-658-4 and 658-5, conditions (contestable x2; pattern 66):** the first condition, that the proceeding is one to which the Code applies, is not in either subsection. It is imported from subsections (1) to (3), or implied.
- **CC-657.4-5-IDENTITY-INFORMATION, conditions (contestable; pattern 36):** the scope limit "In this section" is in the statement only.
- **CC-659, kind and statement (contestable x2; pattern 95 for the statement):** the section lifts a duty to warn, which could be an exemption rather than a definition. The statement opens with a note on the project's own convention; docs/rule-shape.md allows that for a strained classification, but it is not law.
- **CC-658-1 and 657.4-2-a, definition links (contestable x2; patterns 20, 18):** whether CC-2-PERSON belongs where only a human being can be meant. The first has the link and the second does not.

### Escalations (questions about what the law means)

Eleven entries, eight questions:

- **CC-656:** which persons does the presumption reach? English: "any person actively engaged in or on a mine". French: "une personne activement employée aux travaux d’exploitation d’une mine". Contractors and site workers who do no extraction may fall between the two.
- **CC-657.1-2-c.1:** what must the affidavit say about a card that was never issued? English: "no credit card that meets the exact description of that credit card was ever issued". French: "ne correspond à aucune des cartes délivrées par le déclarant", which looks only to the declarant's own cards.
- **CC-657.3-1:** must the expert's report be served before the proceeding? English: "has, before the proceeding, given to the other party a copy". The French gives no time.
- **CC-657.3-7:** does the section limit use, later disclosure, or both? English: "may only be used for the purpose of that proceeding". French: "ne peuvent être communiqués par la suite que dans le cadre de celle-ci".
- **CC-657.4-1:** English "In any proceedings in relation to an offence"; French "Dans toute poursuite pour une infraction". Is a related proceeding that is not a prosecution covered?
- **CC-657.4-2-c:** must the declarant deny consent to use only, or also to obtaining and possession? English: "did not consent to the use of their identity information by the accused". French: "n’a pas consenti à l’utilisation, l’obtention ou la possession de ses renseignements identificateurs par l’accusé".
- **CC-658-1, 658-2, 658-3-a and 658-3-b (one question):** English "In any proceedings to which this Act applies"; French "dans les poursuites intentées sous le régime de la présente loi". Do these rules of evidence reach proceedings that are not prosecutions under the Code?
- **CC-658-3-a:** who may certify the copy? English: "certified under the hand of the person in whose custody the certificate is held". French: "certifiée conforme par le préposé à la conservation des actes de naissance ou de baptême".

The rules already record each of these differences, except the scope difference on CC-658-3-b.

### Bilingual pass

40 of 40 rules read in both languages: 19 rules agree, 11 differ in wording with a shared meaning, 10 are escalated (CC-656, CC-657.1-2-c.1, CC-657.3-1, CC-657.3-7, CC-657.4-1, CC-657.4-2-c, CC-658-1, CC-658-2, CC-658-3-a, CC-658-3-b).

### Gap calls

The effect of a discharge (s. 730) on s. 657.2; the statement-taking procedure in s. 541(3); the offences in ss. 342, 402.2 and 403, which are encoded or defined elsewhere; and the 2026 clause on s. 657.4 (2026, c. 19, s. 109), which applies the section, for greater certainty, to matters already under way on the commencement day. The rules do not mention that clause; it adds no limit, so it is noted and not graded.

## Against prior runs

Compared after adjudication. No verdict here was changed after the comparison.

- **OpenAI Codex GPT-6 Luna, 20 December (adversarial, same family as the drafter):** 279 ok, 40 not applicable and one contestable field, the kind of CC-656. This run passes that field, because docs/rule-shape.md has no kind for a presumption and the record follows the project's convention. The 38 verdicts here that are not ok all differ from it. It also looked at a deeming edge for CC-656 and decided against one, while calling the French reading plausible; this run marks the same point contestable.
- **Google Gemini 4 Neon, 19 December (full reading of an earlier draft, then targeted rereads):** one wrong and seven contestable, most of them fixed before the block landed. The wrong one was the missing deeming edge on CC-656, contestable here. The fix also removed exception edges that pointed CC-657.1-3 and CC-657.4-3 at themselves. The edges found missing here are different ones, to subsections 657.1(1) and 657.4(1).
- **OpenAI Codex GPT-6 Luna, 19 December (same family as the drafter):** no finding sustained on the final text; the kind of CC-656 was left open.

Changed in adjudication, to treat like wording alike: the missing CC-2-PERSON link on CC-657.4-2-a became contestable, and the "proceedings" / "poursuite" difference in s. 657.4(1) was escalated to match s. 658(1) to (3).

## Mechanical layers (run on main `6f1345e2`)

- Block tool: 40 rules, 4 override edges (3 internal), 25 definition links, 65 prose conditions, 0 typed formulas; all designation, quote, override-words and section checks pass.
- `lake build CaLaw.Rules.CcJuryTrialEvidence` succeeded; `lake env lean` on the slice exited 0. No `sorry` or `native_decide`.
- `tools/check_golden.py --committed-only`: passed. `tools/check_counts.py`: passed. `tools/comparators.py`: 0 formula rules, 0 unaccounted items.
- `tools/accounting.py`: 7 items, all adjudicated: "in the absence of" limits the effect of the evidence or states an alternative ground (ss. 656, 657.1(1), 657.2, 657.4(1), 658(4) and (5)); it displaces no other provision, so no edge is due.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

No rule was edited by this run.
