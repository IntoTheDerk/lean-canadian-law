# eta-admin-penalty-special-regimes: second reading, 16 Dec 2026

Same-family second reading. The drafter and every reader are Anthropic Claude (claude-opus-5-5, Claude Code). Each reader was a fresh agent given only the draft rules (the results JSON), the English and French text of Excise Tax Act ss. 285.01, 285.02, 285.03 and 285.1, docs/rule-shape.md and docs/error-patterns.md, which it worked through as a checklist. Source: Justice Canada laws-lois-xml commit 855cdfc65207a6906c414e09a77d7f93267c5356, eng/acts/E-15.xml and fra/lois/E-15.xml (lims:pit-date 2026-10-29, current-date 2026-10-29).

| Round | Scope | Fields | Wrong | Defensible |
| --- | --- | --- | --- | --- |
| 1 (reader A) | ss. 285.01 to 285.03, 22 rules | 198 | 3 | 4 |
| 1 (reader B) | s. 285.1, 32 rules | 288 | 8 | 16 |
| 2 | 16 revised rules, all fields | 144 | 3 | 10 |
| 3 | 5 revised rules, all fields | 45 | 0 | 6 |

Every reader worked the typed formulas by hand: s. 285.02 (greater of $250 and 50% of the tax evaded), s. 285.03(2) (lesser of 50% of the amount sought to be avoided and $100,000 plus gross entitlements), s. 285.1(3)(a) (greater of $1,000 and gross entitlements), s. 285.1(5) (greater of $1,000 and the lesser of $100,000 plus gross compensation and 50% of the (A), (B) and (C) amounts, each floored at nil, (A) by the general rule in s. 125) and the s. 285.1(14) maximum. No formula finding was wrong.

## Wrong findings, all applied

| Round | Rule | Field | Correction |
| --- | --- | --- | --- |
| 1 | ETA-285.01-3-b | statement | Editorial fragment removed. |
| 1 | ETA-285.01-6 | conditions | The assessed-penalty scope, the due-diligence defence and the s. 285.01(7) carve-out. |
| 1 | ETA-285.03-1-S325P | statement | Restores "is or may be relevant" and the arm's length test "immediately before". |
| 1 | ETA-285.1-1-PROP | statement | Restored after the editorial-note cleanup left it empty. |
| 1 | ETA-285.1-15-b | statement | Restored, stating the employee test in full. |
| 1 | ETA-285.1-15-b | conditions | The opening words of s. 285.1(15) spelled out. |
| 1 | ETA-285.1-15-a | overrides | "subsections (2) to (5) do not apply" now reaches (3)(a), (3)(b) and (5) as well (error pattern 52). |
| 1 | ETA-285.1-7, -8-a, -12-b | defLinks | Linked to participate. |
| 1 | ETA-285.1-5 | statement | The (A), (B) and (C) amounts are floored one by one; the formula takes one amount under each. |
| 2 | ETA-285.1-5 | conditions | A round-1 condition that would have excluded the $1,000 minimum is removed. |
| 2 | ETA-285.1-12-b | conditions | Activity, the (3)(a) penalties excluded, the void-assessment carve-out and the prior-notice limit. |
| 2 | ETA-285.1-15-b | defLinks | Linked to excluded activity. |

## Defensible findings taken up

- ETA-285.01-4-b and -4-c quote the opening words of s. 285.01(4), as -2-b and -3-b do.
- ETA-285.1-10's deeming reaches s. 285.1(4) as well as (2).
- ETA-285.1-2's actor names the person who causes another to make or furnish the statement.
- ETA-285.1-3-a and -3-b link false statement; -12-c carries its exclusion limits as conditions.

## Defensible findings not taken up

- The s. 285.1(5) formula takes one amount under each of (A), (B) and (C). Where a false statement bears on several reporting periods, taxes or rebates, each amount is floored separately and all are totalled; that total is not encoded (named as a limit in the property file and the pull request).
- ETA-285.01-6 stays kind definition with actor the Act (a rule that removes a defence fits no kind exactly).
- ETA-285.1-8-a keeps one deeming edge, to s. 285.1(2); its note states the whole-section scope (other than (4) and (5)).
- ETA-285.1-12-b and -12-c keep the s. 285.1(12) scope in the statement; the exclusions stay in prose as input adjustments to the gross entitlements and gross compensation variables.
- ETA-285.1-15-b quotes para. (b) only; its sibling -15-a quotes the opening words.

## French version

The English is encoded. No French reading leads to a different rule. Recorded differences:
- s. 285.1(5)(b)(ii)(B) and (C): the French refers to "division (A)" and "division (B)" where the amounts are labelled (I) and (II); in context both versions mean (I) minus (II).
- s. 285.03(1), section 325 avoidance transaction: French "lorsque le paragraphe 325(5) s'applique ... dépasserait" for "if subsection 325(5) applied ... would exceed".
- s. 285.03(1)(b)(ii): French "dû" with no separate word for "remittable".
- s. 285.1(4): the French pairs "makes" with "to another person" and participation with "by or on behalf of".
- Lists in s. 285.1 add « mécanisme » beside « régime ».
- ss. 285.02 and 285.1(3)(a): "250 $ ou, s'il est plus élevé" and "1 000 $ ou, s'il est plus élevé" are the greater-of comparators the comparator tool does not recognize.

The four verdict files of this directory hold every finding with its reason.
