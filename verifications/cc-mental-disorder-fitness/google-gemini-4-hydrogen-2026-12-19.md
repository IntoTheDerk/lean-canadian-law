# Verification Run — `cc-mental-disorder-fitness` (Google Gemini, Cross-Family Bilingual, 2026-12-19)

- **Block:** `cc-mental-disorder-fitness` (Fitness to stand trial, *Criminal Code*, C-46, Part XX.1, ss. 672.22–672.33)
- **Statement hash:** `stmt-1ef89170` (claim issue #1435, from `docs/rules-blocks.json` on `main`; split approved under parent issue #1404)
- **Layer:** `cross-family-judge` (`docs/rules-blocks.json` on `main` records the drafter as OpenAI Codex on 2026-12-16 and the blind second reader as OpenAI Codex, same family; this independent blind run uses Google Gemini across both English and French official XML)
- **Model:** Google Gemini (`Gemini 4 Hydrogen High` runner across all 27 rules; `Orchestrator Neon` isolated escalation review on 18 hard/borderline rule records seeing only draft data, EN/FR statutory text, `docs/rule-shape.md`, and `docs/error-patterns.md`)
- **Date:** 2026-12-19
- **Source version:** *Criminal Code* (C-46), `lims:pit-date` `2026-07-18` (`lims:current-date` `2026-07-21`), `src-data/laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; EN `eng/acts/C-46.xml` SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR `fra/lois/C-46.xml` SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`
- **Raw verdicts:** [`verifications/cc-mental-disorder-fitness/google-gemini-4-hydrogen-2026-12-19.json`](google-gemini-4-hydrogen-2026-12-19.json)
- **No rules were modified by this run.**

## Aggregate Counts

- **Rules judged:** 27 of 27 (9 `ok` on all 8 fields; 16 rules carry `wrong` or `missing` defects; 18 rules carry at least one non-`ok` finding)
- **Fields judged:** 216 (`ok`: 173, `wrong`: 16, `missing`: 11, `contestable`: 16)
- **Anchor verification:** 0 failures (all 43 `wrong`, `missing`, and `contestable` verdicts mechanically verified as normalized substrings of the official EN or FR XML packet)
- **Bilingual pass (*R. v. Daoust*):** 17 `agree`, 4 `diverge-shared-meaning`, 6 `diverge-escalate` (all 27 of 27 rules checked bilingually)
- **Escalations:** 6 (`CC-672.3`, `CC-672.33-1.1`, `CC-672.33-4-a`, `CC-672.33-4-b`, `CC-672.33-5`, `CC-672.33-6`)
- **Scope & applicability preflight:** All 12 scoped sections (`672.22`–`672.33`, excluding repealed/omitted `672.30`) are in-force (`in-force="yes"`, `lims:inforce-start-date` `2003-01-01` for `672.22`–`672.32` and `2006-01-02` for `672.33`, no repeal placeholders in covered sections).

| Field | `ok` | `wrong` | `missing` | `contestable` |
| --- | ---: | ---: | ---: | ---: |
| `kind` | 22 | 0 | 0 | 5 |
| `actor` | 23 | 4 | 0 | 0 |
| `statement` | 13 | 8 | 0 | 6 |
| `conditions` | 13 | 4 | 9 | 1 |
| `amounts` | 27 | 0 | 0 | 0 |
| `formula` | 27 | 0 | 0 | 0 |
| `overrides` | 26 | 0 | 0 | 1 |
| `defLinks` | 22 | 0 | 2 | 3 |

## Mechanical Layers Run

- `python3 tools/rules_cc-mental-disorder-fitness.py`: `C-46 cc-mental-disorder-fitness: 27 rules {'definition': 4, 'duty': 12, 'permission': 2, 'power': 8, 'prohibition': 1}; 1 edges (1 resolved, 0 marked unencoded); 43 definition links; 44 prose conditions; 1 combinations; 5 golden theorems` — `all bilingual provision, quote and section checks pass`
- `python3 tools/check_golden.py --committed-only`: `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `python3 tools/check_counts.py`: `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV`
- `lake env lean CaLaw/Rules/CcMentalDisorderFitness.lean`: exited 0 (`0 sorry`, `0 native_decide` in `CaLaw/` or `Rules/`)
- `python3 tools/accounting.py --rules results/cc-mental-disorder-fitness-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: `accounting: 27 rules, 0 unaccounted items`
- `python3 tools/comparators.py --rules results/cc-mental-disorder-fitness-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml`: `comparator accounting: 0 formula rules, 0 unaccounted items`
- `tools/boundary.py`: `not-applicable` (`0` typed formulas; all conditions and the two-year deadlines in `s. 672.33(1)` remain prose under the block's pre-v2 / marked prose debt disclosure)

## `wrong` and `missing` Findings (27 fields across 16 rules)

1. **`CC-672.22` (`s. 672.22`) — `actor` (`wrong`) & `conditions` (`missing`):** `actor` is `"the court"`, violating `docs/rule-shape.md` (`"Definition rules carry 'the Act'"`) where `"the court"` acts only in the `"unless"` rebuttal clause (contrast `CC-16-2`, which uses `"the Act"`). `conditions` is `[]`, omitting the `"unless"` / `"sauf si"` defeasance condition and balance-of-probabilities threshold (Error Patterns 30, 42).
2. **`CC-672.23-1` (`s. 672.23(1)`) — `conditions` (`missing`):** Omits `"at any stage of the proceedings"` / `"à toute étape des procédures"` entirely and attaches `"before a verdict is rendered"` to the direction rather than to the court's reasonable grounds.
3. **`CC-672.24-2` (`s. 672.24(2)`) — `conditions` (`missing`):** Omits the express extent limit `"to the extent that the accused is unable to pay them"` / `"dans la mesure où l’accusé ne peut les payer lui-même"` (`docs/rule-shape.md` requires extent limits in `conditions`; Error Pattern 66), and omits `"to the accused"` in `conditions[1]`.
4. **`CC-672.24-3-APPLICATION` (`s. 672.24(3)`) — `conditions` (`missing`):** Omits the narrower FR condition `"Dans le cas de l’application du paragraphe (2)"` (the *R. v. Daoust* shared-meaning scope limit) and FR `"sur leur montant"` (Error Patterns 24, 74).
5. **`CC-672.24-3-TAXATION` (`s. 672.24(3)`) — `conditions` (`missing`):** Same omission of FR `"Dans le cas de l’application du paragraphe (2)"` and `"sur leur montant"`, plus `"of the court"` dropped from `conditions[1]`.
6. **`CC-672.26-a` (`s. 672.26(a)`) — `actor` (`wrong`), `statement` (`wrong`), & `defLinks` (`missing`):** `actor` `"the jury"` is the passive grammatical subject of `"shall be sworn"` / `"doit être assermenté"` (Error Pattern 46; an unsworn jury cannot empanel and swear itself—the court/judge swears the jury). `statement` collapses `"a jury composed of the number of jurors required in respect of the indictment in the province where the trial is to be held"` into `"the required provincial jury"` and weakens mandatory `"shall be sworn"` to `"is also sworn"` for indictment issues. `defLinks` omits both `CC-672.1-COURT` (chapeau `"before a court composed of a judge and jury"`) and `CC-2-IND` (`"indictment"`, already encoded in `dependsOn` block `pilot-cc`; Error Pattern 17).
7. **`CC-672.26-b` (`s. 672.26(b)`) — `actor` (`wrong`) & `defLinks` (`missing`):** Same passive-voice `actor` error (`"the jury"` for `"shall be sworn"`), and `defLinks` omits both `CC-672.1-COURT` (chapeau) and `CC-2-IND` (`"trial on the indictment"`).
8. **`CC-672.29` (`s. 672.29`) — `statement` (`wrong`):** Replaces the statutory reasonable-grounds-to-believe gate (`"if the court has reasonable grounds to believe that the accused would become unfit to stand trial if released"`) with `"and release would likely make the accused unfit"`, loosens `"detained in custody on delivery of a verdict"` to `"in custody after a fit verdict"`, and replaces `"may order the accused to be detained"` with `"may detain"` (Error Pattern 23).
9. **`CC-672.3` (`s. 672.3`) — `statement` (`wrong`) & `conditions` (`missing`):** `statement` records `"shall not be tried"` vs FR `"dessaisi"`, but completely omits the second bilingual divergence on the timing cutoff: EN `"before the issue is tried"` vs FR `"avant qu’un verdict ne soit rendu à l’égard de la question"`; `conditions[1]` encodes only EN `"before the issue is tried"` (Error Patterns 24, 74).
10. **`CC-672.32-1` (`s. 672.32(1)`) — `actor` (`wrong`):** Names `"the parties"`, which does not appear in s. 672.32(1), collides with Part XX.1's defined term `"party"` (`CC-672.1-PARTY`), and misidentifies who tries the accused (the court/prosecutor tries `"the accused"`).
11. **`CC-672.33-1` (`s. 672.33(1)`) — `conditions` (`missing`):** Lists only `"The accused was found unfit to stand trial."`, omitting the two-year schedule and the statutory termination condition `"until the accused is acquitted pursuant to subsection (6) or tried"` (Error Patterns 30, 32).
12. **`CC-672.33-1.1` (`s. 672.33(1.1)`) — `statement` (`wrong`) & `conditions` (`wrong`):** Silently encodes only EN `"satisfied ... necessary for the proper administration of justice"` while omitting the materially lower FR standard `"s’il est d’avis ... que cela servirait la bonne administration de la justice"` (Error Patterns 24, 74); `conditions[1]` also omits `"on the basis of an application by the prosecutor or the accused"`.
13. **`CC-672.33-2` (`s. 672.33(2)`) — `statement` (`wrong`) & `conditions` (`wrong`):** Both fields drop the court's statutory cognitive gate `"if it is satisfied"` / `"S’il est d’avis"`, converting it into an objective condition on the submitted material, and `statement` drops `"any"` and `"by the accused"`.
14. **`CC-672.33-4-a` (`s. 672.33(4)(a)`) — `conditions` (`missing`):** Lists only `"An inquiry is held under section 672.33."`, omitting the substantive witness-admissibility prerequisite for the affidavit (Error Patterns 30, 32).
15. **`CC-672.33-4-b` (`s. 672.33(4)(b)`) — `statement` (`wrong`) & `conditions` (`missing`):** `statement` omits EN `"shall admit"` vs FR `"sont également admissibles"` and EN `"oral testimony"` vs FR `"témoignages"`, mischaracterizes FR as uniformly `"the broader French wording"` when `"audiences semblables"` is narrower than `"previous inquiry or hearing"`, and changes `"admit"` to `"receive"`. `conditions` lists only `"An inquiry is held under section 672.33."`, omitting all certified-copy, testimony, prior-proceeding, and charged-offence prerequisites.
16. **`CC-672.33-5` (`s. 672.33(5)`) — `statement` (`wrong`) & `conditions` (`wrong`):** `statement` drops `"where it concludes"` / `"s’il conclut"` and silently omits both bilingual divergences (`"may determine"` vs FR indicative `"détermine"`; `"follow the practices and procedures"` vs FR `"ordonner qu’elle se tienne en conformité avec les dispositions de la partie XVIII"`). `conditions[1]` violates Error Pattern 67 by applying the second limb's `"interests of justice"` condition rule-wide to the unconditional first limb (`"determine the manner"`).
17. **`CC-672.33-6` (`s. 672.33(6)`) — `statement` (`wrong`) & `conditions` (`wrong`):** `statement` drops `"s’il est convaincu"` and `"pour ordonner que l’accusé subisse son procès"` from the FR summary, and omits both EN `"on the completion"` vs FR `"à l’audience"` and EN `"under this section"` vs FR `"paragraphe (1)"` from the closing reservation. `conditions[0]` hard-codes EN `"An inquiry under section 672.33 is complete."` across both language branches, `conditions[2]` drops `"s’il est convaincu"`, and the flat conjunctive list reads alternative language formulations cumulatively.

## `contestable` Findings (16 fields across 12 rules)

Full verbatim anchors appear in [`google-gemini-4-hydrogen-2026-12-19.json`](google-gemini-4-hydrogen-2026-12-19.json):
- **`kind` (5):** `CC-672.3` (`prohibition` vs FR `dessaisi` divestment of jurisdiction); `CC-672.32-1` (`permission` vs `saving` under `docs/rule-shape.md`); `CC-672.33-4-a` & `CC-672.33-4-b` (EN `duty` `"shall admit"` vs FR admissibility rule `"Est admissible"` / `"sont également admissibles"`); `CC-672.33-5` (bundles two differently conditioned norms and masks EN `"may determine"` vs FR indicative `"détermine"`).
- **`statement` (6):** `CC-672.24-3-APPLICATION` & `CC-672.24-3-TAXATION` (call FR's narrowing s. 672.24(2) limit `"added/additional scope"` and omit `"sur leur montant"`); `CC-672.25-1` (unanchored `"in the specified proceedings"`); `CC-672.26-b` (`"in addition to the issues in respect of which it is already sworn"` compressed to `"also"`); `CC-672.33-1` (`"to put the accused on trial"` compressed to `"for trial"`); `CC-672.33-4-a` (`"receive"` for `"admit"`, vague FR summary).
- **`conditions` (1):** `CC-672.26-a` (drops `"a court composed of"` and mixes consent prerequisite with explanatory commentary).
- **`overrides` (1):** `CC-672.32-1` (empty overrides acceptable if kept as `permission`, missing preserved-liability `exception` edge if reclassified as `saving`).
- **`defLinks` (3):** `CC-672.24-3-APPLICATION` & `CC-672.24-3-TAXATION` (omit `CC-672.1-COURT` where EN says `"registrar of the court"` while FR omits `"du tribunal"`); `CC-672.25-1` (omits `CC-2-IND` where `"by indictment"` denotes procedural mode).

## Bilingual Pass Highlights & Escalations (6)

1. **`CC-672.3` (`s. 672.3`):** EN cuts off at `"before the issue is tried"` (`"it shall not be tried"`), whereas FR cuts off at `"avant qu’un verdict ne soit rendu à l’égard de la question"` (`"le tribunal est dessaisi de la question"`).
2. **`CC-672.33-1.1` (`s. 672.33(1.1)`):** EN requires extension to be `"necessary for the proper administration of justice"` (`"satisfied"`), whereas FR uses `"cela servirait la bonne administration de la justice"` (`"est d’avis"`).
3. **`CC-672.33-4-a` (`s. 672.33(4)(a)`):** EN `"the court shall admit as evidence"` (`"containing evidence..."` by maker) vs FR `"Est admissible à l’audience"` (`"dont le contenu correspond aux déclarations..."` by `"le signataire"`).
4. **`CC-672.33-4-b` (`s. 672.33(4)(b)`):** EN `"shall admit"` + `"oral testimony"` + `"previous inquiry or hearing held before a court"` vs FR `"sont également admissibles"` + `"témoignages"` + `"audiences semblables ou à l’occasion de procédures judiciaires"`.
5. **`CC-672.33-5` (`s. 672.33(5)`):** EN `"may determine"` + `"may follow the practices and procedures"` vs FR `"détermine"` + `"peut ordonner qu’elle se tienne en conformité avec les dispositions de la partie XVIII"`.
6. **`CC-672.33-6` (`s. 672.33(6)`):** EN `"on the completion of an inquiry under this section"` + `"sufficient evidence cannot be adduced"` vs FR `"à l’audience tenue en conformité avec le paragraphe (1)"` + `"le poursuivant n’a pas démontré ... qu’il existe toujours suffisamment d’éléments de preuve"`.

## Corporate, Commercial, and Statutory Intersections

- **No CBCA or provincial Securities Acts intersections:** Part XX.1 ss. 672.22–672.33 govern criminal trial fitness procedures, counsel assignment/taxation, and periodic prima facie inquiries under the *Criminal Code*. No corporate governance, dividend, securities, insolvency (BIA), or federal tax (ITA/ETA) provisions are implicated.
- **Cross-statute / procedural dependencies:** Provincial legal aid programs and provincial bar/solicitor authorization (`s. 2` `"counsel"`), provincial juror counts (`s. 672.26(a)`), and *Criminal Code* Part XVIII preliminary-inquiry procedures (`s. 672.33(5)`).

## Against Prior Runs

- **Prior run (`second-reading`, OpenAI Codex, 2026-12-16, `verifications/cc-mental-disorder-fitness/second-reading-final.md`):** Reported `324/324` fields accepted (`0 remaining substantive issues`) on the 27 corrected rules (including 15 pre-final second-reading field corrections, 1 override edge, and 3 `defLinks`), while explicitly noting that s. 2 and s. 672.1 definition source texts were outside its blind packet.
- **Disagreements with prior run:** This blind cross-family bilingual run disagrees with `second-reading-final.md`'s clean acceptance on **43 fields across 18 rules** (`16 wrong`, `11 missing`, `16 contestable`), notably:
  - **2 unrecorded `defLinks` gaps & 3 `contestable` `defLinks`** uncovered by inspecting the full dependency closure (`CC-672.1-COURT` and `pilot-cc`'s `CC-2-IND` omitted on `CC-672.26-a`/`b`; `CC-2-IND` on `CC-672.25-1`; `CC-672.1-COURT` on `CC-672.24-3-APPLICATION`/`TAXATION`).
  - **3 completely unrecorded bilingual divergences** (`CC-672.33-1.1` `"necessary"` vs `"servirait"`; `CC-672.3` `"before the issue is tried"` vs `"avant qu’un verdict ne soit rendu"`; `CC-672.33-5` `"may determine"` vs `"détermine"` and `"follow ... practices"` vs `"ordonner ... dispositions"`) plus incomplete bilingual summaries on `CC-672.24-3-*`, `CC-672.33-4-a`, `CC-672.33-4-b`, and `CC-672.33-6`.
  - **Condition/modality/actor defects** including Pattern 67 on `CC-672.33-5`, missing judicial satisfaction test on `CC-672.29` (`statement`) and `CC-672.33-2` (`statement`/`conditions`), passive-voice `"the jury"` actor on `CC-672.26-a`/`b`, `"the parties"` actor on `CC-672.32-1`, `"the court"` actor on `CC-672.22`, and omitted extent/termination/admissibility conditions across `CC-672.22`, `CC-672.23-1`, `CC-672.24-2`, `CC-672.33-1`, and `CC-672.33-4-a`/`b`.
- **Earlier runs' not-checked items covered here:** Full definition source texts from `cc-mental-disorder-definitions` (`s. 672.1`), `cc-foundations-general` (`s. 2`), and `pilot-cc` (`CC-2-IND` in `results/f6-rules.json`), plus systematic *R. v. Daoust* bilingual verification across all 27 rules.

## Not Checked

- `case law` (e.g., *R. v. Taylor*, *R. v. Whittle*, *R. v. Demers* on fitness criteria, prima facie inquiry standards, and constitutional limits)
- `guidance divergence`
- `provisions outside the closure` (unencoded `s. 2` definitions `"unfit to stand trial"`, `"prosecutor"`, `"counsel"`, and referenced Parts XVIII/XIX, provincial legal aid, and provincial jury-size statutes)
- `versions after the pinned date` (post-`2026-07-18` amendments)

## Bottom Line

**Not clean (`16 wrong`, `11 missing`, `16 contestable` across 18 of 27 rules; `9/27` rules `ok` on all 8 fields; `6` bilingual escalations).** Mechanical Layers 0–2 pass cleanly, and 9 rules are accurate across all fields, but a separate fix PR is warranted for the omitted definition links (`CC-672.1-COURT`, `CC-2-IND`), passive/misattributed actors (`CC-672.22`, `CC-672.26-a`, `CC-672.26-b`, `CC-672.32-1`), Pattern 67 condition scoping on `CC-672.33-5`, omitted judicial satisfaction / extent / timing / admissibility conditions (`CC-672.22`, `CC-672.23-1`, `CC-672.24-2`, `CC-672.29`, `CC-672.33-1`, `CC-672.33-2`, `CC-672.33-4-a`/`b`), and the unrecorded bilingual divergences (`CC-672.3`, `CC-672.33-1.1`, `CC-672.33-4-a`/`b`, `CC-672.33-5`, `CC-672.33-6`).
