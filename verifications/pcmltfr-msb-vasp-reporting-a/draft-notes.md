# Draft verification notes: pcmltfr-msb-vasp-reporting-a

## Status

First-pass draft only. The independent second reading is deliberately not performed in this run.

Official sources: Justice Canada XML for SOR/2002-184 and P-24.501, fetched with `tools/fetch-source.sh`. The generator checks the regulation and Act sources separately and combines their structural section labels for the single Lean `sectionLabels` value.

Scope: sections 29.1, 30, 31, 32, 32.1, 33, 34, 35, and 35.1. Repealed sections 33.1 and 33.2 are excluded. Sections 124 to 132 and 36 to 37.1 are outside this sub-block. No out-of-scope rule or registry change is made.

## Counts

- 44 rules total.
- 25 operative rules and 19 directly used definition rules.
- By Lean rule kind: 16 `duty`, 8 `exemption`, and 20 `definition`. The twentieth definition-kind rule is the section 29.1 prescribed-services scope provision, not an additional defined term.
- 18 rules carry an exact $10,000 amount. No rule has a formula or typed `cond` value.
- 30 override edges: 26 resolve to encoded provisions and four are explicitly marked `targetEncoded := false` for source-category exclusions.
- 30 combination theorems cover every encoded override combination, including the four unencoded source-category edges.

## Definition closure

The 19 direct closure terms are all encoded.

Regulation section 1(2): `Act`, `cash`, `crowdfunding platform services`, `electronic funds transfer`, `final receipt`, `financial entity`, `foreign money services business`, `initiation`, `international electronic funds transfer`, `large cash transaction record`, `large virtual currency transaction record`, `money services business`, `public body`, and `virtual currency`.

Act section 2(1): `Centre`, `client`, `entity`, `person`, and `prescribed`.

Named nested regulation definition gaps: `crowdfunding platform`, `credit union central`, `dealer in precious metals and precious stones`, `fiat currency`, `financial services cooperative`, `funds`, `jewellery`, `life insurance broker or agent`, `life insurance company`, `precious metal`, `precious stones`, `prepaid payment product`, and `SWIFT`.

Named external gaps: Act section 5(a) to (f), section 5(h) and (h.1), section 41, section 76, Schedules 1 to 4, the Currency Act, the Bank of Canada Act, and the Excise Tax Act hospital-authority designation.

`cheque-cashing services`, `beneficiary`, `single transaction`, and `transport` have no definition in regulation section 1 or Act section 2. They remain prose rather than dangling definition links.

## Representation decisions

The current `Cond` type models taxpayer predicates and has no money services reporting transaction domain. Every $10,000 threshold therefore remains in prose conditions and is explicitly marked as Design Plan v2 debt in the generated statement. The same threshold is carried as an exact numerator and positive denominator amount. No formula is invented.

Section 29.1 is encoded at section grain as a definition-kind scope provision because it prescribes two service categories for Act subparagraphs 5(h)(v) and (h.1)(v).

Section 30(1)(d) and (e) remain separate duties. Their coexistence with paragraphs (b) and (c) is not treated as a reason to collapse or omit a report duty.

The section 30(2) and 33(2) source exclusions each override the corresponding encoded paragraph (1)(a) report duty. The parallel wording in sections 31, 32, 34, and 35 excludes a category of receipt rather than another provision, so those four edges have prose targets and are marked unencoded.

Each transport paragraph has four exception edges: cash receipt report, virtual currency receipt report, large cash record, and large virtual currency record. This gives 12 domestic and 12 foreign transport edges. No target outside this sub-block is needed.

The electronic funds transfer definition keeps its exclusions as conditions, not override edges. Repealed paragraph (a) has no rule. Large record definitions summarize their detailed information lists in conditions while the source quote anchors the record type and threshold.

## Per-rule judgment calls and remaining uncertainty

