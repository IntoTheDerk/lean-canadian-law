# Verification Run — `cc-mental-disorder-disposition-reviews` (Google Gemini, Cross-Family Bilingual, 2026-12-19)

- **Block:** `cc-mental-disorder-disposition-reviews` (Disposition reviews, *Criminal Code*, C-46, Part XX.1, ss. 672.81–672.85)
- **Statement hash:** `stmt-1ef89170` (claim issue #1430, as recorded in `docs/rules-blocks.json` on `main`; computed child brief hash in `notes` and `agent.txt` is `stmt-bc2b2bd3`)
- **Layer:** `cross-family-judge` (on `main`, `docs/rules-blocks.json` records the drafter and second reader as `OpenAI Codex GPT-6 family, same family as drafter`; this independent blind run uses Google Gemini across both official English and French XML)
- **Model:** Google Gemini (`Gemini 4 Hydrogen (High)` runner across all 25 rules; isolated `Orchestrator (Neon)` and `Gemini 4 Hydrogen (High)` blind second-reading adjudications seeing only draft data, statutory text, `docs/rule-shape.md`, `docs/lawyer-agent.md`, and `docs/error-patterns.md`)
- **Date:** `2026-12-19`
- **Source version:** Justice Canada XML commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `eng/acts/C-46.xml` (`sha256` `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`, `lims:pit-date` 2026-07-18, `lims:lastAmendedDate` 2026-07-18, `lims:current-date` 2026-07-21); `fra/lois/C-46.xml` (`sha256` `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`, `lims:pit-date` 2026-07-18, `lims:lastAmendedDate` 2026-07-18, `lims:current-date` 2026-07-21); *National Defence Act* (`N-5`, ss. 202.161, 202.162, 202.25); applicable release window `[2026-07-18, 2026-07-22)`
- **Raw verdicts:** [`google-gemini-4-hydrogen-2026-12-19.json`](google-gemini-4-hydrogen-2026-12-19.json)
- **No rules were modified by this run.**

## Aggregate Counts

- **Rules judged:** 25 of 25 (`22` all-`ok` on all 8 fields; `3` rules carry `wrong` or `missing` defects)
- **Fields judged:** 200 (`ok`: 197, `wrong`: 1, `missing`: 2, `contestable`: 0)
- **Anchor verification:** `0` failures across all 200 fields (every anchor verified as a contiguous normalized substring of official EN or FR `C-46.xml`)
- **Bilingual pass (*R. v. Daoust*):** 17 `agree`, 6 `diverge-shared-meaning`, 2 `diverge-escalate` (all 25 of 25 rules checked bilingually)
- **Scope completeness check:** All 5 operative sections in `ss. 672.81–672.85` (`672.81`, `672.82`, `672.83`, `672.84`, `672.85`) are encoded; `s. 672.83(2)` is verified as a bilingual repeal placeholder (`[Repealed, 2005, c. 22, s. 29]` / `[Abrogé, 2005, ch. 22, art. 29]`, in force `2006-01-02`); `s. 672.81(1.3)(a)` carries the `2026-07-18` replacement (`2026, c. 19, s. 54`).

| Field | `ok` | `wrong` | `missing` | `contestable` |
| --- | ---: | ---: | ---: | ---: |
| `kind` | 25 | 0 | 0 | 0 |
| `actor` | 25 | 0 | 0 | 0 |
| `statement` | 24 | 1 | 0 | 0 |
| `conditions` | 24 | 0 | 1 | 0 |
| `amounts` | 25 | 0 | 0 | 0 |
| `formula` | 25 | 0 | 0 | 0 |
| `overrides` | 25 | 0 | 0 | 0 |
| `defLinks` | 24 | 0 | 1 | 0 |

## Mechanical Layers Run

- `python3 tools/rules_cc-mental-disorder-disposition-reviews.py`: `C-46 cc-mental-disorder-disposition-reviews: 25 rules {'applicationGate': 1, 'definition': 4, 'duty': 14, 'power': 6}; 18 edges (8 resolved, 10 marked unencoded); 84 definition links; 43 prose conditions; 7 combinations; 13 golden theorems; all quote, override-words and section checks pass`
- `python3 tools/check_golden.py --committed-only`: `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `python3 tools/check_counts.py`: `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `python3 tools/accounting.py --rules results/cc-mental-disorder-disposition-reviews-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: `accounting: 25 rules, 2 unaccounted items` (both raw T1 hits adjudicated as false positives: `CC-672.81-1.2` status predicate `"subject to a disposition made under paragraph 672.54(c)"` / FR `"fait l’objet d’une décision"`, and `CC-672.84-5-SEND` shared-subsection bleed from sentence 2 already encoded on `CC-672.84-5-REVIEW`)
- `python3 tools/comparators.py --rules results/cc-mental-disorder-disposition-reviews-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml`: `comparator accounting: 0 formula rules, 0 unaccounted items`
- `"$LEANLAWBAR_LAKE_SHIM" env lean CaLaw/Rules/CcMentalDisorderDispositionReviews.lean`: passed clean (exit `0`; `0` `sorry`, `0` `native_decide` in `CaLaw/` or `Rules/`)
- `boundary` / `properties`: `not-applicable` (`0` typed formula rules)

## `wrong` and `missing` Findings (3 fields across 3 rules)

1. **`CC-672.81-1.3` (`672.81(1.3)`) — `defLinks` (`missing`, Error Pattern 17):**
   - `defLinks` is empty (`[]`), omitting `CC-672.1-ACCUSED` (`accused`), which is already encoded in `cc-mental-disorder-definitions` and imported in `EXTERNAL_DEFINITIONS` of `tools/rules_cc-mental-disorder-disposition-reviews.py`. Paragraph `(1.3)(a)` expressly uses `"accused"` twice (`"including the accused’s intimate partner, a member of the intimate partner’s family and a member of the accused’s family"` / `"notamment le partenaire intime de l’accusé ou un membre de la famille du partenaire intime ou de l’accusé"`).
   - Anchor: `"including the accused’s intimate partner, a member of the intimate partner’s family and a member of the accused’s family:"`

2. **`CC-672.81-2` (`672.81(2)`) — `statement` (`wrong`, cf. Error Pattern 23):**
   - `statement` reads `"after the Board receives notice of the designated person’s request"`. Neither English (`"the person in charge of the place where the accused is detained or directed to attend"`) nor French (`"la personne responsable du lieu où l’accusé est détenu ou doit se présenter"`) uses `"designated"`. In Part XX.1 (`s. 672.1(1)`), `"designated"` carries distinct statutory meanings (`hospital`, `Review Board`, `assessment`, `party`), whereas `s. 672.81(2)` reaches any place where an accused under para. `672.54(b)` or `(c)` is detained or directed to attend.
   - Anchor: `"after receiving notice that the person in charge of the place where the accused is detained or directed to attend requests the review."`

3. **`CC-672.84-5-SEND` (`672.84(5)`) — `conditions` (`missing`, Error Pattern 32):**
   - `conditions` records only `["The superior court decided under the referral procedure to leave the high-risk finding in place."]`, omitting the express statutory conditional qualifier `"if the transcript, document, information or exhibits are in its possession"` (`"qui sont en sa possession"`), even though `"in the court’s possession"` appears in `statement`.
   - Anchor: `"if the transcript, document, information or exhibits are in its possession."`

## Escalations (2) & Key Gap Calls

1. **`CC-672.82-2` (`672.82(2)`) — *R. v. Daoust* (`"requests a review"` vs `"commence à la demande de cette partie"`):**
   - Reading A (FR, shared narrower meaning): deemed abandonment takes effect when the requested review commences (`"Lorsqu’une révision d’une décision visée par un appel interjeté par une partie en vertu de l’article 672.72 commence à la demande de cette partie"`).
   - Reading B (EN): deemed abandonment takes effect immediately upon request (`"Where a party requests a review of a disposition under this section"`).
   - *Rule fields:* `ok` (the encoding transparently states both readings in `statement`, encodes the shared commencement point in `conditions[1]`, and reserves the interval per Pattern 74).
2. **`CC-672.84-5-SEND` (`672.84(5)`) — Record format (`"a transcript of the hearing"` vs `"le procès-verbal de l’audience"`):**
   - Reading A (EN): verbatim `"transcript of the hearing"` (plus `"all exhibits filed with it"`).
   - Reading B (FR): `"le procès-verbal de l’audience"` (minutes/record of proceedings, plus `"tout autre renseignement ou pièce s’y rapportant"`).
   - *Rule fields:* `statement` is `ok` (explicitly discloses and reserves the wording difference).
3. **Key gap calls (`16` rule-level entries):**
   - **Unencoded `s. 2` definitions:** `"intimate partner"` / `"partenaire intime"` (`CC-672.81-1.3`), `"superior court of criminal jurisdiction"` (`s. 672.84`), `"counsel"` (`CC-2-COUNSEL` exists in `cc-jury-qualifications-empanelling`, outside `dependsOn`, limiting `CC-672.81-1.1` and `1.31`), and `"summons"` (`s. 672.85`, Form 6).
   - **External commencement/transitional check (Pattern 106):** `S.C. 2026, c. 19, s. 54` (`inforce-start-date="2026-07-18"`) replaced `672.81(1.3)(a)`, and `src-data/laws-lois-xml/annual-statutes-lois-annuelles/` stops at 2025, so any external transitional clause in `2026, c. 19` cannot be verified from the packet.
   - **External cross-referenced provisions & literal `672.121(a)` reference:** `ss. 672.121(a)/(c)` (noting both EN and FR `672.81(1.2)(c)` literally cite `672.121(a)` rather than `672.121(b)`), `672.45–672.48(1)`, `672.54(a)–(c)`, `672.56(2)` (7-day threshold), `672.64(1)/(3)`, `672.72–672.78`, and listed indictable offences `ss. 151–172, 271–273`.

*Jurisdiction / commercial intersection note:* This block falls under the priority *Criminal Code* (`C-46`) jurisdiction (Part XX.1 mental disorder disposition reviews) and has no intersection with the CBCA or provincial Securities Acts.

## Against Prior Runs

- **Prior run (`second-reading`, OpenAI Codex GPT-6 family, same family as drafter, [`second-reading-final.md`](second-reading-final.md), 2026-12-16):** Following 5 initial corrections (`D1`–`D5`), the same-family re-read reported `175/175` fields (25 rules × 7 fields; `amounts` and `formula` not separately tabulated) and all `25/25` rules passing, with the two raw `accounting.py` T1 hits dismissed as false positives.
- **Disagreements with prior run (3 field-level disagreements across 3 rules; 197 field verdicts agree):**
  1. `CC-672.81-1.3` (`defLinks`): `missing` here (Pattern 17: omits `CC-672.1-ACCUSED`) vs `Pass` in `second-reading-final.md`.
  2. `CC-672.81-2` (`statement`): `wrong` here (cf. Pattern 23: invents `"the designated person’s request"`) vs `Pass` in `second-reading-final.md`.
  3. `CC-672.84-5-SEND` (`conditions`): `missing` here (Pattern 32: omits `"if ... in its possession"` / `"qui sont en sa possession"` even though `D5` in the initial reading added possession to `statement`) vs `Pass` in `second-reading-final.md`.
- **Agreements & earlier `notChecked` items covered here:** Both runs independently dismiss both raw `accounting.py` T1 hits (`CC-672.81-1.2` status predicate; `CC-672.84-5-SEND` sentence-2 bleed) and preserve the `s. 672.82(2)` and `s. 672.84(5)` bilingual reservations. This run supplies the missing Layer 4 cross-family judgement (`Google Gemini`), explicit *R. v. Daoust* status classification across all 25 rules, and explicit enumeration of `s. 2` unencoded definition gaps and the `S.C. 2026, c. 19, s. 54` annual-statute gap.

## Not Checked

*(From the 5-item fixed menu in `docs/lawyer-agent.md`, `"French version"` was checked in full across all 25 rules against `fra/lois/C-46.xml`; the remaining four items were not checked:)*

- `case law` (including judicial resolution of the `s. 672.82(2)` request-to-commencement interval, `"transcript"` vs `"procès-verbal"` in `s. 672.84(5)`, literal `para. 672.121(a)` in `s. 672.81(1.2)(c)`, `"substantial likelihood"`, `"not likely to improve"`, `"severe psychological damage"`, and `"as soon as practicable"`)
- `guidance divergence` (Review Board or Crown practice guidelines)
- `provisions outside the closure` (provisions beyond `ss. 672.81–672.85`, `s. 672.1`, `s. 2`, and the checked `dependsOn` / `N-5` cross-references)
- `versions after the pinned date` (`lims:pit-date` `2026-07-18`, consolidation `2026-07-21`)
