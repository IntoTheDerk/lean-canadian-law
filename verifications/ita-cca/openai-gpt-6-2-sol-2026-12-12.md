# Capital cost allowance verification

Independent judge gpt-6.2-sol, 2026-12-12. Block `ita-cca`.

The registry describes the earlier reviewer as “independent blind second reading (same-family Gemini 4 Neon subagent, blind to tools/rules_ita-cca.py and drafting context)”. This is a reviewer attribution. The block entry does not explicitly identify the drafter’s model family. Same-family status for this run is undetermined from the registry, so the layer is second-reading.

Income Tax Act (I-3.3), consolidation 2026-10-30, lims pit-date 2026-06-18, and Income Tax Regulations (C.R.C., c. 945), lims pit-date 2026-10-23, EN/FR, snapshot 855cdfc65207a6906c414e09a77d7f93267c5356 (Laws Site Update 2026-11-16).

## Scope and verdicts

264 fields across all 33 rules. 219 ok, 18 wrong, 27 missing and 0 contestable. 16 gap calls and 0 escalations. The eight fields were judged in the order kind, actor, statement, conditions, amounts, formula, overrides and defLinks. Conditions include the current typed lift. Bilingual readings agreed on 31 rules, with shared meanings recorded on two.

| Field | Wrong | Missing | Contestable |
|---|---:|---:|---:|
| kind | 0 | 0 | 0 |
| actor | 1 | 1 | 0 |
| statement | 6 | 12 | 0 |
| conditions | 3 | 6 | 0 |
| amounts | 0 | 0 | 0 |
| formula | 8 | 0 | 0 |
| overrides | 0 | 3 | 0 |
| defLinks | 0 | 5 | 0 |

- `ITA-20-1A` — conditions wrong.
- `ITA-20-16` — conditions missing.
- `ITA-20-16-1` — statement missing, conditions missing.
- `ITA-13-2` — actor wrong, conditions missing.
- `ITA-13-4` — statement missing, conditions missing.
- `ITA-13-7` — statement wrong, conditions missing, overrides missing.
- `ITA-13-7-1` — actor missing, statement missing, defLinks missing.
- `ITA-13-21-DP` — statement missing, overrides missing.
- `ITA-13-21-PD` — statement wrong.
- `ITA-13-21-UCC` — statement wrong, defLinks missing.
- `ITA-13-26` — defLinks missing.
- `ITA-13-27` — statement missing, conditions wrong.
- `ITA-13-28` — statement missing.
- `ITA-13-29` — statement missing, conditions missing, defLinks missing.
- `ITA-13-34` — statement missing, overrides missing.
- `ITR-1100-1-A` — statement missing.
- `ITR-1100-1-A-I` — formula wrong.
- `ITR-1100-1-A-VIII` — formula wrong.
- `ITR-1100-1-A-X` — formula wrong.
- `ITR-1100-1-A-XII` — statement missing, formula wrong.
- `ITR-1100-1-A-XII-1` — formula wrong.
- `ITR-1100-1-A-XXXVI` — formula wrong.
- `ITR-1100-1-A-XXXIX` — formula wrong.
- `ITR-1100-1-A-XL` — statement wrong, formula wrong.
- `ITR-1100-2` — statement wrong, defLinks missing.
- `ITR-1100-3` — conditions wrong.
- `ITR-1100-11` — statement missing.
- `ITR-1100-15` — statement missing.
- `ITR-1102-1` — statement wrong.

## Mechanical checks

- GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)
- COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)
- 22/22 committed CCA golden and interaction results reproduced using exact rational arithmetic on the JSON expressions. Lean theorems were not executed.
- Exact-rational scan checked eight class caps one unit below/at/above, five excess floors and three consecutive day counts. All eight class expressions return a negative value on negative adjusted UCC.
- Not run. No block-specific vars artifact in tools/.

## Disagreements with earlier runs

The Gemini comparison is against its pre-fix field verdicts. Same-class findings with different bases and the short-year example clarification are recorded in the raw verdict file.

### anthropic-claude-fable-5-2 (54 field verdict differences)

