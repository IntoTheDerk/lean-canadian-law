# Independent verification: ei-admin-enforcement

- **Reviewer role:** Independent cross-family lawyer agent
- **Model family and version:** OpenAI Codex, gpt-6-luna
- **Date:** 2026-12-15
- **Layer:** Cross-family judge (the block entry on `upstream/main` records the drafter as `google/gemini-4-neon`)
- **Statement hash:** `stmt-2f4f6cf4`, verified in `docs/rules-blocks.json` on `upstream/main`
- **Source version:** Employment Insurance Act (E-5.6), English and French Justice Canada XML; `lims:pit-date 2026-06-18`, `lims:current-date 2026-06-21`. EN and FR XML SHA-256 hashes are recorded in the packet.

## Scope and method

All 44 rules and all eight encoded fields per rule were reviewed (352 field verdicts), with official English and French text, the rule-shape contract, definition closure, override neighbourhoods, the block's kernel combination checks, and the error-pattern library. The rules were reviewed in three bounded, blind sittings: EI-126 (23 records), EI-129 to EI-134 (11), and EI-135 to EI-142 (10). `gpt-6.2-sol` was unavailable in the model list, so the isolated-subagent fallback used gpt-6-luna.

## Findings


| Field | Wrong | Missing | Contestable |
|---|---:|---:|---:|
| kind | 4 | 0 | 8 |
| actor | 1 | 0 | 6 |
| statement | 9 | 4 | 4 |
| conditions | 8 | 0 | 1 |
| amounts | 0 | 0 | 1 |
| formula | 0 | 0 | 0 |
| overrides | 0 | 0 | 2 |
| defLinks | 0 | 0 | 0 |
| **Total** | **22** | **4** | **22** |

The principal findings are: s. 126(5) omits Part-specific limits from conditions; s. 126(12) does not preserve the reasonable-grounds test for the dwelling-house being a s. 126(10) place; s. 126(13) omits the refusal and document-location predicates; s. 126(20) combines copying authority with certified-copy evidentiary effect under one kind/actor formulation; s. 126(21) omits the inability qualification from structured conditions; s. 129 omits the French text's express absence-of-bad-faith qualification and has a contestable kind; ss. 134(1) to (3) encode evidentiary effects as `applicationGate` and omit certification/appearance predicates; s. 135(1) omits several offence particulars; s. 135(2) has contestable kind and override classifications; s. 135(3) conflates its two distinct additional-fine measures; and s. 140 omits all four regulatory subject areas.

All `wrong` and `contestable` field verdicts have exact English or French statutory anchors in the raw JSON. Bilingual escalations address ss. 126(1)(a), 126(13), 126(18), 129 and 138.

## Gap calls

The packet records eight external gaps: EIA s. 2 and Parts I, II and VII.1 definitions/status rules; s. 44 special-warrant requirements; the regulations prescribing the s. 135(1)(b.1) period; s. 19(3) benefit reductions; ss. 38, 39 and 65.1 penalty regimes; ss. 90, 91 and 103 appeal/decision procedures; the Federal Courts Act review route; and the federal legislation assigning Social Insurance Numbers. Affected rules and fields are listed in the raw verdict JSON.

## Prior registry run

The only prior run recorded on `upstream/main` is the same-family Gemini bilingual second reading. I did not inspect its raw verdict file. Its registry summary says four findings were fixed before commit and records unresolved bilingual differences at ss. 126(1)(a), 126(13), and 126(18). This run independently agrees that ss. 126(1)(a) and 126(18) remain unresolved; it also finds omitted statutory predicates in s. 126(13). The prior summary's resolved calls for s. 126(12) and s. 126(20) conflict with this run's field readings. The prior summary says the s. 135(1) mens rea/declaration wording was restored; this run agrees those phrases appear but finds other offence particulars omitted. The s. 129 privilege wording receives a stronger unresolved bilingual finding here than the earlier summary's shared-meaning note.

## Mechanical checks

- Block renderer/checker: **PASS** — 44 rules, 4 definitions, 9 override edges (6 internal, 3 external), 11 defLinks; section, quote and override-word checks pass.
- `python3 tools/check_golden.py --committed-only`: **PASS**, zero faults. The block has no fact-pattern goldens; its Lean slice has four edge-combination theorems.
- `python3 tools/check_counts.py`: **PASS**.
- `tools/accounting.py`: not run; there is no `tools/accounting-vars-ei-admin-enforcement.json`.
- Anchor audit: 94 English/French anchors on wrong/contestable fields checked against the packet text; 0 unmatched.
- Comparators, boundary suite, and combination properties: `not-applicable`; the block has no typed formulas or candidate combination properties.
- Targeted Lean check: pending in the shared throttled Lake queue. Full `lake build CaLaw` is queued behind another checkout’s active build; its result will be recorded before filing.

## Isolated fallback readings

`gpt-6.2-sol` was unavailable, so three fresh isolated `gpt-6-luna` reviewers read the bounded batches using only the draft packets, official EN/FR text, and `docs/rule-shape.md`. These same-family readings are recorded as corroboration, not as Layer 6 adjudications. They agreed with the primary run on s. 126(13), the bilingual concerns at ss. 126(1)(a) and 126(18), the French good-faith qualification in s. 129, evidentiary defects in s. 134, and the distinct s. 135(3) fine measures.

Material differences remain unresolved: the fallback reviewers did not flag s. 126(20), where this run finds kind, actor, and statement issues; they found additional s. 126(5) Part-specific limits and s. 126(21) inability qualification; they treated s. 126(3)'s actor and s. 126(6)'s kind as contestable rather than wrong/contestable in the primary run; and they flagged the s. 135(2) kind and override. After checking the additional quoted bases, this run added s. 126(5) and 126(21) structured-condition findings, changed the s. 129 kind to contestable, and recorded the s. 135(2) kind and override as contestable. The unresolved differences are s. 126(20) (the fallback reviewers did not flag this run’s kind, actor, and statement concerns); s. 126(2) (the fallback reviewer accepts kind and actor while this run contests kind and the actor inference, and the reviewers differ on whether the omitted proceedings phrase is wrong or missing); and s. 126(3) actor (contestable in fallback vs wrong here). The s. 126(6) kind call is contestable in both readings. A different model family was unavailable for adjudication, so disputed calls remain documented rather than collapsed.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the definition closure
- Versions after the pinned date

French text was checked for every rule.

## Jurisdiction and priority intersections

This is a federal Employment Insurance Act administration and enforcement block. Its collection, employer-remittance, inspection, CRA-referral, evidence, offence and reporting provisions intersect with business and regulatory compliance. The block does not encode the ITA, ETA, BIA, CBCA or provincial Securities Acts; no CBCA or provincial securities intersection was identified in this run.

Raw per-rule verdicts and the complete packet are in the matching `.json` files.
