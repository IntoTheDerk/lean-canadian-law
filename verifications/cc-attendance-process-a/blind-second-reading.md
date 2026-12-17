# Blind second reading: cc-attendance-process-a

Rejudged the changed DATA fields and `DEFINITION_CLOSURE` metadata against the pinned English and French Criminal Code ss. 697–703.2, applying `docs/rule-shape.md`. Unchanged field verdicts were retained.

- Role: separate blind second reading from the drafter, using the same OpenAI Codex gpt-6-luna family; no cross-family credit
- Model: OpenAI Codex, gpt-6-luna (exact version: gpt-6-luna)
- Date: 2026-12-16
- Source: `855cdfc65207a6906c414e09a77d7f93267c5356`, point-in-time 2026-07-18; EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`

## Updated findings

- **CC-697 conditions — resolved.** The conditions now say section 527 does not apply.
- **CC-699(1) — marked divergence remains.** English lists an “appeal court”; French s. 699(1) does not separately list “un tribunal siégeant en appel,” unlike French s. 702(1). Revised DATA explicitly records the divergence as unresolved.
- **CC-703(1) statement — resolved.** The revised statement includes the Part XIX provincial-court-judge exclusion.
- **CC-703.2 statement — resolved.** It now says “to its manager, secretary or other senior officer of the organization or one of its branches,” matching both language texts.
- **Definition closure and external links — accounted for, with a verification limit.** Metadata declares 2 reused terms and 8 named gaps, matching the count of 10. DATA links `CC-2-PO` from CC-701(1) and `CC-2-ORG` from CC-703.2; the generator declares both IDs and imports their modules. This is sufficient for the second-reading protocol. Earlier slice contents were not inspected, so I cannot independently confirm the target definitions.

The s. 699(1) divergence remains marked as the only open issue. Per-field tallies were recomputed from the verdict list in `blind-second-reading.json`.

## Corrections by field

| Field | Rule | Correction and disposition |
|---|---|---|
| Conditions | CC-697 | Added the s. 527 carve-out condition; resolved. |
| Statement | CC-699-1 | DATA now marks the English/French appeal-court divergence; retained as the one final issue. |
| Statement | CC-703-1 | Restored the Part XIX provincial-court-judge exclusion; resolved. |
| Statement | CC-703-2-ORG | Corrected recipients to include a senior officer of the organization or one of its branches; resolved. This also records correction from an earlier intermediate draft. |
| Definition closure | — | Moved from unaccounted to accounted: 2 declared reused terms plus 8 named gaps, 10 total. Earlier slice contents were not inspected. |

## Revision audit tallies

Across the six primary fields (kind, actor, statement, conditions, overrides, quote):

- Pre-fix: 128 pass, 4 issue across 132 judgments; 18 of 22 rules right on all six.
- Final: 131 pass, 1 issue across 132 judgments; 21 of 22 rules right on all six. The remaining issue is the CC-699-1 English/French divergence.

These tally structures are also recorded in `revisionAudit` in the JSON so the counts can be derived from that artifact.
