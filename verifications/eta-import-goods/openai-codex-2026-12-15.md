# Independent verification — eta-import-goods

- **Role:** Independent cross-family lawyer agent
- **Model family/version:** OpenAI Codex
- **Date:** 2026-12-15
- **Layer:** Cross-family judge (Layer 4)
- **Drafter family on `upstream/main`:** Anthropic Claude / Muse Spark, recorded in the `eta-import-goods` registry notes; the rules generator header also names Anthropic Claude / Muse Spark as drafter.
- **Claim issue:** #883 (existing claim; no new claim is required for judging)
- **Statement hash:** `stmt-4f0fd5bf` (from `docs/rules-blocks.json` on main)
- **Scope:** 28/28 rules; all 8 fields per rule (224 fields); EN/FR shared-meaning comparison for all 28 rules.
- **Source:** Excise Tax Act (E-15), EN and FR, Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; `lims:pit-date` and `lims:current-date` are 2026-10-29. SHA-256: EN `a7177f17c66f30b37dc47c9bc38f672540840dd3fb86714b90cecaf49c9fbbac`; FR `442c23e426c2eba8989870e11078136c0960f623043de1c950cb065cbe192c61`.

## Mechanical checks

- Read-only block checker: **pass** — 28 rules, 9 definitions, 24 override edges (6 internal), 13 definition links; quote, override-word, section, definition-link and typed-condition checks passed.
- `python3 tools/check_golden.py --committed-only`: **pass**.
- `python3 tools/check_counts.py`: **pass**.
- `tools/accounting.py`: 28 rules, 4 flagged trigger occurrences. These are the four false positives expressly documented in the main registry entry: ministerial terms/conditions in ss. 213.1 and 213.2(1), and the hypothetical “subject to duties” in s. 215.1(3). No unexplained accounting item remains.
- `tools/comparators.py`: **pass**, 6 formula rules and 0 unaccounted items in both languages.
- `tests/boundary/BoundaryEtaImportGoods.lean`: **pass**, 12 theorems over 6 formula rules.
- `lake build CaLaw`: **pass**, 150 jobs.
- No `sorry` or `native_decide` occurrence was found in `CaLaw/` or `Rules/`.

## Findings

There are 15 non-ok field verdicts:

- **Kind:** contestable ×4 — `IMP-213.2-1`, `IMP-213.2-3`, `IMP-214-1`, `IMP-216-6`.
- **Actor:** contestable ×1 — `IMP-214-1`; wrong ×1 — `IMP-216-6` (the text says a rebate “shall … be paid” but does not name the Minister as payor).
- **Conditions:** missing ×2 — `IMP-212.1-3`, `IMP-216-7`; contestable ×2 — `IMP-212.1-4`, `IMP-216-4`.
- **Amounts:** missing ×1 — `IMP-215.1-3` (the two-year period in s. 215.1(3)(d)).
- **Overrides:** missing ×1 — `IMP-216-2` (the exclusion of Customs Act ss. 67(2)–(3), 68 and 70).
- **Definition links:** missing ×3 — `IMP-216-3`, `IMP-216-6`, `IMP-216-7` (each omits the s. 215(1) value rule).
- **Statement and formula:** no defects found.

The bilingual pass found 22 versions agreeing and 6 textual divergences with a shared meaning: `IMP-213.2-2`, `IMP-213.2-4`, `IMP-215.1-1`, `IMP-215.1-2`, `IMP-215.1-3`, and `IMP-216-DTS`. For prescribed form/information, ETA s. 123(1) supplies the Minister-determined meaning that the French text states directly. No bilingual issue remains escalated.

One hard call remains contestable in s. 214. The payment command supports a `duty` reading, while the Customs Act application clause supports an `applicationGate` reading. The payer is implied by the surrounding tax charge, but the provision also directs the treatment of interest and penalties without naming the actor. A fresh isolated same-runner reading confirmed that the two classifications remain plausible. This is recorded with both readings in the raw verdicts.

The comparison with the earlier Google Gemini 4 Neon run found one field-class disagreement: `IMP-214-1.actor` is **contestable** here and **wrong** in that run. Both readings find the payer-only actor incomplete; this run retains contestable because the duty-to-pay language can imply the liable payer. The other prior non-ok field verdicts and all six bilingual shared-meaning calls were reproduced. This run also completed the earlier run's unchecked full `lake build CaLaw`.

## Scope limits

The checked consolidation is marked in force, with root `inforce-start-date` 2018-12-13 and current/last-amended date 2026-10-29. Justice Canada notes that application provisions are not included. The cited amending Acts, commencement orders, savings and transition provisions were not independently checked, so this review makes no legal-applicability claim beyond the pinned text. Case law, guidance divergence, provisions outside the encoded closure, and versions after the pinned date were not checked. No CBCA or provincial Securities Act intersection was identified in this block.

## Packet and artifacts

The packet file contains the 28 encoded records, full EN/FR provision text from the pinned XML, definition closure and named gaps, override neighbourhoods, golden and interaction cases, and relevant error-pattern references: [openai-codex-2026-12-15-packets.json](openai-codex-2026-12-15-packets.json).

Raw verdicts: [openai-codex-2026-12-15.json](openai-codex-2026-12-15.json).
