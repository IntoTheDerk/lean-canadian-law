# ei-fishing-provincial-plans: cross-family-judge run, 2026-12-15

- **Block:** `ei-fishing-provincial-plans` (Employment Insurance Act (E-5.6))
- **Judge:** independent cross-family lawyer agent (Google Gemini 4 Neon, judging Anthropic Claude / Muse Spark draft; operated by @muzammilrahimi)
- **Layer:** `cross-family-judge` — Google Gemini 4 Neon judging Anthropic Claude (Muse Spark) draft
- **Date:** 2026-12-15
- **Source version:** Employment Insurance Act (E-5.6), E-5.6.xml, English and French, lims:pit-date 2026-06-18, lims:current-date 2026-06-21, src-data/laws-lois-xml
- **Scope:** 12 of 12 rules, 96 of 96 fields (all 8 fields per rule), English and French bilingual pass on all 12 rules (checkout `c85757a`).
- **Raw verdicts:** `gemini-4-neon-2026-12-15.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 88 |
| wrong | 0 |
| missing | 4 |
| contestable | 4 |

Rules right on all 8 fields: **7 of 12**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 4 contestable; conditions: 4 missing.

Bilingual pass (12 rules): **8** agree, **4** diverge-shared-meaning, **0** diverge-escalate. Gap calls: **1**. Escalations: **0**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `EIA-153-2` | `kind` | `contestable` | Encoded as definition, but the text expressly grants a permission ('may ... be different') authorizing the regulatory scheme to depart from the Act's provisions. Because permission already exists in the rule-shape taxonomy, encoding it as definition (and without noting any convention strain in statement) is contestable. |
| `EIA-153-4` | `kind` | `contestable` | Subsection 153(4) is a commencement / application-gate rule (fixing when the regulations take effect and establishing the 30-member repeal-motion block), not a definition of a term or computed amount. Under rule-shape.md, carrying an application gate as definition requires recording the convention strain in statement (and error-patterns.md Pattern 13 flags application gates for applicationGate). |
| `EIA-153-4` | `conditions` | `missing` | Subsection 153(4) attaches an explicit negative condition/carve-out ('unless a motion to repeal them, signed by not fewer than 30 members of the House of Commons, is filed with the Speaker of the House of Commons before the 10th sitting day') preventing coming into force; leaving conditions empty omits this carve-out written inside the provision's own text. |
| `EIA-153-5` | `conditions` | `missing` | The House of Commons' duty to take up and consider the motion within five sitting days is expressly conditioned on a repeal motion being filed with the Speaker in accordance with subsection 153(4); leaving conditions empty omits this statutory precondition. |
| `EIA-153-7` | `kind` | `contestable` | Subsection 153(7) fixes the operative status (repeal vs. coming into force) of the regulations upon adoption or defeat of the motion — an application-gate / status-effect rule rather than a definition. Carrying it as definition without recording the convention strain in statement omits the strain notation required by rule-shape.md. |
| `EIA-153-7` | `conditions` | `missing` | Subsection 153(7) attaches two explicit conditional triggers ('If the motion is adopted' and 'if the motion is defeated') governing repeal versus coming into force; leaving conditions empty omits both statutory conditions. |
| `EIA-153-8` | `kind` | `contestable` | Subsection 153(8) enacts an automatic statutory repeal upon prorogation or dissolution — an application-gate / termination rule rather than a definition. Carrying it as definition without recording the convention strain in statement omits the strain notation required by rule-shape.md. |
| `EIA-153-8` | `conditions` | `missing` | Automatic repeal under subsection 153(8) is expressly conditioned on Parliament being prorogued or dissolved before the motion is disposed of or, if no motion has been filed, before the end of the subsection (4) period; leaving conditions empty omits this explicit condition. |

## Bilingual notes (divergences)

| Rule | Status | Note |
|---|---|---|
| `EIA-153-6-SPEAKER` | `diverge-shared-meaning` | EN expressly specifies 'without delay or further debate or amendment', whereas FR states only 'le débat terminé, le président met immédiatement aux voix' without explicitly mentioning further debate or amendment. Under R. v. Daoust, requiring an immediate vote once debate has terminated shares the meaning of excluding further debate or amendment. |
| `EIA-153-8` | `diverge-shared-meaning` | Two textual differences exist: (1) FR states both cutoffs ('avant la mise aux voix de la motion ou l’expiration du délai visé au paragraphe (4)') without EN's qualifier 'if no motion has been filed', which the encoding notes; (2) FR says 'la mise aux voix' (putting to a vote, also the FR marginal note of s. 153(6) corresponding to 'disposition of motion') whereas EN says 'disposed of'. Under R. v. Daoust, the shared meaning in the scheme of ss. 153(4)-(7) restricts the subsection (4) period cutoff to cases where no motion was filed and treats the vote cutoff as disposition of the pending motion. |
| `EIA-153.2-1` | `diverge-shared-meaning` | Two textual nuances appear: (1) EN uses present indicative 'has the effect of reducing or eliminating' while FR uses conditional 'aurait pour effet de réduire ou de supprimer'; (2) EN paragraph (b) says 'adapting any provision of this Act or the regulations' while FR says 'adaptant ces dispositions à cette application', tying adaptation to the provisions and application in paragraph (a). Under R. v. Daoust, both differences resolve to a shared meaning within the chapeau purpose of implementing the federal-provincial agreement and accounting for the provincial law's application or effect. |
| `EIA-153.2-2` | `diverge-shared-meaning` | In paragraph (c), EN lists two parallel populations ('persons employed or residing ... or who have made a claim' and 'self-employed persons, within the meaning of subsection 152.01(1), who work or reside ... or who have made a claim'), whereas FR merges them into a single non-exhaustive clause ('aux personnes, notamment les travailleurs indépendants au sens du paragraphe 152.01(1), qui travaillent ou qui résident ...'). Also EN uses 'increase or decrease', 'and', and 'to and in respect of' where FR uses 'la modification' and 'ou'. Under R. v. Daoust, the narrower English population delimitation (employed persons and s. 152.01(1) self-employed persons with the required provincial nexus) and the shared authority to vary benefit amounts and/or weeks reconcile both texts, as noted in the statement. |

## Escalations

None.

## Gaps

- Unencoded Act-wide defined terms used in ss. 153 and 153.2 are not named in rule statements as definition-closure gaps: 'Commission' (ss. 153(1), 153.2(1); EIA s. 2(1)), 'Minister' (s. 153(3); EIA s. 2(1)), 'special benefits' (s. 153.2(1); EIA s. 2(1)), 'benefits' (ss. 153.2(1), 153.2(2); EIA s. 2(1)), and 'Employment Insurance Operating Account' (s. 153.2(2)(a); EIA s. 70.2).
