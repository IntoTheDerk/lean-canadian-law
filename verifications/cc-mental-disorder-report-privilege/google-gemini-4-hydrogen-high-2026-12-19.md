# Cross-Family Verification Summary — `cc-mental-disorder-report-privilege`

- **Block:** `cc-mental-disorder-report-privilege` (`Assessment reports and protected statements`, Criminal Code, C-46, Part XX.1, ss. 672.2 to 672.21; Claim #1410, split from retained claim #1404)
- **Layer:** `cross-family-judge` (Layer 4; drafter recorded on `main` in `verifications[0].who` as OpenAI Codex GPT-6 family)
- **Reviewer of record:** Independent cross-family blind bilingual lawyer agent, `Google Gemini` (`Gemini 4 Hydrogen High` runner with isolated `Gemini Pro Orchestrator Neon` statutory advisor)
- **Same family as drafter?** No
- **Date:** `2026-12-19`
- **Statement hash:** `stmt-a3196a3b` (child block brief hash; parent retained claim #1404 hash `stmt-1ef89170` recorded in `verifications[0].statementHash`)
- **Raw verdicts artifact:** `verifications/cc-mental-disorder-report-privilege/google-gemini-4-hydrogen-high-2026-12-19.json` (SHA-256 `0b09b348053e16f0936f9ea9a5f94dff8768251aac34fd2641208123a2ae9478`)

## Source Version and Applicability Preflight

- **Pinned commit:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`
- **EN source:** `src-data/laws-lois-xml/eng/acts/C-46.xml` (SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`, `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`, `in-force="yes"`)
- **FR source:** `src-data/laws-lois-xml/fra/lois/C-46.xml` (SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`, `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`, `in-force="yes"`)
- **Section commencement and applicable intervals:**
  - `s. 672.2`: `lims:inforce-start-date="2005-06-30"` (`1991, c. 43, s. 4`; `2005, c. 22, ss. 11, 65`, royal assent `2005-05-19`), applicable interval `[2005-06-30, 2026-07-19)` at pinned `pit-date 2026-07-18`.
  - `s. 672.21`: `lims:inforce-start-date="2014-07-11"` (`1991, c. 43, s. 4`; `2005, c. 22, s. 12`; `2014, c. 6, ss. 5, 33(1)`, royal assent `2014-04-11`, commencing three months after assent), applicable interval `[2014-07-11, 2026-07-19)` at pinned `pit-date 2026-07-18`.
  - Neither `NifProvs` nor `RelatedProvs` contains parallel prospective sections for `672.2` or `672.21`.

## Scope and Mechanical Layers

- **Rules judged:** 14 of 14 (`CC-672.2-1` through `CC-672.2-4`, `CC-672.21-1`, `CC-672.21-2`, `CC-672.21-3`, and `CC-672.21-3-a` through `CC-672.21-3-g`)
- **Fields judged:** 112 of 112 (`14 x 8`: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`)
- **Mechanical checks (Layers 0–2):**
  - `python3 tools/check_golden.py --committed-only` — `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
  - `python3 tools/check_counts.py` — `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV`
  - `python3 tools/accounting.py --rules results/cc-mental-disorder-report-privilege-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml` — `accounting: 14 rules, 0 unaccounted items`
  - `python3 tools/rules_cc-mental-disorder-report-privilege.py` — `C-46 cc-mental-disorder-report-privilege: 14 rules {'definition': 1, 'duty': 3, 'permission': 8, 'power': 1, 'prohibition': 1}; 2 edges with 1 internal; 40 definition links; 30 prose conditions; 2 combination theorems, 7 Lean golden checks` / `all quote, override-words and section checks pass`
  - `"$LEANLAWBAR_LAKE_SHIM" env lean CaLaw/Rules/CcMentalDisorderReportPrivilege.lean` — exited `0` (`sorry`/`native_decide` grep in `CaLaw/` and `Rules/`: 0 matches)
  - `comparators`, `boundary`, `properties`: `not-applicable` (prose slice; 0 typed formulas)

## Defect Counts by Field and Class

- **Overall:** **87 `ok`**, **12 `wrong`**, **4 `missing`**, **9 `contestable`** across 112 fields (**25 non-`ok` fields** across 12 rules; 2 rules `ok` on all 8 fields: `CC-672.2-3` and `CC-672.2-4`; **0** verbatim anchor failures).

| Field | `ok` | `wrong` | `missing` | `contestable` | Total |
| --- | --- | --- | --- | --- | --- |
| `kind` | 6 | 0 | 0 | 8 | 14 |
| `actor` | 14 | 0 | 0 | 0 | 14 |
| `statement` | 10 | 3 | 0 | 1 | 14 |
| `conditions` | 6 | 8 | 0 | 0 | 14 |
| `amounts` | 14 | 0 | 0 | 0 | 14 |
| `formula` | 14 | 0 | 0 | 0 | 14 |
| `overrides` | 14 | 0 | 0 | 0 | 14 |
| `defLinks` | 9 | 1 | 4 | 0 | 14 |
| **Total** | **87** | **12** | **4** | **9** | **112** |

### Summary of Findings

- **Wrong (12):**
  1. `CC-672.21-1.statement`: drops `"the course"` from EN `"during the course and for the purposes of"`, paraphrases FR `"dans le cadre de"` vaguely as `"uses the assessment or treatment setting"` without noting FR lacks a separate purposive prong, and embeds editorial reservation phrasing.
  2. `CC-672.21-1.conditions`: `conditions[2]` (`"A disputed case turning on the French dans le cadre or préposé wording is reserved."`) embeds editorial reservation metadata as a condition (Pattern 95); `conditions[0]` drops `"the course"` and FR `"dans le cadre de"`; `conditions[1]` omits FR `"un préposé de cette personne"` (Patterns 24, 74, 76).
  3. `CC-672.21-2.conditions`: `conditions[0]` (`"The accused made the protected statement, or the offered evidence refers to that statement."`) introduces a broken disjunction omitting offered-evidence in branch 1 and `"made by an accused"` in branch 2.
  4. `CC-672.21-3.conditions`: `conditions[1]` omits the non-purpose statutory predicates attached by paragraphs `(c)`–`(g)` (Patterns 32, 50).
  5. `CC-672.21-3-c.conditions`: `conditions[1]` omits `"for review"` and `"a finding that an accused is a high-risk accused"` (Patterns 32, 89).
  6. `CC-672.21-3-c.defLinks`: links `CC-672.1-COURT` (`court`/`tribunal` in s. 672.1(1)) despite contrary intention from FR `"à la cour"` and s. 672.84 (`superior court of criminal jurisdiction`, Pattern 19), and omits encoded `CC-672.1-REVIEW-BOARD` used by `statement` and `conditions[1]` via s. 672.84(1) (Pattern 17).
  7. `CC-672.21-3-d.statement`: replaces s. 2 defined term `"newly-born child"` / `"enfant nouveau-né"` (`< 1 year`) with colloquial `"newborn child"` without marking the s. 2 gap (Patterns 23, 38), and omits `"commission of"`.
  8. `CC-672.21-3-d.conditions`: repeats `"newborn child"` in `conditions[1]`, and `conditions[2]` (`"determining her mental balance"`) drops the operative statutory test `"was disturbed"` / `"était mentalement déséquilibrée"` and omits `"commission of"` (Patterns 32, 89).
  9. `CC-672.21-3-e.conditions`: `conditions[1]` replaces `"suffering from ... so as to be exempt from criminal responsibility by virtue of subsection 16(1)"` with shorthand `"for the stated subsection 16(1) issue"`, and compresses `"at the time of the commission of an alleged offence"` (Patterns 32, 89).
  10. `CC-672.21-3-f.conditions`: `conditions[1]` narrows EN `"in any proceeding"` / FR `"dans des procédures"` to definite `"in the proceeding"` without an antecedent (Patterns 23, 102).
  11. `CC-672.21-3-g.statement`: weakens EN `"in any proceeding"` / FR `"au cours de quelques procédures que ce soit"` to `"in a proceeding"` (Pattern 23).
  12. `CC-672.21-3-g.conditions`: `conditions[1]` narrows `"an accused"` / `"une personne accusée de parjure"` to `"The accused"` (Pattern 102) and drops `"any"` / `"quelques procédures que ce soit"` (Pattern 23).
- **Missing (4):**
  - `CC-672.2-1.defLinks`, `CC-672.21-1.defLinks`, `CC-672.21-2.defLinks`: omit encoded `CC-2-PERSON` (imported from `CcAppealsSupremeCourt`, Pattern 17).
  - `CC-672.2-2.defLinks`: omits encoded `CC-672.1-ASSESSMENT` for `"An assessment report"` (Pattern 17).
- **Contestable (9):**
  - `CC-672.21-3.kind` and `CC-672.21-3-a`..`g.kind` (8 rules): `permission` (affirmative `"is admissible"`, cf. ITA s. 20(1)) vs `exemption` (marginal note `"Exceptions"` carving out of s. 672.21(2) confidentiality/privilege bar, cf. ITA s. 241(3)).
  - `CC-672.21-3-f.statement` (1 rule): `"in a proceeding"` weakens `"in any proceeding"` / `"dans des procédures"` and leaves cross-proceeding impeachment ambiguous.
- **Gap calls (6):** `s. 2` `writing` / `écrit` (`CC-672.2-1`), `s. 2` `counsel` / `avocat` and `ss. 672.51(3)–(4)` (`CC-672.2-4`, already marked), `s. 2` `superior court of criminal jurisdiction` and `s. 672.84` (`CC-672.21-3-c`), `s. 2` `newly-born child` / `enfant nouveau-né` (`CC-672.21-3-d`), `s. 16(1)` and common-law `automatism` (`CC-672.21-3-e`), and `s. 131` perjury (`CC-672.21-3-g`).
- **Layer 6 escalations (3):**
  1. `CC-672.21-3` & `(a)`–`(g)` `kind`: `permission` vs `exemption` under `docs/rule-shape.md`.
  2. `CC-672.21-1` bilingual scope (*R. v. Daoust*): EN `"during the course and for the purposes of"` vs FR `"dans le cadre de"`, and EN `"anyone acting under that person’s direction"` vs FR `"un préposé de cette personne"`.
  3. `CC-672.21-3-e` `automatism` vs `s. 16(1)`: whether EN `"automatism or a mental disorder so as to be exempt from criminal responsibility by virtue of subsection 16(1)"` and FR `"troubles mentaux ou d’automatisme de nature à ne pas engager sa responsabilité criminelle sous le régime du paragraphe 16(1)"` limit `(e)` to mental-disorder automatism or also reach non-mental-disorder automatism.

## Against Prior Runs

- **Prior run:** `verifications/cc-mental-disorder-report-privilege/steward-second-reading-final.md` (2026-12-16, OpenAI Codex GPT-6 family, same family as drafter) recorded `Pass` on all `98/98` evaluated fields (`14 x 7`, omitting `amounts` and `formula` and including `quote`).
- **Disagreements (25 fields across 12 rules):** This cross-family run disagrees with Steward's `Pass` verdict on all 25 non-`ok` fields above (`12 wrong`, `4 missing`, `9 contestable`), while agreeing on all fields of `CC-672.2-3` and `CC-672.2-4` and on `actor`, `overrides`, `amounts`, and `formula` across all 14 rules. Notably, Steward's initial/final review requested placing the `dans le cadre` / `préposé` reservation into `CC-672.21-1.conditions` (creating `conditions[2]`, Pattern 95), excused `CC-672.1-COURT` on `CC-672.21-3-c` as "contextual", and missed the `"newborn child"` mutation of `s. 2` `"newly-born child"`, `"determining her mental balance"` dropping `"was disturbed"`, the broken disjunction in `CC-672.21-2.conditions[0]`, `"in the proceeding"` / `"The accused"` narrowing in `(3)(f)`–`(g)`, and the four missing `defLinks` (`CC-2-PERSON` x3, `CC-672.1-ASSESSMENT` x1).
- **Earlier runs' not-checked items covered here:** Covered `"Cases turning on differences in the English and French context or recipient wording in section 672.21(1)"` via a complete *R. v. Daoust* bilingual pass across all 14 rules (8 agree, 4 diverge-shared-meaning, 2 diverge-escalate) and formal Layer 6 escalation of `s. 672.21(1)`, plus explicit checking of `amounts` and `formula`.

## Not Checked

- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

*(Note: `"French version"` from the 5-item fixed menu was checked across all 14 rules.)*

## Bottom Line

All Layer 0–2 mechanical checks pass cleanly, and the bilingual EN/FR statutory text supports the structure of the 14-rule encoding, but **12 rules carry 16 concrete defects (`12 wrong`, `4 missing`) and 9 `contestable` calls (`8` on `kind` for `672.21(3)` and `(a)`–`(g)` plus `1` on `672.21(3)(f).statement`)**, together with **6 gap calls** and **3 Layer 6 escalations**. No rules were modified in this verification-only run; a separate fixes PR and Layer 6 adjudication are recommended.
