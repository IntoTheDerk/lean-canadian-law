# Verification Summary: `cc-alternative-measures-a` (Alternative measures A)

- **Block:** `cc-alternative-measures-a` (`Criminal Code (R.S.C., 1985, c. C-46)`, Part XXII.2, ss. 715.44–715.52; claim issue `#1299`, statement hash `stmt-bb984339` in `docs/rules-blocks.json`, `stmt-ff626b91` in `agent.txt`)
- **Layer:** `cross-family-judge` *(filed as `cross-family-judge` because `docs/rules-blocks.json` on `main` explicitly records the drafter's model family in `verifications[0..1].who` as `OpenAI Codex (gpt-6-luna), same family as drafter`, and this independent blind bilingual run is by `Google Gemini`)*
- **Reviewer of record:** `Google Gemini` (`Gemini 4 Hydrogen High` runner + isolated `Orchestrator (Neon)` statutory advisor on hard/borderline calls; no human credential or sign-off)
- **Date:** `2026-12-20`
- **Source version:** Justice Canada Criminal Code (`C-46`) XML commit `855cdfc65207a6906c414e09a77d7f93267c5356`; EN `src-data/laws-lois-xml/eng/acts/C-46.xml` (`sha256 acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`), FR `src-data/laws-lois-xml/fra/lois/C-46.xml` (`sha256 b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`); `lims:pit-date="2026-07-18"`, `lims:lastAmendedDate="2026-07-18"`, `lims:current-date="2026-07-21"`, enacted by `2026, c. 19, s. 59` (`enacted-date="2026-06-18"`, `inforce-start-date="2026-07-18"`), English and French.
- **Applicable interval & transitional preflight:** `[2026-07-18, open)` as of consolidation `2026-07-18` (predecessor `ss. 717–717.4` repealed by `2026, c. 19, s. 61`); `2026, c. 19, s. 111(1)` deems pre-commencement `ss. 717–717.4` alternative measures to be `s. 715.44` alternative measures on/after `2026-07-18`, and `s. 111(2)` applies `s. 59` (Part XXII.2) to any matter or proceeding ongoing on `2026-07-18`.
- **Scope:** `16 of 16 rules`, `128 of 128 fields` (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), full English and French bilingual pass (*R. v. Daoust*), plus definition closure and transitional applicability check.
- **Steering note:** Criminal Code block; no identified CBCA or provincial Securities Act intersection.
- **Raw verdicts:** [google-gemini-4-hydrogen-2026-12-20.json](google-gemini-4-hydrogen-2026-12-20.json)

---

## Mechanical Layers (Layers 0–2)

| Check | Result | Notes |
| --- | --- | --- |
| `python3 tools/rules_cc-alternative-measures-a.py` | Clean (`16 rules, 4 override edges`) | 1 edge resolved in-block (`715.52(1)`), 3 marked external; all quote, override-words, and section checks pass |
| `python3 tools/check_golden.py --committed-only` | PASSED | 0 faults moved to table class; 5 golden theorems + 2 combination theorems in `CaLaw/Rules/AlternativeMeasuresA.lean` |
| `python3 tools/check_counts.py` | PASSED | Counts consistent |
| `python3 tools/accounting.py --rules results/cc-alternative-measures-a-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml` | `16 rules, 0 unaccounted items` | Note: `accounting.py` checks only definitions encoded inside the block (`715.44`), so missing external `s. 2` links (`CC-2-PERSON`, `CC-2-PROSECUTOR`, `CC-2-COUNSEL`) are not flagged by Layer 1 |
| `python3 tools/comparators.py --rules results/cc-alternative-measures-a-rules.json --xml-en ... --xml-fr ...` | `0 formula rules, 0 unaccounted items` | Prose-only block (`comparators`, `boundary`, `properties` are `not-applicable`) |
| `lake env lean CaLaw/Rules/AlternativeMeasuresA.lean` | Clean exit `0` | Kernel invariants (`ids_unique`, `sections_exist`, `provisions_match_sections`, `quotes_present`, `overrides_resolve`, `def_links_resolve`) and golden/combo theorems pass |
| `grep -rnE '\b(sorry\|native_decide)\b' CaLaw/ Rules/` | CLEAN | None found |
| `python3 tools/check_design_rules.py` | `112 warning(s), 0 error(s)` | Repository-wide baseline check |

---

## Defect Counts by Field and Class

- **Totals across 128 fields (16 rules × 8 fields):** `98 ok`, `19 wrong`, `6 missing`, `5 contestable` (`0 of 16 rules` all-`ok`).

| Field | `ok` | `wrong` | `missing` | `contestable` |
| --- | ---: | ---: | ---: | ---: |
| `kind` | 15 | 1 | 0 | 0 |
| `actor` | 14 | 1 | 0 | 1 |
| `statement` | 2 | 12 | 0 | 2 |
| `conditions` | 9 | 4 | 1 | 2 |
| `amounts` | 16 | 0 | 0 | 0 |
| `formula` | 16 | 0 | 0 | 0 |
| `overrides` | 15 | 0 | 1 | 0 |
| `defLinks` | 11 | 1 | 4 | 0 |

### Findings Detail

1. **Part-scoped definitions presented without Part XXII.2 scope (`statement` `wrong` ×3):**
   - `CC-715-44-ALTMEAS`, `CC-715-44-RJ`, and `CC-715-44-RJP` (`s. 715.44`) omit `"The following definitions apply in this Part."` / `"Les définitions qui suivent s’appliquent à la présente partie."` (`For Part XXII.2`) from `statement`, making Part-scoped definitions appear Act-wide (contrast `CC-673-1-A` in `CcAppealsSupremeCourt.lean`).
2. **Purpose and principles compression (`statement` `wrong` ×2):**
   - `CC-715-45-1` (`s. 715.45`): Replaces non-exhaustive `"including by"` (`"notamment par les moyens suivants"`) with closed `"through"`, drops `"or alleged offence"` (`"ou de la prétendue infraction"`) in `(a)`–`(b)`, and omits the statutory subjects `"a person alleged to have committed an offence or an offender"` in `(a)` and `(d)` (Pattern 30).
   - `CC-715-46-1` (`s. 715.46`): Compresses `(a)`–`(c)` into topic nouns, stripping `(c)`'s normative principle (`"crime has a harmful impact on victims and on society and measures that are taken under this Part should take into consideration their interests"`) down to `"victims' and society's interests"` and dropping `"effective"` and `"the offence or alleged offence"` from `(b)` (Pattern 89).
3. **Unrecorded bilingual divergences in rule `statement` and `conditions` (Step 7 *R. v. Daoust*, Patterns 25 & 76):**
   - `CC-715-47-1` (`715.47(1)`) & `CC-715-48-1` (`715.48(1)`): `statement` (`wrong` ×2) silently encodes only EN `"must ... consider"` (`"instead of"` / `"before commencing or continuing"`), omitting FR mandatory indicative `"décide ... : a) soit ... b) soit ..."` and `715.48(1)` FR `"plutôt que d’engager ou de continuer des poursuites"`. `conditions` (`contestable` ×2) omits the pre-information / pre-commencement-or-continuation trigger and `(1)(c)`/`(1)(b)` referral gates (Pattern 50).
   - `CC-715-47-2` (`715.47(2)`) & `CC-715-48-2` (`715.48(2)`): `statement` (`wrong` ×2) silently encodes only EN `"failure ... to consider ... options"`, omitting broader FR `"de ne pas se conformer au paragraphe (1)"` (any non-compliance with subs. `(1)`), and drops `"against the person"` (plus `"any subsequent charges"` narrowed to `"a subsequent charge"` on `715.47(2)`).
   - `CC-715-49-1` (`715.49(c)`): `conditions` (`wrong`) silently encodes EN `"fully and freely consents"` without FR `"a librement manifesté sa ferme volonté d’y participer"`.
   - `CC-715-51-1` (`715.51`): `statement` (`wrong`) and `conditions` (`wrong`) silently encode only EN `"as a condition of"` without FR's broader purposive `"pour pouvoir bénéficier de mesures de rechange"` (and omit `"made by a person alleged to have committed an offence"`).
   - `CC-715-52-3` (`715.52(1)(b)`): `statement` (`wrong`) and `conditions` (`wrong`) silently encode only EN's integrated unfairness test (`"having regard to the circumstances and that person's compliance"`) without FR's separate permissive `"le tribunal peut, avant de rendre une décision, tenir compte du fait que cette personne s’est conformée à ces mesures"`.
   - `CC-715-52-4` (`715.52(2)`): `statement` (`contestable`) silently encodes EN `"proceeding with prosecution"` (changing `"any offence"` to `"an offence"`) without noting FR `"ou de continuer des poursuites"`.
4. **Normative kind, actor, conditions, and overrides defects:**
   - `CC-715-49-1` (`715.49`): `kind` `wrong` (`applicationGate` instead of `permission` — `s. 715.49` names no gated provision and directly states `"Alternative measures may be used ... if the following conditions are met"` / `"peut se faire si..."`, Pattern 82); `statement` `contestable` (adds `"only if"` and drops `"in respect of a person alleged to have committed an offence"`); `conditions` `wrong` (omits `"of the alternative measure"` and `"to participate in it"` in `(c)`, drops `"that forms the basis of the offence"` in `(e)`).
   - `CC-715-5-1` (`715.5`): `conditions` `missing` (`[]` on a conditional prohibition with disjunctive triggers `(a)`/`(b)`, Patterns 33 & 46); `statement` `wrong` (replaces `"expresses the wish"` / `"a manifesté le désir"` with `"wishes"`, drops `"against them"`, and changes `"the court"` to `"a court"`).
   - `CC-715-51-1` (`715.51`): `actor` `wrong` (`"a party tendering evidence"` is non-textual; an evidentiary inadmissibility bar binds `"a court or tribunal in civil or criminal proceedings"`).
   - `CC-715-52-2` (`715.52(1)(a)`) & `CC-715-52-3` (`715.52(1)(b)`): `conditions` `wrong` (both omit the `s. 715.52(1)` chapeau antecedent that alternative measures were used in respect of that person, Patterns 31 & 65; `CC-715-52-2` `conditions[1]` also truncates `"totally complied with the terms and conditions of the alternative measures"` to `"of total compliance"`).
   - `CC-715-52-4` (`715.52(2)`): `actor` `contestable` (`"any person"` vs `"the Act"` on sibling savings); `overrides` `missing` (carries `subjectTo` `"715.52(1)"` but omits the operative `exception` saving edge quoting `"nothing in this Part is to be construed as preventing"` required for `saving` rules under `docs/rule-shape.md`).
5. **Definition links (`defLinks`: `missing` ×4, `wrong` ×1 — Patterns 18 & 20) & closure findings (×6):**
   - Missing `CC-2-PERSON` on `CC-715-47-2`, `CC-715-48-2`, `CC-715-52-1`, and `CC-715-52-4`, plus missing `CC-2-PROSECUTOR` on `CC-715-48-2` (all encoded in `CcAppealsSupremeCourt.lean`).
   - Missing `counsel` (`s. 2` `avocat`) on `CC-715-49-1` (neither linked nor listed in `definition-closure.json` `gaps`).
   - Surplus `CC-715-44-ALTMEAS` on `CC-715-52-4` (`"alternative measures"` does not appear in `s. 715.52(2)`, Pattern 20).
   - `results/cc-alternative-measures-a-definition-closure.json` errors: stray `"Part XXIII.1 exception"` (`Part XXIII.1` does not exist in `C-46.xml`); `"offence"` misattributed to `s. 2`; `"police officer"` misattributed to Part VI `s. 183` (`policier`, vs Part XXII.2 `agent de police`); `"justice"` (`s. 2` `juge de paix`) false-positived against ordinary `"criminal justice system"` / `"approach to justice"`; and `2026, c. 19, ss. 96, 111(1)–(2)` transitional rules omitted.

---

## Bilingual Pass (*R. v. Daoust*), Gap Calls, and Escalations

- **Bilingual summary:** `7 agree` (`CC-715-44-ALTMEAS`, `CC-715-44-RJ`, `CC-715-44-RJP`, `CC-715-45-1`, `CC-715-46-1`, `CC-715-52-1`, `CC-715-52-2`), `2 diverge-shared-meaning` (`CC-715-5-1`, `CC-715-52-4`), `7 diverge-escalate` (`CC-715-47-1`, `CC-715-47-2`, `CC-715-48-1`, `CC-715-48-2`, `CC-715-49-1`, `CC-715-51-1`, `CC-715-52-3`).
- **Gap calls:** `4` rule-level gap calls (`CC-715-44-ALTMEAS` transitional `2026, c. 19, s. 111`; `CC-715-44-RJP` `s. 2` `offender` outside Dec 16 dependencies and `community`; `CC-715-47-1` program authorizations and undefined `police officer`; `CC-715-49-1` `s. 2` `counsel` and LGIC/AG program authorizations) plus `6` closure/applicability findings.
- **Escalations:** `9` escalations across `7` rules (`CC-715-47-1` ×2, `CC-715-47-2` ×1, `CC-715-48-1` ×1, `CC-715-49-1` ×2, `CC-715-51-1` ×1, `CC-715-52-3` ×1, `CC-715-52-4` ×1).

---

## Against Prior Runs

Prior runs on `main`: `verifications/cc-alternative-measures-a/blind-second-reading.json` and `.md` (16 rules, final correction-cycle pass by `OpenAI Codex (gpt-6-luna)`, same family as drafter) and `verifications/cc-alternative-measures-a/steward-feedback-second-reading-2026-12-16.md` (`CC-715-47-1` and `CC-715-48-1` by `OpenAI Codex (gpt-6-luna)`).

- **Disagreements with `blind-second-reading.json` (30 field-level disagreements across all 16 rules, where prior run recorded `pass` and this run records `wrong` ×19, `missing` ×6, `contestable` ×5):**
  - `CC-715-44-ALTMEAS.statement`: `wrong` vs `pass` (omits `"in this Part"` scope)
  - `CC-715-44-RJ.statement`: `wrong` vs `pass` (omits `"in this Part"` scope)
  - `CC-715-44-RJP.statement`: `wrong` vs `pass` (omits `"in this Part"` scope)
  - `CC-715-45-1.statement`: `wrong` vs `pass` (`"through"` replaces `"including by"`, omits `"or alleged offence"` and subjects)
  - `CC-715-46-1.statement`: `wrong` vs `pass` (topic compression drops `(c)`'s normative principle and `(b)` qualifiers)
  - `CC-715-47-1.statement`: `wrong` vs `pass` (also disagrees with `steward-feedback-second-reading-2026-12-16.md` `Pass`)
  - `CC-715-47-1.conditions`: `contestable` vs `pass` (also disagrees with `steward-feedback-second-reading-2026-12-16.md` `Pass`)
  - `CC-715-47-2.statement`: `wrong` vs `pass`
  - `CC-715-47-2.defLinks`: `missing` vs `pass` (`CC-2-PERSON`)
  - `CC-715-48-1.statement`: `wrong` vs `pass` (also disagrees with `steward-feedback-second-reading-2026-12-16.md` `Pass`)
  - `CC-715-48-1.conditions`: `contestable` vs `pass` (also disagrees with `steward-feedback-second-reading-2026-12-16.md` `Pass`)
  - `CC-715-48-2.statement`: `wrong` vs `pass`
  - `CC-715-48-2.defLinks`: `missing` vs `pass` (`CC-2-PROSECUTOR`, `CC-2-PERSON`)
  - `CC-715-49-1.kind`: `wrong` vs `pass` (`permission` vs `applicationGate`)
  - `CC-715-49-1.statement`: `contestable` vs `pass` (`"only if"`)
  - `CC-715-49-1.conditions`: `wrong` vs `pass` (para. `(c)` omissions & FR `"ferme volonté"`, para. `(e)` omits `"that forms the basis of the offence"`)
  - `CC-715-49-1.defLinks`: `missing` vs `pass` (`counsel` s. 2)
  - `CC-715-5-1.statement`: `wrong` vs `pass` (`"wishes"` vs `"expresses the wish"`)
  - `CC-715-5-1.conditions`: `missing` vs `pass` (empty `[]` on conditional prohibition)
  - `CC-715-51-1.actor`: `wrong` vs `pass` (`"a party tendering evidence"`)
  - `CC-715-51-1.statement`: `wrong` vs `pass` (omits declarant, opaque `"qualifying"`, unrecorded FR `"pour pouvoir bénéficier de"`)
  - `CC-715-51-1.conditions`: `wrong` vs `pass` (omits declarant, unrecorded FR `"pour pouvoir bénéficier de"`)
  - `CC-715-52-1.defLinks`: `missing` vs `pass` (`CC-2-PERSON`)
  - `CC-715-52-2.conditions`: `wrong` vs `pass` (omits chapeau antecedent and `"terms and conditions of the alternative measures"`)
  - `CC-715-52-3.statement`: `wrong` vs `pass` (unrecorded FR `"peut ... tenir compte"` structure)
  - `CC-715-52-3.conditions`: `wrong` vs `pass` (omits chapeau antecedent and FR `"peut ... tenir compte"` structure)
  - `CC-715-52-4.actor`: `contestable` vs `pass` (`"any person"` vs `"the Act"`)
  - `CC-715-52-4.statement`: `contestable` vs `pass` (EN `"proceeding with"` vs FR `"continuer"`, `"any offence"` -> `"an offence"`)
  - `CC-715-52-4.overrides`: `missing` vs `pass` (omits `exception` saving edge)
  - `CC-715-52-4.defLinks`: `wrong` vs `pass` (missing `CC-2-PERSON` and surplus `CC-715-44-ALTMEAS`)
- **Closure & applicability disagreements:** Prior run accepted `definitionClosure.reconciles = true` (count 11: 3 in-block, 4 earlier, 4 gaps), whereas this run identified 6 defects in `definition-closure.json` and missing `2026, c. 19, ss. 96, 111` transitional applicability.
- **Earlier runs' not-checked items covered here:** Prior `blind-second-reading.json` recorded no explicit `notChecked` menu and no per-field quote anchors, and recorded bilingual divergences only in a separate note rather than in the rule fields; this run anchored every field verdict to verbatim EN and FR quotes, audited transitional `RelatedOrNotInForce` (`2026, c. 19, s. 111`), and explicitly applied the *R. v. Daoust* bilingual pass per rule.

---

## Not Checked

- `French version`: covered; every scoped provision was read in full in English and French.
- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

---

## Bottom Line

`cc-alternative-measures-a` passes all Layer 0–2 mechanical and Lean kernel checks (`16 rules`, `4 override edges`, `5 golden theorems`, `2 combo theorems`, `0` accounting/comparator errors), but **does not pass cross-family bilingual legal review clean**: `0 of 16` rules are all-`ok` across all 8 fields (`19 wrong`, `6 missing`, `5 contestable` across `128` fields), and `results/cc-alternative-measures-a-definition-closure.json` contains `6` closure/applicability defects. Fixes belong in a separate drafter PR; this verification PR records verdicts only.
