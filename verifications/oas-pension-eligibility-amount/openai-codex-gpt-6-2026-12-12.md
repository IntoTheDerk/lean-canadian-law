# Cross-family verification: OAS pension eligibility and amount

**Agent role:** independent lawyer agent  
**Model family and version:** OpenAI Codex (gpt-6-luna)  
**Date:** 2026-12-12  
**Layer:** cross-family judge (main registry notes identify the drafter as Google Gemini)  
**Source:** Old Age Security Act (O-9), Justice Canada XML, pit-date and last amended 2025-10-01; current-date 2025-10-14, English and French  
**Statement hash:** stmt-cbe338fd  
**Scope:** all 48 rules and all 8 fields (384 field judgments), plus bilingual and operative-phrase review.

## Findings

33 rules are clean on all fields. 15 rules contain 27 wrong or contestable field verdicts: 3 contestable actor, 3 contestable conditions, 1 contestable defLinks, 1 contestable formula, 1 contestable kind, 2 contestable overrides, 9 contestable statement, 3 wrong conditions, 3 wrong kind, 1 wrong statement.

The field-level bases, exact statutory anchors, bilingual comparisons, gap calls, and four escalations are in the raw JSON. The 48-rule review was split into three bounded sittings using isolated fresh agents on the current runner model because gpt-6.2-sol was unavailable. A second fresh three-sitting pass reviewed the completed packet only; I reconciled its suggestions against the encoding contract and retained the final field calls. The block-specific brief URL returned 404; the run followed the general agent brief and repository instructions. No rule encodings were changed.

## Mechanical layers

- Golden corpus: PASS (`check_golden.py --committed-only`).
- Counts: PASS (`check_counts.py`).
- Accounting: 3 flags, all known false positives documented on main: OASP-2-APPLICANT T1 cross-provision deeming; OASP-3-5 D1 “pensioner” appears only in a marginal note; OASP-5-3 T1 “subject to a sentence of imprisonment” is status language.
- Comparators: PASS, 10 formula rules and 0 unaccounted items EN/FR.
- Boundary suite: PASS, 19 theorems over 10 formula rules.
- `lake build CaLaw`: PASS, 89 jobs.

## Differences from the prior verification

The prior run marked only OASP-5-4 statement and conditions contestable; this run agrees on those two fields. This run additionally marks 25 fields non-ok; the prior run marked them ok:

OASP-2.1-1.statement, OASP-2.1-1.defLinks, OASP-3-1A.kind, OASP-3-1A.actor, OASP-3-1A.statement, OASP-4-1.kind, OASP-4-1.statement, OASP-4-2.conditions, OASP-5-1A.statement, OASP-5-1A.conditions, OASP-5-6.conditions, OASP-5.1-2.actor, OASP-6.statement, OASP-7-2.statement, OASP-7-4.kind, OASP-7-4.overrides, OASP-7.1-1.statement, OASP-7.1-2.statement, OASP-7.1-2.conditions, OASP-7.1-3.actor, OASP-7.1-3.statement, OASP-7.1-3.conditions, OASP-7.1-3.formula, OASP-7.1-4.kind, OASP-7.1-4.overrides.

## Not checked

- Case law.
- Guidance divergence (ESDC / Service Canada guidance was not consulted).
- Provisions outside this block’s definition closure, including the OAS Regulations and the sibling OAS pension-payment block.
- Versions after the pinned XML date.

French was checked for every rule. No CBCA, securities, ITA, ETA, BIA, or Criminal Code intersection was identified.
