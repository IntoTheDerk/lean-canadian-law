# Verification Summary: `cc-appeals-commission-establishment`

- **Block:** `cc-appeals-commission-establishment` (*Miscarriage of Justice Review Commission: establishment*, Criminal Code Part XXI.2, ss. 696.7–696.79)
- **Claim issue:** #1393
- **Statement hash:** `stmt-e0f39e28` (from claim issue #1393 and `docs/rules-blocks.json`; child brief `agent.txt` computed hash `stmt-5e6943f6` also recorded in `docs/rules-blocks.json` notes)
- **Layer:** `cross-family-judge` (Layer 4)
- **Model family and version:** Google Gemini (`Gemini 4 Hydrogen High` runner; hard statutory/rule-shape calls reviewed by an isolated `Gemini Pro Orchestrator Neon` statutory advisor subagent)
- **Same family as drafter?** No. The block's registry entry on `main` (`docs/rules-blocks.json`, `verifications[0].who`) records the drafter and second reader as **OpenAI Codex GPT-6 family**.
- **Date:** 2026-12-18
- **Source version:** Criminal Code (`C-46`), Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`, FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`, EN/FR `lims:pit-date` `2026-07-18`, `lims:current-date` `2026-07-21`; Body ss. `696.7`–`696.79` enacted by `2024, c. 33, s. 4` (`lims:enacted-date` `2024-12-17`, `lims:inforce-start-date` `2025-03-06`). Applicable interval `[2025-03-06, open)` at `2026-07-18` (with `s. 696.72(a)` internally gated on future commencement of `S.C. 2024, c. 33, s. 3`; `Schedule[@id='NifProvs']` ss. 2, 3, 5, 6, 7–13 not yet in force).

## Scope

- **Rules judged:** 28 of 28 rules (`CC-696.7-APPLICANT` through `CC-696.79-3`) in `results/cc-appeals-commission-establishment-rules.json`, checked against full EN and FR official XML packets.
- **Fields judged:** 224 of 224 fields (28 rules × 8 fields: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`).
- **Raw verdicts artifact:** [google-gemini-4-hydrogen-high-2026-12-18.json](google-gemini-4-hydrogen-high-2026-12-18.json)

## Mechanical Layers Pre-Pass (Layers 0–2)

- `python3 tools/check_golden.py --committed-only`: **PASSED** (`GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`).
- `python3 tools/check_counts.py`: **PASSED** (`COUNTS CHECK PASSED: counts.json agrees with every recountable CSV`).
- `python3 tools/rules_cc-appeals-commission-establishment.py`: **PASSED** (`C-46 cc-appeals-commission-establishment: 28 rules {'applicationGate': 1, 'definition': 12, 'duty': 7, 'permission': 2, 'power': 5, 'prohibition': 1}; 3 edges, 1 internal; 15 definition links; 20 prose conditions; 3 combination theorems, 9 golden theorems` / `all quote, override-words and section checks pass`).
- `lake env lean CaLaw/Rules/CcAppealsCommissionEstablishment.lean`: **PASSED** (`LAKE_EXIT=0`; 0 `sorry`, 0 `native_decide` in `CaLaw/` or `Rules/`).
- `python3 tools/accounting.py --rules results/cc-appeals-commission-establishment-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: **2 unaccounted items** (`CC-696.71-1 [defLinks/D1]` for `CC-696.7-COMMISSION`; `CC-696.71-2-COMPOSITION [defLinks/D1]` for `CC-696.7-MINISTER`), both confirmed non-defects as adjudicated in `docs/rules-blocks.json`.
- `comparators`, `boundary`, `properties`: `not-applicable` (prose slice with 0 typed formulas).
- Verbatim XML anchor check over all `wrong` and `contestable` verdicts: **100% verified** against `C-46.xml` EN/FR packet text.

## Defect Counts by Field and Class

22 of 28 rules passed on all 8 fields; 6 rules had 14 non-`ok` verdicts (`210 ok`, `4 wrong`, `2 missing`, `8 contestable`):

| Field | `ok` | `wrong` | `missing` | `contestable` | Rules / Notes |
|---|---:|---:|---:|---:|---|
| `kind` | 26 | 1 | 0 | 1 | `wrong`: `CC-696.72-a`. `contestable`: `CC-696.78-1`. |
| `actor` | 24 | 0 | 0 | 4 | `contestable`: `CC-696.71-3`, `CC-696.72-a`, `CC-696.75-1`, `CC-696.78-1`. |
| `statement` | 27 | 0 | 0 | 1 | `contestable`: `CC-696.72-a`. |
| `conditions` | 24 | 2 | 2 | 0 | `wrong`: `CC-696.72-a`, `CC-696.75-1`. `missing`: `CC-696.71-3`, `CC-696.78-1`. |
| `amounts` | 28 | 0 | 0 | 0 | — |
| `formula` | 28 | 0 | 0 | 0 | — |
| `overrides` | 25 | 1 | 0 | 2 | `wrong`: `CC-696.78-3-AERONAUTICS`. `contestable`: `CC-696.72-a`, `CC-696.76-2-LIMIT`. |
| `defLinks` | 28 | 0 | 0 | 0 | — |
| **Total** | **210** | **4** | **2** | **8** | **14 non-`ok` out of 224 fields** |

## Detailed Findings

### 1. Wrong Fields (4)
1. **`CC-696.72-a.kind`** (`wrong` — `RuleKind` misclassification): Encoded as `applicationGate` with `overrides: []`. Under `docs/rule-shape.md` (and Error Patterns 36 and 101), an `applicationGate` fixes when *another rule* applies and carries an override edge to the gated rule. Section `696.72(a)` (`"The Commission’s mandate is to"` / `"review applications made under Part XXI.1 on the grounds of miscarriage of justice after section 3 of the Miscarriage of Justice Review Commission Act (David and Joyce Milgaard’s Law) comes into force"`) defines a mandate branch parallel to sibling `CC-696.72-b` (`definition`), not an application gate on another rule.
2. **`CC-696.72-a.conditions`** (`wrong` — severed temporal nexus): Splitting into `"Section 3 of S.C. 2024, c. 33 has come into force."` and `"The application is made under Part XXI.1 on miscarriage-of-justice grounds."` drops the statutory nexus `"applications made under Part XXI.1 on the grounds of miscarriage of justice after section 3 ... comes into force"` (`"les demandes présentées en vertu de la partie XXI.1 au motif d’erreur judiciaire après l’entrée en vigueur de l’article 3"`). Once s. 3 commences, an old-scheme application made *before* commencement would satisfy both separate conditions (whereas pre-commencement applications require consent transfer under `NifProvs` ss. 8–11). Also replaces the enacted Act title with `"S.C. 2024, c. 33"`.
3. **`CC-696.75-1.conditions`** (`wrong` — standard inverted into precondition): Encodes `"The Governor in Council considers the knowledge and experience related to the mandate."` as a condition, converting `"in the opinion of the Governor in Council"` (`"de l’avis du gouverneur en conseil"`) from the statutory subjective standard into an `"if"` precondition (as if commissioners must have such knowledge only if GIC already considers it related).
4. **`CC-696.78-3-AERONAUTICS.overrides`** (`wrong` — Error Pattern 73): The deeming edge carries `words: "to be employed in the federal public administration"` and `note: ""`, omitting both the shared deeming verb from sentence start (`"A commissioner is deemed"` / `"Ils sont réputés"`) and the contiguous purpose limit (`"for the purposes of any regulations made under section 9 of the Aeronautics Act"`) already present in `quote`.

### 2. Missing Fields (2)
1. **`CC-696.71-3.conditions`** (`missing` — Error Patterns 30 and 45): `conditions` is `[]`, omitting the prerequisite `"in a place in Canada that is designated by the Governor in Council"` (`"au Canada, au lieu que désigne le gouverneur en conseil"`).
2. **`CC-696.78-1.conditions`** (`missing` — Error Patterns 30 and 45): `conditions` is `[]`, omitting `"that is fixed by the Governor in Council"` (`"fixée par le gouverneur en conseil"`), inconsistent with sibling `CC-696.78-2` (`"Payment is in accordance with Treasury Board directives."`).

### 3. Contestable / Escalated Points (8)
1. **`CC-696.71-3.actor`**: Encodes only the Commission's head-office duty without a separate rule or marked gap for the Governor in Council's designation power (`"designated by the Governor in Council"` / `"au lieu que désigne le gouverneur en conseil"`, Error Pattern 39).
2. **`CC-696.72-a.actor` & `.overrides`**: `"the Commission"` conflicts with sibling `CC-696.72-b`'s `"the Act"` if reclassified as `definition`; `overrides: []` fails Pattern 36/101 while classified as `applicationGate`.
3. **`CC-696.72-a.statement`**: Compresses `"applications made under Part XXI.1 on the grounds of miscarriage of justice"` to `"applications for miscarriage of justice"`, cites `"S.C. 2024, c. 33"` without the enacted Act title, and mixes XML/pipeline meta-commentary (`"The active Body text"`, `"at the source pin"`, cf. Pattern 95) into the rule statement.
4. **`CC-696.75-1.actor`**: Assigns `duty` to `"commissioners"` rather than `"the Governor in Council as appointing authority"` (unlike siblings `CC-696.75-2` and `CC-696.75-3`, even though `696.75(1)` expressly turns on `"in the opinion of the Governor in Council"`).
5. **`CC-696.76-2-LIMIT.overrides`**: Targets `"696.76(2)"` (its own shared `provision` with `CC-696.76-2-ACTING`), creating a provision-level self-loop for an internal `"however"` (`"cependant"`) proviso; also notes subtle EN (`"The authorized commissioner is not... authorized"`) vs FR (`"l’intérim ne peut dépasser quatre-vingt-dix jours"`, potentially capping sequential acting terms).
6. **`CC-696.78-1.kind` & `.actor`**: Encodes `"is to receive"` (`"reçoivent"`) as `permission` on `"a commissioner"` without a Marked Gap #3 convention strain note (contrasting with `"is entitled to be paid"` in `696.78(2)` and `"is to be appointed"` in `696.77(1)`), and omits GIC's remuneration-fixing authority (Error Pattern 39).

## Corporate, Tax, Securities & Commercial Insolvency Intersections

- **Priority area check:** This block encodes Criminal Code (`C-46`) Part XXI.2 institutional establishment provisions (`ss. 696.7`–`696.79`). No direct ITA, ETA, BIA, CBCA, or provincial Securities Act provisions are modified; the only cross-statute intersections within the block are `CC-2-PERSON` (which under `C-46 s. 2` includes an `"organization"`, enabling corporate/organizational convicts under `s. 696.2(1)(a)` to be `"applicant"`s under `s. 696.7`), and federal employment/aviation deemings under the *Government Employees Compensation Act* (`G-5`) and *Aeronautics Act* (`A-2`, s. 9) in `s. 696.78(3)`.

## Against Prior Runs

- **Prior run recorded in `docs/rules-blocks.json`:** Same-family second reading (`steward-second-reading-final.md`, OpenAI Codex GPT-6 family, 2026-12-16), which passed `196/196` fields (28 × 7 fields, omitting separate `amounts`/`formula` column verdicts) after 5 initial corrections (`CC-696.77-1.conditions`, `CC-696.78-1.{kind, actor}`, `CC-696.78-2.conditions`, `CC-696.79-3.statement`) and 2 `defLinks` additions.
- **Earlier runs' not-checked items this run covered:** `steward-second-reading-final.md` explicitly stated it did not attest a Lean run; this run executed and verified `lake env lean CaLaw/Rules/CcAppealsCommissionEstablishment.lean`, `check_golden.py --committed-only`, `check_counts.py`, `tools/rules_cc-appeals-commission-establishment.py`, and `tools/accounting.py`.
- **Disagreements with prior run:** Prior final reading passed all 28 rules cleanly (`196/196`). This cross-family run agrees on 22 rules and on both adjudicated D1 accounting non-defects (`CC-696.71-1`, `CC-696.71-2-COMPOSITION`), and disagrees on **14 fields across 6 rules**: `CC-696.71-3.{actor, conditions}`, `CC-696.72-a.{kind, actor, statement, conditions, overrides}`, `CC-696.75-1.{actor, conditions}`, `CC-696.76-2-LIMIT.overrides`, `CC-696.78-1.{kind, actor, conditions}`, and `CC-696.78-3-AERONAUTICS.overrides`.

## Not Checked

- `case law`
- `guidance divergence` (Treasury Board travel/living expense directives, Governor in Council appointments/remuneration/head-office designations, Commission internal policies)
- `provisions outside the closure` (`C-46` ss. `696.1`–`696.6`, `696.8`–`696.87`, uncommenced `S.C. 2024, c. 33` ss. `2–3, 5–13`; `G-5`; `A-2` s. `9`; `I-21` ss. `5–6, 27, 35, 43`; `F-11` s. `7`; `L-6.7`; `SOR/2002-416`)
- `versions after the pinned date` (`lims:pit-date` `2026-07-18` / `lims:current-date` `2026-07-21`, including any subsequent Order in Council bringing `S.C. 2024, c. 33, ss. 2, 3, 5, 6` into force)

## Bottom Line

Layer 0–2 mechanical checks and `lake env lean` pass cleanly (with 2 previously adjudicated D1 accounting false positives confirmed), and 22 of 28 rules pass on all 8 fields. However, **4 `wrong`**, **2 `missing`**, and **8 `contestable`** fields across 6 rules (`CC-696.71-3`, `CC-696.72-a`, `CC-696.75-1`, `CC-696.76-2-LIMIT`, `CC-696.78-1`, `CC-696.78-3-AERONAUTICS`) warrant a separate fix PR and Layer 6 adjudication before treating those fields as settled.
