# cc-sentencing-dispositions-surcharges: second reading, 16 Dec 2026

Same-family second reading. The drafter and every reader are Anthropic Claude (claude-opus-5-5, Claude Code). Each reader was a fresh agent given only the draft rules (the results JSON), the English and French text of Criminal Code ss. 735 to 737.1, docs/rule-shape.md and docs/error-patterns.md, which it worked through as a checklist. Source: Justice Canada laws-lois-xml commit 855cdfc65207a6906c414e09a77d7f93267c5356, eng/acts/C-46.xml and fra/lois/C-46.xml (lims:pit-date 2026-07-18, current-date 2026-07-21).

| Round | Scope | Fields | Wrong | Defensible |
| --- | --- | --- | --- | --- |
| 1 (reader A) | ss. 735, 736 and 737.1, 16 rules | 144 | 4 | 4 |
| 1 (reader B) | s. 737, 17 rules | 153 | 2 | 8 |
| 2 | 10 revised rules, all fields | 90 | 0 | 4 |

The typed formula (s. 737(2)(a), 30% of the fine imposed for the offence) was checked by both readers against the English "30%" and the French "trente pour cent"; no formula finding was wrong.

## Wrong findings, all applied

| Round | Rule | Field | Correction |
| --- | --- | --- | --- |
| 1 | CC-735-1-a, CC-735-1-b | overrides | Edges for "except where otherwise provided by law" (subjectTo) and "in lieu of any imprisonment" (exception) on both paragraphs (error pattern 48). |
| 1 | CC-736-1-a, CC-736-1-b | conditions | The two-year limit on earning credits (error pattern 32). |
| 1 | CC-737-2.2, CC-737-2.3 | conditions | The "for the purposes of" scope (error pattern 42). |

## Defensible findings taken up

- CC-736-1-a quotes the whole of s. 736(1), so its admissibility condition sits inside its quote.
- CC-736-4 carries the s. 736(1) terms (admissibility and the two-year period) as a condition.
- CC-737-2.1 no longer repeats the s. 737(8) start-date limit, which CC-737-8 carries as a gate with edges to s. 737(2.1) to (2.4) (error pattern 66).
- CC-737-4 records the trigger of the reasonable-time fallback; CC-737-7-b names the provisions it applies to.

## Defensible findings not taken up

- The s. 737(2)(a) rate is recorded as 30/100 under the "%" unit, the house form (the checker prints it as "30%").
- CC-737-5's actor is "the province in which the surcharge is imposed", an inference from a passive provision.
- CC-736-2-OTHER stays a permission; CC-737-7-b's deeming edge targets s. 734.1, the provision the notice stands in for.
- CC-735-1-a and -b keep subjectTo for "except where otherwise provided by law" (exception is also a reasonable kind).

## French version

The English is encoded. Recorded differences:
- s. 737(5): French "victimes d'actes criminels" for "victims of offences". In the Code's French, "acte criminel" names an indictable offence (s. 735(1)(a)), which would make the French narrower; read as the ordinary phrase for victims of crime, both versions mean the same. Not adjudicated here: the English is encoded and the point is flagged for a cross-family or legal reading.
- s. 737(3): French "a la capacité de payer" does not repeat "the higher amount"; the rule follows the narrower English.
- s. 737(8): French "commise après l'entrée en vigueur" against English "committed after the day on which"; the rule follows the English.
- s. 737.1(4): English "is exercising its jurisdiction", French "a compétence"; the rule follows the English.
- s. 735(1): the French "Sauf disposition contraire de la loi" opens the subsection, so it governs the whole liability; the English places it after "to be fined in an amount". Both rules carry the edge.
- s. 736(1)(b): French "la peine" for "the fine"; s. 737(2.1)(b), (2.2), (4) and (7): wording differences with the same effect.

The three verdict files of this directory hold every finding with its reason.
