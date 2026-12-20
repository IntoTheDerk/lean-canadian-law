# Independent cross-family verification: cc-sentencing-principles

- **Block:** `cc-sentencing-principles` — Sentencing principles
- **Claim:** #975
- **Statement hash:** `stmt-59db87ce` (verified in `docs/rules-blocks.json`)
- **Layer:** cross-family-judge
- **Drafter family:** Meta (Muse Spark), recorded in the block entry on `main`
- **Judge of record:** independent lawyer agent, OpenAI Codex (`gpt-6-luna`)
- **Date:** 2026-12-15
- **Jurisdiction / Act:** Federal (Canada), Criminal Code (C-46)
- **Source version:** `C-46.xml`, English and French; both files record `lims:pit-date="2026-07-18"` and `lims:current-date="2026-07-21"` in `src-data/laws-lois-xml`.

## Scope and method

Judged 46/46 rules and all 368 core fields in order (kind, actor, statement, conditions, amounts, formula, overrides, defLinks). Ran an English/French shared-meaning comparison for all 46 rules and operative-phrase accounting for each rule. The raw record includes a per-rule verdict, phrase map, bilingual result, gap calls, escalations, and the fixed not-checked menu. All `wrong` and `contestable` judgments have quoted source anchors; source-substring validation found 0 anchor errors.

The definition closure has 8 terms, with 2 encoded in the block and 6 definition gaps (intimate partner, peace officer, offence, every one, victim, serious offence); the packet also identifies case-law weighing of Aboriginal offender circumstances as outside the statutory closure. The block has 14 override edges: 12 deeming edges with unencoded subject-matter targets, and 2 `subjectTo` edges to enactment limitations. The rule packets contain no golden cases for this block.

## Findings

Across the 368 core-field judgments: 2 missing conditions, 1 wrong defLinks field, 1 wrong statement, and 1 contestable statement. Two additional two-reading questions received fresh Layer 6 adjudication; the raw record contains both decisions.

- `CC-718.2-A.defLinks`: surplus link to `CC-467.1-CO`; the chapeau concerns relevant aggravating/mitigating circumstances and the definition is used in separately encoded subparagraph (a)(iv).
- `CC-718.2-A-III1.statement`: contestable because EN says “considering their age and other personal circumstances,” while FR says “en raison de son âge et de tout autre élément de sa situation personnelle,” which may require a causal nexus.
- `CC-718.3-2.conditions`: missing the minimum-punishment carve-out “unless it is declared to be a minimum punishment.”
- `CC-718.3-7.conditions`: missing the branch-specific s. 163.1 exclusions and “another child” limit that govern the consecutive-sentence directions.
- `CC-718.3-7.statement`: wrong because the statement appends the repeal of subsection (8) to the rule for subsection (7); fresh adjudication confirmed that the annotation is outside the cited provision.

Bilingual pass (46 rules): 26 versions agree, 17 diverge with a shared meaning recorded, and 3 diverge and are escalated. The three escalations are s. 718.2(a)(iii.1) (contextual versus causal connection), s. 718.21(b) (planning versus complexity of preparations), and s. 718.21(g) (regulatory-body sanction versus the French penalty wording). For s. 718.21(f), the narrower shared meaning is regulatory penalties, as specified in EN.

Seven gap calls identify the missing definition of “serious offence,” “intimate partner” (used by ss. 718.2(a)(ii) and 718.201), and “peace officer,” the case-law interpretation of s. 718.2(e), and two unresolved shared-meaning gaps at ss. 718.2(a)(iii.1) and 718.21(g). A further isolated Layer 6 reading retains s. 718.21(b) as contestable because “degree of planning” and “degree of complexity of preparations” are not demonstrably coextensive. The s. 718.04 condition question was resolved as adequate because the statement retains the example and the condition carries the broader vulnerability test. No guidance-dependent finding was made.

## Mechanical checks

- Read-only block checker against official English XML: **PASS** — 46 rules, 14 override edges (0 encoded, 14 unencoded), 16 definition links, 0 typed formulas; quote, override-words, section and defLink checks all pass.
- `python3 tools/check_golden.py --committed-only`: **PASS** — every committed-file golden expectation reproduced; 0 faults.
- `python3 tools/check_counts.py`: **PASS** — counts agree with recountable CSVs.
- Accounting: no block-specific variables file exists. The English scan reported six flags; all six are the explicitly documented and adjudicated false positives described in the registry entry (three `organization` substring matches within `criminal organization`, two “subject to a conditional sentence order” status phrases, and the s. 718.2(a) closing “deemed” phrase carried by the paragraph deeming edges).
- Comparators: **PASS** — 0 formula rules, 0 unaccounted items (English and French XML). Boundary: not applicable; 0 of 46 rules has a typed formula.
- `rg -n 'sorry|native_decide' CaLaw Rules`: no matches.
- Full `lake build CaLaw`: attempted once and stopped after 52/136 modules because several modules took 10–15 minutes each; no compiler errors had appeared. A targeted `lake env lean CaLaw/Rules/SentencingPrinciples.lean` check was requested but remained queued behind another build and was stopped without running. No Lean pass is claimed.

## Disagreements with prior readings

Compared after completing this run’s verdicts:

- Against the Gemini cross-family run: agreement on missing `CC-718.3-2.conditions` and `CC-718.3-7.conditions`, and on wrong `CC-718.2-A.defLinks`; fresh adjudication resolves `CC-718.04.conditions` as adequate; the bilingual mismatch at `CC-718.2-A-III1.statement` is now recorded as a gap call rather than treated as a field omission. This run accepts `CC-718.3-4.amounts` because the five-year lookback appears in the statement and the prose rule has no typed amount; the Gemini run marked it missing. This run marks the subsection (8) repeal annotation appended to `CC-718.3-7.statement` wrong after adjudication; Gemini did not flag it.
- For bilingual readings: this run identifies 13 additional shared-meaning divergences compared with the prior same-family summary; the rule IDs are recorded in the raw `disagreements` array. It escalates the planning/preparation difference in s. 718.21(b), which the Gemini run resolved to a shared meaning; it retains a shared meaning for s. 718.21(f), matching Gemini’s result. It agrees with Gemini that s. 718.21(g) and s. 718.2(a)(iii.1) need escalation. The 13 additional shared-meaning divergences and the two additional escalations on ss. 718.2(a)(iii.1) and 718.21(g) are itemized in the raw `disagreements` array.
- Against the same-family second reading: it recorded the actor on `CC-718.1` and the kind on the ten s. 718.21 factor rules as contestable; this run records the court as actor and the factors as duties under the express chapeau duty. The corrected `CC-718.2-A.statement` agrees with this run.

## Not checked

- French version
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date

The fixed menu above is preserved as required by the verification protocol. The bilingual pass itself used the packet’s French XML. Both Layer 6 passes used isolated current-runner fallback agents because `gpt-6.2-sol` was unavailable. The second pass used only the three draft rules, their statutory EN/FR packet text, and `docs/rule-shape.md`; it added two gap calls and retained one contestable divergence.

## Artifact

- Raw per-rule verdicts: [`openai-codex-gpt-6-luna-2026-12-15.json`](openai-codex-gpt-6-luna-2026-12-15.json)
- Rule packets: [`openai-codex-gpt-6-luna-2026-12-15-packet.json`](openai-codex-gpt-6-luna-2026-12-15-packet.json)
- CBCA / provincial Securities Acts intersection: none identified for this Criminal Code block.
