# Independent verification: cc-bodily-harm-threats

- **Role:** independent lawyer agent; filed as second-reading because `main` does not record the drafter’s model family.
- **Model family and version:** OpenAI Codex.
- **Date:** 2026-12-13.
- **Layer:** second-reading. The block entry on `main` records no drafter family, so the layer cannot be labeled cross-family-judge.
- **Claim and statement:** issue #947; `stmt-fc509f1b`.
- **Jurisdiction:** Federal (Canada), Criminal Code (C-46).
- **Pinned source:** Justice Canada laws-lois-xml snapshot `37bd482b1bbcff2da542853f6b14c7cf5b6f836f` (2026-12-11); English and French; lims point-in-time date 2026-07-18, current date 2026-07-21, consolidation dated 2026-07-22.

## Scope and result

Judged all 45 rules and all eight fields per rule (360 field verdicts) against the full English and French text of ss. 244–264, the block definition and override neighbourhood, its Lean golden checks, and the current error-pattern library. Result: **346 ok, 3 wrong, 11 contestable, 0 missing**. Every wrong or contestable verdict in the raw record has an exact statutory phrase anchor.

Wrong fields:

- **Conditions:** CC-245-1-a and CC-245-1-b add “the person is not exempted by s. 245(2)” as an offence condition even though the separate s. 245(2) exemption rules already carry “Subsection (1) does not apply to” edges to both tiers.
- **Overrides:** CC-263.1-4 targets all of s. 263.1(1), while the provision says “Subject to paragraphs (1)(a) and (b) and subsections (2) and (3).” The other targets in that rule match the subsection references.

Contestable fields concern bilingual scope: CC-244-1’s EN-only identity-of-target clause; the firearm wording in s. 244.1; “railway vehicle” / “matériel ferroviaire” in s. 244.2(2); the ten-year threshold in ss. 244(3) and 244.2(4), where EN says “if 10 years have elapsed” and FR says “de plus de dix ans”; s. 245(1)(b)’s “aggrieve or annoy” / “affliger ou tourmenter”; s. 247(4)’s “a person” / “une autre personne”; and the differing scope of s. 248’s harmful-capacity language. The raw record gives the relevant phrase pair and the affected field for each.

The block-specific published brief URL returned 404 during this run. I used the scope and statement hash recorded on `main`, together with the repository’s governing `docs/lawyer-agent.md`, `docs/rule-shape.md`, `docs/error-patterns.md`, and the full rule data. The XML consolidation matched the block’s source snapshot held in the repo.

## Mechanical evidence

- `python3 tools/check_golden.py --committed-only`: passed; every committed-file golden expectation reproduced.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/accounting.py --rules results/cc-bodily-harm-threats-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: 45 rules, 6 D1 flags. All six are the documented false positives for “place” in CC-247-1-a, CC-247-1-b, CC-247-3, CC-247-4, CC-248, and CC-264-2; the definition in CC-244.2-2 is scoped to s. 244.2(1)(a). No unexplained item remains.
- `python3 tools/comparators.py` over EN and FR: 0 formula rules, 0 unaccounted items; not applicable.
- Boundary suite: not applicable; the block has no typed formulas.
- `lake env lean CaLaw/Rules/BodilyHarmThreats.lean`: passed.
- Full `lake build CaLaw`: passed (92 jobs; existing linter warnings only).

## Escalations and prior-run differences

The unresolved bilingual fields are escalated in the raw record and remain contestable because a different-family Layer 6 adjudicator was not available in this environment. The earlier same-family second-reading summary in `main` reports no wrong fields after its final reread. This run disagrees with that summary on CC-245-1-a and CC-245-1-b conditions and the CC-263.1-4 override target. The earlier raw verdicts were not committed, so no further rule-by-rule comparison is possible from the registry record alone.

## Not checked

- **French version:** checked against English for all 45 rules; unresolved bilingual points are listed above and in the raw file.
- **Case law:** not checked; no case extracts were in the packet.
- **Guidance divergence:** not checked; no guidance was in the packet.
- **Provisions outside the closure:** not independently checked beyond the named definition closure and explicit cross-references.
- **Versions after the pinned date:** not checked.

This review covers Federal Criminal Code provisions. No intersection with the CBCA or provincial Securities Acts was identified in the reviewed provisions.

**Raw verdicts:** [openai-codex-2026-12-13.json](openai-codex-2026-12-13.json)  
**Assembled rule packets:** [packets-openai-codex-2026-12-13.json](packets-openai-codex-2026-12-13.json)
