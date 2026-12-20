# Verification Summary: `cc-fraud-sentencing-orders`

- **Block:** `cc-fraud-sentencing-orders` (*Fraud sentencing, prohibition orders and mail fraud*, Criminal Code Part X, ss. 379, 380(2), 380.1, 380.2, 381, with ss. 380.3–380.4 repeal history and S.C. 2015, c. 13, ss. 38–39 transitional savings)
- **Claim issue:** #1671 (Ref #976; parent statement hash `stmt-464bad8c`)
- **Statement hash:** `stmt-072ffc30`
- **Layer:** `second-reading` (Layer 3; `docs/rules-blocks.json` on `upstream/main` does not record the drafter's model family — `holder` is `"chorlacher"`, `verifications[0]` is Steward with model family unstated, and `verifications[1]` is a prior Layer 5 adversarial run by OpenAI Codex GPT-6 Luna)
- **Model family and version:** Google Gemini (`Gemini 4 Hydrogen High` runner; hard statutory and bilingual calls escalated to an isolated `Gemini Pro Orchestrator Neon` advisor subagent)
- **Same family as drafter?** Unknown (`docs/rules-blocks.json` on `upstream/main` does not record the drafter's model family; filed as `second-reading` per `docs/judge-prompt.md` and `.github/PULL_REQUEST_TEMPLATE/verification.md`)
- **Date:** 2026-12-19
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; Criminal Code `C-46` English (`eng/acts/C-46.xml`, SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`) and French (`fra/lois/C-46.xml`, SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`), point-in-time `2026-07-18`, XML current-date `2026-07-21`; `S.C. 2015, c. 13` English (`annual-statutes-lois-annuelles/en/2015/2015-c13_E.xml`, SHA-256 `34037195e61043102bbb3120560914e2b2e5566b8834a0baa82f99351df1afeb`) and French (`annual-statutes-lois-annuelles/fr/2015/2015-c13_F.XML`, SHA-256 `281b3476d9817598a58a3b401ff57ddb4c4c4de8d9c38ed45cb54a30651429cd`).
- **Applicable interval:** At pinned `pit-date` `2026-07-18`: `s. 379` in force from `2018-12-13` (`2018, c. 29, s. 43.1`); `s. 380(2)` current text from `2004-09-15` (`2004, c. 3, s. 2(2)`; section `inforce-start-date` `2011-11-01` from `2011, c. 6, s. 2`); `ss. 380.1` and `380.2` from `2011-11-01` (`2011, c. 6, ss. 3–4`); `s. 381` from `2019-09-19` (`2019, c. 25, ss. 137, 406`); `ss. 380.3–380.4` repealed `2015-07-23` (`S.C. 2015, c. 13, ss. 11, 60(1)`, assented `2015-04-23`), with `S.C. 2015, c. 13, ss. 38–39` saving pre-repeal requests/statements.

## Scope

- **Rules judged:** All 23 rules (`CC-379` through `CC-381-B`) in `results/cc-fraud-sentencing-orders-rules.json`, checked against full EN and FR official XML packets while blind to prior runs' raw verdicts.
- **Fields judged:** 184 of 184 fields (23 rules × 8 fields: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`).
- **Raw verdicts artifact:** [google-gemini-4-hydrogen-high-2026-12-19.json](google-gemini-4-hydrogen-high-2026-12-19.json)

## Mechanical Layers Pre-Pass (Layers 0–2)

- `python3 tools/check_golden.py --committed-only`: **PASSED** (`GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`).
- `python3 tools/check_counts.py`: **PASSED** (`COUNTS CHECK PASSED: counts.json agrees with every recountable CSV`).
- `python3 tools/rules_cc-fraud-sentencing-orders.py`: **PASSED** (`cc-fraud-sentencing-orders: 23 rules ({'definition': 1, 'duty': 9, 'penalty': 5, 'power': 4, 'prohibition': 1, 'saving': 3}); 5 override edges (0 resolved inside the block, 5 marked unencoded); 23 definition links across 8 defined terms; 0 formulas; 5 combinations; 15 golden cases; 49 prose conditions`; `all bilingual provision, repeal, quote, override-words and section checks pass`).
- `lake env lean CaLaw/Rules/CcFraudSentencingOrders.lean`: **PASSED** (`Command exited with code 0` via LeanLawBar throttled `lake` shim; 0 `sorry`, 0 `native_decide` in `CaLaw/` or `Rules/`).
- `python3 tools/accounting.py --rules results/cc-fraud-sentencing-orders-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: **PASSED** (`accounting: 23 rules, 0 unaccounted items`).
- `comparators`, `boundary`, `properties`: `not-applicable` (prose slice; 0 typed formulas).

## Defect Counts by Field and Class

9 of 23 rules passed on all 8 fields; 14 rules had 26 non-`ok` verdicts (`158 ok`, `14 wrong`, `0 missing`, `12 contestable`):

| Field | `ok` | `wrong` | `missing` | `contestable` | Rules / Notes |
|---|---:|---:|---:|---:|---|
| `kind` | 22 | 1 | 0 | 0 | `wrong`: `CC-380.1-1` (`saving` instead of `duty`). |
| `actor` | 16 | 7 | 0 | 0 | `wrong`: all 5 `penalty` rules (`CC-380-2`, `CC-380.2-4-A`, `CC-380.2-4-B`, `CC-381-A`, `CC-381-B`, Pattern 46); both transitional savings (`CC-380.3-SAVING`, `CC-380.4-SAVING`). |
| `statement` | 14 | 2 | 0 | 7 | `wrong`: `CC-380.1-1`, `CC-380.2-3-VARY`. `contestable`: `CC-380.1-1-C`, `CC-380.1-1-D`, `CC-380.1-1-E`, `CC-380.2-1`, `CC-380.2-3-APPEAR`, `CC-380.3-SAVING`, `CC-380.4-SAVING`. |
| `conditions` | 18 | 1 | 0 | 4 | `wrong`: `CC-380.1-1-E` (silently drops FR `norme de conduite professionnelle`). `contestable`: `CC-380.1-1-C`, `CC-380.1-1-D`, `CC-380.1-3`, `CC-380.2-1`. |
| `amounts` | 23 | 0 | 0 | 0 | — |
| `formula` | 23 | 0 | 0 | 0 | — |
| `overrides` | 21 | 2 | 0 | 0 | `wrong`: `CC-380.3-SAVING`, `CC-380.4-SAVING` (quotes repeal tombstone rather than operative saving words). |
| `defLinks` | 21 | 1 | 0 | 1 | `wrong`: `CC-380.2-1` (surplus `CC-2-PROP` link, Pattern 19). `contestable`: `CC-380-2` (FR `marchandises` / `CC-379`). |
| **Total** | **158** | **14** | **0** | **12** | **26 non-`ok` out of 184 fields** |

## Detailed Findings

### 1. Wrong Fields (14)
1. **`CC-380.1-1.kind` (`wrong`) & `CC-380.1-1.statement` (`wrong`)**: EN `"it shall consider the following as aggravating circumstances:"` imposes a mandatory `duty` on the sentencing court (matching twin `CC-380.1-1.1`, `kind: duty`), while `"Without limiting the generality of section 718.2"` is carried by the `forGreaterCertainty` edge and does not make the rule a `saving` (Pattern 103). `statement` drops `"shall consider"` and softens it into `"apply alongside"`, and writes `"paragraphs 380.1(1)(a) to (f)"` without noting `(c.1)`.
2. **All 5 penalty rules `.actor` (`wrong`, Pattern 46)** — `CC-380-2`, `CC-380.2-4-A`, `CC-380.2-4-B`, `CC-381-A`, `CC-381-B`: Each names `"the court determining guilt or imposing punishment"` as actor, whereas EN `"Every one who ... is guilty ... and liable"` / `"Every person who ... is guilty"` (FR `"quiconque ... est coupable ... et passible"`) places liability on the person/accused.
3. **`CC-380.1-1-E.conditions` (`wrong`, Patterns 24/76)**: `conditions[1]` adds `"(French: at the origin of the fraud)"` for FR `"à l’origine de la fraude"`, but silently omits FR's narrower `"norme de conduite professionnelle"` (standard of professional conduct), leaving only broader EN `"professional standard"`.
4. **`CC-380.2-1.defLinks` (`wrong`, Pattern 19)**: Links `CC-2-PROP` (`s. 2` `"property"` / `"biens ou propriété"`, which inclusively reaches personal property, converted property, and stamps) for `"real property"` (`"les biens immeubles"`), contradicting the statutory restriction to real property (title deeds to land are already covered by `CC-2-VS`).
5. **`CC-380.2-3-VARY.statement` (`wrong`)**: Omits `"for any reason"` (`"pour quelque raison"`) from the inability-to-act branch despite `conditions[0]` retaining it; omits `"at any time"` (`"à tout moment"`, which in FR expressly modifies `modifier` as well as `requérir`); omits the expiry reservation carried on `CC-380.2-3-APPEAR`; and embeds Pattern 95 editorial meta-commentary (`"This post-hearing variation power is scoped separately..."`).
6. **`CC-380.3-SAVING.actor` (`wrong`) & `CC-380.4-SAVING.actor` (`wrong`)**: Restricts actor to `"the sentencing court"`, whereas `S.C. 2015, c. 13, ss. 38–39` continue `"Section 380.3 [380.4] of the Act"` for requests/filings before `"the court"`, and the saved pre-repeal texts (`S.C. 2011, c. 6, s. 4`) expressly cover `s. 730` discharging courts, victims (`380.3(4)`), community declarants (`380.4(2)`), and the clerk of the court (`380.4(3)`).
7. **`CC-380.3-SAVING.overrides` (`wrong`) & `CC-380.4-SAVING.overrides` (`wrong`)**: Both `exception` edges quote `"Repealed, 2015, c. 13, s. 11"` (the C-46 repeal marker, which supplies no operative rule) rather than the operative saving text in `S.C. 2015, c. 13, ss. 38–39`.

### 2. Contestable Fields & Escalations (12)
1. **`CC-380.1-1-C.{statement, conditions}` (*R. v. Daoust* escalation)**: Leads with broader EN `"involved a large number of victims"` and relegates narrower FR `"a causé des dommages à un nombre élevé de victimes"` to parentheses without resolving or escalating shared meaning.
2. **`CC-380.1-1-D.{statement, conditions}` (*R. v. Daoust* escalation)**: Leads with broader EN `"high regard"` and relegates narrower FR `"a indûment tiré parti de la réputation d’intégrité"` to parentheses (contrasting with `380.1(2)` FR `"statut ou sa réputation"`).
3. **`CC-380.1-1-E.statement` (*R. v. Daoust* escalation)**: Quotes both EN `"professional standard ... subject-matter of the offence"` and FR `"norme de conduite professionnelle ... à l’origine de la fraude"` without resolving or escalating across `ss. 380, 382, 382.1, 400`.
4. **`CC-380.1-3.conditions` (scope escalation + Pattern 95)**: `conditions[0]` asserts flatly that `"it does not require that the sentence was determined under section 380.1"`, resolving an ambiguous anaphoric phrase (`"The court"` / `"the sentence"` inside `s. 380.1`, alongside `s. 726.2`) without escalation.
5. **`CC-380.2-1.{statement, conditions}` (*R. v. Daoust* escalation + Pattern 95)**: Silently adopts EN `"becoming or being a volunteer in any capacity"` without noting FR `"de chercher, d’accepter ou de garder un emploi ou un travail bénévole"`, adds `"whether or not any such other punishment is imposed..."` for `"may be imposed"` / `"applicables en l’espèce"`, and embeds editorial commentary in `statement`.
6. **`CC-380.2-3-APPEAR.statement` (expiry escalation + Pattern 95)**: Reserves whether `s. 380.2(3)` reaches an expired order without formally escalating, and embeds Pattern 95 meta-commentary.
7. **`CC-380.3-SAVING.statement` & `CC-380.4-SAVING.statement` (Marked Gap #2)**: Do not explicitly note as a Marked Gap that the substantive pre-repeal rules of `ss. 380.3(1)–(5)` and `380.4(1)–(3)` (`S.C. 2011, c. 6, s. 4`) are unencoded.
8. **`CC-380-2.defLinks` (bilingual definition escalation)**: FR `s. 380(2)` uses Part X defined term `"marchandises"` (`CC-379`), while EN uses `"merchandise"` rather than `"goods"` and closes with `"or anything that is offered for sale to the public"`.

### 3. Gap Calls (3)
- Unencoded substantive pre-repeal rules of `ss. 380.3(1)–(5)` and `380.4(1)–(3)` (`S.C. 2011, c. 6, ss. 4–5`).
- Case law on whether `s. 380.2(3)` reaches a prohibition order whose `s. 380.2(2)` duration has expired.
- External provisions incorporated or referenced (`C-46` ss. `380(1)`, `382`, `382.1`, `400`, `718.2`, `726.2`, `730`, and Part XXVII `s. 787(1)` summary-conviction penalty ceiling).

## Corporate, Tax, Securities & Commercial Insolvency Intersections

- **Securities & corporate governance intersections:** This block governs Criminal Code (`C-46`) Part X fraud sentencing and market/mail fraud (`ss. 379, 380(2), 380.1, 380.2, 381`). Subsection `380(2)` criminalizes deceitfully affecting the `"public market price of stocks, shares, merchandise or anything that is offered for sale to the public"`, and `s. 380.1` (`(1)`, `(1.1)`, `(2)`) explicitly integrates sentencing for Criminal Code corporate/capital-markets offences — fraudulent stock-exchange manipulation (`s. 382`), prohibited insider trading (`s. 382.1`), and false prospectuses/accounts (`s. 400`) — including market/investor-confidence aggravation (`s. 380.1(1)(b)`), professional/licensing non-compliance (`s. 380.1(1)(e)`), and the strict `>$1,000,000` aggravator (`s. 380.1(1.1)`). Through `CC-2-PERSON` (`s. 2` `"organization"`), corporate/organizational offenders and victims fall within the regime alongside CBCA corporate officer/director liability and provincial Securities Acts' market-manipulation, insider-trading, and prospectus-misrepresentation prohibitions. Prohibition orders under `s. 380.2(1)` restrict employment or volunteer roles involving authority over `"real property, money or valuable security"` (intersecting with corporate treasury, fiduciary, and financial-instrument roles). No direct ITA, ETA, or BIA provisions are modified.

## Against Prior Runs

- **Prior runs recorded in `docs/rules-blocks.json`:**
  1. `second-reading` by Steward (`richardsondx`, 2026-12-19, PR #1681 review 6424904663): focused bilingual reread of the revised `380.2(3)` court condition (`CC-380.2-3-APPEAR`, `CC-380.2-3-VARY`), approved with `"Required checks still apply"` and `"Case law"` not checked.
  2. `adversarial` by `OpenAI Codex, GPT-6 Luna` (2026-12-19, `openai-codex-gpt-6-luna-2026-12-19.json`): judged all 23 rules (184 fields), reporting 10 `wrong` fields (`CC-380.1-1.kind`, all 5 penalty `.actor` fields, and `CC-380.1-1-C.{statement, conditions}`, `CC-380.1-1-D.{statement, conditions}`).
- **Earlier runs' not-checked items this run covered:** Executed the full mechanical/Lean suite left unattested by Steward's targeted approval (`check_golden.py --committed-only`, `check_counts.py`, `rules_cc-fraud-sentencing-orders.py`, `accounting.py`, and `lake env lean CaLaw/Rules/CcFraudSentencingOrders.lean`), and evaluated all 23 rules end-to-end.
- **Disagreements with prior Layer 5 run (`openai-codex-gpt-6-luna-2026-12-19.json`):**
  - **Agreements on defects:** Both runs independently found `CC-380.1-1.kind` = `wrong` (`duty`, not `saving`), all 5 penalty `.actor` fields (`CC-380-2`, `CC-380.2-4-A`, `CC-380.2-4-B`, `CC-381-A`, `CC-381-B`) = `wrong` under Pattern 46, and flagged the *R. v. Daoust* EN/FR divergences in `CC-380.1-1-C` and `CC-380.1-1-D`.
  - **Severity difference (`contestable` vs `wrong` on 4 fields):** `CC-380.1-1-C.{statement, conditions}` and `CC-380.1-1-D.{statement, conditions}` — prior run marked `wrong`; this run marks `contestable` with Layer 6 escalations because the rules already surface the French text parenthetically rather than silently omitting it.
  - **Additional findings in this run (16 fields where prior run marked `ok`):**
    - `CC-380.1-1.statement`: `wrong` (this run) vs `ok` (prior)
    - `CC-380.1-1-E.conditions`: `wrong` (this run) vs `ok` (prior); `CC-380.1-1-E.statement`: `contestable` (this run) vs `ok` (prior)
    - `CC-380.1-3.conditions`: `contestable` (this run) vs `ok` (prior)
    - `CC-380.2-1.defLinks`: `wrong` (this run) vs `ok` (prior); `CC-380.2-1.{statement, conditions}`: `contestable` (this run) vs `ok` (prior)
    - `CC-380.2-3-VARY.statement`: `wrong` (this run) vs `ok` (prior); `CC-380.2-3-APPEAR.statement`: `contestable` (this run) vs `ok` (prior)
    - `CC-380.3-SAVING.{actor, overrides}`: `wrong` (this run) vs `ok` (prior); `CC-380.3-SAVING.statement`: `contestable` (this run) vs `ok` (prior)
    - `CC-380.4-SAVING.{actor, overrides}`: `wrong` (this run) vs `ok` (prior); `CC-380.4-SAVING.statement`: `contestable` (this run) vs `ok` (prior)
    - `CC-380-2.defLinks`: `contestable` (this run) vs `ok` (prior)

## Not Checked

- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

*(The French official text in `fra/lois/C-46.xml` and `annual-statutes-lois-annuelles/fr/2015/2015-c13_F.XML` was substantively checked across all 23 rules.)*

## Bottom Line

Layer 0–2 mechanical checks, `accounting.py` (0 unaccounted items), and `lake env lean CaLaw/Rules/CcFraudSentencingOrders.lean` all pass cleanly. Substantive bilingual verification across all 23 rules (184 fields) confirms 158 `ok` fields, **14 `wrong`** fields (`CC-380.1-1.{kind, statement}`, all 5 penalty `.actor` fields under Pattern 46, `CC-380.1-1-E.conditions`, `CC-380.2-1.defLinks`, `CC-380.2-3-VARY.statement`, and `CC-380.3-SAVING` / `CC-380.4-SAVING` `.actor` and `.overrides`), and **12 `contestable`** fields across 7 formal Layer 6 escalations. These findings travel in this verification-only PR; any rule fixes belong in a separate follow-up PR.
