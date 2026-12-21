# Cross-family judging run · `cc-maritime-property-boundaries`

- **Block:** `cc-maritime-property-boundaries` (*Maritime, buildings and boundary offences*, Criminal Code Part XI, ss. 438–443)
- **Layer:** `cross-family-judge` (Layer 4; drafter's family recorded on `main` in `docs/rules-blocks.json` at `verifications[0].who` as `OpenAI Codex GPT-6 family`, which differs from `Google Gemini`)
- **Model family and version:** `Google Gemini` (Gemini Hydrogen High runner + isolated Gemini Pro Orchestrator Neon statutory advisor subagent)
- **Date:** `2026-12-19`
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, `C-46.xml` EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` / FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`, EN/FR `lims:pit-date` `2026-07-18`, `lims:current-date` `2026-07-21`; applicable intervals `[2019-09-19, open)` for `S.C. 2019, c. 25, ss. 166–169` amended provisions (`438(1)`, `439(2)`, `440`, `441`, `443(1)`, and `s. 787(1)` via `s. 316`) and `[2003-01-01, open)` for `438(2)`, `439(1)`, `442`, `443(2)`, with pre-`2019-09-19` offences governed by prior text under *Interpretation Act* s. 43(d)–(e) (and `2019, c. 25, s. 360` for summary limitation periods).
- **Statement hash:** `stmt-671411fd` (claim `#1461`; child brief hash `stmt-3369abb4`)
- **Raw verdicts artifact:** [google-gemini-2026-12-19.json](google-gemini-2026-12-19.json) (SHA-256 `d84a6e5448c480d4577588350f849a4671c13c7c472112963f443042a6600919`)

## Scope

- **Rules judged:** `24` of `24` rules in `results/cc-maritime-property-boundaries-rules.json` (C-46 ss. 438–443).
- **Fields judged:** `192` of `192` rule-fields (`24 × 8`: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`), plus verbatim `quote` verification and bilingual EN/FR *R. v. Daoust* / *Interpretation Act* ss. 8.1–8.2 check.
- **Note on focus areas:** No corporate tax (`ITA`), excise tax (`ETA`), `CBCA`, provincial Securities Acts, or insolvency (`BIA`) provisions fall inside this Criminal Code Part XI slice (the only corporate/Crown scope link is `C-46 s. 2` `CC-2-PERSON`, which includes Her Majesty and an organization).

## Mechanical layers (Layers 0–2)

- `python3 tools/check_golden.py --committed-only`: **PASSED** (`GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`).
- `python3 tools/check_counts.py`: **PASSED** (`COUNTS CHECK PASSED: counts.json agrees with every recountable CSV`).
- `python3 tools/rules_cc-maritime-property-boundaries.py`: **PASSED** (`C-46 cc-maritime-property-boundaries: 24 rules {'applicationGate': 2, 'penalty': 10, 'prohibition': 11, 'saving': 1}; 1 edges (0 resolved, 1 marked unencoded); 17 definition links; 45 prose conditions; 1 combinations; 16 golden theorems; all quote, override-words and section checks pass`).
- `python3 tools/accounting.py --rules results/cc-maritime-property-boundaries-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: **PASSED** (`accounting: 24 rules, 0 unaccounted items`).
- `python3 tools/comparators.py --rules results/cc-maritime-property-boundaries-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml`: **not-applicable** (`comparator accounting: 0 formula rules, 0 unaccounted items`).
- `boundary.py` / `Properties`: **not-applicable** (prose slice; 0 typed formulas).
- `"$LEANLAWBAR_LAKE_SHIM" env lean CaLaw/Rules/CcMaritimePropertyBoundaries.lean`: **PASSED** (exit `0`; `0` `sorry` or `native_decide` in `CaLaw/` or `Rules/`).

## Defect summary

- **Overall:** `5` of `24` rules (`CC-438-1-a`, `CC-438-1-b`, `CC-438-2`, `CC-439-2`, `CC-443-1-b`) are `ok` on all `8` fields. Across `192` fields: **`141` `ok`**, **`28` `wrong`**, **`18` `missing`**, **`5` `contestable`** (`51` non-`ok` field verdicts across `19` rules).
- **By field and class:**
  - `kind` (`21 ok`, `2 wrong`, `0 missing`, `1 contestable`):
    - `wrong` ×2: `CC-443-2-a`, `CC-443-2-b` (`applicationGate` with `overrides: []` instead of disjunctive branches of the s. 443(2) surveyor exemption/saving).
    - `contestable` ×1: `CC-443-2` (`saving` matching XML marginal note `"Saving provision"` / `"Réserve"` vs `exemption` under `docs/rule-shape.md`).
  - `actor` (`10 ok`, `13 wrong`, `0 missing`, `1 contestable`):
    - `wrong` ×10 (Error Pattern 46): all 10 `penalty` rules (`CC-438-1-INDICTABLE`, `CC-438-1-SUMMARY`, `CC-439-2-a`, `CC-439-2-b`, `CC-440-a`, `CC-440-b`, `CC-441-a`, `CC-441-b`, `CC-443-1-INDICTABLE`, `CC-443-1-SUMMARY`) name `"the sentencing court"` instead of `"Every person"` / `"quiconque"`.
    - `wrong` ×3: `CC-443-2`, `CC-443-2-a`, `CC-443-2-b` name `"the court determining guilt"` instead of `"a land surveyor"` (`"A land surveyor does not commit..."` / `"Un arpenteur..."`).
    - `contestable` ×1: `CC-441-SEVERANCE` (`"every person"` without possession/occupation vs marginal note `"Occupant injuring building"` / `"Occupant qui détériore un bâtiment"`).
  - `statement` (`14 ok`, `4 wrong`, `6 missing`, `0 contestable`):
    - `wrong` ×4: `CC-440` (`"natural protection for it"` misdirects antecedent to `"public harbour"` instead of `"such a bar"` / `"cette barre"`); `CC-441-BUILDING` (misapplies *Interpretation Act* s. 8.2 to bijural `"mortgagee, a hypothecary creditor"` vs `"créancier hypothécaire"`, misquoting FR); `CC-441-SEVERANCE` (drops FR `"ou d’un bien en propriété franche"` and misapplies *I-21* s. 8.2); `CC-442` (narrows `"anything planted or set up"` / `"une chose plantée ou posée"` to `"an object"`).
    - `missing` ×6: all 5 summary `penalty` rules (`CC-438-1-SUMMARY`, `CC-439-2-b`, `CC-440-b`, `CC-441-b`, `CC-443-1-SUMMARY`) omit the default penalty measure and fail to mark external `s. 787(1)` (`docs/rule-shape.md` Marked Gaps #2); `CC-439-1` silently omits the case-law mens rea gap (and external `s. 787(1)` measure).
  - `conditions` (`13 ok`, `8 wrong`, `0 missing`, `3 contestable`):
    - `wrong` ×5: all 5 summary `penalty` rules (`CC-438-1-SUMMARY`, `CC-439-2-b`, `CC-440-b`, `CC-441-b`, `CC-443-1-SUMMARY`) carry circular precondition `"The person is convicted summarily..."` for `"is punishable on summary conviction if prosecuted summarily"`.
    - `wrong` ×2: `CC-441-BUILDING` (`conditions[1]`) and `CC-441-SEVERANCE` (`conditions[0]`–`[1]`) impose `"in the shared statutory scope"` / `"in the shared case"` on bijural terms governed by *I-21* ss. 8.1–8.2, and `CC-441-SEVERANCE` `conditions[1]` omits FR `"toute chose qui y est ... incorporée"`.
    - `wrong` ×1: `CC-442` repeats `"An object"` / `"that object"` narrowing `"anything"` / `"une chose"`.
    - `contestable` ×3: `CC-440` (scope of `"knowingly"` across `conditions[1]`–`[2]`), `CC-443-2-a` (`"as it was before he took it up"` vs `"dans la position qu’elle occupait auparavant"`), `CC-443-2-b` (`"permanent record"` vs `"levé permanent"` in `conditions[4]`).
  - `amounts` (`24 ok`), `formula` (`24 ok`).
  - `overrides` (`23 ok`, `1 wrong`, `0 missing`, `0 contestable`):
    - `wrong` ×1: `CC-443-2` encodes unencoded prose target `"protection from the subsection 443(1) offence in the specified land surveyor operations"` (`targetEncoded: false`) instead of encoded `"443(1)(b)"` (`CC-443-1-b`, `targetEncoded: true`).
  - `defLinks` (`12 ok`, `0 wrong`, `12 missing`, `0 contestable`):
    - `missing` ×10 (Error Pattern 17): all 10 `penalty` rules have `defLinks: []`, omitting `"CC-2-PERSON"`.
    - `missing` ×2: `CC-443-1-a` silently omits s. 2 `"municipality"` / `"municipalité"`, and `CC-443-2-b` silently omits s. 2 `"highway"` / `"voie publique"` (neither linked nor marked in `statement`).

## Gap calls (5)

1. `C-46 s. 787(1)` default summary conviction penalty measure ($5,000 / 2 years less a day) and `S.C. 2019, c. 25, s. 360` / `I-21 s. 43(d)–(e)` transition.
2. Unencoded `C-46 s. 2` definitions: `wreck` / `épave` (`CC-438-2`), `dwelling-house` / `maison d’habitation` (`CC-441-BUILDING`), `municipality` / `municipalité` (`CC-443-1-a`), and `highway` / `voie publique` (`CC-443-2-b`).
3. Unencoded Part XI general defences: `s. 429(2)` colour of right / legal justification or excuse (`CC-429-2` in `cc-mischief-general`, applicable to ss. 430–446) and `s. 429(3)`.
4. Case-law mens rea / fault classification for `s. 439(1)` (`CC-439-1`), which has no express mental-element word.
5. External statutory/provincial-law dependencies: *Department of Transport Act* (`T-18`, ss. 2–3) for `"Minister of Transport"`, and provincial property/civil-rights law via *Interpretation Act* ss. 8.1–8.2 for `s. 441`.

## Escalations (4)

1. **`CC-441-SEVERANCE`**: Whether `"of which they are in possession or occupation"` / `"dont il a la possession ou l’occupation"` modifies only `"a dwelling-house or other building"` (literal syntax) or also restricts the severance branch (marginal note `"Occupant injuring building"` / `"Occupant qui détériore un bâtiment"` and definite articles).
2. **`CC-443-2`**: Whether `s. 443(2)` (`"A land surveyor does not commit an offence under subsection (1) where..."`) is `exemption` (`docs/rule-shape.md` functional definition) or `saving` (XML marginal note `"Saving provision"` / `"Réserve"`, matching `CC-430-6`/`CC-430-7`).
3. **`CC-443-2-a`**: *R. v. Daoust* shared meaning of EN `"carefully replaces it as it was before he took it up"` vs FR `"la replace soigneusement dans la position qu’elle occupait auparavant"`.
4. **`CC-443-2-b`**: *R. v. Daoust* shared meaning of EN `"permanent record ... sufficient to permit that position to be ascertained"` vs FR `"levé permanent suffisamment précis pour permettre d’en déterminer l’emplacement"`.

## Disagreements with prior runs

The sole prior run on `main` (`second-reading-final.md`, OpenAI Codex GPT-6 family, same family as drafter) passed **`168/168` fields and `24/24` rules**. This cross-family run agrees on `CC-438-1-a`, `CC-438-1-b`, `CC-438-2` (all 8 fields `ok`, with gap calls noted), `CC-439-2`, and `CC-443-1-b`, and disagrees on all **`51` non-`ok` field verdicts across the other `19` rules**:
- `kind`: `CC-443-2` (`contestable` vs Pass), `CC-443-2-a` (`wrong` vs Pass), `CC-443-2-b` (`wrong` vs Pass).
- `actor`: all 10 `penalty` rules (`wrong` Pattern 46 vs Pass), `CC-443-2`, `CC-443-2-a`, `CC-443-2-b` (`wrong` vs Pass), and `CC-441-SEVERANCE` (`contestable` vs Pass).
- `statement`: `CC-440`, `CC-441-BUILDING`, `CC-441-SEVERANCE`, `CC-442` (`wrong` vs Pass), plus `CC-439-1` and the 5 summary `penalty` rules (`missing` vs Pass).
- `conditions`: 5 summary `penalty` rules, `CC-441-BUILDING`, `CC-441-SEVERANCE`, `CC-442` (`wrong` vs Pass), plus `CC-440`, `CC-443-2-a`, `CC-443-2-b` (`contestable` vs Pass).
- `overrides`: `CC-443-2` (`wrong` vs Pass).
- `defLinks`: all 10 `penalty` rules (`missing` `CC-2-PERSON` vs Pass), plus `CC-443-1-a` and `CC-443-2-b` (`missing` unmarked s. 2 definitions vs Pass).

**Earlier `notChecked` items covered by this run:** Reviewed the statutory and *Interpretation Act* ss. 8.1–8.2 / *R. v. Daoust* framing of the reserved bilingual property, restoration, and record provisions; checked statutory fault elements and penalty liability/structure (catching Pattern 46 and unmarked `s. 787(1)`); and verified `I-21 s. 43` and `2019, c. 25, s. 360` at the pinned `2026-07-18` consolidation.

## Not checked

- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

## Bottom line

Do **not** treat this block as clean for Layer 4 without remediation: while all Layer 0–2 mechanical checks pass, this independent cross-family run finds **`28` `wrong`**, **`18` `missing`**, and **`5` `contestable`** field verdicts across `19` of `24` rules (principally Error Pattern 46 and missing `CC-2-PERSON` on all `10` penalty rules, circular conditions and unmarked `s. 787(1)` measures on the `5` summary penalty rules, *Interpretation Act* s. 8.2 bijuralism errors and French omissions in `s. 441`, `CC-443-2`/`2-a`/`2-b` kind/actor/override-target errors, `CC-440` `"for it"` antecedent error, `CC-442` `"an object"` narrowing, and unmarked external gaps in `CC-439-1`, `CC-443-1-a`, and `CC-443-2-b`). No rules were edited in this verification PR.