- `PCMLTFR-D-ACT`: the definition identifies the Act; the rest of the Act is not imported into this slice.
- `PCMLTFR-D-CASH`: the external Currency Act and Bank of Canada Act references remain named gaps.
- `PCMLTFR-D-CENTRE`: Act section 41 is identified but not encoded.
- `PCMLTFR-D-CLIENT`: `includes` is preserved as inclusive wording, not converted into an exhaustive typed predicate.
- `PCMLTFR-D-CPS`: crowdfunding platform and funds remain named nested gaps.
- `PCMLTFR-D-EFT`: the paragraph (f) internal treasury management cases are summarized as stated exclusions; funds and SWIFT remain named gaps and repealed paragraph (a) has no rule.
- `PCMLTFR-D-ENTITY`: the legal forms remain a prose list; no entity taxonomy is added to the core model.
- `PCMLTFR-D-FINAL-RECEIPT`: beneficiary is left as prose because neither definition provision defines it.
- `PCMLTFR-D-FINANCIAL-ENTITY`: the detailed listed activities and exclusions are summarized in conditions; nested entity types and Act sections 5 and 76 remain gaps.
- `PCMLTFR-D-FMSB`: Act paragraph 5(h.1), which supplies the substantive foreign business criteria, is outside this block.
- `PCMLTFR-D-INITIATION`: first transmission is a prose temporal condition and funds remains a named gap.
- `PCMLTFR-D-IEFT`: transfer within Canada is a prose geographic exclusion and funds remains a named gap.
- `PCMLTFR-D-LARGE-CASH-RECORD`: paragraphs (a) to (k) are summarized by information category and conditional applicability; nested currency and precious metals definitions remain gaps.
- `PCMLTFR-D-LARGE-VC-RECORD`: paragraphs (a) to (i) are summarized by information category and conditional applicability; nested precious metals definitions remain gaps.
- `PCMLTFR-D-MSB`: Act paragraph 5(h), which supplies the substantive domestic business criteria, is outside this block.
- `PCMLTFR-D-PERSON`: individual is retained as the complete prose definition.
- `PCMLTFR-D-PRESCRIBED`: the Governor in Council regulation-making source is retained in prose.
- `PCMLTFR-D-PUBLIC-BODY`: public body categories are summarized in conditions and the external hospital-authority designation remains a gap.
- `PCMLTFR-D-VIRTUAL-CURRENCY`: readily exchanged remains a prose judgment; fiat currency and funds remain named gaps.
- `PCMLTFR-29.1`: definition kind represents prescribed-service scope; cheque-cashing services has no definition in the two definition provisions.
- `PCMLTFR-30-1A`: the threshold is prose with an exact amount and Schedule 1 remains external.
- `PCMLTFR-30-1B`: request and international transfer facts remain prose and Schedule 2 remains external.
- `PCMLTFR-30-1C`: final receipt and single transaction remain prose and Schedule 3 remains external.
- `PCMLTFR-30-1D`: the additional same-business final receipt report is kept distinct from paragraph (b); no duplication is removed.
- `PCMLTFR-30-1E`: the additional same-business initiation report is kept distinct from paragraph (c); no duplication is removed.
- `PCMLTFR-30-1F`: the virtual currency threshold is prose with an exact amount and Schedule 4 remains external.
- `PCMLTFR-30-2`: only paragraph 30(1)(a) is overridden; the source category itself is not assigned a fictitious provision target.
- `PCMLTFR-31`: the source exclusion is an unencoded fact-pattern edge, while section 32.1 supplies separate encoded transport exceptions.
- `PCMLTFR-32`: the source exclusion is an unencoded fact-pattern edge, while section 32.1 supplies separate encoded transport exceptions.
- `PCMLTFR-32.1-A`: transport is undefined in the two definition provisions and Act section 5 remains external.
- `PCMLTFR-32.1-B`: Bank of Canada identity is left as the source actor description without importing the Bank of Canada Act.
- `PCMLTFR-32.1-C`: same person or entity and two places of business remain prose facts and Act section 5 remains external.
- `PCMLTFR-33-1A`: receipt from a person or entity in Canada is retained as the foreign-business nexus and Schedule 1 remains external.
- `PCMLTFR-33-1B`: initiation in Canada and transmission between countries remain separate prose conditions and Schedule 2 remains external.
- `PCMLTFR-33-1C`: transmission between countries and beneficiary in Canada remain prose conditions and Schedule 3 remains external.
- `PCMLTFR-33-1D`: the same-foreign-business initiation and final receipt duty remains distinct from paragraph (b).
- `PCMLTFR-33-1E`: the same-foreign-business final receipt and initiation duty remains distinct from paragraph (c), including the beneficiary nexus.
- `PCMLTFR-33-1F`: receipt from a person or entity in Canada is retained as the nexus and Schedule 4 remains external.
- `PCMLTFR-33-2`: only paragraph 33(1)(a) is overridden; the source category itself is not assigned a fictitious provision target.
- `PCMLTFR-34`: the Canada nexus and source exclusion remain prose, with the latter marked as an unencoded fact-pattern edge.
- `PCMLTFR-35`: the Canada nexus and source exclusion remain prose, with the latter marked as an unencoded fact-pattern edge.
- `PCMLTFR-35.1-A`: transport is undefined in the two definition provisions and Act section 5 remains external.
- `PCMLTFR-35.1-B`: Bank of Canada identity is left as the source actor description without importing the Bank of Canada Act.
- `PCMLTFR-35.1-C`: same person or entity and two places of business remain prose facts and Act section 5 remains external.

