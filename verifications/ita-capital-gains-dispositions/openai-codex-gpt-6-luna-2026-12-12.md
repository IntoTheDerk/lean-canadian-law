# Verification summary: ita-capital-gains-dispositions

- **Agent role:** independent lawyer agent, second-reading
- **Model family and version:** OpenAI Codex, GPT-6 Luna (`gpt-6-luna` runner)
- **Date:** 2026-12-12
- **Layer:** second-reading. The block entry on `upstream/main` does not record the drafter’s model family, so this run is not filed as cross-family-judge.
- **Source version:** Income Tax Act (I-3.3), Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356` (2026-11-16); `lims:pit-date` 2026-06-18; `lims:lastAmendedDate` 2026-06-18; `lims:current-date` 2026-10-29; English and French.
- **Statement hash:** `stmt-74848bc2`.
- **Scope:** 115/115 rules; 920/920 fields (kind, actor, statement, conditions, amounts, formula, overrides, defLinks). Each rule had an EN/FR bilingual comparison.
- **Packet:** 115 packet records assembled from `results/ita-capital-gains-dispositions-rules.json`, full official EN/FR section XML, the block golden suite, `docs/rule-shape.md`, and `docs/error-patterns.md`; packet index was `/tmp/ita-capital-gains-dispositions-packets.json` during this run.

## Mechanical layers

- Golden check: **PASS** — `python3 tools/check_golden.py --committed-only`, 0 faults.
- Counts: **PASS** — `python3 tools/check_counts.py`.
- Accounting: not run; no block-specific accounting-vars file exists.
- Comparators: 29 typed formula rules; 12 C3 floor-word flags, all documented in the main registry as reviewed scanner artifacts and not sustained. No unexplained comparator error.
- Boundary: 58 theorems over 29 formulas generated, then `lake env lean /tmp/BoundaryCapitalGainsDispositions.lean` exited successfully.
- Full build: `lake build CaLaw` **PASS**, 86 jobs.

## Findings

All non-`ok` fields were retained as findings; the full rule-by-rule reasons and statutory anchors are in the raw JSON.

| Field | ok | wrong | missing | contestable |
|---|---:|---:|---:|---:|
| kind | 115 | 0 | 0 | 0 |
| actor | 115 | 0 | 0 | 0 |
| statement | 108 | 1 | 0 | 6 |
| conditions | 103 | 0 | 11 | 1 |
| amounts | 115 | 0 | 0 | 0 |
| formula | 115 | 0 | 0 | 0 |
| overrides | 112 | 0 | 2 | 1 |
| defLinks | 106 | 0 | 4 | 5 |


- Rules all `ok` on all eight fields: 89/115.
- Wrong/missing/contestable fields: 31 total.
- Wrong/contestable anchor failures: 0.
- Gap calls and escalations: see each rule in the raw record; bilingual questions remain recorded as escalations where noted.

## Disagreements with earlier runs

### Google Gemini 4 Hydrogen, 2026-12-12: 61 field verdict disagreements
- `ITA-38.1-A`: formula (ok vs contestable).
- `ITA-38.2`: kind (ok vs wrong); overrides (ok vs missing).
- `ITA-39-2.02`: defLinks (ok vs missing).
- `ITA-39-2.1`: overrides (ok vs missing).
- `ITA-39-2.2`: statement (ok vs wrong); defLinks (ok vs missing).
- `ITA-39-2.3`: kind (ok vs wrong); defLinks (ok vs missing).
- `ITA-39-5`: kind (ok vs wrong).
- `ITA-39.1-1ECGB`: statement (ok vs contestable); amounts (ok vs missing); formula (ok vs wrong).
- `ITA-40-2E3`: kind (ok vs wrong).
- `ITA-40-3.14`: defLinks (contestable vs ok).
- `ITA-40-3.15`: defLinks (missing vs ok).
- `ITA-40-3.16`: statement (wrong vs ok); conditions (contestable vs ok).
- `ITA-40-3.18`: defLinks (missing vs ok).
- `ITA-40-3.19`: kind (ok vs wrong).
- `ITA-40-3.2`: kind (ok vs wrong).
- `ITA-40-3.3`: kind (ok vs contestable); defLinks (missing vs ok).
- `ITA-40-3.5`: conditions (missing vs ok).
- `ITA-40-3.6`: statement (contestable vs ok).
- `ITA-40-3.61`: kind (ok vs contestable).
- `ITA-40-4`: defLinks (contestable vs ok).
- `ITA-40-6.1`: defLinks (contestable vs ok).
- `ITA-40-7`: defLinks (contestable vs ok).
- `ITA-40-7.1`: conditions (missing vs ok); defLinks (contestable vs ok).
- `ITA-40-10`: kind (ok vs contestable); statement (contestable vs ok); conditions (missing vs ok).
- `ITA-40-12`: statement (contestable vs wrong).
- `ITA-40-13`: kind (ok vs contestable).
- `ITA-40-15`: kind (ok vs contestable).
- `ITA-42-1A`: conditions (missing vs ok).
- `ITA-42-1B`: conditions (missing vs ok).
- `ITA-43-1`: conditions (missing vs ok).
- `ITA-43-2`: overrides (ok vs contestable).
- `ITA-44-1E`: amounts (ok vs contestable); defLinks (ok vs missing).
- `ITA-44-1F`: defLinks (ok vs missing).
- `ITA-44-1.1`: overrides (contestable vs ok).
- `ITA-44-2`: conditions (missing vs ok).
- `ITA-44-3`: kind (ok vs wrong); conditions (missing vs ok).
- `ITA-44-4`: conditions (missing vs ok).
- `ITA-44-5`: conditions (missing vs ok).
- `ITA-44-6`: conditions (missing vs ok); defLinks (missing vs ok).
- `ITA-44-7`: kind (ok vs wrong).
- `ITA-44.1-ESBCS`: statement (contestable vs wrong); conditions (ok vs missing).
- `ITA-44.1-4`: statement (contestable vs ok).
- `ITA-44.1-5`: statement (contestable vs ok).
- `ITA-44.1-9`: statement (ok vs wrong).
- `ITA-44.1-10`: statement (ok vs wrong).
- `ITA-44.1-11`: overrides (missing vs ok).
- `ITA-44.1-12`: defLinks (ok vs missing).
### Muse second reading, 2026-12-10: 49 field verdict disagreements
- `ITA-38.1-A`: formula (ok vs contestable).
- `ITA-39-2.2`: statement (ok vs contestable).
- `ITA-39-3A`: conditions (ok vs contestable).
- `ITA-39-4.1`: overrides (ok vs contestable).
- `ITA-39-9`: amounts (ok vs contestable).
- `ITA-39-10`: amounts (ok vs contestable).
- `ITA-39.1-2`: formula (ok vs wrong).
- `ITA-40-2I`: statement (ok vs contestable); formula (ok vs contestable).
- `ITA-40-3.11`: formula (ok vs wrong).
- `ITA-40-3.14`: defLinks (contestable vs ok).
- `ITA-40-3.15`: defLinks (missing vs ok).
- `ITA-40-3.16`: statement (wrong vs contestable); conditions (contestable vs ok).
- `ITA-40-3.18`: defLinks (missing vs ok).
- `ITA-40-3.3`: statement (ok vs contestable); defLinks (missing vs ok).
- `ITA-40-3.5`: conditions (missing vs ok); overrides (missing vs ok).
- `ITA-40-3.6`: statement (contestable vs ok).
- `ITA-40-4`: defLinks (contestable vs ok).
- `ITA-40-6.1`: formula (ok vs contestable); defLinks (contestable vs ok).
- `ITA-40-7`: defLinks (contestable vs ok).
- `ITA-40-7.1`: conditions (missing vs ok); defLinks (contestable vs ok).
- `ITA-40-10`: statement (contestable vs ok); conditions (missing vs ok); overrides (ok vs contestable).
- `ITA-40-12`: statement (contestable vs ok); formula (ok vs contestable).
- `ITA-42-1A`: conditions (missing vs ok).
- `ITA-42-1B`: conditions (missing vs ok).
- `ITA-43-1`: conditions (missing vs ok).
- `ITA-43-2`: overrides (ok vs contestable).
- `ITA-44-1F`: formula (ok vs wrong).
- `ITA-44-2`: conditions (missing vs ok).
- `ITA-44-3`: conditions (missing vs ok).
- `ITA-44-4`: conditions (missing vs ok).
- `ITA-44-5`: conditions (missing vs ok).
- `ITA-44-6`: conditions (missing vs ok); defLinks (missing vs ok).
- `ITA-44-7`: overrides (ok vs contestable).
- `ITA-44.1-ABC`: statement (ok vs contestable).
- `ITA-44.1-ESBCS`: defLinks (ok vs contestable).
- `ITA-44.1-2`: formula (ok vs contestable).
- `ITA-44.1-4`: statement (contestable vs ok).
- `ITA-44.1-5`: statement (contestable vs ok).
- `ITA-44.1-11`: overrides (missing vs ok).
### Muse re-judgment, 2026-12-10: 11 field verdict disagreements
- `ITA-39-2.2`: statement (ok vs contestable).
- `ITA-40-3.16`: statement (wrong vs ok); conditions (contestable vs ok).
- `ITA-40-3.3`: defLinks (missing vs ok).
- `ITA-40-6.1`: defLinks (contestable vs ok).
- `ITA-40-10`: statement (contestable vs ok); conditions (missing vs ok).
- `ITA-40-12`: statement (contestable vs ok).
- `ITA-44-1.1`: overrides (contestable vs ok).
- `ITA-44.1-ESBCS`: statement (contestable vs ok).
- `ITA-44.1-2`: statement (ok vs contestable).

**Earlier runs’ not-checked items covered:** This run checked the French statutory version for all 115 provisions; the Muse 2026-12-10 reading was English-only. The Gemini 2026-12-12 run also performed a bilingual pass.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The French version was checked against the pinned XML for each rule. The run’s full fixed not-checked menu is recorded in the raw JSON.

No CBCA or provincial Securities Act intersection appears in this block’s statutory scope. It concerns ITA capital-gains rules; it intersects the project’s corporate-tax priority area.

## Artifacts

- Raw verdicts: `verifications/ita-capital-gains-dispositions/openai-codex-gpt-6-luna-2026-12-12.json`
- Registry entry appended under `ita-capital-gains-dispositions`; no judged rules or prior verification files were changed.
