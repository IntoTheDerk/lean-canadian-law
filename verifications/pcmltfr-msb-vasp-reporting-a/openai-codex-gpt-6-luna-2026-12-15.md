# PCMLTFR MSB/VASP reporting A — Layer 5 adversarial re-reading

## Run record

- **Layer:** adversarial (Layer 5)
- **Reviewer of record:** lawyer agent, OpenAI Codex GPT-6 Luna (OpenAI Codex)
- **Date:** 2026-12-15 (America/Edmonton)
- **Block:** `pcmltfr-msb-vasp-reporting-a`
- **Scope:** all 44 rules and all eight fields per rule (352 field verdicts); EN/FR comparison for all 44 provisions.
- **Draft family:** Moonshot Kimi (`kimi-k3.1-pro`), as recorded in the block's verification history. This run is cross-family to the drafter.
- **Statement hash / claim:** `stmt-96231549`, claim issue #700.
- **Packet:** current encoded data exported to `results/pcmltfr-msb-vasp-reporting-a-rules.json`, paired with all four relevant official XML files and `docs/rule-shape.md`. An isolated fresh same-runner reading used only that draft data, the statutory sections, and `docs/rule-shape.md`; its matrix is included in the raw verdict file and was checked against this run's findings.

## Source pin and applicability

