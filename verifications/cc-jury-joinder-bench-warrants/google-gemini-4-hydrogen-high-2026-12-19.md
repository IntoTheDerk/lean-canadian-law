# Cross-family verification · `cc-jury-joinder-bench-warrants`

- **Block:** `cc-jury-joinder-bench-warrants` (*Jury joinder, severance and bench warrants*)
- **Act:** Criminal Code (`R.S.C., 1985, c. C-46`), Part XX (`ss. 588–598`, including grouped `594 to 596` / `594 à 596` repeal marker)
- **Claim issue / Statement hash:** `#1524` (ref `#1510`, `#975`) / `stmt-d32e0add`
- **Layer:** `cross-family-judge` (Layer 4; drafter and prior second reader are recorded on `main` in `docs/rules-blocks.json` as OpenAI Codex GPT-6 via `verifications[0].who`: `"Separate blind Steward OpenAI Codex GPT-6 reviewer, same model family as drafter"`)
- **Judge of record:** Independent cross-family lawyer agent, Google Gemini (`Gemini Hydrogen (High)` runner; `Orchestrator (Neon)` isolated statutory advisor), blind to the drafter's and prior second reader's reasoning until raw verdicts were sealed
- **Date:** `2026-12-19`
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `eng/acts/C-46.xml` (SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`) and `fra/lois/C-46.xml` (SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`), `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`. Checked `2026-12-19`. Applicable interval: `[2019-12-18, open)` for `s. 597(3)` (`2019, c. 25, s. 266`, with transitional `s. 357`); earlier pinned commencement dates (`2003-01-01`, `2004-06-01`, `2011-04-29`, `2011-08-15`) verified per section.
- **Raw verdict artifact:** `verifications/cc-jury-joinder-bench-warrants/google-gemini-4-hydrogen-high-2026-12-19.json`

## Scope and Applicability Preflight

