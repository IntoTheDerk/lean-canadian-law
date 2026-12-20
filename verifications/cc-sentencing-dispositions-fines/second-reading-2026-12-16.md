# cc-sentencing-dispositions-fines: second reading, 16 Dec 2026

Same-family second reading. The drafter and every reader are Anthropic Claude (claude-opus-5-5, Claude Code). Each reader was a fresh agent given only the draft rules (the results JSON), the English and French text of Criminal Code ss. 734 to 734.8, docs/rule-shape.md and docs/error-patterns.md, which it worked through as a checklist. Source: Justice Canada laws-lois-xml commit 855cdfc65207a6906c414e09a77d7f93267c5356, eng/acts/C-46.xml and fra/lois/C-46.xml (lims:pit-date 2026-07-18, current-date 2026-07-21).

| Round | Scope | Fields | Wrong | Defensible |
| --- | --- | --- | --- | --- |
| 1 (reader A) | ss. 734 to 734.3, 15 rules | 135 | 5 | 5 |
| 1 (reader B) | ss. 734.4 to 734.8, 23 rules | 207 | 9 | 12 |
| 2 | 16 revised rules, all fields | 144 | 4 | 8 |
| 3 | 6 revised rules, all fields | 54 | 0 | 3 |

## Wrong findings, all applied

| Round | Rule | Field | Correction |
| --- | --- | --- | --- |
| 1 | CC-734-4 | overrides | Deeming edge for "shall be deemed to be imposed". |
| 1 | CC-734-5 | amounts | The two-years-less-a-day cap for summary conviction offences. |
| 1 | CC-734-8 | overrides | subjectTo edges to every encoded provision of ss. 734 to 734.8 and to s. 736 (error patterns 36 and 52). |
| 1 | CC-734.3-CHANGE | overrides | Second subjectTo edge, to s. 482.1. |
| 1 | CC-734.3-READ | overrides | Deeming edges to every encoded provision that refers to the order. |
| 1 | CC-734.4-2-BELONG | overrides, conditions | Exception edge to s. 734.4(1); the subsection (1) antecedent restored; "proceedings mentioned in paragraph (a)" kept whole. |
| 1 | CC-734.6-2 | overrides | Deeming edge for "as if it were a judgment obtained by the Attorney General". |
| 1 | CC-734.7-4 | overrides | Edge to s. 734.6(2) as well. |
| 1 | CC-734.8-1 | formula | The penalty is a typed formula: fine plus committal costs. |
| 1 | CC-734.8-3-a | amounts | The one-day unit. |
| 1 | CC-734.8-3-b | statement, conditions | The French shared meaning: the fee bar applies after the warrant is executed. |
| 1 | CC-734.8-4 | conditions | The "under this section" and "if the offender is imprisoned" limits. |
| 2 | CC-734.3-READ | overrides | Deeming edge to s. 734.2(2). |
| 2 | CC-734.8-1 | defLinks | Linked to default of payment ("the defaulter"; French "la personne en défaut de paiement"). |
| 2 | CC-734.8-3-a, -3-b | conditions | The time limit is on acceptance after execution, not on the offer. |

## Defensible findings taken up

- CC-734.4-1-BELONG no longer imports "s. 734.4(2) does not apply"; the exception edge carries it.
- CC-734.4-3-a and -3-b carry exception edges to s. 734.4(1) and (2), since a direction redirects proceeds; -3-b quotes the shared chapeau.
- CC-734.5-a's quote no longer ends with a stray "(b)"; CC-734.7-3 carries subjectTo edges to Parts XVI and XVIII.
- CC-734.3-READ carries its scope and changed-order limits as conditions; CC-734.8-3-b quotes the whole of s. 734.8(3).

## Defensible findings not taken up

- The s. 734(5)(a) default term and the s. 734.8(2) reduction stay untyped: the formula language has no division by a variable and no rounding.
- CC-734-8-EXC stays an exemption; CC-734.2-2 stays a definition with a forGreaterCertainty edge; CC-734.7-4 stays a definition.
- CC-734.3-READ has no deeming edges to s. 734(6) or s. 734.6(2): the English refers there to "the order", but the French texts do not ("ordonnance" is absent), so they are left out on the shared meaning.
- The "In this section" and "for the purposes of" scopes of CC-734-3 and CC-734.8-1 stay in their statements.

## French version

The English is encoded, except where the French is narrower and the rule takes the shared meaning:
- s. 734.8(3): the French ties both limbs (the whole-day minimum and the unpaid-fee bar) to acceptance after the warrant is executed ("à moins que ... et que"); CC-734.8-3-b encodes that narrower meaning, where the English fee limb has no time limit.

Other recorded differences, none changing a rule:
- s. 734(1)(b): no French word for "required".
- s. 734(2): French "pouvant être" imposed in lieu of forfeiture.
- s. 734(6): in French "in whole or in part" attaches to the money found.
- s. 734.1(c): French "l'échéance" has no instalment wording.
- s. 734.3: French "vaut mention de l'ordonnance modifiée" for "shall be read as including".
- s. 734.5: French "document — licence ou permis".
- s. 734.6(1): the French forfeiture trigger lacks "not paid as required by the order", and names only "l'ordonnance de confiscation".
- s. 734.6(2): French adds "contre le délinquant" and "devant ce tribunal".
- s. 734.8(1)(a): French plural "les amendes".

The four verdict files of this directory hold every finding with its reason.
