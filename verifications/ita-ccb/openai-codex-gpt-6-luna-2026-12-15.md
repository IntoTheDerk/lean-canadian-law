# Layer 5 adversarial verification: Canada Child Benefit

- **Block:** `ita-ccb` — Canada Child Benefit, Income Tax Act (I-3.3)
- **Reviewer of record:** Lawyer agent, adversarial reviewer and quoted-evidence adjudicator; OpenAI Codex, GPT-6 Luna
- **Date:** 2026-12-15
- **Layer:** adversarial (Layer 5)
- **Scope:** all 57 rules and 456 fields; full bilingual pass against official English and French XML
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; EN and FR I-3.3 both `lims:pit-date 2026-06-18`, `lims:current-date 2026-10-29`
- **Source files:** [English I-3.3 XML](../../src-data/laws-lois-xml/eng/acts/I-3.3.xml), SHA-256 `3d5e4fc578c3784e0fc3793c8ad483258d68db528f3954c89fd68365de11bfec`; [French I-3.3 XML](../../src-data/laws-lois-xml/fra/lois/I-3.3.xml), SHA-256 `ee681d8b267f8a4d0c42d2fb6d5d5991b847a50844096e5b8fc21c8d9b328b9d`

## Findings

Of 456 fields: **436 ok, 2 wrong, 0 missing, 18 contestable**. The 38 rules with no non-ok field are right on all eight fields.

- **Formula wrong (2):** `ITA-122.61-1-A` and `ITA-122.61-1-M` encode ordinary subtraction (`E − Q`, `N − O`). ITA s. 257 says a negative amount or number determined under a formula “shall be deemed to be nil”; the French version likewise says a negative result “doit être considéré comme égal à zéro.” The prose note and `ITA-257` link do not floor the executable typed expressions. This is the Act-wide nil-floor pattern (error pattern 22).
- **Actor contestable (2):** `ITA-122.63-2` and `ITA-122.63-3`. Prior readings disagree about whether the norm attaches to the Minister or to agreement-derived amounts / the agreement parties. Under the quoted-evidence-only adjudication instruction, the conflict remains open where one side does not quote enough of the operative text to support a balanced decision. A fresh bilingual reading particularly questions assigning s. 122.63(2)'s age/count and 85% constraints to the Minister alone.
- **Other contestable fields (16):** `ITA-122.6-AI.defLinks`; `ITA-122.6-EI.overrides`; `ITA-122.61-1-Q-MID-1/2/3/4.defLinks`; `ITA-122.61-1-Q-HIGH-1/2/3/4.defLinks`; `ITA-122.61-1.2-LOW/HIGH.defLinks`; `ITA-122.61-6.formula/overrides`; and `ITA-122.62-5B/6B.defLinks`. The prior reports disagree on these fields and lack sufficiently balanced quoted evidence to resolve all of them under the required adjudication rule. Each is retained as contestable in the raw record.

## Bilingual reading and escalations

Both texts were checked for every rule. The only unresolved shared-meaning question is s. 122.6(e)(ii): English names a “temporary resident within the meaning of” IRPA, while French adds “ou titulaire d’un permis de séjour temporaire.” Whether the additional French category is already included by the English IRPA reference requires IRPA text outside this packet. The divergence is recorded and escalated; no shared meaning is asserted. Five other divergence points from the cross-family report were reviewed against their quoted text and treated as having a shared narrower/plain meaning (s. 252(1), s. 257, s. 122.61(3), (5), and (7)). The earlier Gemini/Claude disagreement on s. 122.61(6) was adjudicated as agreement on the same historical F reference; the French text supplies added specificity.

The requested `gpt-6.2-sol` advisor was unavailable in this account. Fresh isolated GPT-6 Luna readers reviewed ss. 122.6–122.61 and ss. 122.62–122.64 using only the draft rules, official EN/FR text, and `docs/rule-shape.md`; a further isolated reading addressed the s. 257, actor, death-deeming, and bankruptcy-link questions.

## Adversarial pattern sweep

Patterns **1–93** in `docs/error-patterns.md` were screened. Structural patterns 1–12 do not apply to this rule-slice review. Rule patterns were applied across every rule, including kind/modality, actor, operative limits and exceptions, formula floors and comparators, bilingual divergences, override direction and completeness, definition closure, timing, and branch-specific conditions. No other pattern was confirmed as a defect. The s. 248(1) spouse/common-law-partner definitions remain a named outside-block gap, not an undisclosed missing link. Section 122.64 has no live rule: EN marks it repealed by 2013, c. 40, s. 53, and FR by 2013, ch. 40, art. 53.

## Mechanical checks

- `python3 tools/rules_ita-ccb.py`: 57 rules; 47 edges (24 resolved, 23 unencoded); all quote, edge-word, section, defLink, formula and condition checks passed.
- `python3 tools/check_golden.py --committed-only`: passed.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/accounting.py`: 63 flags. The block registry records these accounting classes as previously adjudicated false positives; this run retains that note and does not use the scan as a semantic verdict.
- `python3 tools/comparators.py`: 27 formula rules, 5 flags. Four s. 257 C3 flags on A/M are supported findings; the French s. 122.63(3) C3 flag is a false positive because the clause applies only when the total exceeds 101% and the formula computes the excess.
- `python3 tools/boundary.py`: generated 81 theorems over 27 formula rules. `lake env lean tests/boundary/BoundaryCanadaChildBenefit.lean` passed all 81 theorems.
- `lake build CaLaw`: passed (150 jobs).
- `rg '\bsorry\b|native_decide' CaLaw Rules`: no matches.

## Prior-run disagreements

The three prior full-block reports disagree on the 18 contestable fields listed above and the two s. 257 formula fields. The s. 257 formula disagreements are resolved as wrong based on the quoted local formula plus s. 257 nil-floor text. The bilingual temporary-resident issue remains escalated. Other disputed fields are left contestable rather than selecting a side without balanced quoted bases. Detailed field records, anchors, and the disagreement list are in the [raw verdict JSON](openai-codex-gpt-6-luna-2026-12-15.json).

## Not checked and gaps

- **Case law:** not consulted.
- **Guidance divergence:** CRA guidance was not consulted.
- **Provisions outside the closure:** external ITA provisions and definitions, Income Tax Regulations, provincial agreement schedules, IRPA, Indian Act and other statutes remain the named gaps in the registry.
- **Versions after the pinned date:** not checked.
- The XML pin and section status were checked, but this run did not reconstruct commencement, savings, transition evidence against a specified fact period. No period-specific entitlement conclusion is made.

No CBCA or provincial securities statute intersection was identified in this federal child-benefit block.

**Raw verdict file:** `verifications/ita-ccb/openai-codex-gpt-6-luna-2026-12-15.json`.
