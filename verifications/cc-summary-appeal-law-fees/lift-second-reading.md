# Summary appeal on a question of law and fees lift

Lift claim #1798 covers Criminal Code Part XXVII, ss. 839–840.
The drafter and independent reader each used OpenAI Codex GPT-6.
The independent reader checked all ten typed mappings against the full English and French Justice Canada XML at commit `855cdfc65207a6906c414e09a77d7f93267c5356`.
The record is pinned to point-in-time 2026-07-18, current to 2026-07-21.

| Accepted ID | Typed predicate | Prose entries |
| --- | --- | --- |
| `CC-839-1-a` | `appealFrom822` | 3 |
| `CC-839-1-b` | `appealFrom834` | 4 |
| `CC-839-1.1` | `appealFromNunavutJudge` | 3 |
| `CC-839-2` | `adaptedAppealProcedure` | 1 |
| `CC-839-3` | `costs` | 2 |
| `CC-839-4` | `enforcement` | 1 |
| `CC-839-5` | `federalAppealRights` | 2 |
| `CC-840-1` | `scheduledFee` | 3 |
| `CC-840-2-EXCLUDE` | `provincialExclusion` | 2 |
| `CC-840-2-REPLACE` | `provincialSubstitute` | 3 |

The independent reader sustained all ten mappings and verified that removing the new typed field gives exact JSON parity with the accepted export. All 24 prose conditions were preserved.

The route classification resolves the priority of subsection 839(1.1) before selecting an ordinary branch. The ordinary receiving court is the court of appeal defined in s. 673. The federal gate qualifies the proceeding for the Attorney General of Canada. The provincial comparator right and actual appeal route remain external.

The gates take established findings about a single appeal, proceeding or fee. Adaptations of the incorporated appeal provisions, exercise of costs discretion, original-court enforcement, schedule item selection, the legal timing and scope of any provincial order, and the replacement tariff remain external. The separate reading did not consider case law, local instruments or later source versions.

The generated Lean slice adds 20 positive and negative gate checks, two boundary or composition witnesses, and one coverage theorem.
