# Verification: eta-admin-return-interest

- **Role:** independent lawyer agent, cross-family judge
- **Model family and version:** OpenAI Codex, gpt-6-luna
- **Date:** 2026-12-14 (America/Edmonton)
- **Layer:** cross-family-judge. On `main`, the block notes identify the drafter as Grok (the independent second reader is recorded as same-family Grok). This judge is OpenAI Codex.
- **Source version:** Excise Tax Act (E-15), Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; consolidation 2026-10-30; `lims:pit-date` 2026-10-29; English and French.
- **Statement hash:** `stmt-4f0fd5bf` (verify in `docs/rules-blocks.json`).

## Scope and checks

Judged all 22 rules and all 176 field slots (kind, actor, statement, conditions, amounts, formula, overrides and defLinks), with a bilingual pass for each provision. The supplied packet has empty per-rule `overrideNeighborhood` and `goldenCasesForRule` arrays; the statutory text, current rules source, block-level golden record and registry were used to complete those packet elements. No case extracts were available.

- Golden check: passed; all committed-file expectations reproduced.
- Counts check: passed; counts match recountable CSVs.
- Accounting: 22 rules, 5 flags. These are the registry-documented same-section / external-provision flags: ETA-278-3, ETA-279-A, ETA-280p3-1, ETA-280p3-2. The registry records their adjudication as scanner limits.
- Comparator scan: 2 rules, 2 flags, both ETA-280p1's 12-month cap in English and French. The registry documents these as a scanner limitation: the threshold counts months.
- Boundary generator: produced 10 theorems over both formula rules; the block registry records the committed suite passing.
- Full `lake build CaLaw`: queued behind the shared LeanLawBar build slot at filing time; result pending.

## Findings

| Field | Wrong | Missing | Contestable |
|---|---:|---:|---:|
| statement | 2 | 0 | 0 |
| conditions | 0 | 2 | 0 |
| amounts | 1 | 0 | 0 |
| defLinks | 0 | 2 | 0 |
| kind | 0 | 0 | 1 |
| actor | 0 | 0 | 1 |
| **Total** | **3** | **4** | **2** |

167 fields were judged ok. Findings:

- **ETA-278-1 statement:** appends non-operative reviewer commentary (“For the manner of filing a form…” / “Prose conditions marked debt”), error-pattern 46.
- **ETA-280p2 amounts:** labels the statutory maximum of $25 (“not more than $25” / “n’excède pas 25 $”) as a minimum.
- **ETA-280-3 conditions:** omits the applicability condition tying the cap to a reporting period for which an instalment is payable.
- **ETA-280p3-2 statement and conditions:** shortens the statutory trigger for extinguishment; the condition that the total amount plus applicable interest be paid is absent from `conditions`.
- **ETA-280-11 and ETA-280-401 defLinks:** omit the s. 123 link for “selected listed financial institution,” a term the registry closure says is defined in another block.
- **ETA-279-A actor:** contestable allocation between the non-individual person on whose behalf signing occurs and the authorized individual who must sign.
- **ETA-280p3-2 kind:** contestable compound record combining a non-application rule with a deeming rule.

The s. 280.3 bilingual point is escalated: English says the debt is extinguished when the total “is paid”; French says “est versé.” The packet does not resolve whether those acts have the same scope in this context. The second rule's compound kind is also escalated.

## Disagreements with prior runs

Field-label disagreements are itemized below as this run / prior run.

- `openai-codex-gpt-6-luna-2026-12-13.json` (26):
  - ETA-278-2 `overrides`: **ok** / wrong.
  - ETA-278-3 `statement`: **ok** / wrong.
  - ETA-278-3 `conditions`: **ok** / wrong.
  - ETA-278-3 `overrides`: **ok** / wrong.
  - ETA-278p1-2 `statement`: **ok** / wrong.
  - ETA-278p1-21 `statement`: **ok** / wrong.
  - ETA-278p1-3 `statement`: **ok** / wrong.
  - ETA-278p1-3 `overrides`: **ok** / wrong.
  - ETA-279-A `actor`: **contestable** / ok.
  - ETA-279-A `statement`: **ok** / wrong.
  - ETA-279-B `statement`: **ok** / wrong.
  - ETA-279-B `defLinks`: **ok** / wrong.
  - ETA-280-1 `statement`: **ok** / wrong.
  - ETA-280-11 `conditions`: **ok** / wrong.
  - ETA-280-11 `defLinks`: **missing** / ok.
  - ETA-280-2 `conditions`: **ok** / wrong.
  - ETA-280-3 `conditions`: **missing** / wrong.
  - ETA-280-401 `conditions`: **ok** / wrong.
  - ETA-280-401 `defLinks`: **missing** / ok.
  - ETA-280-41 `conditions`: **ok** / wrong.
  - ETA-280-7 `statement`: **ok** / wrong.
  - ETA-280p1 `conditions`: **ok** / wrong.
  - ETA-280p3-1 `conditions`: **ok** / wrong.
  - ETA-280p3-2 `kind`: **contestable** / ok.
  - ETA-280p3-2 `statement`: **wrong** / ok.
  - ETA-280p3-2 `conditions`: **missing** / wrong.

