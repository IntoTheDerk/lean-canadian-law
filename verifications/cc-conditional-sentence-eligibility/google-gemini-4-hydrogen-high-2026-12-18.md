# Cross-Family Judge Summary — `cc-conditional-sentence-eligibility`

- **Block:** `cc-conditional-sentence-eligibility` (*Criminal Code*, R.S.C., 1985, c. C-46, Part XXIII, ss. 742–742.2)
- **Claim issue:** `#1451` (split from `cc-sentencing-custody`, Ref `#975`)
- **Statement hash:** `stmt-eaea42af` (from `docs/rules-blocks.json`; note `agent.txt` prints child hash `stmt-117d7d35`)
- **Layer:** `cross-family-judge` (drafter and second-reading reviewer recorded on `main` as `OpenAI Codex GPT-6 family`; this independent blind run is `Google Gemini`)
- **Reviewer of record:** Independent cross-family lawyer agent, `Google Gemini` (`Gemini 4 Hydrogen High` runner + `Gemini Pro Orchestrator Neon` isolated second-reading advisor)
- **Date:** `2026-12-18`
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`
  - `src-data/laws-lois-xml/eng/acts/C-46.xml` (`sha256: acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`, `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`, consolidation `2026-07-22`)
  - `src-data/laws-lois-xml/fra/lois/C-46.xml` (`sha256: b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`, `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"`, consolidation `2026-07-22`)
  - Amending Act *Bail and Sentencing Reform Act*, S.C. 2026, c. 11 (`B-0.5.xml`, ss. 43, 58(1), 84(1)): EN `sha256: df10659f59be8427710f67e697060cffea2926168f8d0c49c0f46ffb37aa013a`, FR `sha256: c0052a952166bf1314583f11cdca0a0e24bb58650d253855780dc5a2de2785ba`
  - *Interpretation Act*, R.S.C., 1985, c. I-21 (`I-21.xml`, s. 43): EN `sha256: 1e0d75e708e8f79751c982ba2ba48a1da3215885ee74adc41d5601ec87df0097`, FR `sha256: 775b35dd6f631b5164181c817d8df0beba833a17b95f22a4a2662eaf17a0402b`
- **Raw verdicts JSON:** [google-gemini-4-hydrogen-high-2026-12-18.json](google-gemini-4-hydrogen-high-2026-12-18.json)

## Scope & Mechanical Layers

