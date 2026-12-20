# Layer 5 adversarial review: eta-admin-records-inspections

- **Reviewer of record:** Layer 5 adversarial bilingual EN/FR reviewer; OpenAI Codex, gpt-6-luna; 2026-12-16.
- **Block:** `eta-admin-records-inspections` — Administration: records and inspections.
- **Drafter:** Google Gemini 4 Neon, as recorded in the registry notes. This run is cross-family to the drafter.
- **Source:** Excise Tax Act (E-15), Justice Canada laws-lois-xml snapshot `855cdfc65207a6906c414e09a77d7f93267c5356` (2026-11-16), EN and FR lims point-in-time date 2026-10-29. SHA-256 digests are in the JSON report.
- **Scope:** All 49 rules and eight fields per rule. English and French sections 286–292, including 289.1, 289.2, 290.1 and 290.2, were compared side by side using the shared-meaning approach in *R. v. Daoust*.

## Findings

- **Kind / statement:** ARI-286-2, ARI-290-5 and ARI-291-2 combine distinct discretionary and mandatory norms. EN/FR modal pairs include “may require” / “peut exiger” and “shall thereafter keep” / “est tenue d’obtempérer” (286(2)); “may seize” / “peut saisir” and “shall … bring … or report” / “doit … apporter … ou … faire rapport” (290(5)); and “No person shall” / “Nul ne peut” alongside “every person shall” / “Quiconque … doit” (291(2)).
- **Bilingual meaning:** ARI-286-2 uses the English “adequate records” trigger, while French says records “nécessaires à l’application” of Part IX. ARI-292-1 pairs “information … available” with “document … located” in French; the current statement allows either predicate for both nouns. ARI-292-6 has a French “under the custody” branch (“sous la garde”) absent from the statement and conditions.
- **Overrides:** ARI-290.2-1 says subsection (2) applies to the listed authorized persons but has no edge to ARI-290.2-2. ARI-292-6 is an application gate for subsection (5) (“For the purposes of subsection (5)” / “Pour l’application du paragraphe (5)”) but has no edge to ARI-292-5. ARI-286-6’s four retention-period edges and ARI-290.1-1’s `notwithstanding` edge on “even though” / “même si” are contestable; the report records both readings.
- **Definition links / gaps:** ARI-289-3 uses the defined term judge without linking ARI-287-JG. ARI-289-1 relies on “listed international agreement” without a definition link; the definition lies outside this block. ARI-291-2 uses the s. 295 term “official”; the sibling-block dependency is identified in the record but not linked on that rule.
- **Other contestable structure:** ARI-288-3 compresses the warrant predicates and the trailing limits on alternative orders. ARI-289.1-3 omits that the judge sets the order conditions. ARI-289.1-4 combines the discretionary contempt finding and its consequence. ARI-289.1-5 combines appeal availability and the separate no-stay rule. ARI-290-4 records the warrant itself as the actor. ARI-291-1 combines copying authority and evidentiary effect.

The JSON report contains a complete 49-rule, 392-field matrix, anchored reasons for the identified issues, cross-language readings, gap calls, escalations, not-checked items, and the broader pattern scan. The prior registry run is one same-family second reading; its registry summary says its findings were resolved. This run disagrees with that summary on the current ARI-286-6 target list and ARI-290.1-1 edge classification; see the quoted readings in the raw report.

## Adversarial pattern pass

I checked every entry in `docs/error-patterns.md` against the block. Relevant matches/findings: pattern 93 (mixed modalities), pattern 36 (application gate without edge), pattern 17 (missing definition links), pattern 24 (bilingual scope), and pattern 39 (distinct norms bundled). Formula-specific patterns have no typed-formula target in this 49-rule prose-only block. Other pattern checks did not yield an additional finding.

## Mechanical checks

- `tools/check_golden.py`: passed, zero faults.
- `tools/check_counts.py`: passed.
- `tools/rules_eta-admin-records-inspections.py`: 49 rules; all quote, override-word, section and defLink checks passed.
- `tools/accounting.py`: 6 unaccounted items (four `subject to` phrase flags, the ARI-289-3 judge defLink, and ARI-292-6 missing gate edge). The four generic `subject to` occurrences in 288(3), 289(3), 289.1(4), and 290(8) do not themselves express provision-overriding edges; the latter two are ordinary qualification/entitlement wording.
- `tools/comparators.py`: 0 typed-formula rules, 0 findings (not applicable to this block).
- `tools/boundary.py`: 0 theorems over 0 formula rules (not applicable to this block).
- Targeted `lake env lean CaLaw/Rules/EtaAdminRecordsInspections.lean`: passed.

## Not checked and limits

- Case law and guidance divergence.
- Provisions outside ss. 286–292, including Criminal Code warrant procedures and ETA ss. 293–295, other than the quoted s. 295 definition reference.
- Versions after the pinned 2026-10-29 consolidation.
- The XML says application provisions are not included. This run verifies the pinned consolidation but does not establish historical commencement, savings or transition outcomes; those require the amending Acts and application provisions.

## Artifacts

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-16.json](openai-codex-gpt-6-luna-2026-12-16.json)
- Registry entry: `docs/rules-blocks.json`
