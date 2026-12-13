# pilot-ita — OpenAI Codex GPT-6 — 2026-12-12

- **Block:** pilot-ita (Rules pilot slice, Income Tax Act)
- **Layer:** second-reading. The block entry on current `main` does not record the drafter's model family, so the assignment requires this label.
- **Drafter family:** not recorded in the block entry on `main`; whether this is same-family cannot be determined.
- **Statement hash:** `stmt-32704352` (verified in `docs/rules-blocks.json`)
- **Source version:** Income Tax Act (I-3.3), consolidated 2026-10-30; `lims:pit-date` 2026-06-18; Justice Canada XML snapshot `855cdfc` (2026-11-16), English and French.
- **Packet:** [openai-codex-gpt-6-packet-2026-12-12.json](openai-codex-gpt-6-packet-2026-12-12.json)
- **Raw verdicts:** [openai-codex-gpt-6-2026-12-12.json](openai-codex-gpt-6-2026-12-12.json)

## Scope and result

All 31 rules were judged across their five represented fields: kind, actor, statement, conditions and overrides (155 field verdicts). The pilot data has no `amounts`, typed `formula` or `defLinks` fields; those 93 field slots are recorded as not applicable, not as clean judgments. Prose computations were still reviewed in the fields that carry them. Each of the 31 encoded provision texts received an English/French comparison.

- **Represented fields:** 137 ok, 9 wrong, 4 missing, 5 contestable; 18 rules are ok on all represented fields.
- **Wrong:** ITA-18-1A statement and conditions; ITA-38-A override note; ITA-104-2 conditions; ITA-241-1 override target; ITA-245-1TB statement; ITA-245-4 statement and conditions; ITA-248-TCG statement.
- **Missing:** ITA-4-1 condition; ITA-104-2 saving edge; ITA-117-2 upper-bracket schedule detail; ITA-241-1 paragraph (c) use limitation.
- **Contestable:** ITA-4-1 statement; ITA-163-2 actor; ITA-231-1 purpose condition; ITA-231-1C kind; ITA-245-2 actor.
- **Bilingual:** 26 agree, 3 diverge with shared meaning (ITA-2-2, ITA-153-1 and ITA-245-1TR), and 2 escalated (ITA-231.1(1) purpose limb and ITA-245(4) misuse/abuse wording).

Every wrong, missing and contestable verdict has an explicit English or French statutory anchor in the raw file. The 245(4) and 231.1(1) escalations include both readings, their quoted bases and the fields affected.

## Findings

- **ITA-4-1:** the statement compresses the source list and the split-place branch; the conditions omit the separate trigger for a business or office/employment duties split between places.
- **ITA-18-1A:** the statement and conditions omit “by the taxpayer”; the conditions also say the amount “remains deductible,” although this paragraph only removes its own prohibition to the stated extent.
- **ITA-38-A:** the subject-to target is correct, but its note calls paragraphs (a.1)–(a.3) “zero-gain cases.” Paragraph (a.3) instead imposes a lesser-of cap. The same inaccurate gloss appears in ITA-248-TCG's statement.
- **ITA-104-2:** the trustee-liability saving clause is encoded as a condition (Pattern 14); no saving edge is recorded.
- **ITA-117-2:** the statement refers to “stated thresholds” but gives only the first bracket. The source supplies three further thresholds, $114,750, $177,882 and $253,414, and defines “amount taxable.”
- **ITA-241-1:** the conditions omit paragraph (c)'s permitted-use limit. The edge phrase “Except as authorized by this section” is broader than its target 241(3), which is only one encoded authorization.
- **ITA-245-1TB:** the statement paraphrases paragraph (c) as “a change to an amount,” omitting reduction, increase or preservation and the two-part relevance/effect test.
- **ITA-245-2:** “in practice, the Minister and the courts” is an actor gloss; subsection (2) says the tax consequences “shall be determined” without naming who determines them.
- **ITA-245-4:** the statement and conditions omit paragraph (a)(v)'s catch-all for enactments relevant to determining an amount used in the computation. The separate English/French misuse/abuse wording is escalated.
- **ITA-248-TCG:** the s. 38 cross-reference is accurate, but “subject to the zero-gain cases” misdescribes s. 38(a.3)'s lesser-of cap.

