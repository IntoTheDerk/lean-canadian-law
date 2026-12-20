# ITA-74.1(3) maintenance reread and verification

- Reviewer role: maintenance reviewer; independent blind second reader
- Model family and version: OpenAI Codex, GPT-6 Luna (GPT-6.2 Sol was unavailable; the project-directed same-runner fallback was used)
- Date: 2026-12-15
- Repository source version: `ff647345ccb07fdf84537cae74998b5bc5ae03f2`, based on current `upstream/main` `3e6203dabed407f73b8aa7c4df78894b2c35e7a4`
- Official statutory source: Justice Canada `laws-lois-xml` snapshot `37bd482b1bbcff2da542853f6b14c7cf5b6f836f`; Income Tax Act (I-3.3), English and French, consolidation `lims:pit-date="2026-06-18"`, `lims:current-date="2026-11-12"`
- Jurisdiction: Federal (Canada)

The blind reread found the final ITA-74.1-3 encoding adequate field by field. In particular, the typed condition requires the individual transfer/loan to or for a person's benefit, expresses the repayment and reduction routes as a disjunction, and compares income derivation time strictly after use-time. Kernel cases cover before, at, and after. The statement retains the statutory FMV-at-use-time and cost-to-that-person ratio, including substituted property in both the included-income source and the amount valued. Variable-denominator division remains identified as prose debt. Overrides, quote, kind, actor, formulas/amounts, and definition links passed the reread against English and French s. 74.1(3).

Verification run:
- `python3 tools/rules_ita-anti-avoidance.py`: passed quote, override-word, section, definition-link, and formula checks.
- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/check_design_rules.py`: 0 errors, 77 repository warnings.
- `tools/accounting.py` on the anti-avoidance block: 7 pre-existing items on other rules; none on ITA-74.1-3.
- `tools/comparators.py` (English and French): 2 pre-existing nil-floor flags on ITA-245-5-1; no formula on ITA-74.1-3.

No CBCA or provincial Securities Act intersection was identified. This is a Federal ITA income-attribution fix within the corporate and business tax priority area.
