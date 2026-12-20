# Sentencing procedure commencement golden cases

Prepared from the English and French Criminal Code XML before rule drafting on 2026-12-16. Source pin `855cdfc65207a6906c414e09a77d7f93267c5356`, point-in-time 2026-07-18.

| Provision | Expected kind and test | Expected edge |
|---|---|---|
| 718.4(1)–(2) | Duty to shorten a specified minimum term that would constitute cruel and unusual punishment in the circumstances. Minimum life imprisonment takes the case outside subsection (1). | Exception from (2) to (1). |
| 719(3)–(3.1) | Discretion to credit offence-related custody. The ordinary ceiling is a separate mandatory limit. The exceptional ceiling applies when circumstances justify it. | Notwithstanding edge from (3.1) to (3). |
| 719(1), (4) and (5) | Sentence normally starts on imposition. The custody start or deemed resumption rule and the fine-default execution rule have their own triggers. | Two notwithstanding edges targeting (1). |
| 721(1)–(2) | Probation officer must file a written report when required by the court for a non-organization accused who pleads guilty or is found guilty. Provincial regulations govern qualifying offences and form or content. | Subject-to edge from (1) to (2). |
| 721(3)(b) | The history-reporting duty preserves the limits of Youth Criminal Justice Act subsection 119(2). | Subject-to edge to the external provision. |

## Worked custody credit caps

- With 12 days of offence-related custody under subsection 719(3), the ordinary ceiling is 12 days. The court may grant a smaller amount.
- With eight such days and circumstances that justify subsection 719(3.1), the ceiling is 12 days. The court may grant a smaller amount.
- With one such day under subsection 719(3.1), the exact rate product is 3/2 days. The expression models the ceiling and leaves any rounding or actual award outside the calculation.

## Applicability boundaries

- For the newly enacted s. 718.4, July 17, 2026 is before commencement, and July 18 is the first day the section applies to an otherwise qualifying sentencing under the pinned text. The life minimum remains outside subsection (1).
- Compare the July 17 and July 18 versions of s. 716, s. 720(2) and paragraph 721(3)(c). From July 18, the s. 716 definition of alternative measures is repealed, s. 715.44 supplies the terms for the changed provisions, and [S.C. 2026, c. 19, s. 111](https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2026_19/page-9.html) preserves affected legacy measures and extends the new provisions to matters or proceedings ongoing at commencement.

## Definition closure and dependencies

The initial scan identified 12 defined terms or statutory senses. Four belong to s. 716 and are carried here: accused, court, fine, and the French-only *mandat d’incarcération*. Three Code-wide terms reuse existing rules: Attorney General, organization, and victim. Two definitions link to the approved future s. 715.44 slice: alternative measures and restorative justice process. The remaining named dependencies are enactment (Interpretation Act s. 2(1)), provincial lieutenant governor in council (Interpretation Act s. 35(1)), and prosecutor (Criminal Code s. 2). The s. 719(6) leave-application inclusion is local to s. 719 and adds its own scoped rule. The bilingual dependency check also identified justice, offender and provincial court judge in Code s. 2. These three general definitions are outside the slice and are recorded as gaps where no stable landed link is available.

Section 320.23, s. 730, YCJA ss. 50, 74 and 119(2), the legacy Young Offenders Act, any applicable provincial reporting regulation, and the transition in S.C. 2026, c. 19, s. 111 are statutory dependencies. The applicable provincial instrument depends on facts the slice does not model. The application of constitutional proportionality and the exercise of the custody-credit discretion remain case-law questions.

The English file is `eng/acts/C-46.xml` (SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`), and the French file is `fra/lois/C-46.xml` (SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`). Both are current to 2026-07-21. The post-commencement test interval `[2026-07-18, 2026-07-22)` describes the pinned evidence window for the amended provisions, with July 22 as the first day beyond the snapshot's stated coverage. It does not denote a repeal. The current s. 719 wording has been in force since 2018-12-13. Sections 720(1) and 721's unchanged portions predate the July 2026 amendments.

The [prior official consolidation](https://laws-lois.justice.gc.ca/PDF/C-46.pdf#page=1054) shows the earlier s. 720(2) treatment-program-only rule and earlier para. 721(3)(c) alternative-measures history. The [prior s. 716 bilingual definitions](https://laws-lois.justice.gc.ca/PDF/C-46.pdf#page=1042) locate the former definition. Sections 60, 63–65, 87, 111 and 205 of the [Protecting Victims Act](https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2026_19/FullText.html) identify the changed law and its commencement; [YCJA s. 50](https://laws-lois.justice.gc.ca/eng/acts/Y-1.5/section-50.html) and [s. 119](https://laws-lois.justice.gc.ca/eng/acts/Y-1.5/section-119.html) identify the external youth-sentencing and records limits.