- **Scope judged:** All `17` rules (`CC-742-CHANGE` through `CC-742.2-2`), `8` fields per rule = `136` field judgments, in both English and French.
- **Layer 0–2 mechanical checks (all clean):**
  - `tools/rules_cc-conditional-sentence-eligibility.py check()`: passed (`17` rules, `3` external override edges, `12` definition links, `27` prose conditions, `0` typed formulas).
  - `python3 tools/check_golden.py --committed-only`: `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`.
  - `python3 tools/check_counts.py`: `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV`.
  - `python3 tools/accounting.py --rules results/cc-conditional-sentence-eligibility-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: `accounting: 17 rules, 0 unaccounted items`.
  - `python3 tools/comparators.py --rules results/cc-conditional-sentence-eligibility-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml`: `comparator accounting: 0 formula rules, 0 unaccounted items` (`not-applicable`).
  - `grep -rn "sorry\|native_decide" CaLaw/ Rules/`: clean (0 hits).
  - `lake env lean CaLaw/Rules/CcConditionalSentenceEligibility.lean`: exited `0`.

## Defect Counts by Field and Class

- **Overall tally (`136` fields across `17` rules):** `125` `ok`, `1` `wrong`, `0` `missing`, `10` `contestable` (`11` of `17` rules all-`ok`; `0` anchor failures).
- **By field:**
  - `kind`: `17` `ok`
  - `actor`: `16` `ok`, `1` `wrong` (`CC-742.2-2`)
  - `statement`: `15` `ok`, `2` `contestable` (`CC-742.2-1`, `CC-742.2-2`)
  - `conditions`: `14` `ok`, `3` `contestable` (`CC-742.1-c.1`, `CC-742.1-c.2`, `CC-742.1-d`)
  - `amounts`: `17` `ok` (prose thresholds `< 2 years`, `< 18`, `>= 10 years` carried in text per `docs/rule-shape.md`)
  - `formula`: `17` `ok`
  - `overrides`: `16` `ok`, `1` `contestable` (`CC-742.2-2`)
  - `defLinks`: `13` `ok`, `4` `contestable` (`CC-742.1-a`, `CC-742.1-c.1`, `CC-742.1-c.2`, `CC-742.1-d`)
- **Bilingual (*R. v. Daoust*) summary:** `15` `agree`, `1` `diverge-shared-meaning` (`CC-742.1-d`, where FR plural `poursuivies`/`passibles` resolves EN comma ambiguity across both terrorism and criminal organization offences), `1` `diverge-escalate` (`CC-742.2-1`).

## Findings (Anchored)

1. **`CC-742.2-2` · `actor` → `wrong`**
   - **Reason:** Encodes `"the sentencing court"`, which appears in neither EN nor FR s. 742.2(2) (and the rule omits `CC-716-COURT` from `defLinks`). Subsection 742.2(2) is a statutory-interaction saving (`"the Act"`) preserving the operation of ss. 109 and 110 across sentencing, variation/expiry (s. 742.4), and prohibition enforcement.
   - **Anchor (EN):** `"For greater certainty, a condition of a conditional sentence order referred to in paragraph 742.3(2)(b) does not affect the operation of section 109 or 110."`
2. **`CC-742.2-2` · `statement` → `contestable`**
   - **Reason:** Drops `"For greater certainty"` / `"Il est entendu que"` from `statement` (relegating it to `overrides[0].note`), losing the declaratory marker guarding against an *expressio unius* inference for other s. 742.3(2) optional conditions.
   - **Anchor (EN):** `"For greater certainty, a condition of a conditional sentence order referred to in paragraph 742.3(2)(b) does not affect the operation of section 109 or 110."`
3. **`CC-742.2-2` · `overrides` → `contestable`**
   - **Reason:** Uses `exception` edges targeting `"109"` and `"110"` per `docs/rule-shape.md`'s `saving` convention, while `"For greater certainty"` / `"Il est entendu que"` triggers `OverrideKind.forGreaterCertainty` without an explicit `rule-shape.md` precedence rule for hybrid declaratory savings.
   - **Anchor (EN):** `"For greater certainty, a condition of a conditional sentence order referred to in paragraph 742.3(2)(b) does not affect the operation of section 109 or 110."`
4. **`CC-742.2-1` · `statement` → `contestable` (and Escalation #2)**
   - **Reason:** Properly records the French text and reserves outcomes turning on verification degree, but the primary operative sentence adopts only the broader English verb (`"must consider"`) rather than framing the narrower *R. v. Daoust* shared meaning (`"verify/ascertain applicability"`, aligned with mandatory s. 109) or escalating for adjudication.
   - **Anchor (FR):** `"le tribunal vérifie l’applicabilité des articles 109 ou 110."`
5. **`CC-742.1-c.1`, `CC-742.1-c.2`, `CC-742.1-d` · `conditions` (3 fields) → `contestable`**
   - **Reason:** Top-level sibling `applicationGate` paragraphs under s. 742.1's `"if"` chapeau encode positive exclusion triggers (`TRUE = excluded`) rather than eligibility conditions (`"not an offence..."`), without a negating parent rule like `CC-742.1-c` (colliding with `CC-742.1.conditions[2]`, `"All statutory prerequisites in paragraphs (a) to (d) applicable to the offence are met."`). By contrast, `CC-742.1-c-i`..`c-iii` are `ok` because `CC-742.1-c` explicitly mediates them.
   - **Anchors (EN):** `"(c.1)the offence is not an offence, prosecuted by way of indictment, under any of the following provisions:"`, `"(c.2)the offence is not an offence, prosecuted by way of indictment, of a sexual nature, or committed for a sexual purpose, that involves a victim under 18 years of age;"`, `"(d)the offence is not a terrorism offence, or a criminal organization offence, prosecuted by way of indictment, for which the maximum term of imprisonment is 10 years or more."`
6. **`CC-742.1-c.1`, `CC-742.1-c.2`, `CC-742.1-d` · `defLinks` (3 fields) → `contestable` (and Escalation #1)**
   - **Reason:** Links `CC-2-IND` (`s. 2` `"indictment includes (a) information or a count therein..."`), which defines a charging document inclusively to cover summary informations, onto `"prosecuted by way of indictment"` / `"poursuivie par mise en accusation"` (the indictable mode of prosecution; French does not use `acte d’accusation`). Step 6 contrary-intention review flags this lexical-only link.
   - **Anchors (FR):** `"poursuivie par mise en accusation"`, `"poursuivies par mise en accusation"`
7. **`CC-742.1-a` · `defLinks` → `contestable`**
   - **Reason:** Omits `CC-718` (`kind = "definition"` in `dependsOn` `pilot-cc`) despite `"the fundamental purpose and principles of sentencing set out in sections 718 to 718.2"`. Marked `contestable` rather than `wrong` because `s. 718` is a substantive principle carried as `definition` under F6 pilot convention rather than a `<Definition>` term, and no slice in `results/` links `CC-718`.
   - **Anchor (EN):** `"the fundamental purpose and principles of sentencing set out in sections 718 to 718.2;"`

## Disagreements with Prior Runs

- **Prior run compared (read only after finalizing our raw verdicts):** `verifications/cc-conditional-sentence-eligibility/steward-second-reading-final.md` (OpenAI Codex GPT-6 family, `2026-12-17`), which passed `119/119` fields (`7` fields × `17` rules) and `17/17` rules.
- **Agreements:** Both runs agree on the `S.C. 2026, c. 11` ss. 43/58(1)/84(1) July 15, 2026 offence-date boundary (including non-application to `(c)(ii)` and `(c)(iii)`), `CC-718.4-5` Part XXIII minimum-term link, non-encoding of repealed `742.1(e)–(f)`, `CC-742.1-d` bilingual resolution via French plural agreement, external s. 2 gaps (`offender`, `terrorism offence`, `criminal organization offence`), and all Layer 0–2 mechanical checks.
- **Disagreements (`11` fields):**
  - `CC-742.2-2.actor`: Prior `P` vs. this run `wrong` (`"the sentencing court"` vs. `"the Act"`).
  - `CC-742.2-2.statement`: Prior `P` vs. this run `contestable` (omits `"For greater certainty"` / `"Il est entendu que"`).
  - `CC-742.2-2.overrides`: Prior `P` vs. this run `contestable` (`exception` vs. `forGreaterCertainty` rule-shape tension).
  - `CC-742.2-1.statement`: Prior `P` vs. this run `contestable` (operative sentence defaults to broader EN `"must consider"` without *R. v. Daoust* framing/escalation).
  - `CC-742.1-c.1.conditions`, `CC-742.1-c.2.conditions`, `CC-742.1-d.conditions`: Prior `P` vs. this run `contestable` (top-level `applicationGate` exclusion-trigger polarity inversion).
  - `CC-742.1-c.1.defLinks`, `CC-742.1-c.2.defLinks`, `CC-742.1-d.defLinks`: Prior `P` vs. this run `contestable` (`CC-2-IND` document-including-information definition linked onto mode-of-prosecution phrase).
  - `CC-742.1-a.defLinks`: Prior `P` vs. this run `contestable` (omitted `CC-718` from `dependsOn`).
- **Earlier runs' `notChecked` items covered here:** Prior run deferred `"Outcomes turning on EN consider versus FR verifies in subsection 742.2(1)"`; this run performed the *R. v. Daoust* analysis on `CC-742.2-1` and formally escalated the verification-standard question for Layer 6 adjudication.

## Not Checked

- `case law` (including jurisprudence on community safety, sentencing principles, sexual nature/purpose, mandatory minimums, and Charter s. 12 / s. 718.4 interactions)
- `guidance divergence` (prosecutorial or administrative sentencing policies outside the statutory XML)
- `provisions outside the closure` (unencoded external sections ss. 109, 110, 153.1, 239(1)(b), 269.1, 271, 272, 273, 318, 718.1–718.2, 742.3(2)(b), `s. 2` definitions of `offender`, `terrorism offence`, `criminal organization offence`, and full text of `S.C. 2026, c. 19`)
- `versions after the pinned date` (and pre-2022-11-17 historical versions beyond `lims:pit-date="2026-07-18"` / `lims:current-date="2026-07-21"`)

## Bottom Line

`125/136` fields pass cleanly (`11/17` rules all-`ok`), with `1` `wrong` field (`CC-742.2-2.actor`), `10` `contestable` fields across `5` other rules, `9` documented gap calls, and `3` formal escalations (`CC-2-IND` mode-vs-document contrary intention, `CC-742.2-1` *R. v. Daoust* `consider` vs. `vérifie`, and `CC-742.2-2` `exception` vs. `forGreaterCertainty` edge kind). All Layer 0–2 mechanical and Lean kernel checks pass.
