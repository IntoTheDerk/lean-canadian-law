# cc-appeals-indictable-powers: second reading, 17 Dec 2026

Same-family second reading. The drafter and every reader are Anthropic Claude (claude-opus-5-5, Claude Code). Each reader was a fresh agent given only the draft rules (the results JSON), the English and French text of Criminal Code ss. 686 to 690, docs/rule-shape.md and docs/error-patterns.md, which it worked through as a checklist. Source: Justice Canada laws-lois-xml commit 855cdfc65207a6906c414e09a77d7f93267c5356, eng/acts/C-46.xml and fra/lois/C-46.xml (lims:pit-date 2026-07-18, current-date 2026-07-21).

| Round | Scope | Fields | Wrong | Defensible |
| --- | --- | --- | --- | --- |
| 1 (reader A) | s. 686(1) to (4) and (6) to (8), 17 rules | 153 | 1 | 4 |
| 1 (reader B) | s. 686(5) to (5.2) and ss. 687 to 689, 31 rules | 279 | 6 | 17 |
| 2 | 12 revised rules, all fields | 108 | 8 | 4 |
| 3 | 12 revised rules, all fields | 108 | 0 | 5 |

## Wrong findings, all applied

| Round | Rule | Field | Correction |
| --- | --- | --- | --- |
| 1 | CC-686-1-d | overrides | The subjectTo edge to s. 672.45 removed: borrowing the trial court's powers is not an override (error pattern 94). |
| 1 | CC-687-1-b | statement, conditions | "Unless the sentence is one fixed by law" limits only the duty to consider fitness, not the power to dismiss; removed from the power rules. |
| 1 | CC-686-5-b, -5-d, -5.01-b, -5.01-d | conditions | The "unless the court of appeal directs" carve-out added as a condition (error patterns 30 and 45). |
| 2 | CC-686-4-b-ii, -5.01-b, -5.01-d | conditions | The French-English difference recorded in the condition as well as the statement (error patterns 24 and 76). |
| 2 | CC-686-5.01-b, -5.01-d | statement | The French quoted exactly ("sauf ordonnance contraire de la cour d'appel" and "de la Cour d'appel"). |
| 2 | CC-686-5-b, -5-d | overrides | The "Subject to subsection (5.01)" edges point at the encoded (5.01) paragraphs (error pattern 52); the same change on CC-686-5-a and -5-c. |
| 2 | CC-687-1-a | conditions | "Within the limits prescribed by law for the offence" as a condition (error pattern 32). |

## Defensible findings taken up

- CC-686-4-b-ii records that the French has no "but for the error in law".
- CC-688-2-a, -2-b and -2-c name the appellant in custody and represented by counsel as actor; CC-688-2-a names the hearing of the appeal as its proceeding.
- CC-688-4's notwithstanding edge targets the fact of the appellant's absence, not s. 688(1).

## Defensible findings not taken up

- The mode-of-new-trial rules of s. 686(5) and (5.01) stay definitions with actor "the Act"; the court of appeal's power to direct the original judge is a condition, not a separate rule.
- CC-686-1-b-iv and CC-686-7 keep notwithstanding edges that target facts (a procedural irregularity; the propriety of the verdict).
- CC-688-2-b and -2-c keep exception edges to s. 688(1), which is "Subject to subsection (2)"; the notes say s. 688(1) covers only the hearing of the appeal.
- CC-688-4 stays a power rather than a saving.
- The French opening of s. 686(5.01), "S'agissant de procédures criminelles au Nunavut", has no English counterpart; it covers the same cases as the English trigger (the Court of Appeal of Nunavut orders the new trial), so it is recorded here only.

## French version

Encoded on the shared meaning and recorded in the rules:
- s. 686(4)(b)(ii): the French has no "but for the error in law"; the rule keeps the English limit.
- s. 686(5.01)(b) and (d): the French says "sauf ordonnance contraire de la cour d'appel" / "de la Cour d'appel" (unless the court orders otherwise); the rules keep the English direction to the original judge.

Other recorded differences, none changing a rule:
- s. 686(1)(b)(iii): the French "aucune erreur judiciaire grave" places the qualifier on miscarriage of justice.
- s. 686(5.1): the French has no paragraphs and reads "un juge sans jury ou un juge" for "a judge without a jury or a provincial court judge".
- s. 688(3): the English "case of argument" is a slip the French "cause ou plaidoirie" corrects; the rule says "case or argument".
- s. 689(1): minor wording.

