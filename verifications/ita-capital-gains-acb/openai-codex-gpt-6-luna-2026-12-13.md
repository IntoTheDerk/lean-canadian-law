# Independent verification: ita-capital-gains-acb

- **Role:** independent cross-family lawyer agent / cross-family judge
- **Model family and version:** OpenAI Codex GPT-6-Luna
- **Date:** 2026-12-13 (review started 2026-12-12)
- **Layer:** cross-family-judge; main at `f4363a7ba724bf825d1d2c8d25b75d61f2ed42b5` records the drafter as Google Gemini (Antigravity).
- **Claim and statement:** issue #151; `stmt-83bcd4ee`
- **Jurisdiction:** Federal (Canada), Income Tax Act.
- **Pinned source:** laws-lois-xml `855cdfc`, I-3.3 EN/FR, pit-date 2026-06-18, consolidation 2026-10-30.

## Scope and result

Judged all 59 rules and all eight fields per rule (472 field verdicts) against the packet’s official English and French text. Result: **457 ok, 8 wrong, 7 contestable, 0 missing**. Every wrong or contestable verdict has a quoted statutory anchor in the raw record.

Wrong fields: kind (ITA-48.1-3, ITA-51-4); statement (ITA-53-1B); overrides (ITA-45-1D, ITA-47-2, ITA-49-5, ITA-51-4, ITA-52-1). Contestable fields: kind (ITA-45-1D); statement (ITA-47.1-26.1, ITA-48.1-4, ITA-53-2B, ITA-53-4); conditions (ITA-48.1-4); formula (ITA-51-3A). The bilingual statement in ITA-53-1B is wrong because the pinned French text contains a clause (D) parallel to English.

## Mechanical evidence

- `check_golden.py --committed-only`: passed, 0 faults; `check_counts.py`: passed.
- Block checker: 59 rules; 109 override edges (20 resolved, 89 marked unencoded); 20 combination theorems; lifted condition checks passed.
- Pinned accounting: 59 rules, 71 flags (43 D1, 26 T1, 2 T4); all align with scanner artifacts already documented in the registry, with no unexplained item.
- Pinned EN+FR comparator scan: 17 formulas, 0 unaccounted items.
- Full `lake build CaLaw`: passed (92 jobs). Manual boundary artifact: 63 additional Lean `decide` theorems passed, probing equality and adjacent values at applicable formula switches.

## Escalations and prior-run differences

The isolated adjudication resolved the read-as edge classifications for ITA-45-1D and ITA-47-2, the duplicate ITA-49-5 edge, and the application-gate classification for ITA-48.1-3. It left the bilingual date/reference questions contestable where the packet does not establish a definitive shared reading.

Against Anthropic Claude Fable 5.2’s 2026-12-11 run: this review disagrees on remaining override classification/duplication in ITA-45-1D, 47-2 and 49-5; on kind/override modeling in ITA-51-4 and 52-1; and treats ITA-48.1-4 and 53-2B bilingual scope as contestable. It identifies the ITA-53-1B French-clause caveat as wrong because clause (D) appears in both versions. ITA-51-3A’s undefined `C/A` input at A=0 is an additional formula boundary concern. ITA-47.1-26.1 remains contestable.

## Not checked

- **French version:** checked for all rules against English; the bilingual points above remain flagged.
- **Case law:** not checked; no case extracts were in the packet.
- **Guidance divergence:** CRA guidance and administrative interpretations not checked.
- **Provisions outside the closure:** external ITA provisions, regulations, and other Acts listed as packet gaps were not independently checked.
- **Versions after the pinned date:** not checked.

The review is limited to Federal Canadian ITA rules. The provisions intersect with corporate share/ACB treatment (including s. 51 and policy/share adjustments), but this run did not independently review CBCA or provincial Securities Acts.

**Raw verdicts:** [openai-codex-gpt-6-luna-2026-12-13.json](openai-codex-gpt-6-luna-2026-12-13.json)
**Packet:** [packets-openai-codex-gpt-6-luna-2026-12-12.json](packets-openai-codex-gpt-6-luna-2026-12-12.json)
**Manual boundary Lean artifact:** [manual-boundary-openai-codex-gpt-6-luna-2026-12-13.lean](manual-boundary-openai-codex-gpt-6-luna-2026-12-13.lean)
