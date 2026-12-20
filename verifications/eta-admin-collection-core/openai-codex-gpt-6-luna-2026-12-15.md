# Verification: eta-admin-collection-core

- **Reviewer:** independent cross-family lawyer judge, OpenAI Codex (GPT-6 Luna)
- **Date:** 2026-12-15
- **Layer:** cross-family-judge. The main registry notes record the drafter as Google Gemini (Gemini 4 Neon); this is a different model family.
- **Statement hash:** `stmt-9efbaca0` (verified in `docs/rules-blocks.json`; claim issue #1165).
- **Source version:** Excise Tax Act (E-15), English and French `E-15.xml`, `lims:pit-date 2026-10-29`, `src-data/laws-lois-xml`.
- **Scope:** all 48 rules, all 384 fields, English and French pass.
- **Packet:** [`openai-codex-gpt-6-luna-2026-12-15-packets.json`](openai-codex-gpt-6-luna-2026-12-15-packets.json). Full EN/FR sections 313–320, closure links/gaps, override neighbors, golden artifact and current error-pattern library are attached.

## Findings

- **overrides:** 3 wrong, 1 contestable.
- **kind:** 3 contestable, 2 wrong.
- **actor:** 4 contestable, 1 wrong.
- **statement:** 1 wrong, 1 contestable.
- **conditions:** 2 wrong, 1 missing.
- **defLinks:** 1 missing.

The sustained issues include the non-compliance liabilities in ss. 317(7)–(8) classified as duties instead of penalties; s. 317(2) employment timing and s. 317(3) payment timing conditions; incomplete s. 317(11) conditions; absent local definition rule/link for “tax debtor” in s. 320(1); and exception/subject-to edges that encode factual prerequisites or ministerial terms rather than another provision. The exact field calls and statutory anchors are in the raw JSON.

One gap call is recorded for the missing s. 320 “tax debtor” definition record. The s. 316(8) bilingual escalation was adjudicated in an isolated text-only reading: both versions cover dispositions pursuant to an issued writ, while whether the English also reaches non-writ processes remains contestable because the French specifies a writ and repeats that reference in the retroactivity clause. The field statement records the difference and the unresolved scope.

## Mechanical layers

- **golden:** PASS: python3 tools/check_golden.py --committed-only; every committed-file golden expectation reproduced, 0 faults.
- **counts:** PASS: python3 tools/check_counts.py.
- **accounting:** 48 rules, 3 unaccounted items: ETA-313-2.3/T1, ETA-315-1/D1, ETA-315-3/D1; all three are expressly adjudicated non-defects in the main registry notes. No accounting-vars file exists for this block.
- **comparators:** 2 formula rules, 2 C3 flags on ETA-314-3 (EN and FR); the main registry note already adjudicates the absence of express “amount, if any, by which” floor words as a false positive because the provision requires surrender only to the extent value exceeds amount.
- **boundary:** 4 generated theorems over both typed formulas; main registry records suite-passing.
- **build:** RUNNING: full `CaLaw` build started once through the throttled Lake shim; pending.

## Disagreements with prior run

There are 23 field-level status disagreements with Anthropic Claude (Fable 5.2): Pass 2 reread where available, otherwise Pass 1. Each was reviewed; cross-family adjudication is recorded in the raw JSON.
- `ETA-313-1.1.kind`: this run **ok**; prior **contestable**.
- `ETA-313-2.overrides`: this run **wrong**; prior **ok**.
- `ETA-313-2.5.kind`: this run **ok**; prior **contestable**.
- `ETA-313-2.8.kind`: this run **ok**; prior **contestable**.
- `ETA-313-3.overrides`: this run **ok**; prior **contestable**.
- `ETA-315-1.overrides`: this run **wrong**; prior **ok**.
- `ETA-315-3.overrides`: this run **wrong**; prior **contestable**.
- `ETA-316-2.overrides`: this run **contestable**; prior **ok**.
- `ETA-316-3.kind`: this run **contestable**; prior **ok**.
- `ETA-316-11.actor`: this run **wrong**; prior **ok**.
- `ETA-317-2.statement`: this run **wrong**; prior **ok**.
- `ETA-317-2.conditions`: this run **wrong**; prior **ok**.
- `ETA-317-3.statement`: this run **contestable**; prior **ok**.
- `ETA-317-3.conditions`: this run **wrong**; prior **ok**.
- `ETA-317-5.kind`: this run **contestable**; prior **ok**.
- `ETA-317-6.actor`: this run **contestable**; prior **ok**.
- `ETA-317-7.kind`: this run **wrong**; prior **ok**.
- `ETA-317-8.kind`: this run **wrong**; prior **ok**.
- `ETA-317-10.actor`: this run **contestable**; prior **ok**.
- `ETA-317-11.conditions`: this run **missing**; prior **ok**.
- `ETA-317-12.actor`: this run **contestable**; prior **ok**.
- `ETA-320-1.defLinks`: this run **missing**; prior **ok**.
- `ETA-320-2.kind`: this run **contestable**; prior **ok**.

Earlier run coverage included the French text; this run independently covered it for all rules.

## Not checked

- Case law.
- CRA or other administrative guidance divergence.
- Provisions outside the encoded closure.
- Versions after the pinned 2026-10-29 consolidation.

## Statutory intersections

The collection block has Bankruptcy and Insolvency Act intersections, particularly the s. 316(10.1) priority/classification rule and the BIA carve-out in s. 317(3). No CBCA or provincial Securities Act intersection was identified in the 48-rule scope.

## Bottom line

The packet covered all 48 rules and 384 fields. Golden and count checks passed. Accounting and comparator flags match the false positives already adjudicated in the main registry. One full build was started through the throttled Lake shim and is still running; the result will be recorded after it completes.
