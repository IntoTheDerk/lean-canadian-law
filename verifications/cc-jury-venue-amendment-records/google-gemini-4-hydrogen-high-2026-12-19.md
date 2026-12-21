# Cross-family verification · `cc-jury-venue-amendment-records`

- **Block:** `cc-jury-venue-amendment-records` (*Jury trial venue, amendment and records*)
- **Act:** Criminal Code (`R.S.C., 1985, c. C-46`), Part XX (`ss. 599–605`, including `599(2)`, `602`, and `604` repeal markers)
- **Claim issue / Statement hash:** `#1531` (ref `#1510`, `#975`) / `stmt-42b5e09e`
- **Layer:** `cross-family-judge` (Layer 4; drafter and prior second reader are recorded on `main` in `docs/rules-blocks.json` as OpenAI Codex GPT-6 via `verifications[0].who`: `"Separate blind Steward OpenAI Codex GPT-6 reviewer, same model family as drafter"`)
- **Judge of record:** Independent cross-family lawyer agent, Google Gemini (`Gemini Hydrogen (High)` runner; `Orchestrator (Neon)` isolated statutory advisor), blind to the drafter's and prior second reader's reasoning until raw verdicts were sealed
- **Date:** `2026-12-19`
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `eng/acts/C-46.xml` (SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`) and `fra/lois/C-46.xml` (SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`), `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`. Checked `2026-12-19`. Applicable interval: `[2019-09-19, open)` for current `s. 599(1)(a)` (`S.C. 2019, c. 25, s. 267`, coming into force on the 90th day after royal assent under `s. 406`) and `[2018-12-13, open)` for `s. 601(9)` (`S.C. 2018, c. 29, s. 65`); earlier pinned commencement dates (`2003-01-01`) verified per section.
- **Raw verdict artifact:** `verifications/cc-jury-venue-amendment-records/google-gemini-4-hydrogen-high-2026-12-19.json`

## Scope and Applicability Preflight

