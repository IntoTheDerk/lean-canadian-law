# Steward separate bilingual second reading response

The reviewer was a separate OpenAI GPT-6 run, the same family as the drafter. The reader checked both pinned C-46 texts, 17 rules across eight fields per rule, and six statutory goldens plus a threshold/formula classification check.

The [initial verdict](steward-second-reading-initial-2026-12-16.json) records 136 judgments. 97 ok, 2 wrong, 24 missing, 13 contestable. 0 of 17 rules were right on all eight fields in that packet.

Flagged fields by category: kind 0, actor 7, statement 7, conditions 8, overrides 1, quote 0, formula 0, defLinks 16.

The rule changes below implement the semantic findings. The definition-link findings are recorded as named dependencies. The branch reuses the two landed definitions in their existing modules. The other 14 defined terms remain gaps, including the parallel sentencing-procedure slice’s Part XXIII terms. This preserves independent landing and keeps each future definition in its owning slice.

| Rule | Rule change | Retained or deferred definition links |
|---|---|---|
| `CC-730-1` | States the two French negative descriptions and literal disjunction. Withholds cases satisfying only one. | Accused and court (s. 716). Organization (s. 2) links to CC-2-ORG. |
| `CC-730-2` | Narrows the actor to the accused subject to the instrument. States that the custody order prevents continuation under this subsection. Adds the Part XVI, instrument-terms and disposition limits to conditions. | Accused and court (s. 716). Appearance notice, summons, undertaking, release order and justice (s. 2). Part XVI judge and accused terms inform the cross-scope reference (s. 493). |
| `CC-730-3` | Definition dependencies recorded. | Offender (s. 2) and court (s. 716). |
| `CC-730-3A` | Definition dependencies recorded. | Offender (s. 2). |
| `CC-730-3B` | Lists the Attorney General and the additional summary-conviction informant or agent route without making them mutually exclusive. | Offender (s. 2), court (s. 716), and the Part XXVII informant and summary conviction court context (s. 785). Attorney General (s. 2) links to CC-2-AG. |
| `CC-730-3C` | Definition dependencies recorded. | Offender (s. 2). |
| `CC-730-4A` | Expands s. 732.2(5)(a)–(c) timing and marks the bilingual conjunction. Leaves disputed timing outside the determinate scope. | Offender (s. 2) and court (s. 716). |
| `CC-730-4B` | Definition dependencies recorded. | Offender (s. 2). |
| `CC-731-1A` | Definition dependencies recorded. | Offender (s. 2) and court (s. 716). |
| `CC-731-1B` | Expresses the probation order as a distinct direction alongside a qualifying sentence. | Offender (s. 2), court and fine (s. 716). |
| `CC-731-2` | Definition dependencies recorded. | Accused and court (s. 716). |
| `CC-731.1-1` | Attaches the duty to the point before an order is made. | Court (s. 716). |
| `CC-731.1-2` | Uses a neutral judicial actor and states the saving directly. Shares the explanation on the first of the two certainty edges. | No definition-link finding. |
| `CC-732-1A` | Marks the French convicting-and-sentencing actor and the French facility wording. Withholds cases where the courts differ. | Offender (s. 2), court and fine (s. 716). |
| `CC-732-1B` | Marks the French actor qualification. States both formulations of the order reference and keeps interim release apart from the qualified post-completion limb. | Offender and prison (s. 2), court and fine (s. 716). |
| `CC-732-2` | Marks the French already-serving wording in actor, statement and conditions. Withholds the precommencement case. | Offender and prosecutor (s. 2), and court (s. 716). |
| `CC-732-3` | Marks the French already-serving wording in actor, statement and conditions. Withholds the precommencement case. | Court (s. 716) and offender (s. 2, explicit in the French). |

## Corrected recheck

The same reader passed all six goldens and the threshold/formula classification. The recheck identified two successive wording refinements to the discharge eligibility explanation and an intermittent-sentence application wording refinement. After these corrections the [final verdict](steward-second-reading-final-2026-12-16.json) reports 136 of 136 judgments ok. The named definition and temporal gaps remain explicit. The verdict addresses the pinned statutory record, with no cross-family credit or separate shared-meaning ruling for the marked bilingual differences.

Steward retains this block in the Layer 4 judgement queue. The complete clean independent bilingual recheck and the recorded limits allow landing before a different model family judges it.
