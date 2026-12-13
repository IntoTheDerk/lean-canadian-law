# Cross-Family Blind Bilingual Judging — `cc-parties-defences`

- **Judge:** `@djennings016` (`google/gemini-4-neon`, Google family — cross-family against Meta Muse Spark drafter)
- **Date:** 2026-12-13
- **Source:** Criminal Code (`C-46`), EN & FR Justice Canada XML (`lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`)
- **Scope:** 22 of 22 rules, 176 of 176 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), EN/FR bilingual pass (*R. v. Daoust*)
- **Method:** Blind read of `tools/rules_cc-parties-defences.py` / `CaLaw/Rules/PartiesDefences.lean` against pinned EN & FR `C-46.xml` without consulting prior verification reports. No Lean files or rule encodings were modified.

## Summary

- **Rules `ok` on all 8 fields:** 16 / 22
- **Field verdicts (176 total):** `169 ok`, `2 wrong`, `0 missing`, `5 contestable`, **`0` anchor failures**
- **Bilingual pass (22 / 22):** `16 agree`, `4 diverge-shared-meaning`, `2 diverge-escalate`

## Findings

### Wrong (2)
- **`CC-35-2.overrides`:** Uses `subjectTo` targeting `35(1)` on `"Subsection (1) does not apply if"` (FR heading `"Exception"`: `"Le paragraphe (1) ne s'applique pas si"`). That inverts edge direction: `s. 35(2)` carves out and defeats `s. 35(1)`, so the edge kind should be `exception`, not `subjectTo`.
- **`CC-35-3.overrides`:** Same inverted edge direction — uses `subjectTo` targeting `35(1)` on `"Subsection (1) does not apply if"` (FR `"Le paragraphe (1) ne s'applique pas si"`), which should be `exception`.

### Contestable (5)
- **`CC-24-1.kind`:** Carried as `definition` (extending the `pilot-cc` `ss. 21–22` convention), though `"is guilty of an attempt to commit the offence"` establishes substantive inchoate criminal liability.
- **`CC-33.1-1.kind`:** Carried as `definition`, though `"nonetheless commits the offence"` imposes substantive criminal liability by substituting marked-departure negligence for general intent or voluntariness.
- **`CC-33.1-1.overrides`:** Carries a `notwithstanding` edge on `"nonetheless commits the offence"` (`"tout de même"`) without `"notwithstanding"` / `"nonobstant"` text (acknowledged in the edge note).
- **`CC-34-2.statement`:** Accurately states `"including, but not limited to"` and all nine factors `(a)`–`(h)`, but its closing gloss (`"The factor list is the provision's whole content"`) loosely overstates the open-ended statutory duty to consider all relevant circumstances.
- **`CC-46-4.overrides`:** Carries a `deeming` edge on `"the act of conspiring is an overt act of treason"` (`"est un acte manifeste de trahison"`), though neither `"deemed"` nor `"réputé"` appears in the statutory text.

### Bilingual Pass (`R. v. Daoust`)
- **`diverge-escalate` (2):** `CC-22.2-FAULT` (EN `"directs the work of"` / `"mental state required to be a party to the offence"` / `"all reasonable measures"` vs FR `"fait en sorte"` / `"état d'esprit requis par la définition de l'infraction"` / `"les mesures voulues"`), `CC-35-2` (EN `"does not have a claim of right to it"` vs FR `"n'invoque pas de droit sur le bien"`). Both are already flagged in the drafter's statements.
- **`diverge-shared-meaning` (4):** `CC-22.1-NEGL`, `CC-23-1`, `CC-23.1-FGC`, `CC-33.1-3`.
- **`agree` (16):** All remaining rules.

## Rule-by-Rule Table

| Rule | Provision | Field Verdicts | Bilingual | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `CC-2-ORG` | `s. 2` | all 8 `ok` | `agree` | — |
| `CC-2-REP` | `s. 2` | all 8 `ok` | `agree` | — |
| `CC-2-SO` | `s. 2` | all 8 `ok` | `agree` | — |
| `CC-2-WPN` | `s. 2` | all 8 `ok` | `agree` | — |
| `CC-22-2` | `s. 22(2)` | all 8 `ok` | `agree` | — |
| `CC-22.1-NEGL` | `s. 22.1` | all 8 `ok` | `diverge-shared-meaning` | In para. (b), English specifies preventing "a representative of the organization" from being a party, whereas French refers generally to "pour empêcher la participation à l’infraction". Under R. v. Daoust, the narrower English text supplies the shared meaning, and the drafter already flags the divergence in statement. |
| `CC-22.2-FAULT` | `s. 22.2` | all 8 `ok` | `diverge-escalate` | Three substantive EN/FR differences: (1) EN para. (b) requires "directs the work of other representatives" (supervisory direction) whereas FR "fait en sorte ... qu’un agent" is broader causation; (2) EN "mental state required to be a party to the offence" vs FR "l’état d’esprit requis par la définition de l’infraction"; (3) EN para. (c) "all reasonable measures" vs FR "les mesures voulues". Drafter encodes EN and flags the escalation in statement. |
| `CC-23-1` | `s. 23(1)` | all 8 `ok` | `diverge-shared-meaning` | English "receives, comforts or assists" vs French "la reçoit, l’aide ou assiste": "comforts" has no distinct French counterpart beyond "aide"/"assiste". Drafter already documents this divergence in statement. |
| `CC-23.1-FGC` | `s. 23.1` | all 8 `ok` | `diverge-shared-meaning` | English "notwithstanding the fact that" aligns with French "même si"; French omits a distinct counterpart for "comforts", mirroring s. 23(1). |
| `CC-24-1` | `s. 24(1)` | `kind`: contestable | `agree` | — |
| `CC-24-2` | `s. 24(2)` | all 8 `ok` | `agree` | — |
| `CC-33.1-1` | `s. 33.1(1)` | `kind`: contestable, `overrides`: contestable | `agree` | — |
| `CC-33.1-2` | `s. 33.1(2)` | all 8 `ok` | `agree` | — |
| `CC-33.1-3` | `s. 33.1(3)` | all 8 `ok` | `diverge-shared-meaning` | English specifies interference "by a person with the bodily integrity of another person", while French reads "d’une personne" without explicitly saying "autrui" or "par une personne". Under R. v. Daoust, the shared meaning is interference with another person’s bodily integrity. |
| `CC-33.1-4` | `s. 33.1(4)` | all 8 `ok` | `agree` | — |
| `CC-34-2` | `s. 34(2)` | `statement`: contestable | `agree` | — |
| `CC-35-1` | `s. 35(1)` | all 8 `ok` | `agree` | — |
| `CC-35-2` | `s. 35(2)` | `overrides`: wrong | `diverge-escalate` | English "does not have a claim of right to it" refers to the absence of a substantive claim of right, whereas French "n’invoque pas de droit sur le bien" refers to not asserting/invoking a right. Drafter encodes EN and flags the escalation in statement. |
| `CC-35-3` | `s. 35(3)` | `overrides`: wrong | `agree` | — |
| `CC-43` | `s. 43` | all 8 `ok` | `agree` | — |
| `CC-45` | `s. 45` | all 8 `ok` | `agree` | — |
| `CC-46-4` | `s. 46(4)` | `overrides`: contestable | `agree` | — |
