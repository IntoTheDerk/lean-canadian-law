# Definition closure and named gaps

Block: `cc-jury-trial-participation-procedure`  
Reviewer of record: drafter, OpenAI Codex GPT-6 Luna  
Review date: 2026-12-19  
Source version: Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; Criminal Code C-46 English and French; point-in-time 2026-07-18, XML current-date 2026-07-21. EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.

## Count

The scoped provisions use seven Criminal Code defined terms directly: organization, counsel, prosecutor, indictment, audioconference, videoconference, and unfit to stand trial. Tracing the statutory definitions adds eight distinct terms: person, Attorney General, count, mental disorder, justice, provincial court judge, chairperson, and Review Board. The closure is 15 terms total.

Two definition rules are in this slice: `CC-2-AUDIO` and `CC-2-VIDEO`. The other 13 definitions are linked from completed blocks:

- `cc-jury-qualifications-empanelling`: `CC-2-ORGANIZATION`, `CC-2-COUNSEL`, `CC-2-PROSECUTOR`, `CC-2-PERSON`, `CC-2-IND`, `CC-2-COUNT`, `CC-2-AG`.
- `cc-appeals-supreme-court`: `CC-2-UNFIT-TO-STAND-TRIAL`, `CC-2-MENTAL-DISORDER`, `CC-2-PROVINCIAL-COURT-JUDGE`.
- `cc-jury-prior-convictions-jurisdiction`: `CC-2-JUSTICE`.
- `cc-mental-disorder-definitions`: `CC-672.1-CHAIRPERSON`, `CC-672.1-REVIEW-BOARD`.

The slice kernel theorem `def_links_resolve` checks every direct link against those 13 dependency definitions and the two local definitions.

## Named gaps and scope limits

- The scoped provisions use “court” and “judge” as institutional terms. Neither is a general definition in Criminal Code s. 2. The Code has context-specific definitions at ss. 164, 320, 493, 552, 672.1 and other sections; those apply in their own Part or provision context and are not imported into Part XX. Their ordinary contextual meaning in ss. 650–654 remains prose debt; this slice does not claim to settle that meaning.
- “Writ of habeas corpus” in s. 650.01(3)(a) has no definition in the 15-term closure. Its legal meaning is outside this statutory slice; the phrase is retained in the statement/conditions.
- Section 650(1)'s authorization cross-reference to ss. 715.231–715.241 is retained, but the substantive remote-attendance rules in those sections are outside this block.
- The English and French texts differ on the scope of s. 650(1.1) appearance by counsel, and on the order trigger in s. 650.01(4). Both differences remain expressly reserved in the rules.
- Section 652.1(2) states a draw method for 13 or 14 jurors but no method for a count above 14. The encoded rule states this limit.

## Golden timing note

Four golden cases are present in `results/cc-jury-trial-participation-procedure-golden.json`. The cases were recorded after the first data pass and before the independent reading and correction cycle, rather than before any draft data was written. This timing deviation is disclosed rather than represented as pre-draft work.
