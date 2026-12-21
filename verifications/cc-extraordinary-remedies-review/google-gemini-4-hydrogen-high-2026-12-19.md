# Cross-Family Judge Verification: `cc-extraordinary-remedies-review`

- **Block:** `cc-extraordinary-remedies-review` — *Extraordinary remedies review and appeals*, Criminal Code (`C-46`), Part XXVI, ss. 777–784 (Steward-approved split on retained claim `#1403` / claim `#1415`)
- **Layer:** `cross-family-judge` (Layer 4; `docs/rules-blocks.json` on `upstream/main` records the prior verification as `"Separate blind Steward reviewer, OpenAI Codex GPT-6 family, same family as drafter"`, which differs from `Google Gemini`)
- **Same family as drafter?** No
- **Reviewer of record:** independent cross-family lawyer agent, `Google Gemini` (Gemini Hydrogen High, with borderline statutory calls escalated to an isolated `Orchestrator (Neon)` subagent)
- **Date:** 2026-12-19
- **Statement hash:** `stmt-18be3d27` (recorded in `docs/rules-blocks.json` from claim issue `#1415`; computed child brief hash `stmt-82e7a3a7`)
- **Source version:** Criminal Code (`C-46`), Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"` (consolidation `2026-07-22`); EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`; checked with `2019-c25` (`S.C. 2019, c. 25, ss. 313, 407`, `s. 779(2)` in force `2019-12-18`) and `Interpretation Act` (`I-21`, ss. 43–44).
- **Method:** Blind field-by-field bilingual (EN/FR) review against the pinned `C-46.xml` files (`src-data/laws-lois-xml/eng/acts/C-46.xml` and `src-data/laws-lois-xml/fra/lois/C-46.xml`), `docs/rule-shape.md`, `docs/design-plan.md`, `docs/law-sources.md`, and `docs/error-patterns.md`, prior to reading any earlier run's raw verdicts. Every anchor in [google-gemini-4-hydrogen-high-2026-12-19.json](google-gemini-4-hydrogen-high-2026-12-19.json) was mechanically verified as a verbatim substring of the normalized EN/FR `<Body>` XML (**0 anchor failures**). No rules or earlier verification files were edited.

## Scope & Mechanical Layers

