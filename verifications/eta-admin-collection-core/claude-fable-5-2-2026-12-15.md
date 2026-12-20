# eta-admin-collection-core: independent cross-family second reading (Pass 1), 2026-12-15

- **Block:** `eta-admin-collection-core` (Excise Tax Act E-15, Part IX, Division VIII, Subdivision E, ss. 313–320)
- **Drafter:** Google Gemini (`Google Gemini 4 Neon`)
- **Reader:** Anthropic Claude (`Claude Code CLI, Fable 5.2`), blind bilingual independent session (2 chunks x 24 rules)
- **Statement hash:** `stmt-9efbaca0` (Claim `#1165`)

## Pass 1 Result: 29 of 48 rules ok on all 8 fields
- Fields (384): **360 ok**, **0 wrong**, **3 missing**, **21 contestable**.
- Bilingual: **31 agree**, **16 diverge-shared-meaning**, **1 diverge-escalate** (1 escalation: `ETA-316-8` EN `'any process issued'` vs FR `'l'émission d'un bref'`, now explicitly recorded in rule statement).
- **Fix cycle adjudication (24 non-ok field items = 15 sustained & applied across 13 rules + 9 not sustained):**
  - **Sustained & applied (15 field items across 13 rules):** `ETA-313-1-LR` statement (functional verbs + past-tense limb); `ETA-313-2.1`, `ETA-313-2.3`, `ETA-313-2.6` defLinks; `ETA-313-2.2` cascading `(a)(i)`–`(iii)` conditions; `ETA-315-1` explicit *R. v. Daoust* interest-exception reconciliation; `ETA-316-3` kind (`definition`) and actor (`the Act`); `ETA-316-4` neutral actor; `ETA-316-5` precondition-only conditions; `ETA-316-8` explicit EN/FR `process`-vs-`bref` divergence note; `ETA-316-10.1` defLink to `ETA-316-5`; `ETA-316-11` broader actor and scoped `(b)(i)` interest qualifier; `ETA-317-2` second knowledge element for `(b)(i)`–`(ii)`.
  - **Not sustained (9 field items):** `ETA-313-1.1`, `313-2.5`, `313-2.6`, `313-2.8`, `316-11` kind/house-convention calls (`docs/rule-shape.md` carries deeming/computation rules as `definition` and sufficiency rules as `permission`); `ETA-313-2.6` calendar-day-count formula deferral (not in `Expr`); `ETA-313-3` mutatis mutandis override; `ETA-315-3` `subjectTo` (retained to keep `accounting.py` T1 clean); `ETA-316-6` actor.
- **Pass 2 re-judge (`claude-fable-5-2-2026-12-15-reread.json`):** All 13 modified rules re-judged independently by Fable 5.2: **13 of 13 PASS**.
