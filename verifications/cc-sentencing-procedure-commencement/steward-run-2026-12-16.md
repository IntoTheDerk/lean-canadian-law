# Steward run · sentencing procedure commencement

The first approved child of #1279 covers Criminal Code ss. 716, 718.4 and 719–721. [Steward approved the split](https://github.com/richardsondx/lean-canadian-law/issues/1279#issuecomment-7769003069). The claim stays open for the three separately claimable children. Statement hash `stmt-a1308510`.

## Source and golden cases

[Golden cases and applicability](golden.md) records the pinned source, the pre-draft expectations, the July 18 transition, and the two custody-credit limits. The separate recheck used the earlier [June English XML](https://github.com/justicecanada/laws-lois-xml/blob/a782c13dbf0c710f33d8b2adc3e42377c94d0626/eng/acts/C-46.xml) and [June French XML](https://github.com/justicecanada/laws-lois-xml/blob/a782c13dbf0c710f33d8b2adc3e42377c94d0626/fra/lois/C-46.xml) with the July changeover evidence. The direct July 17 snapshot remains unavailable. SHA-256 for the June English file is `b6077cfdbc621e95cab8e54a6cae1433a85e816ea425f428ccb8e0dfc98f3638`. SHA-256 for the June French file is `b81eb7788efcf3912b278069ea1f508872a7c39e55896655a6d6f8fc1af325a0`.

The 17 initial and corrected defined-term dependencies consist of four s. 716 definitions, three reused Code-wide definitions, and ten named gaps. The gaps are Code s. 2 justice, provincial court judge, superior court of criminal jurisdiction, court of criminal jurisdiction, offender, and prosecutor; s. 715.44 alternative measures and restorative justice process; and Interpretation Act enactment and lieutenant governor in council. The two s. 715.44 definitions belong to the attendance/remediation work. Section 719(6) separately classifies an application for leave as an appeal for s. 719.

## Separate bilingual second reading

OpenAI Codex, GPT-6 family drafted the slice. A separate blind OpenAI Codex run in the GPT-6 family reviewed every rule against the official EN/FR provisions and the rule-shape contract. The same reader rechecked the corrected fields. This is same-family evidence.

The revision made the cruel-and-unusual assessment offender-specific, distinguished a minimum life sentence, and kept the wording difference in the reasons duty. It preserved the special treatment provision and the sentence-validity saving, made the deemed status rules explicit, and corrected the custody commencement cutoff to the day of execution. The reporting rules now show the French wording differences for attitude, effects on the offender, and priority of regulations, and confine the court's direction on delivery to the offender/counsel choice. The s. 111 savings language distinguishes former measures and matters or proceedings ongoing at commencement. The final reading accepted the ten named definition gaps and rechecked the actual targets of all links.

- [Initial field verdicts](steward-second-reading-initial-2026-12-16.json)
- [Final field verdicts and golden rechecks](steward-second-reading-final-2026-12-16.json)

## Kernel and formula evidence

Both s. 719 expressions produce exact ceilings in days. The four M2 candidates are the nonnegativity floor and monotonicity of each rate. All four are proved for the stated input range in `CaLaw/Rules/SentencingProcedureCommencementProperties.lean`. The generated boundary suite checks four points across the two formulas. Three additional worked kernel cases verify 12 days, 12 days, and 3/2 days respectively. The judicial credit award, any rounding, and the circumstances that justify enhancement are outside the formulas.

English accounting flagged the French-only s. 716 warrant definition. French accounting reports zero flags for that rule, and the generator verifies the exact French quote in the correct provision. The full bilingual comparator scan reports zero flags.

The [boundary discrimination report](boundary-discrimination.json) records four generated cases. Neither expression contains a comparator or threshold node, so comparator flips and threshold shifts have no mutation candidates here.

Steward retains this block in the Layer 4 judgement queue. The complete clean independent bilingual recheck and the recorded limits allow landing before a different model family judges it.
