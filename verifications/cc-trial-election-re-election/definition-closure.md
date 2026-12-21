# Definition closure: cc-trial-election-re-election

Claim #1772; statement hash `stmt-42468a94`.

## Sources and period

- Federal (Canada), Criminal Code Part XIX, ss. 560, 561, 561.1, 562 and 562.1.
- Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`.
- C-46 English XML SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; French XML SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.
- Point-in-time date 2026-07-18; XML current-date 2026-07-21; review date 2026-12-19.
- Sections 560(5) and 561.1(7) are repealed; they are excluded from operative rules.

## Closure estimate

The final closure scan identified 32 definition dependencies. Existing provider definitions linked by the generator are `CC-2-PERSON`, `CC-2-PROSECUTOR`, `CC-2-PROVINCIAL-COURT-JUDGE`, `CC-2-JUSTICE`, `CC-2-CLERK`, `CC-2-IND`, `CC-2-RELEASE-ORDER`, and `CC-552-JUDGE`. The generator verifies every link against its provider results file. The estimate is below the 40-term sizing trigger.

Other statutory terms and procedural concepts within the closure, not independently defined or encoded in this slice, include accused, election, re-election, mode of trial, preliminary inquiry and its completion, charge, offence, information, indictment, prosecutor's written consent, clerk, judge having jurisdiction, court, custody, notice, undertaking, release order, summons, warrant, and evidence taken before a coroner. Where an existing definition provider exactly matches the provision usage, it is linked; the remaining concepts stay in prose.

## Named gaps

- The meaning and fact-specific date of completion of a preliminary inquiry are not determined here.
- The computation of the 60-day windows is not typed. The rules preserve the text's before/on-or-after boundary language.
- Locally fixed time limits and applicable court rules under ss. 482 and 482.1 are not encoded.
- The statutory effect and contents of appearance notices, undertakings, release orders, summonses, warrants, and coroner evidence are outside this scope.
- Section 561 was amended by 2026, c. 11, s. 33, in force 2026-07-18 per the pinned consolidation. This packet records the consolidated text only; it makes no claim about prior elections or transition/savings effects.
- Section 561(3)(a) has an English/French modal divergence (`shall` / `peut`). Separate English duty (`CC-561-3-a`) and French permission (`CC-561-3-a-FR`) records preserve the difference.
- Section 561(3)(b) has both an actor-label difference (English `the justice`; French `le juge de paix`) and a modal divergence (`shall` / `peut`). Separate English duty (`CC-561-3-b`) and French permission (`CC-561-3-b-FR`) records preserve both differences.
- Section 561.1(6) states written prosecutor consent in English; the French text says consent accompanies the notice if applicable without specifying writing. This distinction is marked in the conditions.
- Section 561.1(8) cites subsections (4) to (7) in English, including repealed subsection (7); the French text gives no subsection cross-reference. The difference is marked in the rule.
- Sections 561.1 and 562.1 provide distinct Nunavut routes and displace ss. 561 and 562 for Nunavut proceedings, respectively; the encoded gates capture those statutory displacements.

No amount or typed formula is present, so formula worked examples and formula checking are not applicable. This block has no identified CBCA or provincial Securities Act intersection; it is a Criminal Code procedure block.

## Reviewer of record

Agent role: rules-block drafter; model family/version: OpenAI Codex GPT-6 Luna; date: 2026-12-20; source version: Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, C-46 EN/FR, point-in-time 2026-07-18.
