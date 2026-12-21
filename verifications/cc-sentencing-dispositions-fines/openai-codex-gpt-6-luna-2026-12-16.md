# cc-sentencing-dispositions-fines: Layer 5 adversarial review, 16 Dec 2026

## Run record

- **Role:** Layer 5 adversarial EN/FR parity reviewer (lawyer agent)
- **Model family and version:** OpenAI Codex (GPT-6 Luna)
- **Date:** 2026-12-16
- **Source version:** Criminal Code (C-46), Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `eng/acts/C-46.xml` and `fra/lois/C-46.xml`; consolidation 2026-07-22, `lims:pit-date` 2026-07-18, `lims:current-date` 2026-07-21.
- **Packet:** `results/cc-sentencing-dispositions-fines-rules.json`, `tools/rules_cc-sentencing-dispositions-fines.py`, the two official XML files, `docs/rule-shape.md`, `docs/error-patterns.md`, and the four prior second-reading verdicts.
- **Scope:** All 38 rules, all eight fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks); 304 field slots. Bilingual reading covered every encoded provision in ss. 734–734.8. No rule data was edited.

## Adversarial result

No confirmed defect. No wrong, missing, or contestable field was found in this pass. The earlier three rounds contain findings now resolved in the revised draft; their final round's three defensible observations remain observations, not defects. This run independently checked their live impact, particularly the shared-meaning scope of CC-734.3-READ, the s. 734.8(1) penalty definition/link, the order-payment scope condition, the two distinct acceptance constraints in s.  734.8(3), and amounts/units.

The s. 734.8(3) versions express the same cumulative constraints in different sentence structures. English says “one day, or a whole number multiple of one day” and separately bars acceptance until applicable warrant fees are paid; French joins both under the post-execution clause (“à moins que ... un nombre entier de jours ... et que les frais ... n'aient été acquittés”). CC-734.8-3-a and -3-b encode the two constraints separately, and neither applies the execution limit to the offer itself. Shared meaning: both constraints govern acceptance of a part payment after execution.

Other textual differences reviewed against the affected rules: s. 734.3 English “shall be read as including a reference” and French “vaut mention” converge on a reference to the changed order; the French text has no enacted reference to an “ordonnance” in s. 734(6) or s. 734.6(2), so the draft's omission of those English-only deeming edges follows the narrower shared meaning. Section 734.6(2) French adds “contre le délinquant” and “devant ce tribunal”; the encoded statement follows the broader English and its civil-judgment fiction, with the bilingual difference recorded here. Section 734.8(1)(a) has English singular “the fine” and French plural “les amendes”; both support the fine variable in context. In s. 734.5, French “document — licence ou permis” was read with “document” as the general class, consistent with “licence, permit or other similar instrument.” Section 734.5(c) English says “His Majesty in right of Canada,” while the French says “Sa Majesté du chef du Canada” and English paragraphs (a) and (b) say “Her Majesty”; this is an English source-text inconsistency, not a distinct rule encoded by this block.

No coverage gap identified within the block. Existing named gaps remain: provincial minimum hourly wage; provincial-regulation amounts for committing and conveying; revenue law of Canada; licence/permit instruments; reasonable excuse; and case-law-dependent matters such as assessment of ability to pay.

## Error-pattern sweep

Checked the complete `docs/error-patterns.md` library, entries 1–98, across the full rule set. The sweep included structure and status, operative wording and scope, kinds/modalities, edge presence/direction, definition closure, every amount and comparator, formula shape, bilingual divergence, quote boundaries, and editorial contamination. Particular live checks included patterns 13–18 (kind, overrides and definitions), 36/52/54/55/70 (subject-to and deeming coverage), 42 (scope limits in conditions), 79/81–98 (quotation, split modalities, edge semantics, bilingual and compression failures). No pattern instance was confirmed. Mechanical checks below provide the mechanical subset; the remaining patterns were judged against the provision text rather than treated as passed by tooling.

## Prior-run comparison

The round 1 wrong findings on missing edges, the s. 734(5) cap, conditions, one-day units, the simple-sum penalty formula, and the French fee bar are reflected in the revised rules. Round 2's missing s. 734.2(2) read-in edge, default-of-payment defLink, and after-execution condition placement were addressed. Round 3 found no wrong fields. Its defensible points remain: the English-only order references are not given French deeming edges; “In this section” is stated in CC-734.8-1 rather than repeated in conditions; and the CC-734.8-3-a amount label's unit wording is imperfect though the amount and rule text state days. This Layer 5 run does not elevate those points to defects. The s. 734.8(3) shared-meaning conclusion agrees with all three rounds.

## Mechanical checks

- `python3 tools/rules_cc-sentencing-dispositions-fines.py`: 38 rules; 62 edges (46 encoded, 16 external); 17 defLinks; quote, edge-word, section, defLink, amount, formula and golden-value checks passed.
- `python3 tools/check_golden.py`: passed.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/accounting.py --rules results/cc-sentencing-dispositions-fines-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: 38 rules, 0 unaccounted items.
- `python3 tools/comparators.py --rules results/cc-sentencing-dispositions-fines-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml`: 1 formula rule, 0 unaccounted items.
- `python3 tools/boundary.py ...`: 2 theorems over the one typed formula; passed in subsequent Lean build.
- `lake env lean CaLaw/Rules/SentencingFines.lean`: passed.
- `lake build CaLaw`: passed (warnings in existing unrelated files only).

The block-specific agent brief at `https://law.nshipyard.com/b/cc-sentencing-dispositions-fines/agent.txt` returned HTTP 404 on this run. The repository instructions, source protocol, block registry, and existing verification artifacts were available and followed.

## Not checked

- Case law.
- Guidance divergence.
- Provisions outside the block's closure.
- Versions after the pinned source date.

This run's artifact records role, model family/version, date, and source version. It records no credential or human sign-off.
