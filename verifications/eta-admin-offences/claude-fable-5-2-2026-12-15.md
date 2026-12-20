# eta-admin-offences: cross-family-judge run, 2026-12-15

- **Block:** `eta-admin-offences` (Excise Tax Act (E-15))
- **Judge:** independent cross-family lawyer agent (Anthropic Claude Fable 5.2, judging Google Gemini 4 Neon draft; operated by @muzammilrahimi)
- **Layer:** `cross-family-judge` — Anthropic Claude Fable 5.2 judging Google Gemini 4 Neon draft
- **Date:** 2026-12-15
- **Source version:** Excise Tax Act (E-15), E-15.xml, English and French, lims:pit-date 2026-10-29, lims:current-date 2026-10-29, src-data/laws-lois-xml
- **Scope:** 24 of 24 rules, 192 of 192 fields (all 8 fields per rule), English and French bilingual pass on all 24 rules (checkout `c85757a`).
- **Raw verdicts:** `claude-fable-5-2-2026-12-15.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 178 |
| wrong | 0 |
| missing | 10 |
| contestable | 4 |

Rules right on all 8 fields: **14 of 24**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 1 contestable; statement: 1 contestable; amounts: 9 missing; formula: 1 missing, 2 contestable.

Bilingual pass (24 rules): **15** agree, **9** diverge-shared-meaning, **0** diverge-escalate. Gap calls: **8**. Escalations: **0**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `ETA-326-1` | `amounts` | `missing` | Only the imprisonment term is encoded; the statutory fine figures are absent from amounts. Minimum $1,000 and maximum $25,000 not captured. |
| `ETA-327-1` | `amounts` | `missing` | Only the imprisonment term is encoded; the statutory fine figures are absent from amounts. 50%, 200%, $1,000 and $25,000 not captured. |
| `ETA-327-1` | `formula` | `contestable` | Fine is a percentage of the tax or net tax sought to be evaded or of the rebate or refund sought; a computable relation left as null. |
| `ETA-327-2` | `amounts` | `missing` | Only the imprisonment term is encoded; the statutory fine figures are absent from amounts. 100%, 200%, $2,000 and $25,000 not captured. |
| `ETA-327-2` | `formula` | `contestable` | Fine is a percentage of the tax or net tax sought to be evaded or of the rebate or refund sought; a computable relation left as null. |
| `ETA-327.1-2` | `statement` | `contestable` | Summary drops "or a similar device or software" in (a) and "a right in respect of" in (b), and restates the (b) to (d) test "is, or is intended to be, capable of being used in relation to records" as "in relation to s. 286 records". |
| `ETA-327.1-2` | `amounts` | `missing` | Only the imprisonment term is encoded; the statutory fine figures are absent from amounts. $10,000 and $500,000 not captured. |
| `ETA-327.1-3` | `amounts` | `missing` | Only the imprisonment term is encoded; the statutory fine figures are absent from amounts. $50,000 and $1,000,000 not captured. |
| `ETA-328-1` | `amounts` | `missing` | Only the imprisonment term is encoded; the statutory fine figures are absent from amounts. $5,000 maximum not captured. |
| `ETA-328-2` | `amounts` | `missing` | Only the imprisonment term is encoded; the statutory fine figures are absent from amounts. $5,000 maximum not captured. |
| `ETA-329-1` | `amounts` | `missing` | Only the imprisonment term is encoded; the statutory fine figures are absent from amounts. $1,000 and 20% not captured. |
| `ETA-329-1` | `formula` | `missing` | Maximum fine is a stated computation ($1,000 plus 20% of the tax or net tax that should have been paid, collected or remitted) but formula is null. |
| `ETA-329-2` | `amounts` | `missing` | Amounts is empty although the provision fixes a $1,000 maximum fine. |
| `ETA-330` | `kind` | `contestable` | Section 330 creates no separate prohibited conduct; it extends party liability for the entity's offence to officers, directors and agents. A liability or deeming kind fits better than prohibition. |

## Bilingual notes (divergences)

| Rule | Status | Note |
|---|---|---|
| `ETA-326-2` | `diverge-shared-meaning` | EN limits the power to a conviction under subsection (1) for failure to comply with a provision or regulation; FR says only "coupable d'infraction" and aims the order at "défaut visé par l'infraction". Shared meaning is the narrower EN reading, which the encoding adopts. |
| `ETA-326-3` | `diverge-shared-meaning` | EN "issued" vs FR "envoyé" (sent). Shared meaning under Daoust is the narrower one: the notice of assessment was both issued and sent before the information or complaint. Encoding follows EN "issued"; otherwise the versions agree. FR also says "même infraction" where EN says "same failure"; same result. |
| `ETA-327-1` | `diverge-shared-meaning` | EN fallback fine applies where "the amount that was sought to be evaded cannot be ascertained"; FR "si le montant n'est pas vérifiable" also covers the refund sought. Shared meaning covers at least the evaded amount; the statement is neutral on this. Otherwise agree. |
| `ETA-327-2` | `diverge-shared-meaning` | EN fallback fine applies where "the amount that was sought to be evaded cannot be ascertained"; FR "si le montant n'est pas vérifiable" also covers the refund sought. Shared meaning covers at least the evaded amount; the statement is neutral on this. Otherwise agree. FR says "accusée d'une infraction" without naming subsection (1); context supplies it. |
| `ETA-327-3` | `diverge-shared-meaning` | EN "issued" vs FR "envoyé" (sent). Shared meaning under Daoust is the narrower one: the notice of assessment was both issued and sent before the information or complaint. Encoding follows EN "issued"; otherwise the versions agree. |
| `ETA-327-4` | `diverge-shared-meaning` | EN "may file a stay of proceedings ... thereupon ... stayed" vs FR "peut demander la suspension ... Dès lors, l'appel est suspendu". FR "demander" reads as a request but "Dès lors" gives the same automatic effect; FR drops "final". Shared meaning: automatic stay on the Minister's filing, as encoded. |
| `ETA-327.1-4` | `diverge-shared-meaning` | EN "issued" vs FR "envoyé" (sent). Shared meaning under Daoust is the narrower one: the notice of assessment was both issued and sent before the information or complaint. Encoding follows EN "issued"; otherwise the versions agree. |
| `ETA-327.1-5` | `diverge-shared-meaning` | EN "may file a stay of proceedings ... thereupon ... stayed" vs FR "peut demander la suspension ... Dès lors, l'appel est suspendu". FR "demander" reads as a request but "Dès lors" gives the same automatic effect; FR drops "final". Shared meaning: automatic stay on the Minister's filing, as encoded. |
| `ETA-332-3` | `diverge-shared-meaning` | EN "any court ... within its territorial jurisdiction" vs FR "tout tribunal compétent du district judiciaire". FR adds that the court must be otherwise competent. Shared meaning is the narrower FR reading: a court with subject-matter competence in the district where the accused resides, carries on a commercial activity, is found, apprehended or in custody. The encoding does not contradict it. |

## Escalations

None.

## Gaps

- Fine amounts are not encoded in amounts for any offence rule (326(1), 327(1), 327(2), 327.1(2), 327.1(3), 328(1), 328(2), 329(1), 329(2)); only imprisonment terms and the 8-year limitation period are.
- No formula is encoded for the percentage-based fines in 327(1)(f) and 327(2)(a) or the $1,000 plus 20% cap in 329(1)(a).
- The EN "issued" / FR "envoyé" difference in 326(3), 327(3) and 327.1(4) is not recorded in the encoding.
- The EN/FR difference in 327(1)(f) and 327(2)(a) on which unascertainable amount triggers the fixed fine range is not recorded.
- ETA-329-2 names the subdivision as "Subdivision F"; the packet text says only "this Subdivision", so the label cannot be checked from the packet.
- Cross-referenced provisions outside the packet (ss. 280.1, 280.11, 283 to 285.1, 285.01(1), 286, 291(2), 295) were not available, so the content of those references and of the imported definitions is unverified.
- All conditions are prose only; mental elements (wilfully, knowingly, for the purpose of evading, without lawful excuse) are named gaps and not structured.
- Coverage: every subsection of ss. 326 to 332 in the packet has a rule; no provision is unencoded.