## After the maintainer review (Steward, 17 Dec 2026)

Steward asked for three changes on PR #1381:
- the s. 688(2)(b) and (c) rules should not point at s. 688(1), which covers only the hearing of the appeal, and the s. 688(1) edge should reach the s. 688(2)(a) hearing limit;
- s. 688(4) should be a saving that targets the preserved power;
- the s. 673 definitions from cc-appeals-indictable-rights should be linked, the dependency named, and each remaining gap given a reason.

All three were made, and fresh readers re-read the changed fields in both languages.

| Round | Scope | Fields | Wrong | Defensible |
| --- | --- | --- | --- | --- |
| 4 | the six s. 688 rules, all fields; the defLinks of every other rule | 96 | 1 | 3 |
| 5 | the six s. 688 rules, all fields | 54 | 0 | 4 |
| 6 | CC-688-2-LEAVE and CC-688-4, all fields | 18 | 0 | 3 |
| 7 | CC-688-1, all fields, after Steward's recheck | 9 | 0 | 1 |

The round 4 reader worked from the checklist items in its brief, because the brief did not list the error-patterns file. Rounds 5 and 6 read the file in full.

Wrong, applied: CC-688-2-LEAVE's statement limited the leave power to the proceedings listed in s. 688(2), but no condition said so. It now has that condition.

Defensible, taken up:
- CC-688-1's edge to "688(2)" says it is the literal target and resolves to the leave power, while the limit itself is the s. 688(2)(a) edge.
- CC-688-4's edge to s. 686(4)(b)(ii) and its statement note that the subsection speaks of the appellant, while on a s. 686(4) appeal from an acquittal the accused is usually the respondent.
- CC-688-4's statement says "including" before its list of sentencing powers, so the list does not read as complete.
- CC-688-2-LEAVE now quotes all of s. 688(2).
- After round 6, by the drafter: the commentary sentence was dropped from CC-688-4's statement (error pattern 95); each of its edges quotes the overriding words "may exercise its power to impose sentence notwithstanding that the appellant is not present"; and the full note sits on the first edge only.

Defensible, not taken up:
- CC-688-4 keeps actor "the Act", as the house's other savings do.
- CC-688-1 has no edges to s. 688(2)(b) and (c). Section 688(1) covers only the hearing of the appeal, as Steward's review says.

Definition links: 101 links on 38 rules. They go to the s. 673 definitions of court of appeal, indictment, sentence and trial court (cc-appeals-indictable-rights); to the s. 2 definitions of prosecutor, provincial court judge, unfit to stand trial and mental disorder (cc-appeals-supreme-court); and to property (cc-foundations-general). The slice imports those modules and proves every link (def_links_resolve), and the tool checks each id against the landed results file.

Gaps, each with its reason:
- counsel, audioconference and videoconference (s. 2): defined in the Code but not encoded in any landed block, so there is nothing to link;
- judge for Part XIX (s. 552) and the not-criminally-responsible verdict (s. 672.1): defined in other Parts that no landed block encodes as definitions;
- special verdict and custody: not defined in the Code;
- Part XIX trials, s. 553, re-election under ss. 561(5) and 561.1, s. 672.45 and the orders of ss. 164.2, 462.37, 738 and 739: provisions, not definitions, recorded as override edges or conditions;
- unreasonable verdict, miscarriage of justice, substantial wrong, prejudice, fitness of sentence, sentence fixed by law and what justice requires: no statutory definition, so their content is case law;
- rules of court: made by each court of appeal, outside the Code.

After Steward's recheck of 3ed5080f, CC-688-1 changed in three ways. Its statement and conditions now carry the s. 688(2)(a) exception: a represented appellant at a hearing on a question of law alone, unless rules of court provide for presence or leave is given. It keeps the edge to s. 688(2)(a). The broader edge to s. 688(2) is removed; the literal citation of subsection (2) stays in the edge words and the note. Round 7 re-read the rule in English and French: no wrong field. One defensible finding was not taken up: the rule links no definition, because its quote uses no linkable term.

The verdict files of this directory hold every finding with its reason.