- **Rules judged:** 28 of 28 encoded rules (`results/cc-extraordinary-remedies-review-rules.json`), covering all 8 enacted sections (`ss. 777–784`)
- **Fields judged:** 224 of 224 (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`)
- **Block checker (`python3 tools/rules_cc-extraordinary-remedies-review.py`):** PASS — `C-46 cc-extraordinary-remedies-review: 28 rules {'applicationGate': 3, 'definition': 2, 'duty': 8, 'permission': 5, 'power': 5, 'prohibition': 5}; 3 edges (0 resolved, 3 marked unencoded); 7 definition links; 64 prose conditions; 3 combinations; 11 golden theorems` (`all quote, override-words and section checks pass`)
- **Lean slice check (`$LEANLAWBAR_LAKE_SHIM env lean CaLaw/Rules/ExtraordinaryRemediesReview.lean`):** PASS (exit 0)
- **Full Lean build (`$LEANLAWBAR_LAKE_SHIM build CaLaw`):** PASS (exit 0)
- **Sorry / `native_decide` scan (`rg -n "sorry|native_decide" CaLaw/ Rules/`):** CLEAN (0 matches)
- **Golden check (`python3 tools/check_golden.py --committed-only`):** PASS (`GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`)
- **Counts check (`python3 tools/check_counts.py`):** PASS (`COUNTS CHECK PASSED`)
- **Accounting (`python3 tools/accounting.py --rules results/cc-extraordinary-remedies-review-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`):** PASS (`accounting: 28 rules, 0 unaccounted items`)
- **Comparators (`python3 tools/comparators.py --rules results/cc-extraordinary-remedies-review-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml`):** PASS (`comparator accounting: 0 formula rules, 0 unaccounted items`)
- **Boundary & properties:** `not-applicable` (no typed formulas; 64 prose conditions across 28 rules remain marked debt under Design Plan v2, claim opened `2026-12-16`)
- **CBCA / Securities Act intersection:** None identified in this Criminal Code Part XXVI extraordinary-remedies review and appeals block.

## Summary & Tally

- **Rules all `ok`:** 15 / 28 (`CC-777-3`, `CC-777-4`, `CC-779-1-GENERAL-ORDER`, `CC-779-2`, `CC-780-ENFORCE`, `CC-781-1`, `CC-781-2`, `CC-782`, `CC-783`, `CC-784-1`, `CC-784-3-COURT-OF-APPEAL`, `CC-784-3-SUPREME-COURT`, `CC-784-4`, `CC-784-5-COURT-OF-APPEAL`, `CC-784-6`)
- **Rules with findings:** 13 / 28
- **Field verdicts (224):** **209** `ok`, **2** `wrong`, **9** `missing`, **4** `contestable`
- **Bilingual pass (*R. v. Daoust*):** 27 `agree`, 1 `diverge-shared-meaning` (`CC-779-1-SECURITY`: EN `"a deposit to be prescribed"` vs FR `"le dépôt prescrit"`), 0 `diverge-escalate`
- **Block-scope completeness:** Complete (all 8 enacted sections `ss. 777–784` in `C-46.xml` Part XXVI are active and encoded).

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `kind` | 27 | 0 | 0 | 1 |
| `actor` | 28 | 0 | 0 | 0 |
| `statement` | 27 | 0 | 1 | 0 |
| `conditions` | 24 | 1 | 1 | 2 |
| `amounts` | 28 | 0 | 0 | 0 |
| `formula` | 28 | 0 | 0 | 0 |
| `overrides` | 26 | 1 | 0 | 1 |
| `defLinks` | 21 | 0 | 7 | 0 |

## Findings

### `wrong` (2)

1. **`CC-779-1-SECURITY` (`779(1)`) — `conditions`:** Two defects: (a) `conditions[1]` truncates the `s. 2` defined term `"territorial division"` (`"circonscription territoriale"`) to `"division"`, inviting confusion with an institutional court division; and (b) `conditions[1]` (`"The defendant has entered into a recognizance... or has made the prescribed deposit"`) and `conditions[2]` (`"The security carries..."`) state positive compliance rather than non-compliance (`unless...`), inverting condition polarity relative to the prohibitory quote and `"hear the motion only after"` statement.
   - *Anchor (EN):* `"before one or more justices of the territorial division in which the conviction or order was made or before a judge or other officer"`
2. **`CC-784-3-REPEAT` (`784(3)`) — `overrides`:** Encodes a self-referential `exception` edge (`target: "bar on a repeat application on the same grounds"`, `words: "unless fresh evidence is adduced"`, `targetEncoded: false`). Under `docs/rule-shape.md`, internal `"unless"` carve-outs belong in `conditions` (already encoded in `conditions[2]`), whereas non-deeming `OverrideEdge`s with `targetEncoded: false` represent overrides aiming outside the slice, not prose targets pointing back to the rule itself.
   - *Anchor (EN):* `"unless fresh evidence is adduced"`

### `missing` (9)

1. **`CC-777-1-PROTECT` (`777(1)`) — `conditions`:** `conditions[1]` states `"an offence of the nature described was committed"`, omitting `"in the conviction, order or warrant, as the case may be"` (`"dans la condamnation, l’ordonnance ou le mandat, selon le cas"`), which leaves `"described"` dangling and drops the statutory correspondence test to the impugned instrument (Error Pattern 32).
   - *Anchor (EN):* `"that an offence of the nature described in the conviction, order or warrant, as the case may be, was committed,"`
2. **`CC-784-5-SUPREME-COURT` (`784(5)`) — `statement`:** Unlike sibling `CC-784-5-COURT-OF-APPEAL` (which includes `"only at the instance of..."`), `CC-784-5-SUPREME-COURT` omits `"only"` and `"but not at the instance of any other party"` (`"mais non à l’instance de quelque autre partie"`), leaving the exclusion of other parties unstated in `statement` while no separate prohibition rule encodes it.
   - *Anchor (EN):* `"but not at the instance of any other party"`
3. **`CC-777-2` (`777(2)`) — `defLinks`:** Uses `"a person was properly convicted of an offence"`, where `CC-2-PERSON` (s. 2 `"person"` includes Her Majesty and an organization, directly operative for corporate/organizational fines) is encoded in declared `dependsOn` block `cc-appeals-supreme-court` but omitted from `defLinks` (Error Pattern 17).
   - *Anchor (EN):* `"that a person was properly convicted of an offence"`
4. **`CC-777-2-a-i` (`777(2)(a)(i)`) — `defLinks`:** Inherits `"a person was properly convicted of an offence"` from the `777(2)` chapeau in `conditions[1]` (directly operative for fines on organizations), omitting `CC-2-PERSON` (Error Pattern 17).
   - *Anchor (EN):* `"that a person was properly convicted of an offence"`
5. **`CC-777-2-a-ii` (`777(2)(a)(ii)`) — `defLinks`:** Uses `"the person has not served a term of imprisonment"` (`"la personne n’a pas purgé un emprisonnement"`) in addition to the `777(2)` chapeau `"a person"`, omitting `CC-2-PERSON` (Error Pattern 17).
   - *Anchor (EN):* `"and the person has not served a term of imprisonment"`
6. **`CC-777-2-a-iii` (`777(2)(a)(iii)`) — `defLinks`:** Inherits `"a person was properly convicted"` from the `777(2)` chapeau in `conditions[1]`, omitting `CC-2-PERSON` (Error Pattern 17).
   - *Anchor (EN):* `"that a person was properly convicted of an offence"`
7. **`CC-777-2-b` (`777(2)(b)`) — `defLinks`:** Links `CC-2-PROVINCIAL-COURT-JUDGE`, but omits `CC-2-PERSON` even though FR explicitly states `"la personne coupable"` and EN inherits `"a person was properly convicted"` (Error Pattern 17).
   - *Anchor (FR):* `"qui a déclaré la personne coupable"`
8. **`CC-779-1-SECURITY` (`779(1)`) — `defLinks`:** Uses `"to the person in whose favour the conviction, order or other proceeding is affirmed"`, which covers Her Majesty (the Crown) and organizations under `CC-2-PERSON`, yet leaves `defLinks` empty (Error Pattern 17).
   - *Anchor (EN):* `"will pay to the person in whose favour the conviction, order or other proceeding is affirmed"`
9. **`CC-780-RETURN` (`780`) — `defLinks`:** Uses `"the person from whom it was removed"` (`"la personne dont elle a été retirée"`), covering organizations/public bodies under `CC-2-PERSON`, yet leaves `defLinks` empty (Error Pattern 17).
   - *Anchor (EN):* `"or the person from whom it was removed"`

### `contestable` (4) & Escalations (4)

1. **`CC-777-1-APPEAL-POWERS` (`777(1)`) — `conditions` (Escalation 1):** `conditions[0]` (`"The court or judge is dealing with the certiorari proceedings described in subsection 777(1)."`) is circular/underspecified and leaves unresolved whether the `"but"` / `"; toutefois,"` appellate-powers clause requires `s. 777(1)(a)–(c)` to be satisfied (structural fit with `s. 777(2)`) or applies to any conviction, order, or enforcing warrant removed by certiorari.
   - *Anchor (EN):* `"but the court or judge has the same powers to deal with the proceedings in the manner that the court or judge considers proper"`
2. **`CC-778` (`778`) — `conditions`:** `conditions[0]` clips `"for the offence that appears by the evidence to have been committed"` (`"pour l’infraction paraissant avoir été commise, d’après les témoignages"`) to `"for the offence appearing from the evidence"`, dropping `"to have been committed"`.
   - *Anchor (EN):* `"for the offence that appears by the evidence to have been committed"`
3. **`CC-779-1-SECURITY` (`779(1)`) — `kind` (Escalation 2):** Encoded as `applicationGate` with `actor: "the court hearing the motion to quash"`. Under `docs/rule-shape.md`, `applicationGate` fixes when another rule applies (`actor: "the Act"`), whereas `"no motion ... shall be heard unless"` is a conditional `prohibition` binding the hearing court (paralleling `CC-784-3-REPEAT`).
   - *Anchor (EN):* `"no motion to quash any such conviction, order or other proceeding removed to the court by certiorari shall be heard unless"`
4. **`CC-784-2` (`784(2)`) — `overrides` (Escalation 3):** Encodes `exception` targeting `"Part XXI"` (`words: "Except as provided in this section"`). Defensible under `docs/rule-shape.md`, yet contestable against a `subjectTo` edge targeting `s. 784`'s prevailing rules inside this slice.
   - *Anchor (EN):* `"Except as provided in this section, Part XXI applies"`
5. **Additional Escalation 4 — `CC-784-5-COURT-OF-APPEAL` & `CC-784-5-SUPREME-COURT` (`statement` / slice completeness):** Whether `"but not at the instance of any other party"` (`"mais non à l’instance de quelque autre partie"`) requires a dedicated `prohibition` rule addressed to non-enumerated parties rather than relying on `actor` + `conditions` (and `"only"` in `CC-784-5-COURT-OF-APPEAL`).

## Gap Calls

1. **Unlinked `s. 2` definitions outside `dependsOn`:** `justice`, `territorial division`, `recognizance`, `clerk of the court`, `summons`, `Act`, and `Attorney General` (note `CC-2-AG`, `CC-2-JUSTICE`, and `CC-2-CLERK` exist in other Criminal Code blocks not listed in `dependsOn`).
2. **External Criminal Code Parts and entry provisions:** Part XIX (`s. 783`), Part XXI (`ss. 673–696`, incorporated with modifications by `s. 784(2)`), Part XXV (`ss. 770–773`, incorporated by `s. 779(2)`), and Part XXVI entry (`ss. 774–776`).
3. **External procedural rules:** Provincial/territorial court general orders and cost-taxation practice (`s. 779(1)`, `ss. 482–482.1`), and `Supreme Court Act` (`S-26`) leave procedure (`s. 784(3)`, `(5)`).
4. **Case-law standards:** Meaning of `"irregularity, informality or insufficiency"`, `"perusal of the evidence"`, jurisdictional excess (`s. 783`), `"fresh evidence"` (`s. 784(3)`), and `"at an early date"` (`s. 784(6)`).
5. **Prose conditions debt (Design Plan v2):** 64 prose conditions across 28 rules awaiting Lift.

## Against Prior Runs

Prior same-family runs by `OpenAI Codex GPT-6` (`second-reading-initial.md`, `author-response.md`, and `second-reading-final.md`) passed **196/196 fields** (`28/28` whole records across `Kind`, `Actor`, `Statement`, `Conditions`, `Overrides`, `Definition links`, and `Quote`) and all 5 sealed scenarios.

- **Disagreements with `second-reading-final.md`:** **15 field verdicts across 13 rules** (`2 wrong`, `9 missing`, `4 contestable` vs `Pass` on all 7 graded fields in `second-reading-final.md`):
  - **2 `wrong` vs `Pass`:** `CC-779-1-SECURITY` (`conditions`), `CC-784-3-REPEAT` (`overrides`).
  - **9 `missing` vs `Pass`:** `CC-777-1-PROTECT` (`conditions`), `CC-784-5-SUPREME-COURT` (`statement`), and `defLinks` (`CC-2-PERSON`) on `CC-777-2`, `CC-777-2-a-i`, `CC-777-2-a-ii`, `CC-777-2-a-iii`, `CC-777-2-b`, `CC-779-1-SECURITY`, `CC-780-RETURN` (notably, `author-response.md` argued `"The general inclusive s. 2 meaning of person does not select a payee or a party in this block"`, overlooking that `CC-2-PERSON` expands `"person"` to include Her Majesty and organizations, which determines corporate fine-correction/remittal under `s. 777(2)` and Crown/organizational cost payees under `s. 779(1)`).
  - **4 `contestable` vs `Pass`:** `CC-777-1-APPEAL-POWERS` (`conditions`), `CC-778` (`conditions`), `CC-779-1-SECURITY` (`kind`), `CC-784-2` (`overrides`).
- **Earlier runs' `notChecked` items covered:** Verified `S.C. 2019, c. 25, ss. 313, 407` commencement (`2019-12-18`) and checked `2019-c25` and `Interpretation Act` (`I-21`) ss. 43–44 for transitional limits on `s. 779(2)`; also documented the EN/FR bilingual divergence on `CC-779-1-SECURITY` (`"a deposit to be prescribed"` vs `"le dépôt prescrit"`). Remaining items (`case law`, `guidance divergence`, `provisions outside the closure`, `versions after the pinned date`) remain unchecked.

## Not Checked

- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

*(French version was checked on all 28 rules.)*

## Bottom Line

All Layer 0–2 mechanical and Lean kernel checks pass on the 28-rule slice (`CaLaw/Rules/ExtraordinaryRemediesReview.lean`), and all 8 enacted sections `ss. 777–784` are covered. Cross-family judging finds **15 non-`ok` field verdicts (2 `wrong`, 9 `missing`, 4 `contestable`) across 13 rules** and **4 escalations**, disagreeing with the prior same-family clean pass (`196/196`). Raw verdicts: [google-gemini-4-hydrogen-high-2026-12-19.json](google-gemini-4-hydrogen-high-2026-12-19.json).
