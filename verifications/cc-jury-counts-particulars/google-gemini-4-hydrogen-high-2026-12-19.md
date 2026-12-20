# Cross-Family Judge Verification: `cc-jury-counts-particulars`

- **Block:** `cc-jury-counts-particulars` — *Jury indictment counts and particulars*, Criminal Code (`C-46`), Part XX, ss. 581 to 587
- **Layer:** `cross-family-judge` (Layer 4; `docs/rules-blocks.json` on `upstream/main` records the drafter's family in `verifications[0].who` as `OpenAI Codex GPT-6 family, same family as drafter`, which differs from `Google Gemini`)
- **Same family as drafter?** No
- **Reviewer of record:** independent cross-family lawyer agent, `Google Gemini (Gemini 4 Hydrogen High)`, with isolated escalation review on `Orchestrator (Neon)` subagent
- **Date:** 2026-12-19
- **Statement hash:** `stmt-f318c88c` (verified in `docs/rules-blocks.json`)
- **Source version:** Criminal Code (`C-46`), Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `lims:pit-date="2026-07-18"`, `lims:current-date="2026-07-21"` (consolidation `2026-07-22`); EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`; Interpretation Act (`I-21`) EN SHA-256 `1e0d75e708e8f79751c982ba2ba48a1da3215885ee74adc41d5601ec87df0097` / FR SHA-256 `775b35dd6f631b5164181c817d8df0beba833a17b95f22a4a2662eaf17a0402b`.
- **Method:** Blind field-by-field bilingual (EN/FR) review against the pinned `C-46.xml` files (`src-data/laws-lois-xml/eng/acts/C-46.xml` and `src-data/laws-lois-xml/fra/lois/C-46.xml`), `docs/rule-shape.md`, `docs/design-plan.md`, and `docs/error-patterns.md`, prior to reading `verifications/cc-jury-counts-particulars/steward-second-reading-final.md`. Every verdict anchor was mechanically verified as a contiguous verbatim substring of the normalized EN/FR `<Body>` XML (**0 anchor failures**). No rules or earlier verification files were edited.

## Scope & Mechanical Layers

- **Rules judged:** 38 of 38 encoded rules ([results/cc-jury-counts-particulars-rules.json](../../results/cc-jury-counts-particulars-rules.json))
- **Fields judged:** 304 of 304 (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`)
- **Scope completeness:** All 7 enacted sections in `Part XX: ss. 581 to 587` (`581`–`587`) are covered; 0 omitted sections in scope.
- **Block checker:** `python3 tools/rules_cc-jury-counts-particulars.py` — PASS (`38 rules {'applicationGate': 1, 'duty': 7, 'permission': 6, 'power': 8, 'prohibition': 1, 'saving': 15}; 9 edges with 0 internal; 26 definition links; 58 prose conditions; 5 combination and 10 Lean golden checks; all bilingual designation, commencement, repeal, quote, override-words and section checks pass`)
- **Lean slice check:** `lake env lean CaLaw/Rules/CcJuryCountsParticulars.lean` — PASS (`LEAN_SLICE_EXIT=0`)
- **No-cheating scan:** `grep -rn 'sorry\|native_decide' CaLaw/ Rules/` — PASS (0 matches)
- **Golden check:** `python3 tools/check_golden.py --committed-only` — PASS (`GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced`)
- **Counts check:** `python3 tools/check_counts.py` — PASS (`COUNTS CHECK PASSED`)
- **Accounting (EN):** `python3 tools/accounting.py --rules results/cc-jury-counts-particulars-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml` — PASS (`accounting: 38 rules, 0 unaccounted items`)
- **Accounting (FR):** `python3 tools/accounting.py --rules results/cc-jury-counts-particulars-rules.json --xml src-data/laws-lois-xml/fra/lois/C-46.xml` — exit 1 with the 4 documented unlettered-section source-selection flags (`CC-582`, `CC-583`, `CC-585`, `CC-586`) because `accounting.py` searches for English `quote` strings when `provision == section` (already documented in `docs/rules-blocks.json`).
- **Comparators:** `python3 tools/comparators.py --rules results/cc-jury-counts-particulars-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml` — PASS (`comparator accounting: 0 formula rules, 0 unaccounted items`)
- **Boundary & properties:** `not-applicable` (no typed formulas; 58 prose conditions retained as marked Design Plan v2 debt under `docs/design-plan.md`, block claimed `2026-12-17`).
- **CBCA / Securities Act intersection:** None identified in this Criminal Code jury-indictment procedure block.

## Applicability Preflight

- `C-46` root attributes: `in-force="yes"`, `lims:pit-date="2026-07-18"`, `lims:lastAmendedDate="2026-07-18"`, `lims:current-date="2026-07-21"`.
- Sections `581` and `584`: `lims:inforce-start-date="2018-12-13"` (amended by `2018, c. 29, ss. 63–64`; formerly referenced `s. 49` was repealed `2018-12-13` by `2018, c. 29, s. 1` and is properly omitted in `CC-581-4`). Applicable interval `[2018-12-13, pinned 2026-07-18)`.
- Sections `582`, `583`, `585`, `586`, `587`: `lims:inforce-start-date="2003-01-01"`. Applicable interval `[2003-01-01, pinned 2026-07-18)`.
- `RelatedProvisions` and `AmendmentsNotInForce`: 0 hits affecting `ss. 581`–`587`.