| Rule | Field | This run | Earlier run |
|---|---|---|---|
| ITA-20-1A | conditions | wrong | ok |
| ITA-20-1A | defLinks | ok | contestable |
| ITA-20-16 | conditions | missing | ok |
| ITA-20-16-1 | statement | missing | ok |
| ITA-20-16-1 | conditions | missing | contestable |
| ITA-13-2 | kind | ok | contestable |
| ITA-13-2 | actor | wrong | ok |
| ITA-13-2 | conditions | missing | ok |
| ITA-13-4 | statement | missing | ok |
| ITA-13-4 | conditions | missing | contestable |
| ITA-13-4 | formula | ok | contestable |
| ITA-13-7 | actor | ok | contestable |
| ITA-13-7 | statement | wrong | contestable |
| ITA-13-7 | conditions | missing | ok |
| ITA-13-7 | formula | ok | contestable |
| ITA-13-7 | overrides | missing | contestable |
| ITA-13-7-1 | actor | missing | contestable |
| ITA-13-7-1 | statement | missing | contestable |
| ITA-13-7-2 | actor | ok | contestable |
| ITA-13-21-DP | statement | missing | ok |
| ITA-13-21-DP | overrides | missing | ok |
| ITA-13-21-PD | statement | wrong | ok |
| ITA-13-21-PD | conditions | ok | contestable |
| ITA-13-21-UCC | defLinks | missing | contestable |
| ITA-13-26 | defLinks | missing | ok |
| ITA-13-27 | statement | missing | ok |
| ITA-13-27 | conditions | wrong | ok |
| ITA-13-28 | statement | missing | ok |
| ITA-13-29 | statement | missing | contestable |
| ITA-13-29 | formula | ok | contestable |
| ITA-13-34 | actor | ok | contestable |
| ITA-13-34 | statement | missing | ok |
| ITA-13-34 | overrides | missing | ok |
| ITR-1100-1-A | statement | missing | ok |
| ITR-1100-1-A-I | formula | wrong | ok |
| ITR-1100-1-A-VIII | formula | wrong | ok |
| ITR-1100-1-A-X | formula | wrong | ok |
| ITR-1100-1-A-XII | statement | missing | ok |
| ITR-1100-1-A-XII | formula | wrong | ok |
| ITR-1100-1-A-XII-1 | formula | wrong | ok |
| ITR-1100-1-A-XXXVI | formula | wrong | ok |
| ITR-1100-1-A-XXXIX | formula | wrong | ok |
| ITR-1100-1-A-XL | statement | wrong | ok |
| ITR-1100-1-A-XL | formula | wrong | ok |
| ITR-1100-2 | statement | wrong | contestable |
| ITR-1100-2 | overrides | ok | contestable |
| ITR-1100-2 | defLinks | missing | contestable |
| ITR-1100-3 | conditions | wrong | ok |
| ITR-1100-11 | statement | missing | ok |
| ITR-1100-11 | conditions | ok | contestable |
| ITR-1100-15 | statement | missing | ok |
| ITR-1100-15 | conditions | ok | contestable |
| ITR-1102-1 | statement | wrong | contestable |
| ITR-1102-1 | conditions | ok | missing |

### gemini-4-neon-pre-fix (58 field verdict differences)

