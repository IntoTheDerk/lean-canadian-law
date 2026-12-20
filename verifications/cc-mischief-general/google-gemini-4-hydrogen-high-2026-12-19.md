# Cross-Family Judge Verification: `cc-mischief-general`

- **Block:** `cc-mischief-general` — *Mischief and Part XI interpretation*, Criminal Code (`C-46`), Part XI, ss. 428, 429, and 430 (including all operative subdivisions)
- **Layer:** `cross-family-judge` (Layer 4; `docs/rules-blocks.json` on `upstream/main` records the prior run as `"Separate blind Steward reviewer, OpenAI Codex GPT-6 family, same family as drafter"`, so the drafter's model family is recorded on `main` as `OpenAI Codex GPT-6 family`, which differs from `Google Gemini`)
- **Same family as drafter?** No
- **Reviewer of record:** independent cross-family lawyer agent, `Google Gemini (Gemini 4 Hydrogen High; independent batch reviews on Orchestrator Neon)`
- **Date:** 2026-12-19
- **Statement hash:** `stmt-671411fd` (verified in `docs/rules-blocks.json`, claim issue `#1450`; note that the static brief at `https://law.nshipyard.com/b/cc-mischief-general/agent.txt` lists `stmt-ecc15922`, whereas `docs/rules-blocks.json` on `upstream/main` records `stmt-671411fd`)
- **Source version:** Criminal Code (`C-46`), Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"` (consolidation `2026-07-22`); EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`. Supporting C-51 Schedule Article 1 checked at `src-data/laws-lois-xml/{eng/acts,fra/lois}/C-51.xml` (`lims:pit-date="2019-06-21"`). Amending statutes `2017, c. 23`, `2018, c. 29, s. 51`, and `2019, c. 25, s. 162` checked for commencement/transitional limits.
- **Method:** Blind field-by-field bilingual (EN/FR) review against the pinned `C-46.xml` files (`src-data/laws-lois-xml/eng/acts/C-46.xml` and `src-data/laws-lois-xml/fra/lois/C-46.xml`), `docs/rule-shape.md`, `docs/design-plan.md`, and `docs/error-patterns.md`, executed in two bounded 22-rule batches (`CC-428`–`CC-430-4.101-a` and `CC-430-4.101-b`–`CC-430-8`) prior to reading any earlier run's raw verdicts. Every verdict anchor was mechanically verified as a verbatim substring of the normalized EN/FR `<Body>` XML (**0 anchor failures**). No rules or earlier verification files were edited.

## Scope & Mechanical Layers

- **Rules judged:** 44 of 44 encoded rules (`results/cc-mischief-general-rules.json`); all operative subdivisions of ss. 428–430 are present (**0 scope omissions**).
- **Fields judged:** 352 of 352 (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`)
- **Lean slice check:** `lake env lean CaLaw/Rules/CcMischiefGeneral.lean` — PASS (exit 0)
- **Lean full build:** `lake build CaLaw` — PASS (257 jobs, exit 0)
- **Sorry / native_decide check:** `rg -n '\b(sorry|native_decide)\b' CaLaw/ Rules/` — PASS (0 matches)
- **Block checker:** `python3 tools/rules_cc-mischief-general.py` — PASS (`C-46 cc-mischief-general: 44 rules {'applicationGate': 6, 'definition': 8, 'penalty': 18, 'prohibition': 10, 'saving': 2}; 4 edges (0 resolved, 4 marked unencoded); 51 definition links; 78 prose conditions; 4 combinations; 16 golden theorems; all quote, override-words and section checks pass`)
- **Golden check:** `python3 tools/check_golden.py --committed-only` — PASS (`GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced`)
- **Counts check:** `python3 tools/check_counts.py` — PASS (`COUNTS CHECK PASSED`)
- **Accounting:** `python3 tools/accounting.py --rules results/cc-mischief-general-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml` — Exit 1 with **1 known documented false positive** in `docs/rules-blocks.json` (`CC-430-4.11 [amounts/N1] dollar amount $1,000` already encoded in descendant `CC-430-4.11-a-i`).
- **Comparators:** `python3 tools/comparators.py --rules results/cc-mischief-general-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml` — PASS (`comparator accounting: 0 formula rules, 0 unaccounted items`)
- **Boundary & properties:** `not-applicable` (prose-only rules; `comparators: "not-applicable"`, `boundary: "not-applicable"`, `properties: "not-applicable"`)
- **CBCA / Securities Act intersection:** None identified in this Criminal Code Part XI mischief block.

## Summary & Tally

- **Rules all `ok`:** 4 / 44 (`CC-428`, `CC-429-1`, `CC-430-4.101`, `CC-430-8`)
- **Rules with findings:** 40 / 44
- **Field verdicts (352):** **240** `ok`, **42** `wrong`, **30** `missing`, **40** `contestable`
- **Bilingual pass (*R. v. Daoust*):** 25 `agree`, 11 `diverge-shared-meaning`, 8 `diverge-escalate` (`CC-429-2`, `CC-430-4.1-a`, `CC-430-4.1-b`, `CC-430-4.101-c`, `CC-430-5.1`, `CC-430-5.1-a`, `CC-430-5.1-b`, `CC-430-7`)

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `kind` | 38 | 4 | 0 | 2 |
| `actor` | 18 | 24 | 0 | 2 |
| `statement` | 21 | 4 | 0 | 19 |
| `conditions` | 23 | 9 | 0 | 12 |
| `amounts` | 44 | 0 | 0 | 0 |
| `formula` | 44 | 0 | 0 | 0 |
| `overrides` | 35 | 1 | 4 | 4 |
| `defLinks` | 17 | 0 | 26 | 1 |

## Findings

### `wrong` (42)

1. **Pattern 46 (`actor` on penalty & offence/saving rules, ×24):**
   - **18 `penalty` rules** (`CC-430-2`, `CC-430-3-a`, `CC-430-3-b`, `CC-430-4-a`, `CC-430-4-b`, `CC-430-4.1-a`, `CC-430-4.1-b`, `CC-430-4.11-a-i`, `CC-430-4.11-a-ii`, `CC-430-4.11-a-iii`, `CC-430-4.11-b`, `CC-430-4.11-c`, `CC-430-4.2-a`, `CC-430-4.2-b`, `CC-430-5-a`, `CC-430-5-b`, `CC-430-5.1-a`, `CC-430-5.1-b`) plus **`CC-430-4.11`** name `"the court determining guilt or imposing punishment"` as `actor`, whereas the enacted text places guilt and liability on `"Every one who commits mischief..."` / `"Everyone who commits mischief..."` (`"Quiconque commet un méfait..."`).
     - *Anchor (EN, s. 430(2)):* `"Every one who commits mischief that causes actual danger to life is guilty of an indictable offence and liable to imprisonment for life."`
   - **`CC-430-6` & `CC-430-7` (`actor`, ×2)** name `"the court determining guilt"`, and **`CC-430-6-a`, `CC-430-6-b`, `CC-430-6-c` (`actor`, ×3)** name `"the court determining guilt or imposing punishment"`, whereas ss. 430(6) and 430(7) address `"No person"` / `"he"` (`"Nul"` / `"il"`, matching `CC-2-PERSON` in `defLinks`), and s. 430(6) imposes no punishment.
     - *Anchor (EN, s. 430(6)):* `"No person commits mischief within the meaning of this section by reason only that"`
2. **Misclassified `kind` (`kind`, ×4):**
   - **`CC-430-4.11`:** Encoded as `applicationGate`, whereas the s. 430(4.11) chapeau directly declares hybrid criminal guilt and penalty liability (`penalty` chapeau or `prohibition`, not a gate fixing when another rule applies).
     - *Anchor (EN, s. 430(4.11)):* `"is guilty of an indictable offence or an offence punishable on summary conviction and is liable,"`
   - **`CC-430-6-a`, `CC-430-6-b`, `CC-430-6-c`:** Encoded as `applicationGate`, whereas paragraphs `(a)–(c)` are the three disjunctive branches of s. 430(6)'s `saving` rule.
     - *Anchor (EN, s. 430(6)(a)):* `"he stops work as a result of the failure of his employer and himself to agree on any matter relating to his employment;"`
3. **Pattern 52 ranged override (`overrides`, ×1):**
   - **`CC-429-2`:** Collapses `"sections 430 to 446"` into a single `targetEncoded = false` edge (`"offences under sections 430 to 446"`), omitting `exception` edges (`targetEncoded = true`) to the encoded s. 430 offences in this slice alongside an external edge for `"sections 431 to 446"`.
     - *Anchor (EN, s. 429(2)):* `"A person shall not be convicted of an offence under sections 430 to 446 if they act with legal justification or excuse or colour of right."`
4. **Definition / illustrative narrowing & chapeau omissions (`statement`, ×4):**
   - **`CC-430-4.101-b`, `CC-430-4.101-c`, `CC-430-4.101-d`:** Pattern 102 narrows class-wide `"such a building or structure"` (`"un tel bâtiment ou une telle structure"`) to `"that building or structure"`; Pattern 89 drops illustrative statutory expansions (`daycare centre`/`garderie` in `(b)`, `playground`/`terrain de jeu` in `(c)`); Pattern 40 drops the object-association referent (`"associated with that institution"` vs `"lié à un établissement d’enseignement"`, `"associated with such an activity or event"`, `"associated with that residence"` vs `"lié à une telle résidence"`) into bare `"an associated object"`.
     - *Anchor (EN, s. 430(4.101)(b)):* `"as an educational institution — including a school, daycare centre, college or university —, or an object associated with that institution located in or on the grounds of such a building or structure;"`
   - **`CC-430-4.11`:** Omits `"is guilty of an indictable offence or an offence punishable on summary conviction and is liable"`, replaces `"in or on the grounds of such a building or structure"` with `"in or on the premises"`, and drops `"to honour"` and `"who were killed or"`.
     - *Anchor (EN, s. 430(4.11)):* `"primarily serves as a monument to honour persons who were killed or died as a consequence of a war, including a war memorial or cenotaph, or an object associated with honouring or remembering those persons that is located in or on the grounds of such a building or structure, or a cemetery is guilty of an indictable offence or an offence punishable on summary conviction and is liable,"`
5. **Narrowed, truncated, or placeholder conditions (`conditions`, ×9):**
   - **`CC-430-4.11` & `CC-430-4.11-a-i..iii`, `4.11-b`, `4.11-c` (×6):** All six rules share the `MEMORIAL` string, which drops `"to honour"` (`"érigé en l’honneur"`) and `"who were killed or"` (`"tuées ou"`), compresses `"an object associated with honouring or remembering those persons"` / `"un objet servant à honorer ces personnes ou à en rappeler le souvenir"` to `"an associated commemorative object"`, and applies Pattern 102 `"that building or structure"` in place of `"such a building or structure"`.
   - **`CC-430-6` & `CC-430-7` (×2):** Narrow statutory `"by reason only that"` / `"par le seul fait que"` to `"The sole basis asserted"` / `"The sole asserted basis"` (Pattern 23); `CC-430-7` also omits the EN/FR `"attends at"` vs `"se trouve dans"` and `"dwelling-house or place"` vs `"un lieu, notamment une maison d’habitation"` divergences in the affected condition (Patterns 24/74).
   - **`CC-430-6-c` (×1):** Uses an unanchored placeholder (`"the named collective action"`) for `"a combination of workmen or employees"` (`"une entente d’ouvriers ou d’employés"`) and drops `"as workmen or employees"` (`"à titre d’ouvriers ou d’employés"`) (Patterns 32/38/89).

### `missing` (30)

1. **Pattern 17 (`defLinks` missing `CC-2-PERSON`, ×18):** `CC-430-3-a`, `CC-430-3-b`, `CC-430-4-a`, `CC-430-4-b`, `CC-430-4.1-a`, `CC-430-4.1-b`, `CC-430-4.11`, `CC-430-4.11-a-i`, `CC-430-4.11-a-ii`, `CC-430-4.11-a-iii`, `CC-430-4.11-b`, `CC-430-4.11-c`, `CC-430-4.2-a`, `CC-430-4.2-b`, `CC-430-5-a`, `CC-430-5-b`, `CC-430-5.1-a`, `CC-430-5.1-b` all omit `CC-2-PERSON` despite opening with `"Every one"` / `"Everyone"` (`"Quiconque"`), inconsistent with sibling `CC-430-2` and `CC-430-5.1`.
2. **Pattern 17 (`defLinks` missing `CC-429-1`, ×8):** `CC-430-1-a..d` and `CC-430-1.1-a..d` omit `CC-429-1` (encoded as `kind = "definition"` in this slice, deeming reckless causation to constitute `"wilfully"` / `"volontairement"` for Part XI).
3. **Patterns 36/101 & 48 (`overrides` empty, ×4):** `CC-430-4.11` (under its encoded `kind = "applicationGate"`) and `CC-430-6-a..c` carry `overrides = []`.

### `contestable` (40)

- **`kind` (×2):** `CC-429-3-a`, `CC-429-3-b` (`applicationGate` vs `saving` for `"does not prevent him from being guilty"`).
- **`actor` (×2):** `CC-429-3-a`, `CC-429-3-b` (`"the court determining guilt"` vs `"a person"` with partial/total interest).
- **`statement` (×19):** `CC-429-2` (unmarked EN `"legal justification or excuse"` vs FR `"soit avec une justification, soit avec une excuse légale"`); `CC-430-1-d` (`"any person"` narrowed to `"someone"`); `CC-430-1.1-d` (`"person in the lawful use"` shifted to `"person’s lawful use"` + dropped `"computer"`); `CC-430-2` (unnoted FR `"pour la vie des gens"`); `CC-430-3-a`, `3-b` (detaches `"property"` from `"testamentary instrument"`, unmarked s. 2 gap & FR `"titre testamentaire"`); summary-conviction `penalty` rules `3-b`, `4-b`, `4.1-b`, `4.2-b`, `5-b`, `5.1-b` (recast `"is guilty of an offence punishable on summary conviction"` as prosecutorial `"may be prosecuted as a summary conviction offence"` without noting unencoded s. 787(1) penalty ceiling); `4.2-a` (abbreviates Convention title without marking C-51 Art. 1 gap); `4.101-a` (`"that worship"` vs `"religious worship"` + dropped examples); `5.1` (`"required act"` vs `"duty"`); `5.1-a` (omits FR `"susceptible de"`); `6-a..c` (`"sole basis asserted"` + dangling `"the exclusion"` + dropped `"own"` in `6-c`); `430-7` (omits `"at"` vs `"dans"` in `"attends at"` / `"se trouve dans"`, silently converts `"a dwelling-house or place"` / `"un lieu, notamment une maison d’habitation"` to `"other place"`, and omits marking s. 2 `"dwelling-house"` as unencoded).
- **`conditions` (×12):** `CC-429-2` (unmarked EN/FR justification/excuse asymmetry); `CC-430-1.1-d` (`"affected person’s lawful data use"`); `CC-430-2` (omits FR `"pour la vie des gens"`); `CC-430-3-a`, `3-b` (detaches `"property"` from `"testamentary instrument"`); `CC-430-4.1-a`, `4.1-b` (`HATE_MOTIVE` omits FR `"préjugés ou haine"`); `CC-430-5.1`, `5.1-a`, `5.1-b` (`LIKELY` omits FR `"susceptible de"`); `CC-430-6-a`, `6-b` (`"could not agree"` vs `"failure ... to agree"`, `"the bargaining agent"` vs `"a bargaining agent"`).
- **`overrides` (×4):** `CC-429-3-a`, `CC-429-3-b` (`applicationGate` with `overrides = []` vs non-citing general rule); `CC-430-6`, `CC-430-7` (unencoded tautological target `"protection from a mischief finding..."` with `targetEncoded = false` vs Pattern 52 encoded s. 430 targets).
- **`defLinks` (×1):** `CC-430-5.1` (whether `CC-429-1` should also be linked).

## Gap Calls (7) & Escalations (7)

- **Gap calls:** (1) `C-46` s. 2 `"testamentary instrument"` (EN `testamentary instrument`, FR s. 2 `acte testamentaire`, FR s. 430(3) `titre testamentaire`); (2) `C-46` s. 2 `"dwelling-house"` (`CC-430-7`); (3) `C-51` Schedule Article 1 `"cultural property"` (`CC-430-4.2-a`, `4.2-b`); (4) `C-46` s. 787(1) general summary conviction punishment (`3-b`, `4-b`, `4.1-b`, `4.2-b`, `5-b`, `5.1-b`); (5) `C-46` s. 727(1) notice of greater punishment (`4.11-a-ii`, `4.11-a-iii`); (6) unencoded Part XI offences in ss. 431–446 and external destruction/damage offences (`429-2`, `429-3-a..b`); (7) case-law/external concepts (`wilfully` direct intention, legal `duty`, `legal justification`/`excuse`/`colour of right`, `intent to defraud`, `actual danger to life`, Crown election under Interpretation Act s. 34(1)(a), `bargaining agent`).
- **Escalations (`ESC-1` to `ESC-7`):** Full Reading A / Reading B bases are recorded in the raw JSON for: (`ESC-1`) exact s. 430 target set for `CC-429-2` under Pattern 52; (`ESC-2`) `429(2)` bilingual `"legal justification or excuse"` vs `"une justification, soit avec une excuse légale"`; (`ESC-3`) `429(3)(a)–(b)` `kind` and `overrides`; (`ESC-4`) linking `CC-429-1` on `"wilfully"` rules; (`ESC-5`) `430(4.11)` chapeau `kind`/`overrides`; (`ESC-6`) `430(6)`/`(6)(a)–(c)`/`430(7)` encoded s. 430 targets vs prose saving targets; (`ESC-7`) unresolved *R. v. Daoust* bilingual divergences (`430(4.1)`, `430(4.101)(c)`, `430(5.1)`, `430(7)`).

## Disagreements with Prior Runs

Prior same-family runs by OpenAI Codex GPT-6 Steward (`verifications/cc-mischief-general/second-reading-final.md`, following initial findings `M1`–`M5` in `second-reading-initial.md`) passed **308/308 fields and 44/44 rules** (`P` on every field of every rule across Kind, Actor, Statement, Conditions, Edges, Definition links, Quote). This cross-family run agrees on only **4 rules all `ok`** (`CC-428`, `CC-429-1`, `CC-430-4.101`, `CC-430-8`) and **disagrees on 40 rules (112 non-`ok` field verdicts: 42 `wrong`, 30 `missing`, 40 `contestable`)**:
- Most notably, `second-reading-initial.md` (`M5`) explicitly directed narrowing `actor` on `429(2)` and `429(3)` to `"the court determining guilt"` and `second-reading-final.md` approved `"the court determining guilt or imposing punishment"` on all 18 `penalty` rules (violating Pattern 46), `applicationGate` on `430-4.11` and `430-6-a..c`, `targetEncoded = false` ranged/saving edges on `429-2` (Pattern 52), `430-6`, and `430-7`, `statement`/`conditions` compressions in `430-4.101-b..d`, `430-4.11`, `430-6`, `430-6-c`, and `430-7`, and the omission of `CC-2-PERSON` (×18) and `CC-429-1` (×8) in `defLinks`.
- **Earlier runs' `notChecked` items covered here:** Bilingual EN/FR comparison across all 44 rules (catching unnoted divergences in `429(2)`, `430(2)`, `430(3)`, `430(4.101)(b)/(d)`, `430(4.11)`, and `430(7)` plus missing `conditions` reserves in `430(4.1)`, `430(5.1)`, and `430(7)`); and inspection of `2017, c. 23`, `2018, c. 29, s. 51`, and `2019, c. 25, s. 162` for transitional/commencement limits.

## Not Checked

- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

*(French version was checked on all 44 rules.)*

## Bottom Line

Layer 0–2 mechanical checks pass (with the one documented Pattern-aware N1 false positive on `CC-430-4.11` `$1,000`), and all 44 rules cover the full operative scope of Criminal Code ss. 428–430. However, blind Layer 4 cross-family review finds **42 `wrong`**, **30 `missing`**, and **40 `contestable`** field verdicts across **40 of 44 rules**, plus **7 gap calls** and **7 Layer 6 escalations**. Raw verdicts: [google-gemini-4-hydrogen-high-2026-12-19.json](google-gemini-4-hydrogen-high-2026-12-19.json).
