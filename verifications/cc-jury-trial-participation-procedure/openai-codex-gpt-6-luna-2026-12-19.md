# Layer 5 adversarial verification: jury trial participation and procedure

## Run record

- **Role:** adversarial lawyer agent, Layer 5 (EN/FR parity pass)
- **Model family and version:** OpenAI Codex, GPT-6 Luna (`gpt-6-luna` runner)
- **Date:** 2026-12-19
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; Criminal Code C-46 EN/FR, point-in-time 2026-07-18; XML current-date 2026-07-21
- **Packet:** `results/cc-jury-trial-participation-procedure-rules.json` and official `src-data/laws-lois-xml/eng/acts/C-46.xml` / `fra/lois/C-46.xml`
- **Scope:** all 31 rules and all eight fields (248 field verdicts); all patterns in `docs/error-patterns.md` screened.
- **Bilingual method:** Each covered provision was read in both official versions and compared for shared meaning under *R. v. Daoust*. Material divergences already recorded for ss. 650(1.1) and 650.01(4) remain explicit; s. 652.1(2) preserves the statutory method gap for more than 14 jurors.

## Findings

The report sustains 19 field defects: kind (4), actor (3), statement (1), conditions (3), overrides (2), and defLinks (6). The complete field-by-field verdicts, quote anchors, gap calls, and bilingual labels are in the companion JSON. No typed formula applies, so comparator and boundary checks are not applicable.

Key adversarial catches include: the mandatory directions bundled into the discretionary power in s. 652(1); the “more than 12” trigger narrowed to 13 or 14 in s. 652.1(2); the s. 650.01(3)(b) equivalence rule lacking its deeming edge; and s. 654’s saving misclassified as a prohibition. Missing and surplus definition links are listed per rule in the JSON.

## Prior-run disagreement adjudication

The Codex blind second-reading report summarized the affected rules as pass or limited without field-level findings; Gemini’s report identified 22 non-ok fields. An isolated third reading adjudicated the disagreements using only the two prior artifacts’ quoted anchors, the draft field values, and `docs/rule-shape.md`. GPT-6.2-sol was unavailable, so the same-runner fallback was used and recorded.

The adjudicator upheld the 19 defects itemized in the JSON. Three Gemini calls were rejected:

- **CC-650.1.kind:** permission is defensible because the text says the judge “may ... confer” and imposes no duty or compulsory order.
- **CC-652.1-2.overrides:** “However” introduces a separate procedure but does not expressly identify an overridden target; no edge is required by the override convention.
- **CC-652-2.statement:** “directions considered necessary” reasonably compresses “directions that he considers necessary”; the omitted “by any person” is a precision improvement, not a material error in this statement.

## Mechanical pre-pass

- `python3 tools/rules_cc-jury-trial-participation-procedure.py`: pass; 31 rules, bilingual designation/quote/edge/section checks pass.
- `python3 tools/check_golden.py --committed-only`: pass.
- `python3 tools/check_counts.py`: pass.
- `python3 tools/accounting.py --rules results/cc-jury-trial-participation-procedure-rules.json --xml src-data/laws-lois-xml/eng/acts/C-46.xml`: 0 unaccounted items.
- `python3 tools/comparators.py --rules results/cc-jury-trial-participation-procedure-rules.json --xml-en src-data/laws-lois-xml/eng/acts/C-46.xml --xml-fr src-data/laws-lois-xml/fra/lois/C-46.xml`: 0 formula rules; not applicable.
- Boundary/properties: not applicable (no typed formulas).

## Not checked

- Case law, including the legal scope of “full answer and defence” and interests-of-justice standards.
- Guidance divergence (none consulted).
- Provisions outside the closure, including the substantive remote-attendance rules in ss. 715.231–715.241 and named external definitions/gaps in the registry.
- Versions after the pinned date.

## Registry

The registry entry records this run as Layer 5 adversarial, with the same-runner fallback disclosed. This verification-only report does not change the rules.

## Priority-area screen

The target is Federal Criminal Code procedure. No corporate tax, dividend, business/regulatory compliance, securities, insolvency, or capital provision is in this block; no intersection with the CBCA or provincial Securities Acts was identified.