## Summary & Tally

- **Rules all `ok`:** 24 / 38
- **Rules with findings:** 14 / 38
- **Field verdicts (304):** **280** `ok`, **2** `wrong`, **11** `missing`, **11** `contestable`
- **Bilingual pass (*R. v. Daoust*):** 33 `agree`, 4 `diverge-shared-meaning` (`CC-581-1`, `CC-581-3`, `CC-585`, `CC-587-1-a`), 1 `diverge-escalate` (`CC-584-1-LIBEL`)

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `kind` | 37 | 1 | 0 | 0 |
| `actor` | 38 | 0 | 0 | 0 |
| `statement` | 37 | 0 | 0 | 1 |
| `conditions` | 29 | 1 | 0 | 8 |
| `amounts` | 38 | 0 | 0 | 0 |
| `formula` | 38 | 0 | 0 | 0 |
| `overrides` | 28 | 0 | 8 | 2 |
| `defLinks` | 35 | 0 | 3 | 0 |

## Findings

### `wrong` (2)

1. **`CC-584-3` (`584(3)`) — `kind` (Pattern 13):** Encoded as `kind: "applicationGate"` with `overrides: []`. Section `584(3)` does not fix when another statutory rule applies; it states a trial sufficiency-of-proof rule (`permission`, or `definition` with Marked-gaps #3 strain recorded).
   - *Anchor (EN):* `"It is sufficient, on the trial of a count for publishing a libel, to prove that the matter published was libellous, with or without innuendo."`
2. **`CC-585` (`585`) — `conditions`:** `conditions[0]` embeds an editorial bilingual reservation (`"with the French incitation wording reserved where material"`) inside a structured condition string rather than keeping it solely in `statement`, breaching `docs/rule-shape.md`'s field contract.
   - *Anchor (EN):* `"(d)procuring the commission of an offence mentioned in paragraph (a), (b) or (c)"`

### `missing` (11)

1. **`CC-583-a` through `CC-583-h` (`583(a)`–`(h)`, 8 rules) — `overrides` (Pattern 48 / `docs/rule-shape.md` `saving`):** All 8 split `saving` rules carry `overrides: []`, omitting the Clause 2 `exception` edge (`"no count in an indictment is insufficient by reason only that"`), whereas `CC-583` carries an `exception` edge only for Clause 1 (`"No count in an indictment is insufficient by reason of the absence of details"`), and both split `saving` branches of `s. 584(1)` carry the shared chapeau `exception` edge.
   - *Anchor (EN):* `"no count in an indictment is insufficient by reason only that"`
2. **`CC-584-1-LIBEL`, `CC-584-2`, `CC-584-3` (`584(1)`–`(3)`, 3 rules) — `defLinks` (Pattern 17):** All three rules govern `"publishing a ... libel"`, and `cc-defamatory-libel` (which encodes `CC-299` `"A person publishes a libel when..."`) is already an imported `dependsOn` provider, yet `CC-299` is omitted from `defLinks` on all three (`CC-584-1-LIBEL` links only `CC-298-1`; `CC-584-2` and `CC-584-3` have `defLinks: []`).
   - *Anchor (EN, `584(1)`):* `"No count for publishing a seditious or defamatory libel"`

### `contestable` (11)

1. **`CC-583-a` through `CC-583-h` (`583(a)`–`(h)`, 8 rules) — `conditions`:** Each rule places Clause 1's `"In the court's opinion, the count otherwise fulfils the requirements of section 581"` in `conditions[0]` even though grammatically that proviso sits in Clause 1 before `"and, without restricting the generality of the foregoing, no count in an indictment is insufficient by reason only that"` (though `s. 581(6)` preserves `s. 581` independently); additionally, on `CC-583-h`, `conditions[1]` compresses `"where the consent of a person, official or authority is required before proceedings may be instituted for an offence"` to `"Prior consent is required"` (cf. Patterns 32/45).
   - *Anchor (EN):* `"where, in the opinion of the court, the count otherwise fulfils the requirements of section 581 and, without restricting the generality of the foregoing, no count in an indictment is insufficient by reason only that"`
2. **`CC-585` (`585`) — `statement` (Pattern 89):** Compresses `"the nature of the authority of the tribunal before which the oath or statement was taken or made"` to `"the relevant tribunal authority"`, dropping `"the nature of"` and the oath/statement nexus (mitigated by `quote`).
   - *Anchor (EN):* `"does not state the nature of the authority of the tribunal before which the oath or statement was taken or made"`
3. **`CC-581-6` (`581(6)`) — `overrides`:** Uses a single `targetEncoded: false` target (`"continued application of section 581"`), leaving `CC-581-6` disconnected in the Lean override graph from encoded `581(1)`–`581(5)` and Part XX saving rules `ss. 583`–`586`, though `docs/rule-shape.md` permits naming the preserved target when not a single encoded provision.
   - *Anchor (EN):* `"Nothing in this Part relating to matters that do not render a count insufficient shall be deemed to restrict or limit the application of this section."`
4. **`CC-582` (`582`) — `overrides` (Pattern 94):** Attaches a self-referential `exception` edge (`"bar to conviction for high treason or first-degree murder"`) for an internal `"unless"` condition already encoded in `conditions[1]` (and expressed in FR without an exception clause: `"Seules les personnes inculpées expressément ... peuvent être déclarées coupables"`).
   - *Anchor (EN):* `"unless in the indictment charging the offence he is specifically charged with that offence."`

## Gap Calls & Escalations

- **Gap calls (5 categories):**
  1. `C-46` s. 2 `"count"` (encoded as `CC-2-COUNT` in `cc-jury-qualifications-empanelling`, outside this block's `dependsOn`).
  2. `C-46` s. 2 `"counsel"` (encoded as `CC-2-COUNSEL` in `cc-jury-qualifications-empanelling`, outside `dependsOn`, limiting `CC-587-3-a`).
  3. `C-46` s. 2 `"writing"` (unencoded in `dependsOn`, limiting `CC-583-d`, `CC-584-1-OBSCENE-WRITING`, `CC-587-1-d`, `CC-587-1-e`).
  4. External `C-46` substantive/procedural cross-references (`ss. 46(1)`, `47`, `50`–`53`, `59(2)`, `131`, `134`, `137`, `163`, `231`, `380`, `464`, `589`–`591`, `601`, `662`, `795`).
  5. `Interpretation Act` `ss. 2(1)` (`"enactment"`), `34(1)` (`"indictable offence"`), and case-law standards (`"single transaction"` / `"une seule affaire"`, `"popular language"`, `"reasonable information"`, `"necessary for a fair trial"`, `"innuendo"`, `"libellous"`).
- **Escalations (3):**
  1. Whether `CC-299` (`s. 299`) and `CC-298-1` (`s. 298(1)`) belong in `defLinks` for `"publishing a libel"` in `ss. 584(1)–(3)` despite `s. 299(c)` referring to `"the person whom it defames"` and `ss. 584(2)–(3)` also covering seditious libel (`s. 59(2)`).
  2. Bilingual divergence in `s. 584(1)` between EN `"the words that are alleged to be libellous"` and FR `"les mots allégués comme diffamatoires"` on seditious libel counts.
  3. Whether split saving branches `CC-583-a`–`h` require individual Clause 2 `exception` edges and removal of Clause 1's `s. 581` opinion test from `conditions`.

## Against Prior Runs

- **Prior run:** [steward-second-reading-final.md](steward-second-reading-final.md) (`second-reading`, `OpenAI Codex GPT-6 family`, same family as drafter, `2026-12-17`) passed all **38/38 rules** and **266/266** ordinary fields (`Kind`, `Actor`, `Statement`, `Conditions`, `Edges`, `Links`, `Quote`).
- **Disagreements (24 field verdicts across 14 rules):**
  - `CC-584-3.kind`: prior `pass` vs our `wrong` (`applicationGate` misclassification).
  - `CC-585.conditions`: prior `pass` vs our `wrong` (editorial bilingual caveat in `conditions[0]`).
  - `CC-583-a`..`h.overrides` (8 rules): prior `pass` vs our `missing` (omitted Clause 2 `exception` edges).
  - `CC-584-1-LIBEL`, `CC-584-2`, `CC-584-3` `defLinks` (3 rules): prior `pass` vs our `missing` (omitted `CC-299`).
  - `CC-583-a`..`h.conditions` (8 rules): prior `pass` vs our `contestable` (Clause 1 `s. 581` opinion test imported into Clause 2, plus `CC-583-h` consent-clause compression).
  - `CC-585.statement`: prior `pass` vs our `contestable` (`"relevant tribunal authority"` compression).
  - `CC-581-6.overrides`: prior `pass` vs our `contestable` (disconnected `targetEncoded = false` target).
  - `CC-582.overrides`: prior `pass` vs our `contestable` (self-referential `exception` edge for internal `"unless"` condition).
- **Earlier run's not-checked items covered:** Confirmed the 2018 text changes (`s. 49` repeal, `s. 581(4)`, `s. 584(1)`) and bilingual EN/FR comparison across all 38 rules (prior run already checked EN/FR for the pinned consolidation).

## Not Checked

- `case law`
- `guidance divergence`
- `provisions outside the closure`
- `versions after the pinned date`

## Bottom Line

Raw verdicts are filed in [google-gemini-4-hydrogen-high-2026-12-19.json](google-gemini-4-hydrogen-high-2026-12-19.json) (`280 ok`, `2 wrong`, `11 missing`, `11 contestable` across `304` fields; `0` anchor failures). All mechanical checks pass. The slice faithfully captures the bulk of `C-46` `ss. 581`–`587`, but requires targeted fixes in a separate rules PR for `CC-584-3.kind`, `CC-585.conditions`, `CC-583-a`–`h.overrides` (or adjudication on Escalation 3), and `CC-299` `defLinks` on `s. 584` (or adjudication on Escalation 1), plus Layer 6 adjudication on the three escalations.