## Golden and kernel checks

Golden expectations were committed before rule data in `verifications/pcmltfr-msb-vasp-reporting-a/golden.md`.

The generated Lean file contains `ids_unique`, `sections_exist`, `provisions_match_sections`, `quotes_present`, `overrides_resolve`, and `def_links_resolve`, all proved by `decide`. It also contains exact-kind and exact-amount goldens for sections 31 and 32, coexistence of section 30(1)(d) and (e), and the electronic funds transfer definition kind and treasury exclusion. Combination theorems cover all domestic and foreign transport edges and the remaining override edges.

The golden and combination theorems establish facts about this encoding. They are not independent legal conclusions.

## Verification log

Initial drafting checks passed:

- `python3 tools/rules_pcmltfr-msb-vasp-reporting-a.py`: 44 rules, 19 defined terms, 30 override edges, 26 resolved and four unencoded; `all quote, override-words and section checks pass`.
- `lake env lean CaLaw/Rules/PcmltfrMsbVaspReportingA.lean`: passed with no output.
- `python3 tools/check_counts.py`: passed.
- Search for `sorry` and `native_decide` in the generated Lean file: no matches.

## Mutation-based test proof

Tests run: the generator source checker; all six closing kernel theorems; all 30 combination theorems; all seven golden kernel theorems; restoration after every mutation; and the repository count check.

Tests seen failing:

- A non-verbatim regulation quote made the generator exit 1 with `PCMLTFR-D-ACT: quote is not a verbatim operative substring`. See `test-proof-source-check-failure.log`.
- Duplicate ids, a missing structural section, a provision and section mismatch, an empty quote, a dangling encoded override target, and a dangling definition link each made their corresponding closing theorem fail. See `test-proof-closing-failures.log`.
- Replacing every override target with an unencoded test target made all 30 combination theorems fail. The log contains 30 `decide` failures. See `test-proof-all-combinations-failure.log`.
- Mutating the section 31 and 32 kinds and amounts, the section 30(1)(d) and (e) kinds, and the electronic funds transfer kind and treasury condition made all seven golden theorems fail. See `test-proof-golden-failure.log`.

Tests that never failed: none of the 43 generated closing, combination, or golden kernel theorems remains without a failing fixture. The final source-check fixture also failed as expected. Every restored draft passed afterward.

Test calibration: an initial `overrides_resolve` fixture changed an encoded edge to `targetEncoded := false`. That validly passed because `overridesResolve` requires resolution only for edges marked true. The fixture was replaced with a missing target marked true, which produced the required failure. The initial run is retained in `test-proof-closing-calibration.log`; the final six-case proof is in `test-proof-closing-failures.log`. A separate single-edge transport proof is retained in `test-proof-combination-failure.log`.

## Final verification

The final required command and pushed-head preflight results are recorded in the pull request and RESULT envelope. No independent second reading is claimed.
