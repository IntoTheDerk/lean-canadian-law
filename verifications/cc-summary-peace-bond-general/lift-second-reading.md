# Layer 3 bilingual reading of Criminal Code ss. 810 and 810.01

Claim #1809 and accepted statement hash `stmt-1c42026e`. Separate drafting and review contexts both used OpenAI Codex GPT-6. The reviewer independently checked the 22 s. 810 and 20 s. 810.01 mappings against the English and French source pins from Justice Canada XML revision `855cdfc65207a6906c414e09a77d7f93267c5356`. Removing the new field reproduces the accepted export exactly, including all 55 prose conditions.

The reader found that the shared optional-condition gate needed the statutory reasonableness requirement. The correction makes reasonableness a conjunct in both branches and adds a negative witness for each section. The reviewer rechecked the corrected optional, sampling, and monitoring gates and sustained all 42 mappings.

| Conditional record | Section and sustained gate |
| --- | --- |
| `CC-810-1` | `general / layInformation` |
| `CC-810-1-a` | `general / injuryOrDamageFear` |
| `CC-810-1-b` | `general / section1621Fear` |
| `CC-810-2` | `general / receiveInformation` |
| `CC-810-3` | `general / recognizance` |
| `CC-810-3.01` | `general / committal` |
| `CC-810-3.02` | `general / optionalCondition` |
| `CC-810-3.02-a` | `general / optionalCondition` |
| `CC-810-3.02-b` | `general / sampleOnDemand` |
| `CC-810-3.02-c` | `general / sampleAtIntervals` |
| `CC-810-3.1` | `general / considerPossessionProhibition` |
| `CC-810-3.1-ADD-CONDITION` | `general / addPossessionProhibition` |
| `CC-810-3.11` | `general / specifySurrender` |
| `CC-810-3.11-a` | `general / specifySurrender` |
| `CC-810-3.11-b` | `general / specifySurrender` |
| `CC-810-3.12` | `general / recordReasonsForOmission` |
| `CC-810-3.2` | `general / considerProtectiveConditions` |
| `CC-810-3.2-a` | `general / locationCondition` |
| `CC-810-3.2-b` | `general / contactCondition` |
| `CC-810-4` | `general / form23Warrant` |
| `CC-810-4.1` | `general / varyCondition` |
| `CC-810-5` | `general / proceeding` |
| `CC-810.01-1` | `intimidationOrOrganizedCrime / layInformation` |
| `CC-810.01-2` | `intimidationOrOrganizedCrime / receiveInformation` |
| `CC-810.01-3` | `intimidationOrOrganizedCrime / recognizance` |
| `CC-810.01-3.1` | `intimidationOrOrganizedCrime / extendedRecognizance` |
| `CC-810.01-4` | `intimidationOrOrganizedCrime / committal` |
| `CC-810.01-4.1` | `intimidationOrOrganizedCrime / optionalCondition` |
| `CC-810.01-4.1-a` | `intimidationOrOrganizedCrime / optionalCondition` |
| `CC-810.01-4.1-b` | `intimidationOrOrganizedCrime / electronicMonitoring` |
| `CC-810.01-4.1-c` | `intimidationOrOrganizedCrime / optionalCondition` |
| `CC-810.01-4.1-d` | `intimidationOrOrganizedCrime / optionalCondition` |
| `CC-810.01-4.1-e` | `intimidationOrOrganizedCrime / optionalCondition` |
| `CC-810.01-4.1-f` | `intimidationOrOrganizedCrime / sampleOnDemand` |
| `CC-810.01-4.1-g` | `intimidationOrOrganizedCrime / sampleAtIntervals` |
| `CC-810.01-5` | `intimidationOrOrganizedCrime / considerPossessionProhibition` |
| `CC-810.01-5-ADD-CONDITION` | `intimidationOrOrganizedCrime / addPossessionProhibition` |
| `CC-810.01-5.1` | `intimidationOrOrganizedCrime / specifySurrender` |
| `CC-810.01-5.2` | `intimidationOrOrganizedCrime / recordReasonsForOmission` |
| `CC-810.01-6` | `intimidationOrOrganizedCrime / varyCondition` |
| `CC-810.01-7` | `intimidationOrOrganizedCrime / appliesToRecognizance` |
| `CC-810.01-8-AG` | `intimidationOrOrganizedCrime / proceeding` |

The ordinary recognizance ceiling is 12 months in both sections. The 24-month s. 810.01 ceiling requires the merits finding and the qualifying prior-conviction finding. Code committal is limited to 12 months. The s. 810.01 monitoring trigger is a request from the locally defined Attorney General, while laying information under s. 810.01 requires consent. Sampling gates reflect operation of the conditions, distinguishing grounds held by an authorized demander from intervals lawfully set and served in Form 51. The statutory prerequisites for initially imposing a condition are captured by the optional-condition gate.

Operative versions remain external, including September 1, 2024 for the revised weapons lists and July 18, 2026 for the amended French s. 810(1)(b). The reading reserves English and French differences in the timing or wording of consideration under ss. 810(3.1), 810(3.2) and 810.01(5), and differences in contact and surrender language. Proper forum, territorial division, the YCJA routes under ss. 14(2) and 20(2), qualifying fears and offences, Attorney General identity or delegation, item classification and handling, notices and required forms, Part XXVII adaptations, and judicial findings remain external inputs.