Other gap calls and the full provision-by-provision reasons are in the raw verdicts. No rule was edited in this verification.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: passed; 0 faults moved to the table class.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/rules_pilot.py`: 31 I-3.3 rules, 15 override edges; all quote, override-word and section checks pass. It also reports 18 typed-condition rules, 30/35 prose conditions lifted and 5 named gaps.
- `lake build CaLaw`: passed, 88 jobs.
- `tools/accounting.py`: 53 unaccounted items (D1 20, T1 15, T4 2, N1 16); the complete report is attached in [accounting-2026-12-12.json](accounting-2026-12-12.json), and every flag is copied into `layer1AccountingFindings` on its matching rule in the raw verdicts. The flags concern unlinked defined terms where the pilot has no `defLinks` property, triggers and floors within listed paragraphs the rules mark outside chapeau coverage, and numbers in those unencoded paragraphs. They are retained as Layer 1 findings, not re-decided.
- `tools/comparators.py`: 0 formula rules, 0 unaccounted items; not applicable because this block has no typed formulas.
- Boundary suite: no typed formulas; not applicable.

The accounting command exits 1 for its 53 flags. These are explained by the pilot's encoded scope and data shape, and overlap the existing pilot findings; the deterministic XML quote/section checks, golden check, counts check and Lean build pass.

## Disagreements with earlier runs

Pairs below are `prior → this run`. The raw JSON contains the exhaustive rule/field pairs and grouped differences for the three fields this pilot does not represent.

- **Anthropic Claude Opus 5.5:** ITA-4-1 statement ok→contestable and conditions ok→missing; ITA-8-1 statement wrong→ok; ITA-18-1A statement ok→wrong; ITA-38-A overrides ok→wrong; ITA-104-2 conditions ok→wrong and overrides ok→missing; ITA-117-2 statement wrong→missing; ITA-153-1 conditions missing→ok; ITA-163-2 actor ok→contestable, statement wrong→ok and conditions wrong→ok; ITA-231-1C kind ok→contestable; ITA-241-1 statement wrong→ok, conditions ok→missing and overrides contestable→wrong; ITA-241-2 actor wrong→ok; ITA-241-3 statement wrong→ok; ITA-245-2 actor ok→contestable; ITA-245-4 conditions ok→wrong. Bilingual: ITA-245-4 shared-meaning→escalated.
- **Grok Bot:** ITA-4-1 statement ok→contestable and conditions ok→missing; ITA-8-1 statement wrong→ok; ITA-18-1A statement ok→wrong and conditions contestable→wrong; ITA-104-2 conditions ok→wrong and overrides ok→missing; ITA-117-2 statement wrong→missing and conditions contestable→ok; ITA-163-2 actor ok→contestable, statement wrong→ok and conditions wrong→ok; ITA-231-1 conditions ok→contestable; ITA-231-1C kind ok→contestable; ITA-241-1 conditions ok→missing and overrides contestable→wrong; ITA-241-2 actor contestable→ok; ITA-245-2 actor ok→contestable; ITA-245-4 statement and conditions ok→wrong. Bilingual: ITA-2-2 agree→shared-meaning; ITA-245-4 shared-meaning→escalated.
- **Google Gemini 4 Neon:** ITA-4-1 statement wrong→contestable; ITA-38-A overrides ok→wrong; ITA-163-2 actor ok→contestable; ITA-231-1 conditions ok→contestable; ITA-231-1C kind ok→contestable; ITA-245-2 actor ok→contestable; ITA-245-4 statement and conditions ok→wrong; ITA-248-TCG statement ok→wrong. Bilingual: ITA-2-2 agree→shared-meaning; ITA-231-1 agree→escalated; ITA-245-1TR agree→shared-meaning; ITA-245-4 shared-meaning→escalated.
- **Optional-field scope:** Grok also treated amounts, formula and defLinks as not applicable. Claude and Gemini issued statuses for all 93 such slots; this run treats them as not applicable because the pilot records do not carry those fields. For every affected rule and its earlier status, see `disagreementsWithPriorRuns` in the raw JSON.

This run compared the complete English and French texts for the provision portions encoded by the rules, including the full s. 8(1), s. 20(1), s. 153(1) and s. 163(2) texts, which Grok's prior run said it had only compared at operative phrases. The s. 241(10) taxpayer-information definition and other provisions outside the encoded closure remain unchecked.

## Not checked

- **French version:** checked for all 31 encoded provisions; the two unresolved wording issues are escalated.
- **Case law:** not checked.
- **Guidance divergence:** no CRA or other administrative guidance was consulted.
- **Provisions outside the closure:** not independently judged; named gaps are recorded, including s. 241(10), s. 245(4.1)–(4.2), s. 117.1 and the listed paragraphs excluded by the pilot statements.
- **Versions after the pinned date:** not checked.

No CBCA or provincial Securities Act provision appears in this encoded closure; no cross-statutory conclusion was attempted.

## Filing

- **Raw verdict file:** `verifications/pilot-ita/openai-codex-gpt-6-2026-12-12.json`
- **Packet file:** `verifications/pilot-ita/openai-codex-gpt-6-packet-2026-12-12.json`
- **Accounting report:** `verifications/pilot-ita/accounting-2026-12-12.json`
- **Registry entry:** added to the `pilot-ita` `verifications` array in `docs/rules-blocks.json`.