| Rule | Field | This run | Earlier run |
|---|---|---|---|
| ITA-13-4 | statement | missing | wrong |
| ITA-13-4 | overrides | ok | missing |
| ITA-13-4 | amounts | ok | missing |
| ITA-13-7 | statement | wrong | missing |
| ITA-13-7 | defLinks | ok | missing |
| ITA-13-7 | amounts | ok | contestable |
| ITA-13-27 | statement | missing | wrong |
| ITR-1100-2 | statement | wrong | contestable |
| ITR-1100-3 | overrides | ok | missing |
| ITR-1102-1 | amounts | ok | missing |
| ITA-13-4 | formula | ok | contestable |
| ITA-13-29 | formula | ok | contestable |
| ITA-13-21-DP | overrides | missing | contestable |
| ITR-1100-1-A | defLinks | ok | missing |
| ITR-1100-1-A-I | defLinks | ok | missing |
| ITR-1100-1-A-VIII | defLinks | ok | missing |
| ITR-1100-1-A-X | defLinks | ok | missing |
| ITR-1100-1-A-XII | defLinks | ok | missing |
| ITR-1100-1-A-XII-1 | defLinks | ok | missing |
| ITR-1100-1-A-XXXVI | defLinks | ok | missing |
| ITR-1100-1-A-XXXIX | defLinks | ok | missing |
| ITR-1100-1-A-XL | defLinks | ok | missing |
| ITA-20-1A | conditions | wrong | ok |
| ITA-20-16 | conditions | missing | ok |
| ITA-20-16-1 | statement | missing | ok |
| ITA-20-16-1 | conditions | missing | ok |
| ITA-13-2 | actor | wrong | ok |
| ITA-13-2 | conditions | missing | ok |
| ITA-13-4 | conditions | missing | ok |
| ITA-13-7 | conditions | missing | ok |
| ITA-13-7-1 | actor | missing | ok |
| ITA-13-7-1 | statement | missing | ok |
| ITA-13-7-1 | defLinks | missing | ok |
| ITA-13-21-DP | statement | missing | ok |
| ITA-13-21-PD | statement | wrong | ok |
| ITA-13-21-UCC | statement | wrong | ok |
| ITA-13-21-UCC | defLinks | missing | ok |
| ITA-13-27 | conditions | wrong | ok |
| ITA-13-28 | statement | missing | ok |
| ITA-13-29 | statement | missing | ok |
| ITA-13-29 | conditions | missing | ok |
| ITA-13-29 | defLinks | missing | ok |
| ITA-13-34 | statement | missing | ok |
| ITA-13-34 | overrides | missing | ok |
| ITR-1100-1-A | statement | missing | ok |
| ITR-1100-1-A-I | formula | wrong | ok |
| ITR-1100-1-A-VIII | formula | wrong | ok |
| ITR-1100-1-A-X | formula | wrong | ok |
| ITR-1100-1-A-XII | statement | missing | ok |
| ITR-1100-1-A-XII | formula | wrong | ok |
| ITR-1100-1-A-XII-1 | formula | wrong | ok |
| ITR-1100-1-A-XXXVI | formula | wrong | ok |
| ITR-1100-1-A-XXXIX | formula | wrong | ok |
| ITR-1100-1-A-XL | statement | wrong | ok |
| ITR-1100-1-A-XL | formula | wrong | ok |
| ITR-1100-3 | conditions | wrong | ok |
| ITR-1100-11 | statement | missing | ok |
| ITR-1100-15 | statement | missing | ok |

### Bilingual classifications compared with Claude

- ITA-13-7 — agree here, diverge-shared-meaning in Claude. The covered changes of use, cap, mixed-use allocation and exception to scope align.
- ITA-13-21-PD — agree here, diverge-shared-meaning in Claude. Both texts permit the reasonable-time repair exclusion and both use an inclusive list.
- ITA-13-21-UCC — agree here, diverge-shared-meaning in Claude. The blind pass recorded agreement on the formula and broad input descriptions. After comparison, this run also identified the more precise English timing and attribution limits in B and F/G and recorded them as the shared reading.
- ITA-13-27 — agree here, diverge-shared-meaning in Claude. Both texts set the earliest event. The English trailing corporate partial-cost rule appears inside French paragraph (f) with the same scope.
- ITA-13-29 — agree here, diverge-shared-meaning in Claude. The election is filed for the particular year and accelerates availability immediately before the inclusion year ends. Both versions use the same basis for allowable amounts.
- ITR-1100-15 — agree here, diverge-shared-meaning in Claude. The same expanded input base and cap appear in both versions.
- ITR-1102-1 — agree here, diverge-shared-meaning in Claude. Both texts use the same acquisition cutoff and narrower creator exception for works in (e)(i) and (ii).

This run reviewed the French text for all 33 rules, the eight Schedule II class descriptions and the adjacent Class 10.1 definition, plus the ITA s. 257 floor text. Gemini reported only automated French comparator coverage, and Claude listed Schedule II class descriptions outside its packet.

## Not checked

- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date
- lake build CaLaw was not run in this environment (operator skipped it because the host was too small).
- CCA-specific Lean golden, interaction, boundary and property theorems were inspected as committed evidence but not executed in Lean.
- Accounting was not run because no ita-cca vars file exists in tools/.

## Bottom line

The run found omissions in statutory conditions, definition links and timing rules, including details of long-term projects and the half-year adjustment. All eight class formulas apply the correct rates and return a negative value on a negative adjusted UCC input. The raw verdicts anchor each substantive finding to the packet.
