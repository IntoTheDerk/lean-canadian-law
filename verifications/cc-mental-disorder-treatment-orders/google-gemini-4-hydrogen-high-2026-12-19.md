# Verification Summary: `cc-mental-disorder-treatment-orders`

- **Block:** `cc-mental-disorder-treatment-orders` (*Treatment orders*, Criminal Code Part XX.1, ss. 672.58–672.63)
- **Claim issue:** #1436 (split approved on claim issue #1404)
- **Statement hash:** `stmt-1ef89170` (retained split claim #1404 / issue #1436, recorded in `docs/rules-blocks.json`; child brief `agent.txt` computed hash `stmt-6aafb8fc` also recorded in `docs/rules-blocks.json` notes)
- **Layer:** `cross-family-judge` (Layer 4)
- **Model family and version:** Google Gemini (`Gemini 4 Hydrogen High` runner; hard statutory/rule-shape calls reviewed by an isolated `Gemini Pro Orchestrator Neon` statutory advisor subagent)
- **Same family as drafter?** No. The block's registry entry on `main` (`docs/rules-blocks.json`, `verifications[0].who`) records the drafter and second reader as **OpenAI Codex GPT-6 family**.
- **Date:** 2026-12-19
- **Source version:** Criminal Code (`C-46`), Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`, FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`, EN/FR `lims:pit-date` `2026-07-18`, `lims:current-date` `2026-07-21`; Body ss. `672.58`–`672.62` `lims:inforce-start-date` `2003-01-01` (`1991, c. 43, s. 4`; `s. 672.6` also `1997, c. 18, s. 87`); `s. 672.63` `lims:inforce-start-date` `2006-01-02` (`1991, c. 43, s. 4; 2005, c. 22, s. 23`). Applicable interval `[2003-01-01, open)` for `ss. 672.58`–`672.62` and `[2006-01-02, open)` for `s. 672.63` at `2026-07-18` (no `Schedule[@id='NifProvs']` or `Schedule[@id='RelatedProvs']` entries for `ss. 672.58`–`672.63`).

## Scope

- **Rules judged:** 17 of 17 rules (`CC-672.58-TREATMENT` through `CC-672.63-DURATION`) in `results/cc-mental-disorder-treatment-orders-rules.json`, checked against full EN and FR official XML packets.
- **Fields judged:** 136 of 136 fields (17 rules × 8 fields: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`).
- **Definition closure:** 13 linked definitions (`CC-672.61-2-ECT`, `CC-672.61-2-PSYCHOSURGERY` local; 8 from `cc-mental-disorder-definitions`: `ACCUSED`, `ASSESSMENT`, `REVIEW-BOARD`, `COURT`, `DISPOSITION`, `HOSPITAL`, `MEDICAL-PRACTITIONER`, `PRESCRIBED`; 3 from `cc-appeals-supreme-court`: `PERSON`, `PROSECUTOR`, `UNFIT-TO-STAND-TRIAL`), with named gaps for `CC-2-MENTAL-DISORDER` (omitted on `CC-672.61-2-ECT`), `CC-672.1-ACCUSED` (omitted on `CC-672.59-2-d`), s. `672.95` regulations, external Part XX.1 sections (`672.11`, `672.121`, `672.45`, `672.47`, `672.54`, `672.55`, `672.64`, `672.81`, `672.95`), and provincial substitute-consent laws.
- **Raw verdicts artifact:** [google-gemini-4-hydrogen-high-2026-12-19.json](google-gemini-4-hydrogen-high-2026-12-19.json)

## Mechanical Layers Pre-Pass (Layers 0–2)

- `python3 tools/check_golden.py --committed-only`: **PASSED** (`GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`).
- `python3 tools/check_counts.py`: **PASSED** (`COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`).
- `python3 tools/rules_cc-mental-disorder-treatment-orders.py`: **PASSED** (`C-46 cc-mental-disorder-treatment-orders: 17 rules {'applicationGate': 4, 'definition': 2, 'duty': 5, 'permission': 2, 'power': 2, 'prohibition': 1, 'saving': 1}; 5 edges with 4 internal; 54 definition links; 21 prose conditions; 4 combination theorems, 11 Lean golden checks` / `all bilingual deadlines, quote, override-words and section checks pass`).
- `lake env lean CaLaw/Rules/CcMentalDisorderTreatmentOrders.lean`: **PASSED** (exit 0; 0 `sorry`, 0 `native_decide` in `CaLaw/` or `Rules/`).
- `python3 tools/accounting.py --rules results/cc-mental-disorder-treatment-orders-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: **2 unaccounted T1 items** (`CC-672.58-TREATMENT [overrides/T1]` and `CC-672.58-NONCUSTODIAL [overrides/T1]` on shared phrase `'subject to such conditions as the court considers appropriate'`), both confirmed false positives (judicial order terms, not a statutory override of another provision).
- `comparators`, `boundary`, `properties`: `not-applicable` (prose slice with 0 typed formulas).
- Verbatim XML anchor check over all `wrong`, `missing`, and `contestable` verdicts: **100% verified** against `C-46.xml` EN/FR packet text.

## Defect Counts by Field and Class

2 of 17 rules passed on all 8 fields (`CC-672.58-TREATMENT`, `CC-672.58-NONCUSTODIAL`); 15 rules had 36 non-`ok` verdicts (`100 ok`, `19 wrong`, `3 missing`, `14 contestable`):

| Field | `ok` | `wrong` | `missing` | `contestable` | Rules / Notes |
|---|---:|---:|---:|---:|---|
| `kind` | 9 | 2 | 0 | 6 | `wrong`: `CC-672.63-START`, `CC-672.63-DURATION`. `contestable`: `CC-672.59-2`, `CC-672.59-2-a`–`d`, `CC-672.62-2`. |
| `actor` | 12 | 5 | 0 | 0 | `wrong`: `CC-672.59-2`, `CC-672.59-2-a`, `CC-672.59-2-b`, `CC-672.59-2-c`, `CC-672.59-2-d`. |
| `statement` | 7 | 7 | 0 | 3 | `wrong`: `CC-672.59-2-b`–`d`, `CC-672.61-1`, `CC-672.61-2-PSYCHOSURGERY`, `CC-672.62-1`, `CC-672.63-DURATION`. `contestable`: `CC-672.59-2`, `CC-672.6-2`, `CC-672.61-2-ECT`. |
| `conditions` | 11 | 4 | 1 | 1 | `wrong`: `CC-672.6-2`, `CC-672.61-1`, `CC-672.63-START`, `CC-672.63-DURATION`. `missing`: `CC-672.61-2-PSYCHOSURGERY`. `contestable`: `CC-672.6-1`. |
| `amounts` | 17 | 0 | 0 | 0 | — (both 60-day limits verified in EN and FR) |
| `formula` | 17 | 0 | 0 | 0 | — |
| `overrides` | 12 | 1 | 0 | 4 | `wrong`: `CC-672.63-DURATION`. `contestable`: `CC-672.59-1`, `CC-672.6-1`, `CC-672.62-1`, `CC-672.63-START`. |
| `defLinks` | 15 | 0 | 2 | 0 | `missing`: `CC-672.59-2-d` (`CC-672.1-ACCUSED`), `CC-672.61-2-ECT` (`CC-2-MENTAL-DISORDER`). |
| **Total** | **100** | **19** | **3** | **14** | **36 non-`ok` out of 136 fields** |

## Detailed Findings

### 1. Wrong Fields (19)
1. **`CC-672.59-2.actor` & `CC-672.59-2-a`–`d.actor` (5):** Attributes the rule to `"the proponent of the medical practitioner's testimony"`, a phrase absent from EN (`"The testimony required by the court for the purposes of subsection (1) shall include"`) and FR (`"Pour l’application du paragraphe (1), le témoignage comporte"`).
2. **`CC-672.59-2-b.statement`, `CC-672.59-2-c.statement`, `CC-672.59-2-d.statement` (3):** Drop `"other"` (`"autre"`) and `"by the medical practitioner"` (`"qu’il précise"`) from the specified psychiatric and other related medical treatment; `2-d` additionally substitutes `"available in the circumstances"` for EN `"that could, in the circumstances, be specified"` / FR `"qui, dans les circonstances, pourraient être prescrits"` and embeds an imperative reviewer instruction (`"Reserve disputes..."`, Error Pattern 95).
3. **`CC-672.6-2.conditions` (1):** Encodes only the EN receipt trigger with editorial shorthand (`", with the precise bilingual timing reserved"`, Error Pattern 95) while omitting the broader FR condition (`"L’accusé visé par une demande mentionnée au paragraphe (1)"`, Error Pattern 74).
4. **`CC-672.61-1.statement` & `.conditions` (2):** `statement` silently blends FR-only `"ou être réputée avoir autorisé un tel traitement"` (`"or be read as authorizing"`) into the rule without attributing it to FR (cf. Error Patterns 24 and 76); `conditions` narrows a categorical prohibition to `"The proposed treatment is..."` and misdescribes `"prohibited treatment that is prescribed"` (`"désigné par règlement"`) as `"an applicable prescription under section 672.95"`.
5. **`CC-672.61-2-PSYCHOSURGERY.statement` (1):** Broadens `"treating psychiatric illness"` (`"traitement de maladies psychiatriques"`) to `"psychiatric treatment"`, drops `"the continuity of"`, fails to note FR omits `"indwelling"` and `"pulsed"` (while adding `"dans le cerveau"`), and ends with imperative `"Reserve cases..."` (Error Pattern 95).
6. **`CC-672.62-1.statement` (1):** Sentence 2 (`"The consent concerns the disposition and its terms, including timing, as explained in R. v. Conception."`) imports unverified external case law and non-textual terms absent from s. 672.62(1) (violating packet-only authority, `docs/rule-shape.md` Marked Gaps #2, and Error Pattern 95).
7. **`CC-672.63-START.kind` & `.conditions` (2):** Classifies a statutory effective-date rule with `actor: "the Act"` and `overrides: []` as `applicationGate` instead of `definition` (`docs/rule-shape.md`), and omits the branching later-day specification condition (`"or on any later day that the court or Review Board specifies in it"`, Error Patterns 31, 32, and 42).
8. **`CC-672.63-DURATION.kind`, `.statement`, `.conditions`, `.overrides` (4):** Misclassifies a general duration rule as `saving` (Pattern 103); fabricates a circular `exception` override targeting `"the disposition's continuing force"` on `"shall remain in force until"` (Pattern 94); asserts an unanchored external gloss (`"This general rule does not enlarge the specified treatment duration under section 672.58."`, Marked Gaps #2 / Pattern 95) despite s. 672.1(1) defining `disposition` to include a s. 672.58 order; and omits the conjunctive termination boundary (`"until the Review Board holds a hearing to review the disposition and makes another disposition"`, Patterns 32 and 42).

### 2. Missing Fields (3)
1. **`CC-672.59-2-d.defLinks` (1):** Omits `CC-672.1-ACCUSED` (Error Pattern 17), despite dereferencing `"for the purpose referred to in subsection (1)"` (making `"the accused"` fit to stand trial) to link `CC-2-UNFIT-TO-STAND-TRIAL`.
2. **`CC-672.61-2-ECT.defLinks` (1):** Empty `defLinks` omits `CC-2-MENTAL-DISORDER` (Error Pattern 17), encoded in dependency block `cc-appeals-supreme-court`, despite `"certain mental disorders"` / `"des troubles mentaux"`.
3. **`CC-672.61-2-PSYCHOSURGERY.conditions` (1):** Empty `conditions` omits the express conditional exclusion `"but does not include neurological procedures used to diagnose or treat intractable physical pain, organic brain conditions, or epilepsy, where any of those conditions is clearly demonstrable"` / `"lorsque l’une de ces conditions existe réellement"` (Error Pattern 42).

### 3. Contestable / Escalated Points (14)
1. **`CC-672.59-1.overrides`, `CC-672.6-1.overrides`, `CC-672.62-1.overrides` (3):** `exception` vs `subjectTo` on `applicationGate` rules (tension between `docs/rule-shape.md` `DIV-83-2.2` / Pattern 75 priority direction and Error Pattern 44's `subjectTo` generalization).
2. **`CC-672.59-2.kind` & `CC-672.59-2-a`–`d.kind` (5):** `duty` vs `definition` (or `applicationGate` gating `672.59(1)`), noting FR indicative `"le témoignage comporte"`.
3. **`CC-672.59-2.statement` (1):** Paraphrases EN defined noun `"has made an assessment of the accused"` (`CC-672.1-ASSESSMENT`) as verb `"assessed the accused"` and omits FR `"a évalué l’état mental de l’accusé"` without flagging the Step 6 contrary-intention / Step 7 bilingual question.
4. **`CC-672.6-1.conditions` (1):** Positive prerequisite in `conditions` (`"The prosecutor has notified..."`) vs negative phrasing in `statement` (`"must refrain ... unless..."`), plus unnoted FR `"dans les plus brefs délais"` / `"du dépôt de la demande"`.
5. **`CC-672.6-2.statement` & `CC-672.61-2-ECT.statement` (2):** Imperative reviewer commands (`"Reserve disputes..."` / `"Reserve any classification..."`) embedded in `statement` (Error Pattern 95).
6. **`CC-672.62-2.kind` (1):** `permission` vs `power` (`"may direct that treatment of an accused be carried out"`, matching sibling `CC-672.58-TREATMENT`).
7. **`CC-672.63-START.overrides` (1):** Empty `overrides` while encoded as `applicationGate` (Patterns 36 and 101; clean once reclassified to `definition`).

## Corporate, Tax, Securities & Commercial Insolvency Intersections

- **Priority area check:** This block encodes Criminal Code (`C-46`) Part XX.1 mental-disorder treatment disposition provisions (`ss. 672.58`–`672.63`). No direct ITA, ETA, BIA, CBCA, or provincial Securities Act provisions are modified; the only indirect link to organizational entities is via `CC-2-PERSON` (which under `C-46 s. 2` includes `"Her Majesty and an organization"`, linked on `CC-672.58-NONCUSTODIAL`, `CC-672.62-1`, and `CC-672.62-2` for persons providing or authorized to consent to treatment).

## Against Prior Runs

- **Prior run recorded in `docs/rules-blocks.json`:** Same-family second reading (`steward-second-reading-final.md`, OpenAI Codex GPT-6 family, 2026-12-16), which passed `119/119` fields (`17 × 7` columns: `Kind`, `Actor`, `Statement`, `Conditions`, `Overrides`, `Definition links`, `Quote`, omitting separate `amounts` and `formula` columns) after initial corrections `M1` (`672.59(2)`..`(d)`) and `M2` (`672.61(2)`), and adjudicated the 2 raw `accounting.py` T1 hits as false positives.
- **Earlier runs' not-checked items this run covered:** `steward-second-reading-final.md` did not attest a Lean compilation run, `check_golden.py --committed-only`, or `check_counts.py`, and judged 7 columns rather than 8; this run executed and verified all mechanical layers including `lake env lean CaLaw/Rules/CcMentalDisorderTreatmentOrders.lean` and judged all 8 fields (`17 × 8 = 136` fields), plus independently verified verbatim XML anchors.
- **Disagreements with prior run:** Agrees with `steward-second-reading-final.md` on `CC-672.58-TREATMENT`, `CC-672.58-NONCUSTODIAL`, both adjudicated T1 false positives, all `amounts` (`60` days twice), and all `formula` (`null`) fields, and disagrees on **36 fields across 15 rules** (`19 wrong`, `3 missing`, `14 contestable`):
  - `CC-672.59-1`: `overrides` (`contestable` vs `Pass`)
  - `CC-672.59-2`: `kind` (`contestable` vs `Pass`), `actor` (`wrong` vs `Pass`), `statement` (`contestable` vs `Pass`)
  - `CC-672.59-2-a`: `kind` (`contestable` vs `Pass`), `actor` (`wrong` vs `Pass`)
  - `CC-672.59-2-b`: `kind` (`contestable` vs `Pass`), `actor` (`wrong` vs `Pass`), `statement` (`wrong` vs `Pass`)
  - `CC-672.59-2-c`: `kind` (`contestable` vs `Pass`), `actor` (`wrong` vs `Pass`), `statement` (`wrong` vs `Pass`)
  - `CC-672.59-2-d`: `kind` (`contestable` vs `Pass`), `actor` (`wrong` vs `Pass`), `statement` (`wrong` vs `Pass`), `defLinks` (`missing` vs `Pass`)
  - `CC-672.6-1`: `conditions` (`contestable` vs `Pass`), `overrides` (`contestable` vs `Pass`)
  - `CC-672.6-2`: `statement` (`contestable` vs `Pass`), `conditions` (`wrong` vs `Pass`)
  - `CC-672.61-1`: `statement` (`wrong` vs `Pass`), `conditions` (`wrong` vs `Pass`)
  - `CC-672.61-2-ECT`: `statement` (`contestable` vs `Pass`), `defLinks` (`missing` vs `Pass`)
  - `CC-672.61-2-PSYCHOSURGERY`: `statement` (`wrong` vs `Pass`), `conditions` (`missing` vs `Pass`)
  - `CC-672.62-1`: `statement` (`wrong` vs `Pass`), `overrides` (`contestable` vs `Pass`)
  - `CC-672.62-2`: `kind` (`contestable` vs `Pass`)
  - `CC-672.63-START`: `kind` (`wrong` vs `Pass`), `conditions` (`wrong` vs `Pass`), `overrides` (`contestable` vs `Pass`)
  - `CC-672.63-DURATION`: `kind` (`wrong` vs `Pass`), `statement` (`wrong` vs `Pass`), `conditions` (`wrong` vs `Pass`), `overrides` (`wrong` vs `Pass`)

## Not Checked

- `case law` (including *R. v. Conception* cited in `CC-672.62-1` and Charter / judicial interpretation of `ss. 672.58`–`672.63`)
- `guidance divergence` (prosecutorial/hospital administration and provincial substitute-consent practices)
- `provisions outside the closure` (`C-46` ss. `672.11`, `672.121`, `672.45`, `672.47`, `672.54`, `672.55`, `672.64`, `672.81`, `672.95`; `I-21` ss. `5`, `6`, `26`, `27`, `43`; provincial health-care consent statutes; regulations if any under `s. 672.95`)
- `versions after the pinned date` (`lims:pit-date` `2026-07-18` / `lims:current-date` `2026-07-21`)

## Bottom Line

Layer 0–2 mechanical checks and `lake env lean` pass cleanly (with both T1 `accounting.py` hits confirmed false positives), and `CC-672.58-TREATMENT` and `CC-672.58-NONCUSTODIAL` pass all 8 fields. However, **19 `wrong`**, **3 `missing`**, and **14 `contestable`** fields across 15 rules (`CC-672.59-1` through `CC-672.63-DURATION`) warrant a separate fix PR and Layer 6 adjudication before treating those encodings as settled.
