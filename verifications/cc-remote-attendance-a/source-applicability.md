# Remote attendance A source and applicability

Claim [#1385](https://github.com/richardsondx/lean-canadian-law/issues/1385) covers eight live provisions in Part XXII.01 of the Criminal Code. The split approved on [#1221](https://github.com/richardsondx/lean-canadian-law/issues/1221) remains open for the other children. The claim and registry use the parent statement hash, stmt-bb984339, as in sibling claim [#1357](https://github.com/richardsondx/lean-canadian-law/issues/1357). The child brief returned HTTP 404 on December 16, 2026. Applying the site's hash function to the registry's child ID and exact scope yields stmt-e12bb86b, which the claim records separately.

## Source pair

The drafter used OpenAI Codex and checked the pinned snapshot on December 16, 2026. The Code files identify their point-in-time as July 18, 2026 and XML current-date as July 21, 2026. The recorded applicability interval for proceedings tested against the combined post-2023 text is [2023-01-14, 2026-07-22), ending immediately after the pin's current-to date. This bounds the tested corpus. It does not assert a repeal on the upper date. [English C-46 XML](https://github.com/justicecanada/laws-lois-xml/blob/855cdfc65207a6906c414e09a77d7f93267c5356/eng/acts/C-46.xml) · [French C-46 XML](https://github.com/justicecanada/laws-lois-xml/blob/855cdfc65207a6906c414e09a77d7f93267c5356/fra/lois/C-46.xml)

| File at XML commit 855cdfc65207a6906c414e09a77d7f93267c5356 | SHA-256 |
| --- | --- |
| eng/acts/C-46.xml | acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518 |
| fra/lois/C-46.xml | b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679 |
| eng/acts/I-21.xml | 1e0d75e708e8f79751c982ba2ba48a1da3215885ee74adc41d5601ec87df0097 |
| fra/lois/I-21.xml | 775b35dd6f631b5164181c817d8df0beba833a17a0402b |

Both versions have operative text for all eight labels and neither has a repeal placeholder for an in-scope provision. Section 715.22 and the French wording of s. 715.21 took effect on September 19, 2019 under S.C. 2019, c. 25, ss. 292 and 406. S.C. 2022, c. 17, s. 45 changed the English wording of s. 715.21 from “personally” to “in person”, and s. 46 enacted or replaced ss. 715.221, 715.222, 715.23 and 715.231–715.233. Royal assent was December 15, 2022. Section 79 sets commencement for those clauses at January 14, 2023. The transition under s. 78 concerns Code s. 489.1 and establishes no separate remote-attendance rule. General savings in Interpretation Act s. 43 preserve earlier operation and accrued matters where applicable, so the slice does not apply the amended rules retroactively. [2019 annual act](https://laws.justice.gc.ca/eng/AnnualStatutes/2019_25/FullText.html) · [2022 text of the remote-attendance amendments](https://www.laws-lois.justice.gc.ca/eng/AnnualStatutes/2022_17/page-3.html) · [2022 commencement and transition](https://www.laws-lois.justice.gc.ca/eng/AnnualStatutes/2022_17/page-5.html) · [Earlier English wording of s. 715.21](https://laws.justice.gc.ca/eng/acts/c-46/section-715.21-20190919.html) · [Interpretation Act s. 43](https://laws-lois.justice.gc.ca/eng/acts/I-21/section-43.html)

Section 715.23(d) uses “a fair and public hearing” in English and “un procès public et équitable” in French. The same requirement is listed within the broad appropriateness inquiry in both texts. No independent claim about the scope of hearing rights in a particular non-trial proceeding is encoded. The July 18, 2026 transition from S.C. 2026, c. 19, s. 111 applies to affected alternative-measures provisions and changes no provision in this child. The bilingual version checked and the neighboring context are available from Justice Canada. [English rendition](https://www.laws-lois.justice.gc.ca/eng/acts/C-46/page-125.html) · [French rendition](https://www.lois-laws.justice.gc.ca/fra/lois/C-46/page-125.html) · [2026 alternative-measures transition](https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2026_19/page-9.html)

## Closure and dependencies

| Term or dependency | Treatment |
| --- | --- |
| Person and similar expressions, C-46 s. 2 | Uses the prior person definition CC-2-PERSON. Physical participation and presiding still depend on the actor and proceeding. |
| Prosecutor, C-46 s. 2 | Uses the earlier general definition CC-2-PROSECUTOR where the text requires prosecutor consent. That record links to the s. 2 Attorney General and person definitions. |
| Organization and Attorney General, C-46 s. 2 | Reviewed in both languages as indirect closure through the person and prosecutor terms. No duplicate local rules. |
| Offender, C-46 s. 2 | Limited to the statutory post-guilt status, entered by acceptance of a guilty plea or a finding of guilt. No new definition rule in this scope. |
| Prosecutor and proceedings, C-46 s. 785 | Part XXVII contains its own definitions. Resolving the office-holder or agent in a particular summary proceeding remains an external fact and the Part XXII.01 rule does not import the Part XXVII definition wholesale. |
| Indictable and summary conviction classification, I-21 s. 34(1)–(2) | The applicable trial posture is a supplied fact, including any treatment of a hybrid offence. The slice does not classify individual charges. |
| Rules of court, C-46 ss. 482–482.1 | The purpose provision preserves the reference to rules of court. This slice does not encode a jurisdiction's court rules or practice directions. |
| External remote-attendance provisions | Section 715.241 expressly overrides ss. 715.231–715.233 for accused in custody with access to legal advice, subject to the exclusion for the part taking a witness's evidence. Section 715.242 imposes comprehension and voluntariness requirements on permission for someone without access to legal advice and s. 715.243 protects private communication with counsel when the person is represented. These provisions sit in the sibling block. Other Code exceptions to s. 715.21 remain outside the slice unless supplied as established facts. |

Statutory terms of jurisdiction, consent, custody, and conduct of a hearing remain procedural facts, with no case-law or current local court-rules determination. Design Plan v2 records the conditions as prose debt.
