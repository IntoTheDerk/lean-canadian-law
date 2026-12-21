# Independent verification: Mental disorder appeals

- **Block:** `cc-mental-disorder-appeals` (claim issue #1441)
- **Reviewer of record:** independent lawyer-agent verification run, OpenAI Codex, GPT-6 (exact deployment version not surfaced)
- **Date:** 2026-12-19
- **Layer:** second-reading. The block's registry entry on main does not record the drafter's model family; the task rule therefore requires this layer.
- **Drafter family:** not recorded in the block entry on main; whether this run is same-family cannot be established.
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, C-46 EN/FR, point-in-time 2026-07-18 (XML current-date 2026-07-21).
- **Statement hash:** `stmt-1ef89170`, as recorded in `docs/rules-blocks.json`.

## Scope and method

Judged all 28 rules and all 224 fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks) in English and French. The pinned XML hashes are EN `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` and FR `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.

The mechanical pre-pass passed: block checker (28 rules, 7 edges, 2 internal edges, 95 definition links, 42 prose conditions, 4 combination theorems, 11 Lean golden checks); committed goldens; counts; accounting (0 unaccounted items); comparator accounting (0 formula rules, not applicable); targeted Lean compilation; full `lake build CaLaw` (253 jobs). The checker confirmed bilingual deadline, quote, override-word, and section checks.

## Findings

Three field findings remain:

- `CC-672.74-1.statement` — **contestable**. English says the recipient is the court or Review Board “that made the disposition”; French includes the body that made the appealed placement order. The rule records the difference but the applicable recipient in a placement-only appeal remains unsettled.
- `CC-672.74-2-TIME.statement` — **contestable**. English permits “within any time” the court or judge directs; French says “dans tel délai supplémentaire.” Whether a direction can shorten the default transmission time remains unsettled.
- `CC-672.75.overrides` — **missing**. Section 672.75 says filing notice “suspends the application of that disposition.” The rule has no edge to the s. 672.58 disposition whose application is suspended.

Totals: **1 missing override edge, 2 contestable statement fields**; no other field defects identified. The raw file includes the eight field verdicts, operative-phrase accounting, bilingual assessment, gap calls, and escalations for each rule.

## Disagreements with the prior Steward reread

The Steward reread recorded Pass for all 196 fields. This run differs on:

- `CC-672.74-1.statement`: contestable here because the two texts name different recipient classes for placement-only appeals.
- `CC-672.74-2-TIME.statement`: contestable here because “any time” and “additional period” leave a material extension-versus-shortening question.
- `CC-672.75.overrides`: missing here because the stated suspension has no edge to the disposition whose application is suspended.

These are disagreements for independent adjudication; they do not change the judged rules in this verification.

## Applicability and not checked

This review assesses the pinned consolidated text only. The packet did not reconstruct every amending Act, commencement order, transitional clause, or savings boundary, so it does not establish application to historical facts outside this consolidation. A gap call in the raw record identifies that limit.

Not checked: case law; guidance divergence; provisions outside the supplied definition/dependency closure; versions after the pinned date. The French version was checked.

## Evidence

- **Raw verdicts:** [openai-codex-gpt-6-2026-12-19.json](openai-codex-gpt-6-2026-12-19.json)
- **Registry entry:** added to `docs/rules-blocks.json`.
- **Verdict/fix separation:** this run records findings only and does not edit any judged rule or prior verification artifact.
