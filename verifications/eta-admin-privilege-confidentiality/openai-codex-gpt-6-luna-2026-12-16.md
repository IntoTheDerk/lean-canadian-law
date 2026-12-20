# eta-admin-privilege-confidentiality: Layer 5 adversarial and bilingual review

- **Block:** `eta-admin-privilege-confidentiality` — Administration: privilege and confidentiality
- **Layer:** adversarial (Layer 5)
- **Reviewer of record:** independent lawyer agent; OpenAI Codex (`gpt-6-luna`)
- **Date:** 2026-12-16
- **Target jurisdiction:** Federal (Canada)
- **Source:** Excise Tax Act (E-15), Justice Canada XML, `lims:pit-date 2026-10-29`, English and French; snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`.
- **Registry statement hash:** `stmt-b88b577b`.
- **Scope:** adversarial pattern screen against rules 1–98 across all 49 rules; targeted field verdicts are recorded in the raw JSON. This is not a fresh 392-field reading; the block registry’s prior second reading is same-family and its summary is the only prior report available.

## Findings

- **APC-293-1-SCP, statement — wrong:** The English text says “an oral or documentary communication”; the French says “une communication entre elle et son avocat en confidence professionnelle.” The shared meaning under *R. v. Daoust* does not support the English-only oral/documentary limitation. Both texts limit the accounting-record exclusion to “an accounting record of a lawyer” / “le relevé comptable d’un avocat.”
- **APC-293-12, defLinks — missing:** Its prohibition uses “officer,” defined in s. 293(1), but omits the link to APC-293-1-OF.
- **APC-294, statement — contestable:** English says “prescribed information”; French says “les renseignements déterminés par celui-ci.” The encoded rule does not disclose this bilingual divergence. Adjudication needs the statutory definition and relevant regulations/rules.
- **APC-294, conditions — wrong:** The six-month filing period is a deadline on the duty (“shall ... file ... within six months” / “doit ... présenter ... dans les six mois”), not a condition precedent.
- **APC-295-5, conditions/overrides — missing limitation:** Paragraph (5)(c)(i) makes the Minister-authorized recipient class “subject to such conditions as the Minister may specify” / “sous réserve de conditions précisées par le ministre.” The statement reduces this to “Minister-authorized”; the recorded edge only points to s. 295(5.01), and the conditions list is empty.

No CBCA, provincial securities statute, or insolvency statute is directly implicated by this block. It concerns federal GST/HST administration and confidentiality. Criminal Code cross-references in s. 295 are present, but this run did not verify their procedures or external definitions.

## Pattern screen and mechanical checks

Error patterns 1–98 were considered. Structural reference patterns 1–12 do not apply to these rule fields. Potential rule-level matches are patterns 17, 18, and 24. Pattern 95 reviewer commentary markers were not found. Formula-specific comparator and boundary patterns are not applicable because the block has no typed formulas. The patterns screen is documented in the raw record; verdicts are limited to the fields listed above.

- Golden corpus: PASS, 0 faults.
- Counts: PASS.
- English accounting: 13 unaccounted items (12 D1 flags, one T1 flag). APC-293-12 is a genuine missing definition link. Most s. 295 “officer” D1 flags arise from ordinary lexical mentions or terms outside the s. 293 definition scope and are tool false positives; D1 also reports APC-295-1-CI / APC-295-2 / APC-295-3 government-entity links although the tool lists six alternative definition rules rather than a single general definition. APC-295-5 T1 corresponds to the missing Minister-specified condition noted above.
- French accounting: one quote-selection warning for APC-294; direct inspection confirms the encoded quote is an exact substring of the official French s. 294 text.
- Comparator accounting: not applicable, 0 formula rules.
- Boundary suite: not applicable, 0 formula rules and 0 generated theorems.
- `lake build CaLaw`: not completed. It remained queued at the shared throttled slot for over eight minutes while other worktrees held build processes; I stopped the queued command without starting a concurrent build.

## Against prior run

The registry summarizes a same-family bilingual second reading and says all six minor/style items were resolved. It notes nuances in ss. 293(6)(b)(i), 295(4)(b), and 295(5)(l)(i), but supplies no raw quotations or field verdicts for these newly identified issues. The verification directory was empty before this run, so field-level disagreement comparison is unavailable.

## Not checked

- Case law, including privilege procedure and remedies.
- Guidance divergence.
- Provisions outside ss. 293–295, including ETA s. 123(1), the applicable prescribed-information regulations/rules, referenced Criminal Code provisions, and the sibling ss. 286–292 beyond recorded cross-split references.
- Versions after the pinned 2026-10-29 consolidation.

## Artifact

- Raw verdict file: [openai-codex-gpt-6-luna-2026-12-16.json](openai-codex-gpt-6-luna-2026-12-16.json).