The source is Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`. The Act and regulation XML each report `lims:pit-date="2026-03-26"` and `lims:current-date="2026-03-31"`. SHA-256 digests:

| Instrument/language | XML path | SHA-256 |
|---|---|---|
| PCMLTFR English | `src-data/laws-lois-xml/eng/regulations/SOR-2002-184.xml` | `70cd748a111d6a5ff8368152736ad608ddcddcbdb9eef6efeae51d2c2b58de30` |
| PCMLTFR French | `src-data/laws-lois-xml/fra/reglements/DORS-2002-184.xml` | `46cddda0faf599ac30b7662a08443fefd1e78fb18b9732e84a45c7fa8a3747ed` |
| PCMLTFA English | `src-data/laws-lois-xml/eng/acts/P-24.501.xml` | `354ea7c94e0bdc995c41365c664aaa0af085934ea6263451a38ee745999feab8` |
| PCMLTFA French | `src-data/laws-lois-xml/fra/lois/P-24.501.xml` | `bc04d80f08cdc8814ba8f3493782869fe7b3ca4a0d31133ab4e7eb02d2198224` |

The relevant regulation provisions have recorded in-force starts: ss. 30–32, 33–35, and the s. 1 definitions relied on by them are in force no later than 2021-06-01; ss. 32.1 and 35.1 from 2024-07-01; and s. 29.1 from 2025-04-01. The PCMLTFA s. 2 section begins 2017-06-22; the EN and FR history notes record 2026, c. 3, ss. 359 and 577 and c. 4, s. 76 as effective 2026-03-26. The source marks the amended s. 2 text in force on that date. No in-scope provision has a repeal placeholder in these files. The in-force-start metadata was checked at each boundary: the prior day precedes that recorded start, and the start date is included. The encoded set is assessed as it appears in the 2026-03-31 consolidation snapshot, with the latest scope provision effective 2025-04-01. No transaction date or other target facts were supplied, so this is not a conclusion about a particular historical transaction. Versions after 2026-03-31 and later transitions are not checked.

## Result

| Field verdict | Count |
|---|---:|
| `ok` | 339 |
| `wrong` | 7 |
| `missing` | 5 |
| `contestable` | 1 |
| **Total** | **352** |

The substantive findings are: statement wrong (1), statement missing (4), conditions wrong (2), `defLinks` wrong (4), `defLinks` missing (1), and statement contestable (1). Wrong and contestable findings below are anchored to the official text.

### Findings by rule

| Rule / field | Verdict | Evidence and reason |
|---|---|---|
| `PCMLTFR-D-CASH` / statement | wrong | EN defines cash as “coins referred to in section 7 of the Currency Act” and notes “issued by the Bank of Canada under the Bank of Canada Act”; FR says “Pièces de monnaie visées à l’article 7 de la Loi sur la monnaie” and “billets émis aux fins de circulation au Canada par la Banque du Canada en vertu de la Loi sur la Banque du Canada.” The statement’s “Currency Act coins” drops the section 7 limit, and its shorthand for Bank of Canada notes omits their statutory issuer/source. |
| `PCMLTFR-D-CENTRE` / statement | contestable | The source says “Centre means the Financial Transactions and Reports Analysis Centre of Canada established by section 41” (FR: « Le Centre d’analyse des opérations et déclarations financières du Canada constitué par l’article 41 »). The statement repeats “established by section 41” without “of the Act,” while this slice also cites regulation sections; the actor and definition link point to the Act, but the cross-reference is not explicit in the statement. The prior Z.ai record marked this field right without a quoted basis, while Gemini marked it contestable. The quoted record is insufficient to resolve the disagreement under the required quote-only adjudication rule; the point remains contestable. |
| `PCMLTFR-D-EFT` / defLinks | missing | The definition uses “initiated” and “finally received” in its chapeau and limbs, and para. (e) uses “both initiated and finally received”; the in-slice definitions `PCMLTFR-D-INITIATION` and `PCMLTFR-D-FINAL-RECEIPT` are not linked. The corresponding French definition uses “amorcée” and “reçue à titre de destinataire”; para. (e) says “qui est amorcée et reçue à titre de destinataire”. |
| `PCMLTFR-30-1D` / statement | missing | The shared s. 30(1) chapeau requires “A money services business shall report the following transactions and information to the Centre” (FR: « L’entreprise de services monétaires est tenue de déclarer au Centre »). The statement for para. (d) names the information and Schedule 2 but omits the recipient. |
| `PCMLTFR-30-1E` / statement | missing | The shared s. 30(1) chapeau requires “A money services business shall report the following transactions and information to the Centre” (FR: « L’entreprise de services monétaires est tenue de déclarer au Centre »). The statement for para. (e) names the information and Schedule 3 but omits the recipient. |
| `PCMLTFR-31` / defLinks | wrong | `PCMLTFR-D-PERSON` appears twice in the link list. The provision separately uses “from a person or entity” and “from a person who is acting on behalf of a client”; the second identical link adds no new definition and is surplus (pattern 19). |
| `PCMLTFR-32` / defLinks | wrong | `PCMLTFR-D-PERSON` appears twice in the link list. The provision separately uses “from a person or entity” and “from a person who is acting on behalf of a client”; the second identical link adds no new definition and is surplus (pattern 19). |
| `PCMLTFR-32.1-A` / conditions | wrong | Para. (a) says transport is at the request of “such a person or entity” (FR: “à la demande d’une telle personne ou entité”). Condition 2, “that person or entity requests the transport,” narrows this to the same individual/entity transported to or from; para. (c), by contrast, expressly uses “that person or entity” / “cette personne ou entité” for the same-actor case. |
| `PCMLTFR-33-1D` / statement | missing | The shared s. 33(1) chapeau requires “A foreign money services business shall report the following transactions and information to the Centre” (FR: « L’entreprise de services monétaires étrangère est tenue de déclarer au Centre »). The statement for para. (d) omits the recipient. |
| `PCMLTFR-33-1E` / statement | missing | The shared s. 33(1) chapeau requires “A foreign money services business shall report the following transactions and information to the Centre” (FR: « L’entreprise de services monétaires étrangère est tenue de déclarer au Centre »). The statement for para. (e) omits the recipient. |
| `PCMLTFR-34` / defLinks | wrong | `PCMLTFR-D-PERSON` appears twice in the link list. The provision separately uses “from a person or entity” and “from a person who is acting on behalf of a client”; the second identical link adds no new definition and is surplus (pattern 19). |
| `PCMLTFR-35` / defLinks | wrong | `PCMLTFR-D-PERSON` appears twice in the link list. The provision separately uses “from a person or entity” and “from a person who is acting on behalf of a client”; the second identical link adds no new definition and is surplus (pattern 19). |
| `PCMLTFR-35.1-A` / conditions | wrong | Para. (a) says “at the request of such a person or entity” (FR: “à la demande d’une telle personne ou entité”). The encoded “that person or entity requests the transport” narrows the class to the same transported-to/from person or entity; para. (c) separately demonstrates the text’s same-actor wording. |

### Bilingual comparison (*R. v. Daoust*)

All 44 provision texts were compared in English and French. Forty-two versions agree on operative meaning; two are recorded as divergence with shared meaning; none has a disjoint or unresolved language conflict.

- `PCMLTFR-D-FINAL-RECEIPT`: EN describes the event, “receipt of the instructions by the person or entity that is to make the remittance”; FR names the recipient, “la personne ou entité qui doit faire le versement.” The reporting provisions’ “réception à titre de destinataire” corresponds to “final receipt”; shared operational meaning is the receipt event by the remitting recipient.
- `PCMLTFR-D-LARGE-VC-RECORD`: French para. (e) adds “le cas échéant” to the exchange-rate/source item; English says “the exchange rates used and their source.” The condition says “exchange rates used,” which limits the recorded item to rates actually used and captures the shared conditional scope. Para. (f)’s French wording “au cours de laquelle la réception a lieu” makes explicit the single-transaction relation already supplied by the chapeau. The language difference does not make the encoded conditions wrong.

The independent fresh reading initially called `PCMLTFR-D-LARGE-VC-RECORD` conditions contestable. I resolve that disagreement in favor of `ok`: “rates used” already makes the obligation conditional on use, while recording the French qualifier in the bilingual result. This is a field-level disposition, not a claim that the French text is identical.

## Gap calls

- `PCMLTFR-D-CLIENT`: “financial transaction” is used in PCMLTFA s. 2(1) but is not defined in the supplied PCMLTFR s. 1(2) or PCMLTFA s. 2(1) closure and is not named as a gap in the block note. Record this as an undefined external term affecting conditions/definition closure; do not invent a definition link.
- The block’s existing external gaps remain: Act s. 5 / s. 76, the prescribed Schedules’ information, nested financial-entity and precious-metal terms, Currency Act and Bank of Canada Act dependencies, among others in the registry notes. Their substantive contents are outside this pass’s closure.
- `PCMLTFR-D-FINAL-RECEIPT`’s “beneficiary” is already identified as an undefined term in the draft notes; no additional gap is raised.

## Adversarial pattern pass

All numbered rules-pattern entries 13–94 and the three unnumbered source-selection/rational-amount/historical-repeal checks in `docs/error-patterns.md` were considered. Findings are patterns 17 (missing EFT definition links), 19 (duplicate person links), and 23 (scope compressed in definition statements). Pattern 18 was checked against all 30 override edges and found no missing or reversed edge; the four unencoded source-category exclusions remain explicitly unencoded. Pattern 24 found no disjoint bilingual categories. Pattern 25 found no adjacent-subsection mis-citation in the encoded cross-references. Patterns 13–15, 16, 20–22, 26, 29, 37, 53, 68, 71–74, 78, 81–84, 88, 92–94 were checked and do not apply to these prose reporting/definition rules (no gate/saving/deeming or typed formula, tax computation, judicial liability, mixed deontic modalities, or election). Patterns 27–28, 30–36, 38–40, 42–52, 54–67, 75–80, 85–87, 89–91 and the remaining structural patterns were checked against the relevant actors, chapeaux, branch conditions, cross-references, edge direction, bilingual referents, and definition limbs; no further defect was established beyond the findings above. No finding was accepted solely from a scanner flag.

## Earlier runs and independent check

- Z.ai GLM 5.3 (2026-12-14) did not check French; this run covered that omission for all 44 rules.
- Gemini 4 Neon (2026-12-15) found 8 wrong, 5 missing and 2 contestable fields. This run sustains its cash, four report-recipient, four duplicate-link, and transport-request findings; sustains its definition-link finding for EFT; retains the Centre contestable point; resolves the financial-entity statement call as `ok` because its exact limits are preserved in conditions, and resolves the large-VC-record condition call as `ok` while recording the bilingual shared meaning.
- The isolated fresh same-runner reader found no substantive errors, but marked the CLIENT and FINAL-RECEIPT links contestable and identified quote-span limits. Its all-ok read is not followed where the official chapeau or paragraph wording directly contradicts the encoded field. Its two definition-link concerns were assessed as gap-scope questions: beneficiary was already named as a gap; financial transaction is added above as a gap, not as a nonexistent in-scope link.
- The Z.ai / Gemini difference on `PCMLTFR-D-CENTRE.statement` cannot be adjudicated from quoted evidence on both sides: Z.ai recorded “right” without a supporting quote, while Gemini quoted “established by section 41.” The field remains contestable and is not silently selected.

## Mechanical layers

- `python3 tools/rules_pcmltfr-msb-vasp-reporting-a.py`: 44 rules, 19 defined terms, 30 override edges (26 resolved, 4 marked unencoded); all quote, override-word and section checks pass.
- `python3 tools/check_golden.py --committed-only`: PASS, 0 faults.
- `python3 tools/check_counts.py`: PASS.
- `python3 tools/accounting.py --rules results/pcmltfr-msb-vasp-reporting-a-rules.json --xml src-data/laws-lois-xml/eng/regulations/SOR-2002-184.xml`: 44 rules, 8 unaccounted D1 flags. All eight are the already recorded nested-substring artifacts: “money services business” within “foreign money services business,” and “electronic funds transfer” within “international electronic funds transfer.”
- `python3 tools/comparators.py` over English and French: 0 formula rules, 0 flags; not applicable because no typed formulas.
- `python3 tools/boundary.py`: 0 theorems over 0 formula rules; not applicable because no typed formulas.
- `lake build CaLaw` was requested through the LeanLawBar shim. The shared lake slot was occupied by unrelated worktree builds at report time, so no local Lean success is claimed. `sorry`/`native_decide` scan of `CaLaw` and `Rules` found no matches.

## Not checked

- Case law beyond applying the bilingual shared-meaning method required by the project.
- Guidance divergence.
- Provisions outside the encoded closure, including the full Act s. 5 / s. 76 tests and Schedules 1–4 contents.
- Versions after the pinned 2026-03-31 consolidation and later commencement, savings, or transition effects.
- A target transaction’s historical date and facts; none were supplied.

No CBCA or provincial Securities Act intersection was identified in the 44-rule scope. No rule files were changed. This is a verdict-only run; fixes belong in a separate pull request.