- `openai-codex-gpt-6-luna-2026-12-14.json` (24):
  - ETA-278-2 `overrides`: **ok** / wrong.
  - ETA-278-3 `statement`: **ok** / wrong.
  - ETA-278-3 `conditions`: **ok** / wrong.
  - ETA-278-3 `overrides`: **ok** / missing.
  - ETA-278p1-2 `statement`: **ok** / wrong.
  - ETA-278p1-21 `statement`: **ok** / wrong.
  - ETA-278p1-3 `statement`: **ok** / wrong.
  - ETA-278p1-3 `overrides`: **ok** / wrong.
  - ETA-279-A `actor`: **contestable** / ok.
  - ETA-279-A `statement`: **ok** / wrong.
  - ETA-279-A `overrides`: **ok** / missing.
  - ETA-279-B `statement`: **ok** / wrong.
  - ETA-279-B `defLinks`: **ok** / wrong.
  - ETA-280-1 `statement`: **ok** / wrong.
  - ETA-280-11 `conditions`: **ok** / missing.
  - ETA-280-11 `defLinks`: **missing** / ok.
  - ETA-280-2 `conditions`: **ok** / missing.
  - ETA-280-401 `conditions`: **ok** / missing.
  - ETA-280-401 `defLinks`: **missing** / ok.
  - ETA-280-41 `conditions`: **ok** / missing.
  - ETA-280-7 `statement`: **ok** / wrong.
  - ETA-280p1 `conditions`: **ok** / missing.
  - ETA-280p3-1 `conditions`: **ok** / missing.
  - ETA-280p3-2 `statement`: **wrong** / contestable.

- `openai-codex-gpt-6-luna-independent-reading-2026-12-14.json`: none.

- `main:verifications/eta-admin-return-interest/google-gemini-4-neon-2026-12-13.json` (16):
  - ETA-278-1 `statement`: **wrong** / ok.
  - ETA-278-3 `statement`: **ok** / contestable.
  - ETA-278-3 `conditions`: **ok** / wrong.
  - ETA-279-A `actor`: **contestable** / ok.
  - ETA-279-A `overrides`: **ok** / missing.
  - ETA-279-B `conditions`: **ok** / contestable.
  - ETA-279-B `defLinks`: **ok** / wrong.
  - ETA-280-11 `defLinks`: **missing** / ok.
  - ETA-280-3 `conditions`: **missing** / ok.
  - ETA-280-401 `defLinks`: **missing** / ok.
  - ETA-280-41 `conditions`: **ok** / wrong.
  - ETA-280-7 `conditions`: **ok** / contestable.
  - ETA-280p2 `amounts`: **wrong** / ok.
  - ETA-280p3-2 `kind`: **contestable** / ok.
  - ETA-280p3-2 `statement`: **wrong** / ok.
  - ETA-280p3-2 `conditions`: **missing** / ok.

The disagreement is concentrated in conditional trigger completeness, s. 280.3 representation, and whether external s. 123 definitions require explicit links. A label disagreement triggers review; it is not by itself proof that either run is wrong.
## Not checked

- **French version:** checked for all 22 provisions.
- **Case law:** not consulted; none was included in the packet.
- **Guidance divergence:** no guidance sources were included or consulted.
- **Provisions outside the closure:** not independently read beyond the provisions expressly named as gaps.
- **Versions after the pinned date:** not checked.

**Bottom line:** The block has three wrong fields, four missing fields, and two contestable fields in this independent reading. No rules were modified. Fixes must be filed separately from this verification.

**Statutory intersections:** No CBCA or provincial Securities Acts intersection was identified within this Federal GST/HST administration block.

## Evidence

- Raw verdicts: [openai-codex-gpt-6-luna-cross-family-2026-12-14.json](openai-codex-gpt-6-luna-cross-family-2026-12-14.json)
- Registry entry: to be appended under `eta-admin-return-interest` in `docs/rules-blocks.json`.
