# Summary appeal initiation and release lift

Lift claim #1795 covers Criminal Code Part XXVII, ss. 812–820.
The drafter and independent reader each used OpenAI Codex GPT-6.
The reader worked separately and examined every touched field against the full English and French Justice Canada XML at commit `855cdfc65207a6906c414e09a77d7f93267c5356`.
The source has point-in-time date 2026-07-18 and is current to 2026-07-21.

## Conditional record accounting

| Accepted ID | Typed predicate | Prose entries |
| --- | --- | --- |
| `CC-812-1` | `forumDefinition` | 1 |
| `CC-812-2` | `nunavutForumEnglish` | 1 |
| `CC-813-a-CONVICTION-ORDER` | `defendantConvictionOrOrder` | 2 |
| `CC-813-a-SENTENCE` | `defendantSentence` | 2 |
| `CC-813-a-VERDICT` | `defendantVerdict` | 2 |
| `CC-813-b-ORDER` | `prosecutionStayOrDismissal` | 2 |
| `CC-813-b-SENTENCE` | `prosecutionSentence` | 2 |
| `CC-813-b-VERDICT` | `prosecutionVerdict` | 2 |
| `CC-813` | `federalAppealRights` | 2 |
| `CC-814-1` | `manitobaAlbertaVenue` | 2 |
| `CC-814-1-OTHER-PLACE` | `manitobaAlbertaOtherPlace` | 3 |
| `CC-814-2` | `saskatchewanVenue` | 2 |
| `CC-814-2-OTHER-PLACE` | `saskatchewanOtherPlace` | 3 |
| `CC-814-3` | `britishColumbiaVenue` | 2 |
| `CC-814-3-OTHER-PLACE` | `britishColumbiaOtherPlace` | 3 |
| `CC-814-4` | `territorialVenue` | 2 |
| `CC-815-1` | `notice` | 1 |
| `CC-816-1` | `custody` | 3 |
| `CC-816-1-SURRENDER` | `surrenderTerm` | 1 |
| `CC-816-1.1` | `immediateRelease` | 2 |
| `CC-816-2` | `incorporatedReleaseProcedure` | 1 |
| `CC-817-1` | `appearBeforeJustice` | 3 |
| `CC-817-1-RECOGNIZANCE` | `orderRecognizance` | 1 |
| `CC-817-2` | `recognizanceAppearanceTerm` | 1 |
| `CC-818-1` | `canSeekReview` | 1 |
| `CC-818-2-a-DISMISS` | `dismissReview` | 3 |
| `CC-818-2-b-ALLOW` | `allowReview` | 3 |
| `CC-819-1` | `requestHearingDate` | 3 |
| `CC-819-2` | `fixHearingDate` | 2 |
| `CC-820-1` | `paymentSaving` | 2 |

All 30 conditional records carry typed gates, retaining all 60 prose entries. The four other records have empty condition fields.

## Independent findings and recheck

- Both Nunavut forum paths require ss. 813–828. The English route accepts verdicts. The French route covers convictions, orders and sentences. The printed forum names and successor-court application remain external.
- The federal Attorney General and agent route requires affirmative clearance of the s. 813 contrary-law proviso, in addition to federal institution and conduct. Appealed outcomes refer to the defendant in the same proceeding.
- Section 817(1) requires a reasonable opportunity for the prosecutor and respondent before an order for a recognizance. The s. 817(3) exception is composed into the three relevant predicates through an affirmative scope fact.
- The s. 818(1) gate matches the accepted prior-order condition. A separate predicate supplies standing and the before-or-during hearing window. Section 819(1) takes completed legal days from notice under s. 815 and an established within-window hearing status. Its 30-day boundary starts on expiry.
- The independent reread sustained all 30 mappings and the revised helpers. It confirmed exact JSON parity with the accepted records after removal of the new typed field.

## External inputs and remaining scope

The typed gates take established facts about the same proceeding. Court identity and territorial routing, hearing geography and appointment, local notice rules and extensions, the section 515 order and incorporated ss. 495.1, 512.3 and 524, discretionary recognizance amounts, sureties or deposits, the review merits and replacement order, and the s. 820(2) contrary-proof presumption remain in the accepted prose. Legal computation of notice days and case law or source versions after the pin were outside the reading.

The generated Lean slice has 60 applicability witnesses, six separate boundary or helper witnesses, and one coverage theorem.