- **Rules judged:** `47 / 47` (`CC-599-1` through `CC-605-2-SUMMARY` in `results/cc-jury-venue-amendment-records-rules.json`)
- **Fields judged:** `376 / 376` (`47 × 8`: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`)
- **Languages:** Bilingual English and French official XML (`eng/acts/C-46.xml`, `fra/lois/C-46.xml`) for all 47 rules (`"French version"` from the 5-item menu was checked in full)
- **Repeal & transition check:** `599(2)` (`[Repealed, R.S., 1985, c. 1 (4th Supp.), s. 16]`), `602` (`[Repealed, R.S., 1985, c. 27 (1st Supp.), s. 124]`), and `604` (`[Repealed, 1997, c. 18, s. 69]`) are verified as repealed placeholders supplying no operative rule. Amending statutes `S.C. 2019, c. 25` (`s. 267`, `s. 406`) and `S.C. 2018, c. 29` (`s. 65`) were checked in `src-data/laws-lois-xml/annual-statutes-lois-annuelles/` with no unencoded commencement/transitional limits affecting ss. 599–605.
- **Design Plan v2 status:** Claim `#1531` opened `2026-12-17` (post-Dec 10, 2026); its `80` prose conditions are explicitly marked as Design Plan v2 debt in `docs/rules-blocks.json`.

## Mechanical Layers (Layers 0–2)

| Check | Outcome | Details |
| --- | --- | --- |
| Block checker (`python3 tools/rules_cc-jury-venue-amendment-records.py check`) | Pass (exit 0) | `47` rules (`applicationGate`: 15, `definition`: 1, `duty`: 14, `permission`: 2, `power`: 9, `prohibition`: 2, `saving`: 4); `10` edges (`0` internal); `64` `defLinks`; `80` prose conditions; `5` combination and `11` Lean golden checks; all bilingual designation, commencement, repeal, quote, override-words and section checks pass |
| `python3 tools/check_golden.py --committed-only` | Pass (exit 0) | `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)` |
| `python3 tools/check_counts.py` | Pass (exit 0) | `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV` |
| `python3 tools/test_law_history.py` | Pass (exit 0) | `Ran 4 tests in 0.001s — OK` |
| `python3 tools/accounting.py` (EN) | 12 D1 flags (exit 1; 11 FPs + 1 contestable) | `12 [defLinks/D1]` flags for `CC-601-10` (`"court"`, scoped `"In this section"` to s. 601 only): `11` outside s. 601 (`ss. 599, 603, 605`) are known false positives documented in `docs/rules-blocks.json`; `1` inside s. 601 (`CC-601-4.1` chapeau) is recorded as `contestable` in `defLinks` |
| `python3 tools/accounting.py` (FR) | 3 adjudicated FPs (exit 1) | `CC-600`, `CC-600-APPOINTMENT`, `CC-603-POSTPONEMENT [quote/T0]` — raw English quotes checked against French XML, documented in `docs/rules-blocks.json` |
| `python3 tools/comparators.py` (EN + FR) | Pass (exit 0) | `comparator accounting: 0 formula rules, 0 unaccounted items` (prose-only block) |
| `lake env lean CaLaw/Rules/CcJuryVenueAmendmentRecords.lean` | Pass (exit 0) | Clean exit 0 |
| `grep -rn "sorry\|native_decide" CaLaw/ Rules/` | Pass | Clean (no matches) |

## Findings Summary (Layers 3–7)

- **Overall:** `14 / 47` rules `ok` on all 8 fields; `33` rules with one or more non-`ok` fields.
- **Field totals (`376` fields):** `318 ok`, `17 wrong`, `12 missing`, `29 contestable`, `0` anchor failures.
- **By field and class:**
  - `kind`: `3 wrong` — `CC-600` (statutory authority/warrant `power` misclassified as `applicationGate`), `CC-601-6` (`"is a question of law"` legal classification misclassified as `applicationGate` instead of `definition`), `CC-605-2` (`"Every one who fails to comply ... is guilty of contempt of court"` misclassified as `applicationGate` instead of `prohibition` / `penalty`) [Pattern 13].
  - `actor`: `4 wrong` (`CC-601-6` and `CC-601-10` violate `"Definition rules carry 'the Act'"` in `docs/rule-shape.md`; `CC-601-11` Act-level gate uses `"the authority applying the procedural rule"` instead of `"the Act"`; `CC-605-2` names `"the authority applying the procedural rule"` instead of `"Every one"` / `"Quiconque"` per Pattern 46), `8 contestable` (`CC-599-4-PROCEEDINGS`, `CC-601-4.1`, `CC-601-4.1-a`, `CC-601-4.1-b`, `CC-601-7`, `CC-601-7-CONTINUATION`, `CC-601-8`, `CC-601-8-IMMATERIAL` use generic `"authority ..."` placeholders for `saving` or passive-voice duties).
  - `statement`: `3 wrong` (`CC-599-3` converts subjective `"conditions that he thinks proper"` / `"qui lui paraissent appropriées"` to objective `"appropriate conditions"`; `CC-601-9` injects unanchored out-of-scope commentary `"Section 581(4) has its own list and indictment duty."` per Pattern 95; `CC-605-2` converts personal guilt `"Every one ... is guilty of contempt of court"` into impersonal `"Failure to comply ... constitutes contempt of court"` and omits punishment-measure Marked Gap), `8 contestable` (`CC-599-1-a`, `CC-601-1`, `CC-601-5-COSTS`, `CC-605-1` editorial directives/mischaracterized FR or ambiguity; `CC-601-1-CURE`, `CC-601-5` unresolved bilingual divergences; `CC-601-4.1-a` `"time of the alleged offence"`; `CC-603-POSTPONEMENT` imperative voice + editorial note).
  - `conditions`: `1 wrong` (`CC-601-5-COSTS` wrongly inherits `CAN_ADJOURN` contradicting FR's semicolon-separated independent clause `"; il peut aussi rendre l’ordonnance..."` and omits `"as it considers desirable"`), `4 missing` (`CC-599-3` subjective standard; `CC-601-1` pre-plea / post-plea-by-leave timing misplaced in `overrides`; `CC-601-11` empty `conditions: []` omitting `"with such modifications as the circumstances require"` per Pattern 31; `CC-605-1` safeguarding/preservation term-setting extent limit misplaced in `overrides`), `5 contestable` (`CC-600` drops `"removal"` and `"reception"`; `CC-601-2` compresses `(a)`/`(b)` into `"qualifying variance"`; `CC-601-3-b-ii` `"required exception"`; `CC-601-5` unflagged EN `"may be removed"` vs FR `"ferait disparaître"`; `CC-603-POSTPONEMENT` `"unconnected to"`).
  - `amounts`: `0` defects (`47 ok`; `CC-605-1` carries exact literal `3` days).
  - `formula`: `0` defects (`47 ok`, all `null`).
  - `overrides`: `6 wrong` (`CC-601-1` and `CC-603-POSTPONEMENT` prose self-loops on internal carve-outs; `CC-601-4.1` and `CC-601-8-IMMATERIAL` circular saving targets + missing saving notes; `CC-601-9` prose target with `targetEncoded: false` omitting encoded `"601(1)"`, `"601(2)"`, `"601(3)"`; `CC-605-1` lexical false positive on `"subject to such terms..."`), `1 missing` (`CC-601-11` `applicationGate` with `overrides: []` per Pattern 36/101), `5 contestable` (`CC-601-2`, `CC-601-3` `"Subject to this section"` prose targets with `targetEncoded: false` and empty notes; `CC-601-2-b-ii` counterfactual baseline as `deeming`; `CC-601-4.1-a`, `CC-601-4.1-b` `saving` rules with `overrides: []`).
  - `defLinks`: `7 missing` (Pattern 17: `CC-601-3-b`, `CC-601-4-a` through `CC-601-4-e`, and `CC-601-5-COSTS` omit `CC-2-IND`), `3 contestable` (`CC-599-1-a`, `CC-599-1-b` omit `CC-2-IND` while inheriting `CC-2-PROSECUTOR`; `CC-601-4.1` omits `CC-601-10` flagged by Layer 1 accounting).

## Bilingual Pass (*R. v. Daoust*) & Layer 6 Escalations

- **Agree:** `22` rules.
- **Diverge — shared meaning resolved (`22` rules):** `CC-599-1`, `CC-599-1-a` (Interpretation Act s. 33(2) generic plural `"des victimes et des témoins"`), `CC-599-3`, `CC-599-4-PROCEEDINGS` (EN `"shall be held"` / FR `"sont intentées"`), `CC-599-5` (EN `"shall serve"` / FR `"en fait signifier"`), `CC-600`, `CC-601-2`, `CC-601-3` (FR `"Sous réserve des autres dispositions du présent article"` clarifies `"Subject to this section"`), `CC-601-4-a`..`e` (5 rules; EN explicit indictment object, `(a)` `"matters"`/`"faits"`), `CC-601-4.1`, `CC-601-4.1-a`, `CC-601-4.1-b` (3 rules; `"présumée"`/`"présumé"` = `"alleged"`, `"importe peu"` = immaterial), `CC-601-5-COSTS` (FR semicolon resolves clause independence), `CC-601-8-IMMATERIAL`, `CC-601-9` (FR `"l’un des articles 50, 51 ou 53"` confirms disjunction), `CC-601-10`, `CC-603-b` (`"reasonable fee"` / `"taxe raisonnable"`), `CC-605-1` (EN `"necessary or desirable"` harmonizes with narrower FR `"estimées utiles"`; FR confirms `"judge"` governs both court tiers).
- **Diverge — escalated for Layer 6 adjudication (`3` rules):**
  1. **`CC-601-1` (`601(1)`, first sentence):** EN `"for a defect apparent on its face"` (any facial defect, form or substance) vs. FR `"pour un vice de forme apparent à sa face même"` (facial defect of form only, contrasting with `601(3)(b)(iii)` `"défectueux en substance"`).
  2. **`CC-601-1-CURE` (`601(1)`, second sentence):** EN `"to cure the defect"` vs. FR `"afin de remédier au vice indiqué"` (derivatively referencing sentence 1's `"vice de forme"`).
  3. **`CC-601-5` (`601(5)`, adjournment limb):** EN `"if it is of the opinion that the misleading or prejudice may be removed by an adjournment"` (possibility: `may`) vs. FR `"s’il estime qu’un ajournement ferait disparaître cette impression erronée ou ce préjudice"` (conditional certainty: `would remove`, unflagged in the encoding).

## Gap Calls

- **Unencoded C-46 s. 2 definitions absent from `dependsOn` blocks (8 operative terms + 1 narrowed term):** `territorial division` (`ss. 599(1), (1)(b), (3) FR, 600`), `clerk of the court` (`ss. 599(4), (5)`, encoded outside `dependsOn` in `cc-jury-qualifications-empanelling` as `CC-2-CLERK`), `writing` (`ss. 599(4), (5)`), `prison` (`s. 600`), `count` (`s. 601`, encoded outside `dependsOn` in `cc-jury-qualifications-empanelling` as `CC-2-COUNT`), `justice` (`s. 601(10)`, encoded outside `dependsOn` in `cc-jury-prior-convictions-jurisdiction` as `CC-2-JUSTICE`), `superior court of criminal jurisdiction` (`s. 605(1)`), `court of criminal jurisdiction` (`s. 605(1)`), and `Act` (`s. 601(3)(a)` `"Act of Parliament"`). *(Note: `s. 2` `"day"` is a daytime-hours definition and does not apply to calendar-day periods in `601(5)` and `605(1)`.)*
- **External provisions & tariffs outside the closure:** `s. 587` (`601(2)`, `601(2)(b)(ii)` particulars), `ss. 46, 50, 51, 53` and `s. 581(4)` (`601(9)`), provincial Attorney General fee tariff (`603(b)`), and contempt sentencing / non-summary contempt procedure (`605(2)`, `s. 9` / common law).

## Comparison Against Prior Runs

- **Prior run:** `verifications/cc-jury-venue-amendment-records/steward-second-reading-final.md` (OpenAI Codex GPT-6, same model family as drafter) recorded `47 / 47` rules and `329 / 329` ordinary fields passing (`pass` across all columns: `Kind`, `Actor`, `Statement`, `Conditions`, `Edges`, `Links`, `Quote`, and `Amount` on `CC-605-1`).
- **Disagreements (`58` fields across `33` rules where this run differs from Steward's `pass`):**
  - `CC-599-1-a` (`statement`: `contestable`, `defLinks`: `contestable` vs. `pass`)
  - `CC-599-1-b` (`defLinks`: `contestable` vs. `pass`)
  - `CC-599-3` (`statement`: `wrong`, `conditions`: `missing` vs. `pass`)
  - `CC-599-4-PROCEEDINGS` (`actor`: `contestable` vs. `pass`)
  - `CC-600` (`kind`: `wrong`, `conditions`: `contestable` vs. `pass`)
  - `CC-601-1` (`statement`: `contestable`, `conditions`: `missing`, `overrides`: `wrong` vs. `pass`)
  - `CC-601-1-CURE` (`statement`: `contestable` vs. `pass`)
  - `CC-601-2` (`conditions`: `contestable`, `overrides`: `contestable` vs. `pass`)
  - `CC-601-2-b-ii` (`overrides`: `contestable` vs. `pass`)
  - `CC-601-3` (`overrides`: `contestable` vs. `pass`)
  - `CC-601-3-b` (`defLinks`: `missing` vs. `pass`)
  - `CC-601-3-b-ii` (`conditions`: `contestable` vs. `pass`)
  - `CC-601-4-a`, `CC-601-4-b`, `CC-601-4-c`, `CC-601-4-d`, `CC-601-4-e` (`defLinks`: `missing` on all 5 vs. `pass`)
  - `CC-601-4.1` (`actor`: `contestable`, `overrides`: `wrong`, `defLinks`: `contestable` vs. `pass`)
  - `CC-601-4.1-a` (`actor`: `contestable`, `statement`: `contestable`, `overrides`: `contestable` vs. `pass`)
  - `CC-601-4.1-b` (`actor`: `contestable`, `overrides`: `contestable` vs. `pass`)
  - `CC-601-5` (`statement`: `contestable`, `conditions`: `contestable` vs. `pass`)
  - `CC-601-5-COSTS` (`statement`: `contestable`, `conditions`: `wrong`, `defLinks`: `missing` vs. `pass`)
  - `CC-601-6` (`kind`: `wrong`, `actor`: `wrong` vs. `pass`)
  - `CC-601-7` (`actor`: `contestable` vs. `pass`)
  - `CC-601-7-CONTINUATION` (`actor`: `contestable` vs. `pass`)
  - `CC-601-8` (`actor`: `contestable` vs. `pass`)
  - `CC-601-8-IMMATERIAL` (`actor`: `contestable`, `overrides`: `wrong` vs. `pass`)
  - `CC-601-9` (`statement`: `wrong`, `overrides`: `wrong` vs. `pass`)
  - `CC-601-10` (`actor`: `wrong` vs. `pass`)
  - `CC-601-11` (`actor`: `wrong`, `conditions`: `missing`, `overrides`: `missing` vs. `pass`)
  - `CC-603-POSTPONEMENT` (`statement`: `contestable`, `conditions`: `contestable`, `overrides`: `wrong` vs. `pass`)
  - `CC-605-1` (`statement`: `contestable`, `conditions`: `missing`, `overrides`: `wrong` vs. `pass`)
  - `CC-605-2` (`kind`: `wrong`, `actor`: `wrong`, `statement`: `wrong` vs. `pass`)
- **Agreements:** Both runs confirm the 11 EN `CC-601-10` D1 false positives outside s. 601, the 3 raw FR quote-matching false positives, the `599(2)`/`602`/`604` repeal markers, the `3`-day notice literal in `CC-605-1`, and the non-applicability of typed formulas.
- **Prior not-checked items covered:** This run verified full bilingual French XML parity across all 47 rules, resolving the reservations in `CC-599-1-a` and `CC-605-1` as harmonizable under *R. v. Daoust* while escalating `CC-601-1`, `CC-601-1-CURE`, and `CC-601-5` for Layer 6 adjudication.

## Not Checked

- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

## Bottom Line

`cc-jury-venue-amendment-records` passes all Layer 0–2 mechanical and Lean kernel checks (accounting for the 11 out-of-scope EN `CC-601-10` D1 flags and 3 raw FR quote flags documented in `docs/rules-blocks.json`). Across Layers 3–7, `14 / 47` rules (`318 / 376` fields) are clean, while `17 wrong`, `12 missing`, and `29 contestable` field verdicts (with `3` Layer 6 bilingual escalations on `ss. 601(1)` and `601(5)`) are filed for drafter/adjudication follow-up in a separate PR. No rule files were modified by this verification run.
