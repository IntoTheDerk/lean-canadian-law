# Verification: cc-foundations-general

## Run

- **Block:** `cc-foundations-general` — Criminal Code foundations: general provisions
- **Claim / statement hash:** claim issue #960; `stmt-cca79138` (verified in `docs/rules-blocks.json` on `main`)
- **Layer:** `cross-family-judge`
- **Reviewer of record:** independent cross-family judge, OpenAI Codex
- **Drafter family on main:** Muse Spark (Meta family); different from this reviewer
- **Date:** 2026-12-14
- **Source version:** Criminal Code (C-46), official Justice Canada English and French XML, `lims:pit-date` 2026-07-18, `lims:current-date` 2026-07-21; `laws-lois-xml` snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`.
- **Scope:** all 43 rules and all 344 values across `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, and `defLinks`.
- **Packet:** [openai-codex-2026-12-14-packet.json](openai-codex-2026-12-14-packet.json), with each rule record, the official provision text in both languages, definition closure, override neighbourhood, golden-corpus note, and error-pattern library.

## Findings

- **Defects by field:** conditions missing on 14 rules; overrides missing on one, wrong on two, and contestable on one; statement wrong on one and contestable on two; kind wrong on one; definition links missing on four. Total: 19 missing, 4 wrong, and 3 contestable field verdicts. Each wrong and contestable verdict is anchored to packet text in the raw record.
- **Conditions missing:** CC-2.1, CC-2.3-1, CC-2.3-2, CC-2.3-3, CC-3, CC-4-1, CC-4-3, CC-4-6, CC-4-61, CC-4-7, CC-4-8, CC-6-2, CC-10-3, and CC-20.
- **Other findings:** CC-2.3-1 is missing the separate paragraph (d) deeming edge; CC-4-5 and CC-4-8 have unsupported override targets; CC-6-3 contains an inaccurate bilingual divergence note; CC-12 combines distinct proceedings and punishment effects and lacks the `indictment` definition link; CC-16-1/2/3 lack links to the `mental disorder` definition encoded in `pilot-cc`.
- **Unresolved contestable points:** CC-2.3-2(f), whether French carries the English “ancillary” limitation; CC-16-1, the shared reach of English “wrong” and French “mauvais”; CC-17, the exception edge targeting section 17 itself. The isolated adjudicator found the CC-17 edge defensible on the literal wording, while the convention leaves the self-edge unresolved.
- **Layer 6 adjudications:** resolved CC-6-3’s shared definition to include federal regulations; resolved CC-12 as two operative effects requiring separate records; resolved CC-4-5 as a factual concession without an override edge; resolved CC-4-8 as lacking an edge target permitted by the stated convention. Reading bases and outcomes appear in the raw record.
- **Gap calls:** 13, including terms defined outside this slice and the case-law content of “wrong” under s. 16; see the raw verdicts.
- **Guidance:** no external guidance used. The judgment follows the packet’s statutory text.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: **passed**; committed golden expectations reproduced.
- `python3 tools/check_counts.py`: **passed**; recountable CSV counts agree.
- `python3 tools/rules_cc-foundations-general.py`: **passed**; 43 rules, 21 override edges (7 encoded, 14 unencoded), 11 definition links, and 17 lifted conditions; quote, override-word, section, definition-link, and condition checks pass.
- Accounting: no accounting variables file exists for this block; not applicable.
- Comparator and boundary checks: not applicable; the block has zero typed formulas.
- Full build: `lake build CaLaw` passed through the LeanLawBar throttle (127 jobs).
- Targeted slice check: a dedicated `lake env lean CaLaw/Rules/FoundationsGeneral.lean` invocation did not acquire the shared LeanLawBar slot during this run. The full `lake build CaLaw` succeeded and compiled the slice as part of its 127 jobs.
- Safety grep: no `sorry` or `native_decide` occurrences in `CaLaw/` or `Rules/`.

## Against prior run

Compared with the filed Google Gemini 4 Neon cross-family run of 2026-12-13, 38 field verdicts differ. The rule/field/value comparison is itemized in the raw JSON; a disagreement alone is not treated as a defect.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date (`lims:pit-date` 2026-07-18)

The French version was checked for every rule.

## Evidence

- **Raw verdicts:** [openai-codex-2026-12-14.json](openai-codex-2026-12-14.json)
- **Definition closure:** 38 terms: six encoded in this block, two relied on from `pilot-cc`, three defined within scoped provisions, and named gaps recorded in the packet.
- **CBCA / provincial securities / corporate tax / insolvency intersections:** none identified in this Criminal Code foundations block.
- **Rule changes:** none; this is a verification-only run.
