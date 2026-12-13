# Verification summary: cc-maid-suicide-organs

- **Agent role:** Independent lawyer agent, second reading
- **Model family and version:** OpenAI Codex, gpt-6-luna
- **Date:** 2026-12-12
- **Source version:** Criminal Code (C-46), official Justice Canada English and French XML, LIMS PIT date 2026-07-18 in both files
- **Layer:** `second-reading` (Layer 3). The registry identifies the drafter family as Anthropic Claude (`claude-opus-5-5`), so this OpenAI Codex run is cross-family by family. It is not classified as Layer 4 because the prior registry summary was visible during this run; Layer 4 requires blindness to the drafter's and second reader's reasoning.
- **Statement hash:** `stmt-fc509f1b` (verified in `docs/rules-blocks.json` on `upstream/main`)
- **Claim:** #942
- **Scope:** All 70 rules and all 8 fields per rule (560 fields); official English and French texts of Criminal Code ss. 240.1–243.

## Findings

There are **5 wrong fields**: `actor` ×2, `statement` ×1, `conditions` ×1, and `overrides` ×1. There are **11 contestable fields**: `kind` ×4, `statement` ×1, `conditions` ×1, `overrides` ×2, and `defLinks` ×3. No field was marked missing.

The clearest errors are the actor assigned to the s. 240.1(3) penalty rule (the text says “Everyone who commits an offence”), the actor for the s. 241.2(1) eligibility gate (“A person may receive”), and the s. 241.2(3.2) description that says only express consent is waived even though the provision waives “the requirement set out in paragraph (3)(h),” which includes both withdrawal opportunity and express consent. The s. 241.31(3) conditions also omit enumerated information categories, consent limits, and an exclusion that appear in paragraph (3)(a)(i).

There are **12 gap calls** and **9 escalations**, including the unresolved “with all of the requirements” language in s. 241.3, the EN/FR difference on intersectional analysis in s. 241.31(3)(b), and borderline kind and definition-link classifications. The French version was checked for every rule; no other meaning-changing divergence was reported. The agent did not consult cases or administrative guidance.

The prior registry summary records three earlier findings as fixed and says the final same-family re-read was clean. This run disagrees with that clean summary on the five wrong fields listed above and identifies the contestable fields recorded in the raw file. The earlier raw verdict artifacts were not committed, so field-by-field comparison is limited to the summary in the registry. The earlier summary's French divergence at s. 241.31(3)(b) was independently confirmed. Because this summary was available to the run, the run is recorded as a second reading even though its family differs from the recorded drafter family.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: passed; every committed-file golden expectation reproduced, 0 faults.
- `python3 tools/check_counts.py`: passed; `counts.json` agrees with every recountable CSV.
- `tools/accounting.py`: not applicable; there is no block-specific accounting-vars file. The main registry notes report a prior 70-rule accounting run with 0 unaccounted items; that result was not rerun here.
- `tools/comparators.py` and `tools/boundary.py`: not applicable; the block has no typed formulas.
- `"$LEANLAWBAR_LAKE_SHIM" build CaLaw`: passed; build completed successfully (91 jobs).

No CBCA or provincial securities-statute intersection was identified in this Criminal Code block.

## Gap calls and escalations

See the machine-readable list in the raw verdict file. Escalations include quoted bases and both readings.

## Not checked

- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date

## Evidence

- **Raw verdict file:** `verifications/cc-maid-suicide-organs/openai-codex-gpt-6-luna-2026-12-12.json`
- **Registry entry added:** yes, under `cc-maid-suicide-organs.verifications`
- **Rules changed:** none
