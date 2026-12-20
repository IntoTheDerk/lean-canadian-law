# Verification Run — `cc-jury-libellous-pleas-organization-records` (Google Gemini, Blind Bilingual, 2026-12-19)

- **Block:** `cc-jury-libellous-pleas-organization-records` (Jury libellous pleas, organization and records, *Criminal Code*, R.S.C. 1985, c. C-46, Part XX, ss. 611–625.1, including grouped repeal marker ss. 614–619)
- **Statement hash:** `stmt-7a29a4b2` (claim issue #1577; split from `cc-jury-trials` per claim issue #1510)
- **Layer:** `second-reading` (per verification protocol: `docs/rules-blocks.json` on `main` records `"holder": "richardsondx"` and a prior `second-reading` by `"Separate OpenAI Codex GPT-6 Steward source-first bilingual reading"` without explicitly naming the drafter's model family on `main`, so this run is filed as `second-reading` while providing an independent Google Gemini bilingual reading)
- **Model:** Google Gemini (`Gemini 4 Hydrogen (High)` runner across all 25 rules; isolated `Orchestrator (Neon)` bilingual statutory advisor pass seeing only draft data, statutory text, definitions closure, `docs/rule-shape.md`, `docs/lawyer-agent.md`, and `docs/error-patterns.md`)
- **Date:** 2026-12-19
- **Source version:** Justice Canada XML commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `eng/acts/C-46.xml` (`sha256` `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`, `lims:pit-date` `2026-07-18`, `lims:current-date` `2026-07-21`); `fra/lois/C-46.xml` (`sha256` `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`, `lims:pit-date` `2026-07-18`, `lims:current-date` `2026-07-21`); export `results/cc-jury-libellous-pleas-organization-records-rules.json` (`sha256` `8fc93eae595162348ba4381eee11111e11e026a19d8b322902ea8c8541c599fd`); applicable release window `[2026-07-18, 2026-07-22)` (with ss. 620–623 in force from `2004-03-31` under S.C. 2003, c. 21, s. 11 / SI/2004-22; ss. 614–619 repealed `1992-02-04` under S.C. 1991, c. 43, s. 3 / SI/92-9; s. 625.1(1) from `1997-06-16` under S.C. 1997, c. 18, s. 73 / SI/97-68; and s. 625.1(2) from `2002-07-23` under S.C. 2002, c. 13, s. 50 / SI/2002-106).
- **Raw verdicts:** [`verifications/cc-jury-libellous-pleas-organization-records/google-gemini-4-hydrogen-2026-12-19.json`](google-gemini-4-hydrogen-2026-12-19.json)
- **No rules were modified by this run.**

## Aggregate Counts

- **Rules judged:** 25 of 25 (16 all-`ok` on all 8 fields; 7 rules carry `wrong` or `missing` defects; 2 additional rules carry `contestable` points only)
- **Fields judged:** 200 (`ok`: 189, `wrong`: 5, `missing`: 3, `contestable`: 3)
- **Anchor verification:** 0 failures (all `wrong`, `missing`, and `contestable` verdicts mechanically verified as normalized substrings of official `C-46.xml` EN or FR text)
- **Bilingual pass (*R. v. Daoust*):** 22 `agree`, 1 `diverge-shared-meaning`, 2 `diverge-escalate` (all 25 of 25 rules checked bilingually)
- **Scope completeness check:** All 10 live sections (`611`, `612`, `613`, `620`, `621`, `622`, `623`, `624`, `625`, `625.1`) are encoded across 25 rules; grouped repeal marker `614 to 619` / `614 à 619` is verified as a bilingual repeal placeholder (`[ Repealed, 1991, c. 43, s. 3]` / `[Abrogés, 1991, ch. 43, art. 3]`) supplying no operative rule.
- **Definition closure:** 40 encoded `defLinks` across 9 imported definitions (`CC-2-IND`, `CC-2-COUNT`, `CC-2-ORGANIZATION`, `CC-2-PROSECUTOR`, `CC-2-CLERK`, `CC-2-COUNSEL`, `CC-2-PROVINCIAL-COURT-JUDGE`, `CC-298-1`, `CC-299`), plus 2 unencoded Criminal Code s. 2 dependencies (`writing` / `écrit` on `CC-611-3`, `justice` / `juge de paix` on `CC-625.1-1`), 1 omitted imported link (`CC-299` on `CC-611-3-FACTS`), and 2 rules with Pattern 19 surplus links (`CC-2-CLERK`, `CC-2-PROSECUTOR` on `CC-621-2` and `CC-621-2-WARNING`).

| Field | `ok` | `wrong` | `missing` | `contestable` |
| --- | ---: | ---: | ---: | ---: |
| `kind` | 25 | 0 | 0 | 0 |
| `actor` | 25 | 0 | 0 | 0 |
| `statement` | 23 | 1 | 0 | 1 |
| `conditions` | 22 | 2 | 0 | 1 |
| `amounts` | 25 | 0 | 0 | 0 |
| `formula` | 25 | 0 | 0 | 0 |
| `overrides` | 24 | 0 | 0 | 1 |
| `defLinks` | 20 | 2 | 3 | 0 |

## Mechanical Layers Run

- `python3 tools/rules_cc-jury-libellous-pleas-organization-records.py`: `C-46 cc-jury-libellous-pleas-organization-records: 25 rules {'applicationGate': 1, 'definition': 1, 'duty': 10, 'permission': 8, 'power': 4, 'prohibition': 1}; 4 edges with 2 internal; 40 definition links; 33 prose conditions; 4 combination and 15 Lean golden checks` — `all bilingual designation, commencement, repeal, quote, override-words and section checks pass`
- `python3 tools/check_golden.py --committed-only`: `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `python3 tools/check_counts.py`: `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `python3 tools/accounting.py --rules results/cc-jury-libellous-pleas-organization-records-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: `CC-612-1 [overrides/T1] trigger 'in the absence of' in the provision text is not covered by any override edge's words: ...ters charged in an alleged libel shall not be inquired into in the absence of a plea of justification under section 611 unless the accused i...` / `accounting: 25 rules, 1 unaccounted items` (documented false positive: `"in the absence of a plea of justification under section 611"` is a procedural applicability condition, not an override edge; Steward disposition noted in `docs/rules-blocks.json`).
- `python3 tools/comparators.py --rules results/cc-jury-libellous-pleas-organization-records-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml`: `comparator accounting: 0 formula rules, 0 unaccounted items`
- `"$LEANLAWBAR_LAKE_SHIM" env lean CaLaw/Rules/CcJuryLibellousPleasOrganizationRecords.lean`: exited clean (0); `grep` for `sorry` and `native_decide` in `CaLaw/` and `Rules/` found nothing.

## Defects by Field and Class

1. **`CC-611-3` (`611(3)`) — `defLinks` `missing` (Pattern 17 + `gapCall`)**: `defLinks: []` omits Criminal Code s. 2 `"writing"` (`"écrit"`), despite `s. 611(3)` (`"shall be in writing"` / `"est établie par écrit"`) and `statement` expressly invoking `"in writing within the Code section 2 meaning"`.
2. **`CC-611-3-FACTS` (`611(3)`) — `defLinks` `missing` (Pattern 17)**: `defLinks: []` omits already-imported `CC-299` (s. 299 `"Publishing"` / `"Publication"`, linked by `CC-611-1`, `CC-612-1`, `CC-612-1-KNOWLEDGE`) for `"that the matter should have been published"` / `"publier cette chose"`.
3. **`CC-612-1-KNOWLEDGE` (`612(1)`) — `conditions` `wrong`**: Condition 2 (`"The evidence addresses the allegation that the accused knew the libel was false."`) weakens and broadens statutory `"evidence of the truth may be given to negative the allegation that the accused knew that the libel was false"` / `"la preuve de la vérité peut être faite afin de réfuter l’allégation selon laquelle le prévenu savait que le libelle était faux"` by replacing `"evidence of the truth ... to negative"` (`"afin de réfuter"`) with `"addresses"`.
4. **`CC-613` (`613`) — `conditions` `wrong`**: Condition 2 (`"The accused relies on the ground under a plea of not guilty."`) is tautological with the permitted norm itself (`"may be relied on under the plea of not guilty"` / `"peut être invoqué en vertu du plaidoyer de non-culpabilité"`).
5. **`CC-621-2` (`621(2)`) — `defLinks` `wrong` (Pattern 19)**: Carries surplus `CC-2-CLERK` and `CC-2-PROSECUTOR`, neither of which appears in `s. 621(2)` EN/FR or `CC-621-2` text (only `s. 621(1)` names them), while also inconsistently omitting `CC-2-ORGANIZATION` (which appears twice in `s. 621(2)`).
6. **`CC-621-2-WARNING` (`621(2)`) — `defLinks` `wrong` (Pattern 19)**: Carries surplus `CC-2-CLERK` and `CC-2-PROSECUTOR`, neither of which appears in `s. 621(2)` EN/FR or `CC-621-2-WARNING` text.
7. **`CC-625.1-1` (`625.1(1)`) — `statement` `wrong` (Pattern 76 / Step 7 + bilingual escalation)**: Compresses EN `"and to make arrangements for decisions on those matters"` to `"and arranges decisions"` (misstating making arrangements *for* decisions as arranging decisions) and silently omits FR `"afin de discuter ... et des mesures utiles en l’espèce"` and FR's attachment of `"en vue de favoriser une audition rapide et équitable"` to `"peut ... ordonner"`, even while recording the participants divergence.
8. **`CC-625.1-1` (`625.1(1)`) — `defLinks` `missing` (Pattern 17 + `gapCall`)**: Omits Criminal Code s. 2 `"justice"` (`"juge de paix"`), even though `s. 625.1(1)` uses `"justice"` twice and `statement` expressly invokes `"justice within the Code section 2 meaning"`.

## Contestable Points & Escalations (Layer 6)

1. **`CC-622` (`622`) — `statement` & `conditions` (`contestable`, bilingual *R. v. Daoust* escalation)**:
   - **Reading A (Non-appearance only — *Daoust* Step 1 shared meaning)**: EN `"Where an organization does not appear in accordance with the notice referred to in section 621"`, supported by both marginal notes (`"Procedure on default of appearance"` / `"Procédure à suivre si l’organisation ne comparaît pas"`), `s. 622`'s deeming clause (`"as if the organization had appeared"`), and `s. 606(2)` governing refusal to plead upon appearance.
   - **Reading B (Non-compliance with either notice prong — broader FR harmonized with ss. 621(2) & 623)**: FR `"Lorsqu’une organisation ne se conforme pas à l’avis prévu à l’article 621"`, aligning with `s. 621(2)`'s paired warning (`"appears ... and enters a plea"`) and `s. 623`.
   - *Note:* `CC-622` avoids Pattern 24 by preserving both texts; escalated for Layer 6 adjudication.
2. **`CC-623-SENTENCING` (`623`) — `overrides` (`contestable`, external `applicationGate` escalation)**:
   - **Reading A (Missing unencoded `subjectTo` edge)**: Under `docs/rule-shape.md` Marked Gaps #1 and Pattern 54, an `applicationGate` expressly applying `"section 735"` should carry `subjectTo` targeting `"735"` with `targetEncoded: false` (or an explicit Marked Gaps #2 note in `statement`).
   - **Reading B (`overrides: []` is acceptable)**: Patterns 36 and 101 specify `"another encoded provision"` in the same slice, and `"section 735 applies"` routes affirmatively to external sentencing rules without subordinating either rule (matching sibling `cc-jury-*` gates).
3. **`CC-625.1-1` (`625.1(1)`) — bilingual escalation on purpose/scope clause**:
   - **Reading A (EN narrower scope)**: Conference function is `"to make arrangements for decisions on those matters"` (matters better decided before the start of the proceedings), and `"to promote a fair and expeditious hearing"` qualifies which matters are better decided pre-hearing.
   - **Reading B (FR broader case-management scope & ordering criterion)**: Authority `"peut, en vue de favoriser une audition rapide et équitable, ordonner"` the conference `"afin de discuter"` both pre-hearing/similar questions and `"des mesures utiles en l’espèce"`.

## Against Prior Runs

- **Prior run:** `verifications/cc-jury-libellous-pleas-organization-records/steward-second-reading-final.json` (`OpenAI Codex GPT-6`, `2026-12-17`) passed all `200 / 200` fields (`ok: 200, wrong: 0, missing: 0, contestable: 0`) after fixing 12 initial findings (`JLR-08` accepted with explanation).
- **Disagreements (11 field verdicts across 9 rules):**
  - `CC-611-3.defLinks`: prior `ok` vs our `missing` (unencoded s. 2 `writing` invoked by `statement` without `defLinks` entry).
  - `CC-611-3-FACTS.defLinks`: prior `ok` vs our `missing` (omits already-imported `CC-299` for `"published"`).
  - `CC-612-1-KNOWLEDGE.conditions`: prior `ok` vs our `wrong` (condition 2 weakens `"evidence of the truth ... to negative"` / `"afin de réfuter"` to `"addresses"`).
  - `CC-613.conditions`: prior `ok` vs our `wrong` (condition 2 is tautological with the permitted norm).
  - `CC-621-2.defLinks`: prior `ok` vs our `wrong` (Pattern 19 surplus `CC-2-CLERK`, `CC-2-PROSECUTOR`, omitting `CC-2-ORGANIZATION`).
  - `CC-621-2-WARNING.defLinks`: prior `ok` vs our `wrong` (Pattern 19 surplus `CC-2-CLERK`, `CC-2-PROSECUTOR`).
  - `CC-622.statement` & `CC-622.conditions`: prior `ok` (preserved dual text with reservation) vs our `contestable` (escalated under *R. v. Daoust*).
  - `CC-623-SENTENCING.overrides`: prior `ok` (`JLR-08`) vs our `contestable` (Marked Gaps #1 / Pattern 54 vs Pattern 36/101 encoded-only scope).
  - `CC-625.1-1.statement`: prior `ok` vs our `wrong` (`"arranges decisions"` misstatement + silent omission of FR `"des mesures utiles en l’espèce"` / fairness attachment).
  - `CC-625.1-1.defLinks`: prior `ok` vs our `missing` (unencoded s. 2 `justice` invoked by `statement` alongside linked `CC-2-PROVINCIAL-COURT-JUDGE`).
- **Earlier run's not-checked items covered:** Prior run listed `"Cross-family judging"` among `notChecked`; this run supplies an independent blind bilingual reading by **Google Gemini** (`Gemini 4 Hydrogen (High)` + isolated `Orchestrator (Neon)`), though recorded under `layer: "second-reading"` per the registry rule because `docs/rules-blocks.json` on `main` does not explicitly name the drafter's model family.

## Not Checked

- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

## Bottom Line

All mechanical checks pass (with the single documented Layer 1 `accounting.py` false-positive T1 flag on `CC-612-1`'s `"in the absence of"`). Across 25 rules (200 fields), 16 rules and 189 fields pass cleanly; 7 rules carry 8 actionable defects (`5 wrong`, `3 missing`) and 2 rules carry 3 `contestable` points (with 3 total Layer 6 escalations) anchored to official EN/FR `C-46.xml` text. No rules were modified; a separate fix PR is warranted for the 8 defects and 3 escalations.
