# Verification Run — `cc-mental-disorder-high-risk-dual-status` (Google Gemini, Blind Bilingual Cross-Family Judge, 2026-12-19)

- **Block:** `cc-mental-disorder-high-risk-dual-status` (High-risk accused and dual status offenders, *Criminal Code*, R.S.C. 1985, c. C-46, Part XX.1, ss. 672.64–672.71, including omitted-section placeholder ss. 672.65 and 672.66)
- **Claim issue:** `#1447` (split approved by Steward on claim issue `#1404`)
- **Statement hash:** `stmt-58b8fa72` (block brief / computed child hash; `docs/rules-blocks.json` also records retained split claim `#1404` hash `stmt-1ef89170` filed in issue `#1447`)
- **Layer:** `cross-family-judge` (per `docs/lawyer-agent.md` and `docs/judge-prompt.md`: `docs/rules-blocks.json` on `main` explicitly records the drafter's model family in `verifications[0].who` as `"Separate blind Steward reviewer, OpenAI Codex GPT-6 family, same family as drafter"`, and this independent blind bilingual run uses `Google Gemini`, a different model family)
- **Model:** Google Gemini (`Gemini Hydrogen (High)` runner across all 24 rules; isolated `Orchestrator (Neon)` bilingual statutory advisor pass seeing only draft data, EN/FR statutory text, definitions closure, `docs/rule-shape.md`, `docs/lawyer-agent.md`, and `docs/error-patterns.md`)
- **Date:** 2026-12-19
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `eng/acts/C-46.xml` (`sha256` `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`, `lims:pit-date` `2026-07-18`, `lims:current-date` `2026-07-21`); `fra/lois/C-46.xml` (`sha256` `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`, `lims:pit-date` `2026-07-18`, `lims:current-date` `2026-07-21`); export `results/cc-mental-disorder-high-risk-dual-status-rules.json` (`sha256` `bba97eac386ab6dd760d029c5294f309e127534b57e9269a21018f37d9e21723`); applicable release window `[2026-07-18, 2026-07-22)` with verified section commencement dates (`672.64` from `2014-07-11` under S.C. 2014, c. 6, s. 12 & s. 33(1) with no transitional offence-date carve-out; `672.65 and 672.66` omitted-section placeholder from `2014-07-11`; `672.67` from `2006-01-02` under S.C. 2005, c. 22, s. 25; `672.68` from `2005-04-04` under S.C. 2005, c. 10, s. 34; `672.69` from `2006-01-02` under S.C. 2005, c. 22, s. 42(F); `672.7` and `672.71` from `2003-01-01` under S.C. 1991, c. 43, s. 4 and 1995, c. 22, s. 10; plus `RelatedProvs` 1991, c. 43, s. 10(1) continuity for pre-1992 Lieutenant Governor warrants).
- **Raw verdicts:** [`verifications/cc-mental-disorder-high-risk-dual-status/google-gemini-4-hydrogen-2026-12-19.json`](google-gemini-4-hydrogen-2026-12-19.json)
- **No rules were modified by this run.**

## Aggregate Counts

- **Rules judged:** 24 of 24 (13 all-`ok` on all 8 fields; 7 rules carry `wrong` or `missing` defects; 4 additional rules carry `contestable` points only)
- **Fields judged:** 192 (`ok`: 171, `wrong`: 11, `missing`: 4, `contestable`: 6)
- **Anchor verification:** 0 failures (all 21 `wrong`, `missing`, and `contestable` verdicts mechanically verified as normalized substrings of official `C-46.xml` EN or FR text)
- **Bilingual pass (*R. v. Daoust*):** 10 `agree`, 5 `diverge-shared-meaning`, 9 `diverge-escalate` (all 24 of 24 rules checked bilingually)
- **Scope completeness check:** All 6 live sections (`672.64`, `672.67`, `672.68`, `672.69`, `672.7`, `672.71`) are encoded across 24 rules with 9 unencoded external override edges (`targetEncoded = false`) and 3 numeric anchors (`18` years; `30` and `60` days); grouped `672.65 and 672.66` / `672.65 et 672.66` is verified in EN/FR XML as `[No sections 672.65 and 672.66]` / `[Pas d’articles 672.65 et 672.66]`, supplying no operative rule.
- **Definition closure:** 94 encoded `defLinks` across 13 imported/local definitions (1 local `CC-672.68-1`; 9 from `cc-mental-disorder-definitions`; 2 from `cc-appeals-supreme-court`; 1 from `cc-mental-disorder-disposition-reviews`), plus 3 omitted closure definitions present verbatim in provisions (`CC-672.1-PARTY`, `CC-672.1-ASSESSMENT`, `CC-2-PERSON`), 3 surplus/contestable `defLinks` items (`CC-672.1-COURT` on `CC-672.64-4`/`CC-672.64-5`; `CC-672.1-PLACEMENT` on `CC-672.68-2` [marginal note only] and `CC-672.69-4`; `CC-672.1-DUAL-STATUS` on `CC-672.68-3`/`CC-672.68-5`), and 3 unimported Criminal Code s. 2 gaps (`offender`, `prison`, `writing`).

| Field | `ok` | `wrong` | `missing` | `contestable` |
| --- | ---: | ---: | ---: | ---: |
| `kind` | 21 | 1 | 0 | 2 |
| `actor` | 23 | 1 | 0 | 0 |
| `statement` | 19 | 5 | 0 | 0 |
| `conditions` | 19 | 1 | 1 | 3 |
| `amounts` | 24 | 0 | 0 | 0 |
| `formula` | 24 | 0 | 0 | 0 |
| `overrides` | 23 | 0 | 1 | 0 |
| `defLinks` | 18 | 3 | 2 | 1 |

## Mechanical Layers Run

- `python3 tools/rules_cc-mental-disorder-high-risk-dual-status.py`: `C-46 cc-mental-disorder-high-risk-dual-status: 24 rules {'applicationGate': 5, 'definition': 5, 'duty': 10, 'permission': 1, 'power': 2, 'prohibition': 1}; 9 edges with 0 internal; 94 definition links; 36 prose conditions; 6 combination theorems, 11 Lean golden checks` — `all bilingual thresholds, quote, override-words and section checks pass`
- `python3 tools/check_golden.py --committed-only`: `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `python3 tools/check_counts.py`: `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `python3 tools/accounting.py --rules results/cc-mental-disorder-high-risk-dual-status-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: `24 rules, 2 unaccounted items` (`CC-672.64-3-DETENTION [overrides/T1]` trigger `'subject to'` in `"must not be subject to any condition"`; `CC-672.69-3 [overrides/T1]` trigger `'subject to'` in `"who is subject to it"` — both confirmed false positives documented in `docs/rules-blocks.json`).
- `python3 tools/comparators.py --rules results/cc-mental-disorder-high-risk-dual-status-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml`: `comparator accounting: 0 formula rules, 0 unaccounted items`
- `"$LEANLAWBAR_LAKE_SHIM" env lean CaLaw/Rules/CcMentalDisorderHighRiskDualStatus.lean`: exited 0 cleanly; `grep` for `sorry` and `native_decide` in `CaLaw/` and `Rules/` found 0 matches.
- Full `lake build CaLaw`: exited 0 cleanly.

## Defects by Field and Class (`wrong` / `missing` — 15 fields across 7 rules)

1. **`CC-672.64-3-ABSENCE` (`672.64(3)`) — `statement` `wrong` (Patterns 24, 76, 89):** `"a structured plan addresses any absence-related risk"` drops `"has been prepared"` (`"a été établi"`) and `"will not present"`, and `statement` silently encodes EN `(a)` `"necessary for the accused’s treatment"` without recording FR `"pour les besoins de son traitement"` (or FR `"à cette fin"`).
2. **`CC-672.64-3-ABSENCE` (`672.64(3)`) — `conditions` `missing` (Patterns 28, 32, 45):** `conditions` holds only `"The court sets conditions on detention of the accused under subsection (3)."`, omitting the chapeau high-risk finding trigger and the cumulative `(a)` and `(b)` `"unless"` prerequisites written in `672.64(3)`'s own text.
3. **`CC-672.64-4` (`672.64(4)`) — `defLinks` `wrong` (Pattern 19):** Carries surplus `CC-672.1-COURT`; neither `"court"` nor `"tribunal"` appears in `672.64(4)` EN or FR.
4. **`CC-672.64-5` (`672.64(5)`) — `defLinks` `wrong` (Pattern 19):** Carries surplus `CC-672.1-COURT`; neither `"court"` nor `"tribunal"` appears in `672.64(5)` EN or FR.
5. **`CC-672.68-2` (`672.68(2)`) — `defLinks` `missing` (Pattern 17, plus Pattern 10 note):** Omits already-imported `CC-2-PERSON` for EN `"well-being of other persons"` (inconsistent with `CC-672.64-1-a`, `CC-672.64-1-b`, and `CC-672.64-3-ABSENCE`); also notes `CC-672.1-PLACEMENT` appears only in the marginal note.
6. **`CC-672.68-3` (`672.68(3)`) — `statement` `wrong` (Patterns 38, 76, 89):** Compresses `(b)` to `"treatment needs and the availability of suitable resources"` (dropping `"of the offender"`, `"treatment"`, `"to address those needs"`, and omitting FR `"des installations et des personnes affectées au traitement"`), drops `"to the proceedings"` in `(d)`, and converts subjective `(e)` (`"factors that the Review Board considers relevant"` / `"qu’elle juge pertinents"`) into objective `"any other relevant factor"`.
7. **`CC-672.68-3` (`672.68(3)`) — `defLinks` `missing` (Pattern 17):** Omits three imported closure definitions present verbatim in `672.68(3)`: `CC-672.1-PARTY` (`"any other party to the proceedings"` / `"toute autre partie"`), `CC-672.1-ASSESSMENT` (`"assessment report"` / `"rapports d’évaluation"`), and `CC-2-PERSON` (`"dangerous persons"` / `"personnes dangereuses"`), while carrying anaphoric `CC-672.1-DUAL-STATUS` for bare `"the offender"`.
8. **`CC-672.68-5` (`672.68(5)`) — `statement` `wrong` & `conditions` `wrong` (Patterns 24, 74):** Both encode only the EN actual-detention trigger (`"Where the offender is detained in a prison pursuant to the placement decision"`) and silently omit the distinct FR decision-making trigger (`"Lorsque la commission d’examen rend une décision de placement portant que le contrevenant soit détenu dans une prison"`).
9. **`CC-672.69-4` (`672.69(4)`) — `kind` `wrong`, `actor` `wrong`, `statement` `wrong` (`docs/rule-shape.md`):** `"The Minister shall be a party..."` / `"Le ministre est partie..."` (FR marginal note `"Statut de partie accordé au ministre"`) confers statutory party status by operation of law (`kind: "definition"`, `actor: "the Act"`), not a behavioural `duty` (`"The Minister must be a party..."`) borne by `"the Minister"`.
10. **`CC-672.69-4` (`672.69(4)`) — `defLinks` `wrong` (Patterns 17 & 19):** Omits `CC-672.1-PARTY` (`"a party"` / `"partie"`) and carries surplus `CC-672.1-PLACEMENT` (`"the placement"` / `"le placement"`, rather than `"placement decision"` / `"ordonnance de placement"`).
11. **`CC-672.71-2` (`672.71(2)`) — `statement` `wrong` (Pattern 89):** Writes `"convicted of the offence"` (definite `"the"` instead of `"in respect of an offence"` / `"à l’égard d’une infraction"`) and compresses `"on the conditions set out in a probation order made under section 730"` to `"on probation conditions under section 730"`.
12. **`CC-672.71-2` (`672.71(2)`) — `overrides` `missing` (Patterns 18, 54):** Carries only `notwithstanding` targeting `"732.2(1)"` and omits an `exception` edge targeting `"any probation order made in respect of the offence"` for `"takes precedence over any probation order"` (unlike sibling rules `CC-672.67-1` and `CC-672.67-2`).

## Contestable Points & Escalations (6 contestable fields; 11 Layer 6 escalations)

- **Contestable fields (6):**
  1. `CC-672.64-1-a.kind` & `CC-672.64-1-b.kind`: Internal disjunctive ground paragraphs inside `672.64(1)` encoded as `applicationGate` with `overrides: []` (Part XX.1 split-paragraph convention vs `docs/rule-shape.md` / Patterns 13, 36, 101).
  2. `CC-672.68-2.conditions`: Condition 3 encodes EN reasonable notice across both Ministerial-application and own-motion routes with an opaque pointer, without stating FR's own-motion em-dash attachment and `"s’il y a lieu"` inline.
  3. `CC-672.68-4.conditions`: Condition 1 embeds EN `"gives notice to, the Minister"` with an opaque pointer instead of stating FR `"après avoir envoyé le préavis"` inline (Pattern 74).
  4. `CC-672.68-5.defLinks`: Carries anaphoric `CC-672.1-DUAL-STATUS` for `"the offender"` / `"le contrevenant"` when `CC-672.1-PLACEMENT` already carries dual-status scope (Pattern 19).
  5. `CC-672.71-2.conditions`: Condition 2 (`"The exact instrument gaining priority is subject to the stated bilingual reservation."`) is meta-commentary on the consequence rather than stating the existence of a custodial disposition (EN) or placement decision (FR) (Patterns 31, 95).
- **Bilingual *R. v. Daoust* escalations (in addition to the `kind` escalations above):** `CC-672.64-2` (para. `(b)` repetitive behaviour vs similar acts), `CC-672.64-3-ABSENCE` (`(a)` `"necessary"` vs `"pour les besoins"` and `(b)` `"undue"` vs `"inacceptable"`), `CC-672.68-2` (notice scope), `CC-672.68-3` (`(c)` `"or"`/suitability vs `"et"`/response and `(b)` resources vs facilities/personnel), `CC-672.68-4` (`giving` vs `sending` notice), `CC-672.68-5` (actual prison detention vs decision rendering), `CC-672.7-2` (`may be in Form 50` vs `selon le formulaire 50`), `CC-672.71-1-CONFINEMENT` (`for all purposes` vs omitted), `CC-672.71-2` (`custodial disposition` vs `ordonnance de placement`).

## Gap Calls (4 block-level gaps)

1. `Criminal Code` s. 2 `"offender"` (encoded in `cc-jury-prior-convictions-jurisdiction`, outside `dependsOn`) — limits `672.67`–`672.69` rules using bare `"offender"`.
2. `Criminal Code` s. 2 `"prison"` (unencoded) — limits `CC-672.68-2`, `CC-672.68-5`, `CC-672.71-1-CONFINEMENT`.
3. `Criminal Code` s. 2 `"writing"` (unencoded) — limits `CC-672.68-3`, `CC-672.7-1`.
4. External `Criminal Code` provisions (`ss. 672.54, 672.72–672.78, 730, 732.2(1)`, `Form 50`) and `Interpretation Act` s. 32.

## Against Prior Runs

- **Prior run:** `verifications/cc-mental-disorder-high-risk-dual-status/steward-second-reading-final.md` (`Separate blind Steward reviewer, OpenAI Codex GPT-6 family, same family as drafter`, `2026-12-16`) passed `168 / 168` fields across all `24` records (after 5 initial findings `R1`–`R5` across 14 fields in `steward-second-reading-initial.md` were addressed in `steward-second-reading-response.md`).
- **Disagreements (21 field verdicts across 11 rules — prior final `Pass` vs this run's `wrong`/`missing`/`contestable`):**
  - `CC-672.64-1-a.kind`: prior `Pass` vs our `contestable` (internal disjunctive limb vs standalone `applicationGate`).
  - `CC-672.64-1-b.kind`: prior `Pass` vs our `contestable` (same).
  - `CC-672.64-3-ABSENCE.statement`: prior `Pass` vs our `wrong` (drops `"has been prepared"` / `"will not present"` and omits FR `(a)` `"pour les besoins de son traitement"`).
  - `CC-672.64-3-ABSENCE.conditions`: prior `Pass` vs our `missing` (omits chapeau finding trigger and cumulative `(a)`/`(b)` `"unless"` prerequisites from `conditions`).
  - `CC-672.64-4.defLinks`: prior `Pass` vs our `wrong` (Pattern 19 surplus `CC-672.1-COURT`).
  - `CC-672.64-5.defLinks`: prior `Pass` vs our `wrong` (Pattern 19 surplus `CC-672.1-COURT`).
  - `CC-672.68-2.conditions`: prior `Pass` vs our `contestable` (EN notice rule only with opaque pointer to FR own-motion em-dash scope).
  - `CC-672.68-2.defLinks`: prior `Pass` vs our `missing` (omits `CC-2-PERSON` for `"other persons"`, plus marginal-note-only `CC-672.1-PLACEMENT`).
  - `CC-672.68-3.statement`: prior `Pass` vs our `wrong` (`(b)` drops `"of the offender"`, `"treatment"`, `"to address those needs"` and FR `"installations et des personnes affectées au traitement"`; `(d)` drops `"to the proceedings"`; `(e)` turns subjective `"considers relevant"` into objective `"relevant"`).
  - `CC-672.68-3.defLinks`: prior `Pass` vs our `missing` — **direct substantive disagreement on Steward's `R4`**: Steward's initial reading directed removing `CC-672.1-PARTY` because `672.1(1)` references dispositions rather than placement, and Steward missed `CC-672.1-ASSESSMENT` and `CC-2-PERSON`; this run flags `CC-672.1-PARTY`, `CC-672.1-ASSESSMENT`, and `CC-2-PERSON` as `missing` (while noting the `672.1(1)` scope interaction as a gap/context check).
  - `CC-672.68-4.conditions`: prior `Pass` vs our `contestable` (Pattern 74 EN `"gives notice to, the Minister"` only with opaque pointer).
  - `CC-672.68-5.statement`: prior `Pass` vs our `wrong` (Pattern 74 silently omits FR decision-rendering trigger).
  - `CC-672.68-5.conditions`: prior `Pass` vs our `wrong` (Pattern 74 omits FR decision-rendering trigger).
  - `CC-672.68-5.defLinks`: prior `Pass` vs our `contestable` (anaphoric `CC-672.1-DUAL-STATUS` for bare `"the offender"`).
  - `CC-672.69-4.kind`: prior `Pass` vs our `wrong` (statutory party status `definition` misclassified as `duty`).
  - `CC-672.69-4.actor`: prior `Pass` vs our `wrong` (`"the Minister"` instead of `"the Act"`).
  - `CC-672.69-4.statement`: prior `Pass` vs our `wrong` (`"must be a party"` converts constitutive status into obligation).
  - `CC-672.69-4.defLinks`: prior `Pass` vs our `wrong` (direct disagreement on Steward's `R4`: omits `CC-672.1-PARTY` and includes surplus `CC-672.1-PLACEMENT`).
  - `CC-672.71-2.statement`: prior `Pass` vs our `wrong` (`"convicted of the offence"` definite article error and drops `"a probation order made under section 730"`).
  - `CC-672.71-2.conditions`: prior `Pass` vs our `contestable` (`conditions[1]` states consequence reservation commentary rather than instrument-existence precondition).
  - `CC-672.71-2.overrides`: prior `Pass` vs our `missing` (omits `exception` edge for `"takes precedence over any probation order"`).
- **Earlier run's not-checked items covered:** Prior Steward run was same-family (`OpenAI Codex GPT-6`) and noted external Part XX.1/bilingual limits; this run supplies the independent blind cross-family bilingual check (`Google Gemini`) and verifies `S.C. 2014, c. 6` commencement/transitional silence directly in `annual-statutes-lois-annuelles`.

## Not Checked

- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date

## Bottom Line

All Layer 0–2 mechanical checks (`rules_cc-mental-disorder-high-risk-dual-status.py`, `check_golden.py --committed-only`, `check_counts.py`, `comparators.py`, `lake env lean`, `lake build CaLaw`, and `sorry`/`native_decide` scans, with both `accounting.py` T1 hits confirmed false positives) pass cleanly. Substantively across Layers 3–4, 13 of 24 rules (and 171 of 192 fields) pass cleanly, while 11 rules exhibit 11 `wrong`, 4 `missing`, and 6 `contestable` findings (notably `CC-672.69-4`'s `duty`/`definition` misclassification, `CC-672.68-5`'s unrecorded FR decision-time trigger, `CC-672.64-3-ABSENCE`'s missing `conditions` and omitted FR `(a)` wording, `CC-672.68-3`'s statement compressions and omitted `CC-672.1-PARTY`/`CC-672.1-ASSESSMENT`/`CC-2-PERSON` links, `CC-672.71-2`'s missing probation-precedence `exception` edge, and `CC-672.64-4`/`5`'s surplus `CC-672.1-COURT` links), plus 11 Layer 6 escalations.
