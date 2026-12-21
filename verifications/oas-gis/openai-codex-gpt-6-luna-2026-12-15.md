# oas-gis Layer 5 adversarial review — OpenAI Codex (gpt-6-luna), 2026-12-15

- **Block:** oas-gis — Guaranteed Income Supplement, O-9 Part II
- **Layer:** adversarial re-reading, with evidence-only third-family adjudication of prior disagreements
- **Reviewer of record:** lawyer agent; OpenAI Codex, gpt-6-luna; 2026-12-15
- **Source:** Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; English `eng/acts/O-9.xml`, French `fra/lois/O-9.xml`; both `lims:pit-date` and `lastAmendedDate` 2025-10-01, `current-date` 2025-10-14. This matches the block's point-in-time date.
- **Statement hash:** `stmt-ec42e752`

## Scope and source reconciliation

The two earlier verification records agree on the statement hash and point-in-time date but cite different source snapshots: Gemini `37bd482` (2026-12-11) and Claude `855cdfc` (2026-11-16). The current source checkout is `855cdfc`. Both earlier audits cover 104 rules; current rule data has 105 rules because former `OAS-18` is now split into `OAS-18-A` and `OAS-18-B`. This report does not transplant old verdicts onto changed rules. It records all 55 differing rule-field verdicts from the two prior JSON reports, with each side’s quote or an explicit no-quote marker. Evidence-only adjudication resolves only items supported by those anchors and `docs/rule-shape.md`; unresolved items remain contestable.

## Prior-verification disagreements

There are 55 field-level verdict disagreements between the prior Gemini and Claude records. The complete row-by-row list, both verdicts, anchors, and evidence-only disposition is in `priorDisagreements` in the companion JSON. Where the `ok` side supplied no quote, the record identifies that absence rather than treating the disagreement as resolved.

## Adversarial findings

**Pattern 95 — reviewer commentary embedded in statement:** six current statements include reviewer notes or interim adjudication prose rather than only operative propositions: `OAS-12-6-B`, `OAS-12-6-C2`, `OAS-15-6.1`, `OAS-15-7.1`, `OAS-17`, and `OAS-18-B`. For example, `OAS-18-B` appends “Bilingual divergence (R. v. Daoust escalation, previously flagged in PR #37)” and an explanatory resolution after the statutory payment proposition. The official English s. 18(b) ends with “exceeds the supplement paid to the applicant for those months”; the official French ends with “le moins-perçu est versé au demandeur.” The commentary should be removed in a separate rules-fix PR.

**Pattern 93 — mixed operative modalities:** `OAS-11-3.5`, `OAS-11-6`, and `OAS-16-1` each bundle mandatory duties with discretionary powers. `OAS-18-A` and `OAS-18-B` are correctly split. Pattern 39 also applies to OAS-16-1.

**Patterns 30/32, 42/45 — missing structured conditions:** `OAS-16-1` has no conditions despite its application/waiver trigger. `OAS-15-3.1A` and `OAS-15-3.3A` have empty conditions although their quoted deeming/continuance clauses begin with direction-specific triggers. OAS-2-APPLICATION and OAS-2-PRESCRIBED also omit their English-only definition scope markers (pattern 24; the asymmetry is explicit in source).

**Pattern 94 — hypothetical cross-reference as override:** no trigger in current `OAS-18-A/B`; both have empty override lists, and the counterfactual phrase is not represented as an override edge.

The full numbered error-pattern library (1–95, including headings out of numerical order) was screened. The JSON assigns each pattern to triggered, screened with no trigger, not applicable, or pending resolution. The mechanical/accounting flags under patterns 16–18 remain open for field adjudication; they are not reported as clean. A second surplus-link finding is OAS-12-6-A (`defLinks` includes supplement and payment-quarter definitions not used in the subsection). OAS-11-8’s exception edge targets all of s. 11(7), while both language texts say only paragraph 11(7)(e) does not apply.

## Evidence-only adjudications

- **OAS-11-2, kind and conditions:** current encoding is `prohibition` by the Crown and retains the `unless waived` carve-out. The quoted “No supplement may be paid” matches the prohibition kind in `docs/rule-shape.md`; the earlier wrong-kind/actor and condition findings are not sustained on the current record.
- **OAS-15-8, kind:** `saving` is expressly one of the nine kinds in current `docs/rule-shape.md`; the earlier wrong-kind verdict relied on the outdated seven-kind list and is not sustained.
- **OAS-12-1-SINGLE, OAS-12-1-COUPLE, OAS-12-5.1, formula:** current expressions use `excess`, matching the French “l’excédent” wording. Earlier bare-subtraction findings describe an older draft.
- **OAS-18-A, formula:** the excess of supplement paid over supplement payable on actual income matches the English s. 18(a) comparison and French overpayment retention.
- **OAS-18-B, formula:** remains contestable. French explicitly pays the underpayment shortfall (“le moins-perçu est versé au demandeur”); the English counterfactual “if the actual income had been equal to the shown income” points differently on a literal reading. Escalate for Layer 6.

## Mechanical layers

- `tools/rules_oas-gis.py`: 105 rules, 63 override edges, 23 combination theorems; quote/override-word/section checks pass.
- Golden and counts checks pass.
- Accounting reports 51 unaccounted items; comparator accounting reports 12 items over 26 typed-formula rules. These are recorded for field review, not treated as clean.
- Boundary generator produced 151 theorems for 26 formula rules; the generated suite and targeted `OasGis.lean` / properties checks compile.
- Full `lake build CaLaw` passed (150 jobs; existing linter warnings).

No rule files or generated rule files were edited. Verdict and fixes remain separate. Corporate tax, GST/HST, securities and insolvency provisions are outside this OAS block; no CBCA or provincial Securities Act intersection was identified in the Part II closure. OAS income-definition rules do link to the Income Tax Act and other external statutes.

## Not checked

- Case law and purpose-based resolution beyond the quoted record evidence
- ESDC / Service Canada guidance divergence
- Provisions outside the Part II closure and dependencies identified in the block registry
- Versions after the 2025-10-01 point-in-time date
- No clean field verdicts are individually expanded; both blind sittings report all remaining assigned fields supported

See the full machine-readable record in the companion JSON.
