# Independent verification: Publication orders

- **Block:** `cc-mental-disorder-publication-orders`
- **Layer:** second-reading. The verification entry on `upstream/main` identifies the prior run as OpenAI Codex GPT-6 family and says it is the same family as the drafter. This run is also OpenAI Codex GPT-6, so it is same-family.
- **Reviewer of record:** independent lawyer-agent, OpenAI Codex, GPT-6 Luna
- **Date:** 2026-12-19
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; Criminal Code C-46 English and French, `lims:pit-date` 2026-07-18 and `lims:current-date` 2026-07-21. SHA-256: EN `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.
- **Claim / statement hash:** issue #1425; registry statement hash `stmt-1ef89170` (`stmt-ebd4af59` is the child-computed hash, not the registry hash).

## Scope and applicability

Judged all 23 rules and all eight fields per rule (184 field verdicts), using the pinned bilingual Code, rule records, linked definitions, edge neighbourhood, golden cases, and error-pattern library. Sections 672.501(1), (3)–(12) carry the 2006-01-02 wording; subsection (2) carries the 2025-10-10 wording. Section 672.5011 came into force on 2026-07-18 under S.C. 2026, c. 19, ss. 53 and 205(1); s. 110 expressly applies the new procedure to earlier s. 672.501 orders. The new procedure’s applicable interval begins 2026-07-18. I did not extend conclusions beyond the pinned snapshot.

The statutory calls requiring a second reading were the eligible applicants in s. 672.501(3), bilingual scope in ss. 672.501(8)(b)–(c) and 672.501(10)(c), and privacy wording in s. 672.5011(1), (3), and (4). An isolated independent statutory read confirmed the classifications and noted the same wording differences; it did not resolve the shared-meaning questions. Those fields remain contestable pending adjudication.

## Findings

- **Contestable:** conditions, `CC-672.501-3`; statement, `CC-672.501-8`; statement, `CC-672.501-10-c`; statement, `CC-672.5011-1`; statement, `CC-672.5011-3`; statement, `CC-672.5011-4`.
- **Wrong / missing:** none.
- **Gap calls:** no packet-source gaps. Case law, administrative guidance, provisions beyond the definition closure, and versions after the pinned date were not checked.
- **Escalations:** six, recorded with both readings and statutory quotes in the raw verdict file. The independent read agreed the kind, actor, edge direction and substantive classifications were sound, while noting s. 672.501(8)(c)’s English “or” / French “et” variation.

## Mechanical layers

- Block checker: PASS — 23 rules; 11 edges (9 internal); 49 definition links; 36 prose conditions; 10 combination theorems; 8 Lean golden checks; quote, override-word and section checks pass.
- Golden: PASS — committed-only expectations reproduced.
- Counts: PASS.
- Accounting: one T1 hit on `CC-672.501-9`, “subject to”. The block registry documents this exact flag as a false positive: the provision’s “may be subject to any conditions” grants the represented order-conditions power; it does not state an inter-rule override.
- Comparators: 0 formula rules; no unaccounted items (not applicable).
- `lake build CaLaw`: PASS (253 jobs).

## Disagreements with prior run

The registry’s existing same-family second reading reports 161/161 fields accepted. This run records the six bilingual/eligibility fields above as contestable. I did not read its raw verdict reasoning before completing this run. The prior registry says its final reread did not check case law, jurisdictional practice, provisions beyond linked dependency context, or operative versions outside its source coverage; this run also leaves those outside scope.

## Not checked

- French version: **checked** across all 23 provisions.
- Case law.
- Guidance divergence.
- Provisions outside the definition closure.
- Versions after the pinned date.

## Priority intersections

This is a federal Criminal Code block. No CBCA, provincial securities, corporate tax, GST/HST, or insolvency intersection was identified in the reviewed provisions.

## Files

- Raw verdicts: `verifications/cc-mental-disorder-publication-orders/openai-codex-gpt-6-luna-2026-12-19.json`
- Registry entry: added to the block’s `verifications` array.