- **Rules judged:** `39 / 39` (`CC-588` through `CC-598-2-REELECTION` in `results/cc-jury-joinder-bench-warrants-rules.json`)
- **Fields judged:** `312 / 312` (`39 × 8`: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`)
- **Languages:** Bilingual English and French official XML (`eng/acts/C-46.xml`, `fra/lois/C-46.xml`) for all 39 rules
- **Repeal & transition check:** `594 to 596` (`594 à 596`) is verified as a repealed placeholder (`[Repealed, R.S., 1985, c. 27 (1st Supp.), s. 120]`) and supplies no operative rule. Amending statutes `2019, c. 25` (`s. 266` and `s. 357` transitional release-order deeming), `2011, c. 16` (`s. 5`), and `2010, c. 14` (`s. 11`) were checked in `src-data/laws-lois-xml/annual-statutes-lois-annuelles/`.
- **Design Plan v2 status:** Claim `#1524` opened `2026-12-17` (post-Dec 10, 2026); its `69` prose conditions are explicitly marked as Design Plan v2 debt in `docs/rules-blocks.json`.

## Mechanical Layers (Layers 0–2)

| Check | Outcome | Details |
| --- | --- | --- |
| Block checker (`rules_cc-jury-joinder-bench-warrants.check()`) | Pass (exit 0) | 39 rules; 15 edges (1 internal); 37 `defLinks`; 69 prose conditions; 6 combination + 10 Lean golden checks; all bilingual designation, commencement, repeal, quote, override-words, and section checks pass |
| `python3 tools/check_golden.py --committed-only` | Pass (exit 0) | `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced` |
| `python3 tools/check_counts.py` | Pass (exit 0) | `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV` |
| `python3 tools/test_law_history.py` | Pass (exit 0) | `Ran 4 tests in 0.001s — OK` |
| `python3 tools/accounting.py` (EN) | 1 adjudicated FP (exit 1) | `CC-591-1-FORM-4 [overrides/T1]` on `"subject to"` — known split-rule false positive (`CC-591-1` holds `"Subject to section 589"` for joinder; Form 4 formatting duty is unconditional) |
| `python3 tools/accounting.py` (FR) | 3 adjudicated FPs (exit 1) | `CC-588`, `CC-589`, `CC-592 [quote/T0]` — raw English quotes checked against French XML, documented in `docs/rules-blocks.json` |
| `python3 tools/comparators.py` (EN + FR) | Pass (exit 0) | `comparator accounting: 0 formula rules, 0 unaccounted items` (prose-only block) |
| `lake env lean CaLaw/Rules/CcJuryJoinderBenchWarrants.lean` | Pass (exit 0) | Clean exit 0 |
| `grep -rnE '\b(sorry\|native_decide)\b' CaLaw/ Rules/` | Pass | Clean (no matches) |

## Findings Summary (Layers 3–7)

- **Overall:** `22 / 39` rules `ok` on all 8 fields; `17` rules with one or more non-`ok` fields.
- **Field totals (`312` fields):** `288 ok`, `12 wrong`, `2 missing`, `10 contestable`, `0` anchor failures.
- **By field and class:**
  - `kind`: `3 wrong` (`CC-588`, `CC-597-5`, `CC-598-2`) — standalone deeming provisions encoded as `applicationGate` instead of `definition` under `docs/rule-shape.md` (unlike genuine gate `CC-598-2-REELECTION`, Pattern 13).
  - `actor`: `3 wrong` (`CC-588`, `CC-597-5`, `CC-598-2` — should carry `"the Act"` as `definition`/deeming rules), `1 contestable` (`CC-597-4` — EN `"A judge"` vs. FR `"Le tribunal"`).
  - `statement`: `1 wrong` (`CC-597-2` — appends extra-textual `"subject to the court's applicable order and other statutory requirements"` to an unqualified statutory permission), `2 contestable` (`CC-597-3` — EN arrest precondition omitted in FR; `CC-597-4` — EN judge vs. FR court institutional split).
  - `conditions`: `1 wrong` (`CC-590-2-a` — `conditions[2]` compresses `"stated in the alternative in the enactment"` to `"as alternatives taken from the enactment"`), `2 contestable` (`CC-597-3`, `CC-597-4` — carry unresolved bilingual divergences).
  - `amounts`: `0` defects (`39 ok`, all `[]`).
  - `formula`: `0` defects (`39 ok`, all `null`).
  - `overrides`: `4 wrong` (`CC-589`, `CC-591-4.2`, `CC-593-1`, `CC-598-1` — prose self-loops targeting the rule's own effect, misclassifying `"even though"` as `exception` on `CC-593-1`, and quoting the internal `"Unless..."` defeater instead of `"continue to bind the parties"` on `CC-591-4.2`), `2 contestable` (`CC-590-1` — empty `note` on `saving` edge; `CC-591-2` — permissive `"may be treated as"` encoded as `deeming`).
  - `defLinks`: `2 missing` (Pattern 17: `CC-592` omits imported `CC-21-1` / `CC-21-2` from `pilot-cc` for `"party to the offence"`; `CC-593-1-a` omits imported Act-wide `CC-4-3` from `cc-foundations-general` for `"had in possession"`), `3 contestable` (`CC-593-1-b-i`, `CC-598-1-a`, `CC-598-2` omit `CC-2-IND` on `"indicted"`, whereas `CC-592` links `CC-2-IND` for `"may be indicted"`).

## Bilingual Pass (*R. v. Daoust*) & Layer 6 Escalations

- **Agree:** `34` rules.
- **Diverge — shared meaning resolved (`3` rules):**
  - `CC-591-3-b`: EN `"one or more of them"` resolves ambiguous FR plural `"qu’ils subissent leur procès séparément"` (confirmed by singular FR `591(4)(b)` and `591(6)`).
  - `CC-593-1-a`: FR `"en leur possession"` clarifies and narrows impersonal EN `"the property was had in possession"` to the jointly charged persons.
  - `CC-597-5`: EN `"for the offence in respect of which the accused is charged"` and FR `"l’accusé visé par un mandat d’arrestation"` supply complementary specificity.
- **Diverge — escalated for Layer 6 adjudication (`2` rules):**
  1. **`CC-597-3` (`597(3)`):** EN (`"If an accused is arrested under a warrant issued under subsection (1)..."`) requires prior arrest under the warrant before a judge of the issuing court may make a s. 515 release order; FR (`"Le juge du tribunal qui lance le mandat d’arrestation prévu au paragraphe (1) peut rendre l’ordonnance de mise en liberté visée à l’article 515."`) omits the arrest precondition (relevant where a warrant is deemed executed upon voluntary appearance under `s. 597(5)`).
  2. **`CC-597-4` (`597(4)`):** EN names `"A judge"` as issuing authority and `"before a judge having jurisdiction"` as voluntary-appearance forum; FR names `"Le tribunal"` (`the court`) in both roles. (EN `"before which"` vs. FR `"pendant laquelle"` harmonizes to `"during which"`.)

## Gap Calls

- **Unencoded definition (`CC-2-COUNT`):** Criminal Code `s. 2` defines `"count"` (`"count means a charge in an information or indictment"`); it is encoded in `cc-jury-qualifications-empanelling` (`CC-2-COUNT`) rather than any of this block's five `dependsOn` blocks, leaving `defLinks` across `ss. 589–591` without a link for `"count"`.
- **External Criminal Code provisions & forms outside the closure:** `Form 4` (`591(1)`), `ss. 354, 355.4, 356(1)(b)` (`593`), `Form 7` (`597(1)`), `s. 515` (`597(3)`), `ss. 536, 536.1, 561, 561.1, 568, 569` (`598`), plus `S.C. 2019, c. 25, s. 357` (transitional release-order deeming for pre-2019-12-18 `s. 597` undertakings).
- **Part-scoped definitions:** `s. 493` (`accused`, `warrant`) and `s. 552` (`judge`) are scoped to Parts XVI and XIX respectively and do not apply to Part XX.

## Comparison Against Prior Runs

- **Prior run:** `verifications/cc-jury-joinder-bench-warrants/steward-second-reading-final.md` (OpenAI Codex GPT-6, same model family as drafter) recorded `39 / 39` rules and `273 / 273` ordinary fields passing (`pass` on all 7 columns: `Kind`, `Actor`, `Statement`, `Conditions`, `Edges`, `Links`, `Quote`).
- **Disagreements (`24` fields across `17` rules where this run differs from Steward's `pass`):**
  - `CC-588` (`kind`: `wrong`, `actor`: `wrong` vs. `pass`)
  - `CC-589` (`overrides`: `wrong` vs. `pass`)
  - `CC-590-1` (`overrides`: `contestable` vs. `pass`)
  - `CC-590-2-a` (`conditions`: `wrong` vs. `pass`)
  - `CC-591-2` (`overrides`: `contestable` vs. `pass`)
  - `CC-591-4.2` (`overrides`: `wrong` vs. `pass`)
  - `CC-592` (`defLinks`: `missing` vs. `pass`)
  - `CC-593-1` (`overrides`: `wrong` vs. `pass`)
  - `CC-593-1-a` (`defLinks`: `missing` vs. `pass`)
  - `CC-593-1-b-i` (`defLinks`: `contestable` vs. `pass`)
  - `CC-597-2` (`statement`: `wrong` vs. `pass`)
  - `CC-597-3` (`statement`: `contestable`, `conditions`: `contestable` vs. `pass`)
  - `CC-597-4` (`actor`: `contestable`, `statement`: `contestable`, `conditions`: `contestable` vs. `pass`)
  - `CC-597-5` (`kind`: `wrong`, `actor`: `wrong` vs. `pass`)
  - `CC-598-1` (`overrides`: `wrong` vs. `pass`)
  - `CC-598-1-a` (`defLinks`: `contestable` vs. `pass`)
  - `CC-598-2` (`kind`: `wrong`, `actor`: `wrong`, `defLinks`: `contestable` vs. `pass`)
- **Agreements:** Both runs confirm the `CC-591-1-FORM-4` Layer 1 EN T1 false positive, the `594 to 596` repeal marker handling, the `CC-593-1-a` *Daoust* narrowing (`en leur possession`), and the `CC-591-3-b` shared-meaning resolution.
- **Prior not-checked items covered:** This run verified full bilingual French XML parity across all 39 rules, resolving the reservations noted in the prior run for `CC-591-3-b`, `CC-593-1-a`, and `CC-597-5`, while escalating `CC-597-3` and `CC-597-4`.

## Not Checked

- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

## Bottom Line

`cc-jury-joinder-bench-warrants` passes all Layer 0–2 mechanical and Lean kernel checks (accounting for the documented EN split-rule T1 and 3 raw FR quote flags). Across Layers 3–7, `22 / 39` rules (`288 / 312` fields) are clean, while `12 wrong`, `2 missing`, and `10 contestable` field verdicts (with `2` Layer 6 bilingual escalations on `ss. 597(3)` and `597(4)`) are filed for drafter/adjudication follow-up in a separate PR. No rule files were modified by this verification run.
