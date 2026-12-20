# Verification: ei-fishing-provincial-plans

- **Layer:** second-reading. The registry entry on `upstream/main` does not record the drafter's model family, so the project rule requires this layer.
- **Reviewer of record:** independent lawyer agent, OpenAI Codex, `gpt-6-luna`
- **Date:** 2026-12-14
- **Source version:** Employment Insurance Act (E-5.6), Justice Canada XML snapshot `855cdfc` (`lims:pit-date 2026-06-18`), English and French
- **Statement hash:** `stmt-34f24673`
- **Scope:** 12 current rules, all eight statutory fields per rule, and quote evidence coverage per rule (108 verdicts).

## Mechanical layers

- `check_golden.py --committed-only`: passed, 0 faults.
- `check_counts.py`: passed.
- `accounting.py`: 12 rules, 0 unaccounted items.
- `comparators.py`: 0 formula rules, 0 unaccounted items; no typed formulas, out of scope.
- Boundary suite: not applicable; no typed formulas.
- Block checker: 12 rules, 2 override edges (both unencoded Act-wide targets), 8 defLinks, 0 typed formulas, 6 prose conditions; quote, override-word, and section checks pass.
- `lake build CaLaw`: passed, 130 jobs.

## Findings

- **Wrong:** 2 quote coverage findings. `EIA-153-1` quotes the general power but not the operative limbs (a) and (b) that its statement summarizes. `EIA-153.2-2` quotes only the opening of paragraph (a), not the balance of (a), (b), or (c) that its statement encodes.
- **Missing:** 4 conditions findings. `EIA-153-4`, `EIA-153-5`, `EIA-153-7`, and `EIA-153-8` leave enacted exception, filing, outcome, and prorogation/dissolution triggers in statement prose while their `conditions` fields are empty.
- **Missing:** 2 defLinks findings. `EIA-153.2-1` uses the encoded definitions of provincial law, special benefits, and benefits under Part VII.1 without linking them. `EIA-153.2-2` expressly relies on the encoded definition `EIA-152.01-SEP` but has an empty link list.
- **Contestable:** 0.

## Gap calls

- `EIA-153-1`: regulations made under s. 153 and the detailed scheme they establish are outside the packet; limits judgment of the regulations' eventual operation.
- `EIA-153.2-1`: the agreement and provincial law that trigger the power, plus s. 69(2) in Part III, are outside the packet beyond their cross-reference wording; limits judgment of the factual trigger and benefits affected.
- `EIA-153.2-2`: regulations made under s. 153.2(1), the administrative agreement, and provincial law are not supplied; limits judgment of the actual adjustments, information exchange, and benefit administration terms.

## Prior runs

The prior same-family reading reported a clean 11-rule draft. This run differs on `EIA-153-1.quote` and on the empty conditions for `EIA-153-4`, `EIA-153-5`, `EIA-153-7`, and `EIA-153-8`. The current 12-rule data also contains follow-up provisions that were not adjudicated by that earlier record. Its prior bilingual pass covered s. 153(8), which this run also checked and found accurately represented, including the English qualifier and the French wording difference.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure (the related material is recorded as gap calls above)
- Versions after the pinned date

The French version was checked rule by rule; it is included in the fixed menu but is not listed as unchecked for this run.
