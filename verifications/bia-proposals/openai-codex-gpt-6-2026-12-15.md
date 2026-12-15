# Layer 5 Adversarial Review: `bia-proposals`

- **Block:** `bia-proposals` (*Proposals, including consumer proposals*), BIA Part III, ss. 50–66.4
- **Layer:** Adversarial re-reading (Layer 5; partial)
- **Reviewer of record:** OpenAI Codex, GPT-6
- **Date:** 2026-12-15
- **Source version:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; English B-3 SHA-256 `4dabd032b1bfda6cd942834ce46732d7a7cbb74845d9058377bb93c2cb58dcc8`; French B-3 SHA-256 `f28367fe27d210f48d3d2c499b762e7ab691cda45c0e856661d57693b98532f0`; `lims:pit-date` 2026-06-20, consolidation 2026-06-22.
- **Statement hash:** `stmt-25b352e1`.

## Scope and status

This is a partial Layer 5 report, not a complete verification of the 271-rule block. Targeted bilingual readings found three definite field defects and three contestable calls. The full error-pattern library has not been applied to every rule, and the complete field-by-field pass remains outstanding. This report does not certify block completion.

The independent early-scope reader examined ss. 50–59 and identified the s. 50(1.6) override issue below. A separate late-scope reading identified issues in ss. 60(1.1) and 65.12(5), but reported its full ss. 60–66.4 pass incomplete. I independently checked the exact paired text for the named findings and the cited disputed provisions. No claim is made for unreviewed fields.

## Findings

1. **`BIA-50-1.6.overrides` — wrong.** The existing edge to s. 124 records a procedural incorporation as `subjectTo` and omits the secured-creditor procedure. EN provides the manner “in (a) sections 124 to 126, in the case of unsecured creditors; or (b) sections 124 to 134, in the case of secured creditors.” FR gives “a) aux articles 124 à 126, dans le cas des créanciers non garantis; b) aux articles 124 à 134, dans le cas des créanciers garantis.” The rule-shape contract defines override edges for provisions that override or displace another rule, not for procedural references.

2. **`BIA-60-1.1.statement` — wrong.** The statement narrows the provincial-claims branch and omits its extent limit and related amounts. EN says “to the extent that it provides for the collection of a sum, and of any related interest, penalties or other amounts”; FR says “dans la mesure où elle prévoit la perception d’une somme, et des intérêts, pénalités ou autres montants y afférents.” Both versions distinguish withheld/deducted sums from sums of the same nature as a CPP contribution.

3. **`BIA-65.12-5.statement` — wrong.** The statement omits the responding person's possession/control limit and the court's power to set terms. EN: “subject to any terms and conditions it specifies” and “in the person’s possession or control.” FR: “aux conditions qu’il précise” and “en leur possession ou à leur disposition.”

4. **`BIA-50.4-4` bilingual pass — earlier divergence claim unsupported.** The prior report attributed “ou encore” to French s. 50.4(4), but that phrase is not in the pinned official XML. EN states (a) “such release would unduly prejudice the insolvent person” and (b) “non-release would not unduly prejudice the creditor or creditors in question”; FR states “a) la communication […] causerait un préjudice indu à la personne insolvable; b) la non-communication […] ne causerait pas de préjudice indu au créancier ou aux créanciers en question.” The paired conditions are conjunctive; no EN/FR conditions divergence is supported by this text.

5. **`BIA-66.35-1.kind` — contestable.** The prior report calls the kind `definition`; the parallel reading finds `prohibition` defensible. EN says an assignment “is of no effect in respect of wages earned after the filing”; FR says it “est sans effet sur les salaires gagnés après cette date.” The current kind convention does not clearly settle this invalidity formulation.

6. **`BIA-65.22.formula` and `BIA-66.32-2.formula` — contestable.** EN says the s. 65.22 claim “shall be reduced by the amount of compensation paid” and FR says “est réduite du montant de l’indemnité […] payée”; neither expressly states a zero floor. For s. 66.32(2), EN says “the amount of their claims less any dividends received” and FR says “jusqu’à concurrence du montant de leurs réclamations, déduction faite toutefois des dividendes reçus.” A zero floor is plausible as legal semantics, but is not explicit in either language.

The earlier cross-family report also identified FR supremacy language in ss. 65.1(5) and 66.34(5), and kind questions at ss. 65.1(5), 65.11(10), and 66(1.4). This run did not complete independent dispositions for those calls.

## Mechanical pre-pass

- `python3 tools/check_golden.py --committed-only`: passed; 0 faults moved to table class.
- `python3 tools/check_counts.py`: passed.
- `python3 tools/rules_bia-proposals.py`: passed (271 rules, 161 edges, 166 definition links; quote, edge-word, section, definition-link and formula checks passed). The checker rewrote the generated `CaLaw/Rules/BiaProposals.lean`; I restored that generated-file change immediately.
- `tools/accounting.py`: 20 raw flags; the registry records their adjudications. The raw flags were not treated as defects.
- `tools/comparators.py`: five flags across 13 formula rules; the four C3 zero-floor items remain contestable and the s. 66.11 eligibility amount is an encoded threshold.
- Boundary suite: the registry records 26 passing theorems; this run did not regenerate or evaluate it.
- `lake build CaLaw`: queued behind the global LeanLawBar throttle and had not completed when this report was written.

## Not checked

- Complete field-by-field bilingual review of all 271 rules.
- Full adversarial application of every `docs/error-patterns.md` entry across the block.
- Case law or guidance divergence.
- Provisions outside the block's encoded closure.
- Versions after the pinned source date.
- Commencement, savings, transitions, interval-boundary cases, and external dependencies required for a current-law applicability conclusion under `docs/law-sources.md`.

The complete machine-readable record is [openai-codex-gpt-6-2026-12-15.json](openai-codex-gpt-6-2026-12-15.json).
