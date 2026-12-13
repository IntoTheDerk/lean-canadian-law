# Verification Summary: `ita-capital-gains-core`

- **Block:** Capital gains core and the principal residence (`ita-capital-gains-core`)
- **Statement hash:** `stmt-a8aae5f6`, as recorded for this block in `docs/rules-blocks.json` on `main`. The block-page brief returned `stmt-68842443`; the main registry value controls under the judging instructions.
- **Layer:** `second-reading`. The `main` registry does not record the drafter’s model family, so this run is filed as a second reading.
- **Reviewer of record:** independent lawyer agent, OpenAI Codex (`gpt-6-luna` runner), 2026-12-12. No human credential or sign-off.
- **Source version:** Income Tax Act (I-3.3), Justice Canada XML snapshot `855cdfc` (2026-11-16), `lims:pit-date` 2026-06-18, `lims:lastAmendedDate` 2026-06-18, `lims:current-date` 2026-10-29, English and French.
- **Scope:** all 46 rules and all 368 fields: kind, actor, statement, conditions, amounts, formula, overrides, and defLinks. English/French comparison completed for all provisions.
- **Claim:** none required for judging this done block.

## Findings

- **348 ok, 4 wrong, 16 missing, 0 contestable fields** across 46 rules.
- **Wrong:** ITA-248-DISP statement overstates the trust-agent limb; ITA-54.1-1 override target names section 54 instead of the deemed previous-taxation-year subject matter; ITA-54.1-2 adds a false EN/FR divergence; ITA-41-2 reverses the 7-year carryback and 3-year carryforward amounts.
- **Missing conditions:** ITA-248-DISP (trust-agent scope and exclusions); ITA-38-A2 (deemed-disposition estate-gift conditions); ITA-54-ACB (reacquisition branch); ITA-54-PR (personal-trust designation branch); ITA-54-SL (same/identical property and acquiring person); ITA-40-2B (acquisition-year residency and election actor/ownership gates).
- **Missing statement:** ITA-54-PR compresses the personal-trust no-other-designation class to “family unit” and omits the listed members and child exceptions.
- **Missing defLinks:** ITA-54-ACB → ITA-248-DISP; ITA-38-A3 → ITA-38-AF; ITA-39-1.1B → ITA-39-1B; ITA-39-1.1C → ITA-39-1A; ITA-40-1A → ITA-40-1A3; ITA-40-1A3 → ITA-40-1A; ITA-40-1.1 → ITA-40-1A3; ITA-41-2 and ITA-41-3 → ITA-39-1A.
- **Bilingual result:** 45 provisions agree; ITA-54-PR s. 54(c.1)(iv) diverges with a shared textual meaning. Both versions exclude a married child or a child aged 18 or older from the relevant no-other-designation class. EN additionally excludes a child in a common-law partnership; FR omits that category. A fresh isolated text-only adjudication recorded the shared meaning as the expressly common married/18+ exception and did not import the extra EN category. Case law was not checked.
- **Escalations:** one bilingual issue on ITA-54-PR was adjudicated as described above. Thirteen gap calls identify external provisions or case-law material that limit portions of the packet’s scope.

## Mechanical layers

- **Layer 0 rule checker:** 46 rules; 31 override edges (13 resolved inside the block, 18 unencoded); 10 combination theorems. Quote, override-word, section, link, and formula checks pass. Outputs were directed to `/tmp` to leave generated files untouched.
- **Golden cases:** `python3 tools/check_golden.py --committed-only` passed with 0 faults.
- **Counts:** `python3 tools/check_counts.py` passed.
- **Accounting:** not run; there is no accounting vars file for this block.
- **Comparator accounting:** 18 formula rules, 5 unaccounted items. They match documented limitations: s. 257 floors on s. 40(1)(b) and s. 40(2)(b), and French greater-of wording on s. 46(1). The registry already records comparator accounting as run-with-findings.
- **Boundary suite:** 42 theorems over 18 formula rules; generated suite Lean check passed.
- **Lean:** `lake build CaLaw` succeeded earlier in this run (86 jobs). Targeted checks for `CapitalGains.lean`, `CapitalGainsProperties.lean`, and the boundary suite passed after syncing to current `main`.
- **Forbidden tactics:** search found no `sorry` or `native_decide` in `CaLaw/` or `Rules/`.

## Disagreements with prior runs

The machine-readable comparison in the raw verdict file records 69 field or bilingual outcome differences across prior runs: 21 against Google Gemini 4 Hydrogen High (16 field, 5 bilingual), 16 against Google Gemini 4 Neon (15 field, 1 bilingual), and 32 against Anthropic Claude Fable 5.2 (22 field, 10 bilingual). These include the new findings listed above, the s. 40(2)(a) prohibition classification (this run finds it is not an application gate), and the bilingual re-readings for ss. 54(c.1)(iv), 54.1(1), 54.1(2), 38(a.3), 40(2)(b), and 40(2)(c). The full rule/field comparison is in the raw JSON.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The French version was checked; the other four items above remain unchecked.

## Artifacts

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-12.json](openai-codex-gpt-6-luna-2026-12-12.json)
- Assembled bilingual rule packets: [openai-codex-gpt-6-luna-packets-2026-12-12.json](openai-codex-gpt-6-luna-packets-2026-12-12.json)
