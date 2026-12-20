# Verification: eta-admin-return-interest

- **Role:** independent lawyer agent (cross-family judge)
- **Model:** OpenAI Codex, gpt-6-luna
- **Date:** 2026-12-13
- **Layer:** `cross-family-judge`. The main-branch block notes identify the drafter as Grok (the separate second reading is described as same-family Grok); this OpenAI Codex run is from a different model family.
- **Source version:** Excise Tax Act (E-15), Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; English and French `lims:pit-date=2026-10-29` (consolidation 2026-10-30).
- **Drafter family:** Grok, recorded in the main-branch block notes.
- **Statement hash:** `stmt-4f0fd5bf` (as recorded in the main-branch registry entry).

## Scope

Read all 22 rules and nine fields per rule: kind, actor, statement, conditions, overrides, quote, formula, amounts, and defLinks. Reviewed official English and French text for each rule; for provisions 279 and 280.1–280.3, read the full French section where directed extraction did not yield a separate node. Assembled 22 packets in `packets-2026-12-13.json` with full official EN+FR section XML, each rule record, definition closure, override neighbourhood, golden cases, and the error-pattern library. Compared the rules with `docs/rule-shape.md`.

## Mechanical layers

- `check_golden.py --committed-only`: passed; 0 faults.
- `check_counts.py`: passed.
- Block checker: 22 rules, 14 override edges (3 resolved, 11 unencoded), 6 definition links, 2 formulas, 29 prose conditions, 3 combination theorems; quote, override-word, and section checks passed.
- Accounting: 5 T1 flags. The main registry documents these as scanner false positives: Bank Act s. 524(2) wording and operative clauses carried by sibling rules in s. 279 and s. 280.3.
- Comparator accounting: 2 C1 flags for the s. 280.1 cap of 12 in English and French. The main registry documents this scanner limit: 12 counts complete months, while the scan expects a dollar cap phrase.
- Boundary generator: 10 theorems across 2 formula rules, matching the suite recorded in the registry as passing.
- `lake build CaLaw`: completed under the LeanLawBar throttled shim; see final build result in the PR evidence.

## Findings

Wrong fields: statement 9, conditions 9, overrides 3, defLinks 1, amounts 1. Classes include editorial notes embedded in statements, omitted statutory triggers or temporal limits in structured conditions, incomplete override wording, an unrelated definition link, and an imprecise amount label. See the raw JSON for every field verdict and quoted basis.

Notable examples:

- `ETA-278-2.overrides`: the edge words stop before “to be collected by another person.”
- `ETA-278-3.conditions` and `.overrides`: the statutory “unless the person cannot reasonably pay or remit” exception is restated positively and has no exception edge.
- `ETA-278p1-3.overrides`: the edge omits the deemed filing endpoint “on the day the Minister acknowledges acceptance of it.”
- `ETA-279-B.conditions` and `.defLinks`: an extra signatory condition is added for the estate representative, and the electronic-filing link is unrelated to this rule.
- `ETA-280-3.conditions`, `ETA-280-41.conditions`, and the s. 280.3 rules' conditions omit statutory scope or triggers despite conditional deeming/computation text.
- `ETA-280p3-1.conditions` and `ETA-280p3-2.conditions`: conditions are empty despite the statutory charge trigger and payment condition for extinguishment. The statements accurately summarize the two operative clauses when read together.

The earlier bilingual summary recorded an escalation over English “is paid” and French « est versé ». This run's independent text reading and an isolated adjudication found no distinct trigger established by the packet: s. 278(2)-(3) pairs “pay or remit” with « payer ou verser ». The summary does not include item-level prior verdict artifacts, so other earlier field findings cannot be compared item by item.

Gap calls include the prescribed interest rate and filing manner, ministerial criteria/classes, provisions 221, 225, 228, 237, 238, 264 and 281, the Bank Act restriction, FAA s. 155.1, and the Interest and Administrative Charges Regulations. These are outside the slice or rely on prescribed/external content.

No CBCA, provincial securities, or BIA intersection was identified in this federal ETA administration block.

## Not checked

- French version: checked.
- Case law: not checked.
- Guidance divergence: not checked.
- Provisions outside the closure: not checked beyond the named gaps above.
- Versions after the pinned date: not checked.

## Conclusion

This second reading records statutory-field issues for a separate fixes pull request. No rules were changed in this verification run.
