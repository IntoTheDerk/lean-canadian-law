# eta-admin-service: cross-family-judge run, 2026-12-15

- **Block:** `eta-admin-service` (Excise Tax Act (E-15))
- **Judge:** independent cross-family lawyer agent (Anthropic Claude Fable 5.2, judging Google Gemini 4 Neon draft; operated by @muzammilrahimi)
- **Layer:** `cross-family-judge` — Anthropic Claude Fable 5.2 judging Google Gemini 4 Neon draft
- **Date:** 2026-12-15
- **Source version:** Excise Tax Act (E-15), E-15.xml, English and French, lims:pit-date 2026-10-29, lims:current-date 2026-10-29, src-data/laws-lois-xml
- **Scope:** 23 of 23 rules, 184 of 184 fields (all 8 fields per rule), English and French bilingual pass on all 23 rules (checkout `c85757a`).
- **Raw verdicts:** `claude-fable-5-2-2026-12-15.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 184 |
| wrong | 0 |
| missing | 0 |
| contestable | 0 |

Rules right on all 8 fields: **23 of 23**. Verbatim XML anchor failures: **0**.

Defects by field: none.

Bilingual pass (23 rules): **17** agree, **6** diverge-shared-meaning, **0** diverge-escalate. Gap calls: **5**. Escalations: **0**.

## Findings

No non-ok field findings.

## Bilingual notes (divergences)

| Rule | Status | Note |
|---|---|---|
| `ETA-333-2` | `diverge-shared-meaning` | EN requires the document to be 'served personally on one of the partners'; FR paragraph a) says only 'signifié à l'un des associés', without 'à personne' (it appears only in the marginal note). Under Daoust the shared meaning is the narrower EN reading (personal service on a partner), which the rule encodes. |
| `ETA-334-1` | `diverge-shared-meaning` | EN says 'subject to subsection (2)'; FR has no such words. The FR result is the same because s. 334(2) is the specific rule for payments and remittances. The shared meaning is the EN subordination, and the statement records the FR omission. |
| `ETA-335-2` | `diverge-shared-meaning` | EN requires the affidavit to state the item 'was served personally'; FR says only 'a été signifié à l'intéressé', though the subsection opens with 'signification à personne' and the affidavit proves 'la signification à personne'. The shared meaning is personal service, as encoded. |
| `ETA-335-8` | `diverge-shared-meaning` | EN requires execution 'over the name in writing of' the official; FR says 'au nom ou sous l'autorité du' (in the name or under the authority of), which is broader and has no written-name requirement. Under Daoust the shared meaning is the narrower EN reading, which the rule encodes. The statement does not record the FR wording. |
| `ETA-335-8.1` | `diverge-shared-meaning` | Same divergence as s. 335(8): EN 'over the name in writing of' against FR 'au nom ou sous l'autorité du'. The shared meaning is the narrower EN written-name reading, as encoded. The statement does not record the FR wording. |
| `ETA-335-12.1` | `diverge-shared-meaning` | EN 'shall be received as evidence' is mandatory; FR 'est admissible en preuve' speaks of admissibility. Both make the print-out admissible and, absent contrary evidence, proof of the return filed under s. 278.1. The statement records the FR wording. |

## Escalations

None.

## Gaps

- {"rule": "ETA-335-8", "note": "The statement encodes the EN 'over the name in writing of' without recording the broader FR 'au nom ou sous l'autorité du'. The encoded reading is the Daoust shared meaning, so this is not a field error, but the FR wording could be recorded as ETA-334-1 and ETA-335-12.1 do."}
- {"rule": "ETA-335-8.1", "note": "Same unrecorded FR wording ('au nom ou sous l'autorité du') as ETA-335-8."}
- {"rule": "ETA-333-2", "note": "FR paragraph a) omits 'personally' ('signifié à l'un des associés'). The statement follows EN, which is the shared narrower meaning, but does not record the FR wording."}
- {"rule": "ETA-335-10 / ETA-335-10.1 / ETA-335-10.2", "note": "These are rebuttable presumptions ('presumed' / 'présumé'), carried as deeming edges because there is no presumption edge kind. The edge notes say 'Presumes'; this is a convention strain, not an error."}
- {"rule": "block", "note": "s. 335(9) is repealed in both languages and correctly has no rule. The evidentiary provisions of s. 335 are carried as kind 'definition' by convention, since none of the seven kinds is an evidentiary rule. The out-of-block citations in statements (ss. 123(1), 278.1, 301, 306) could not be checked against the chunk."}
