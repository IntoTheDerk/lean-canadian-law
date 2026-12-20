# Verification Run — `ita-administration` (OpenAI Codex, Adversarial bilingual, 2026-12-15)

- **Block:** `ita-administration` (Administration, Income Tax Act, I-3.3)
- **Statement hash:** `stmt-0da2d4c1`
- **Layer:** `adversarial` (Layer 5, including adjudication of prior quoted disagreements)
- **Agent role:** lawyer agent, adversarial verifier
- **Model family and version:** OpenAI Codex (`gpt-6-luna`)
- **Date:** 2026-12-15
- **Source version:** Justice Canada `laws-lois-xml` snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; I-3.3 English and French, `lims:pit-date=2026-06-18`. The XML currently carries `lims:current-date=2026-11-12`; prior registry runs record 2026-10-29. I treat the statutory point-in-time date and snapshot as the matched source pin; later changes are not reviewed.
- **Rules judged:** all 23 rules in `results/ita-administration-rules.json`, plus encoded `adminCond` semantics in `CaLaw/Rules/Administration.lean`.
- **Jurisdiction:** Federal (Canada).
- **Raw verdict file:** `verifications/ita-administration/openai-codex-2026-12-15.json`

## Mechanical pre-pass

- `tools/check_golden.py`: PASS, 0 faults.
- `tools/check_counts.py`: PASS.
- `tools/accounting.py` (official English XML): 2 flags, both on ITA-164-1, where the shared provision contains two separate “deemed” occurrences not represented by an edge. These align with the existing recorded accounting exception; they were inspected as a trigger-accounting limitation, not treated as a clean scan.
- `tools/comparators.py` (English and French): 7 flags on four typed penalty formulas. The seven flags are the documented month/day duration-cap and French currency-regex false positives. Formula text, statutory rate, period cap, and greater/lesser direction were read against both texts. The `sub` in ITA-163-1-1 also requires the general nil floor in ITA s. 257 (pattern 22).
- `tools/boundary.py`: generated 23 theorems over the four typed formulas; targeted `lake env lean tests/boundary/BoundaryAdministration.lean` passed.

## Adversarial findings

1. **ITA-150-1-1 — conditions: wrong.** The `adminCond` allows graduated rate estates, other estates/trusts and registered charity trusts to enter the individual exemption branch. The enacted categories are narrower: EN says “the taxpayer is a corporation that was a registered charity throughout the year; or the taxpayer is an individual unless”; FR says “le contribuable est une société qui a été un organisme de bienfaisance enregistré tout au long de l’année; le contribuable est un particulier, sauf si”. The separate trust subsection does not expand these categories. Pattern 13 (gate/exemption classification) and pattern 31 (application-gate conditions) were also checked; the error here is overbroad encoded entity scope.
2. **ITA-164-1 — kind: wrong.** The one duty record merges paragraph (1)(a)'s discretionary “may” refund and paragraph (1)(b)'s mandatory “shall” refund. EN and FR preserve that distinction (“may” / “peut”; “shall” / “doit”). This is two operative norms, matching pattern 39; the prior Claude run called it contestable and Gemini called it wrong. I resolve the dispute as wrong because the enacted verbs assign different norm kinds.
3. **ITA-164-1 — conditions: wrong.** `adminCond` requires an assessment notice and a written application for every route, although (1)(a)(i) permits a pre-assessment refund. FR (1)(b) specifically ties notice and written application to the mandatory refund: “doit effectuer le remboursement visé au sous-alinéa a)(iii) … après avoir envoyé l’avis de cotisation, si le contribuable en fait la demande par écrit”. EN opens the section with the 3-year return condition, not those branch-specific requirements. Pattern 32 (attached conditions) and pattern 39 apply.
4. **ITA-164-1 — overrides: wrong.** “if that subsection were read without reference to paragraph 152(4)(a)” supplies a hypothetical measure for the s. 164 application period; it does not give s. 164 priority over, or except a class from, s. 152(4). Claude marked this contestable and Gemini wrong. I resolve it as wrong: neither language states an override of s. 152(4), so the current `exception` edge asserts a priority relation absent from the quoted words.
5. **ITA-163-1-1 — formula: wrong.** The encoded bare subtraction can make the penalty negative when withheld tax exceeds the understated amount. ITA s. 257 supplies the general nil floor: “if the amount or number when so determined or calculated would … be a negative amount or number, it shall be deemed to be nil.” Pattern 22 requires that floor even though s. 163(1.1) itself says “the amount determined by the formula 0.5 × (A – B)”. Gemini escalated this as contestable; Claude marked it okay. I resolve the quoted statutory conflict as wrong: naming s. 257 as a gap does not implement the controlling floor in a typed formula.
6. **ITA-166.1-7 — kind: ok as applicationGate.** “No application shall be granted under this section unless” gates the Minister’s grant. Error-pattern 13 expressly classifies an application gate as `applicationGate`; I follow that enacted rule kind despite the contrary older prose in rule-shape. The French “Il n’est fait droit à la demande que si” confirms the same gate.
7. **ITA-166.1-7 — overrides: wrong.** The edge targets the permission to apply in s. 166.1(1), but “No application shall be granted under this section unless” limits the grant administered under unencoded s. 166.1(5). The French likewise says “Il n’est fait droit à la demande que si”. Claude marked the edge contestable and Gemini wrong; the target is wrong because the text names the grant, not the application right.
8. **ITA-169-1 — conditions: wrong.** The final condition turns the outer negative bar into a positive prerequisite for a confirmation/reassessment notice. EN permits an appeal after 90 days of inaction in (b), then says “but no appeal … may be instituted after the expiration of 90 days from the day notice has been sent”. FR has the same “toutefois, nul appel … ne peut être interjeté après l’expiration des 90 jours”. The notice bar does not erase the inaction branch. Gemini flagged this; Claude’s prior clean verdict is not sustained.
9. **ITA-220-3-1 — overrides: wrong.** “notwithstanding subsections 152(4) to (5)” spans s. 152(4.4), but the encoded out-of-block range skips it by naming only (4.01)–(4.31). The same range is in the French text (“malgré les paragraphes 152(4) à (5)”). Gemini flagged it; Claude’s prior clean verdict is not sustained. Pattern 52 (encoded members omitted from a ranged override) applies.
10. **ITA-150-1-1 — actor: contestable.** The rule says “the Act” although the relieved classes are the charity corporation and qualifying individual. The two prior bilingual readings both flagged this field; their quoted basis is “subsection (1) does not apply to a taxation year of a taxpayer if”. I retain contestable because rule-shape does not give a fully explicit actor convention for exemptions, while its “the Act” instruction is expressly for definitions.
11. **ITA-161-1 — statement: contestable.** Statement omits the enacted determination parenthetical “(determined in accordance with subsection 191.5(9))” / “(déterminé conformément au paragraphe 191.5(9))”. This is outside this block’s closure. The two prior bilingual readings flagged the omission; the finding is retained as a gap in the statement, not a claim about the unencoded provision’s operation.

All remaining fields across the 23 rules were read against the English and French subsection text and found to carry the operative actor, statement, conditions, amounts/formula, overrides, or definition links represented by those fields. No other definite defect or disjoint bilingual divergence was identified. Shared-meaning observations retained: ITA-164-1 definition paragraph lettering differs by language; ITA-231.2(1) English alone says “for greater certainty” while both versions include tax treaties. No claim of identical wording is made for these provisions.

## Error-pattern coverage

The full `docs/error-patterns.md` checklist through pattern 89 was applied. Structural/reference-index patterns 1–12, the nested-label lookup pattern, and historical repeal/schedule indexing patterns (85 and the repeal notice flag) have no corresponding source-index or schedule rule in this 23-rule block. Pattern 88 concerns election-dependent dividend recharacterization, which has no dividend rule in this block. Pattern 89 was checked against the s. 152(3.1) normal-reassessment-period definition; its 3/4-year branches and triggering dates are retained. Rules-layer patterns were checked against each provision, definition, branch, formula and edge. Findings correspond to patterns 13, 22, 32, 39 and 52; pattern 31's entity-scope check exposed the s. 150(1.1) condition defect. No additional instance of the remaining listed patterns was found in this slice. Corporate-tax relevance: penalty administration and tax-return/refund rules are reviewed; no CBCA or provincial Securities Act intersection is encoded in this block.

## Disagreements with prior runs

- `ITA-164-1` kind and override: Claude `contestable`, Gemini `wrong`; both resolved to `wrong` on the distinct “may/shall” norms and the hypothetical, non-priority reading of s. 152(4).
- `ITA-166.1-7` override: Claude `contestable`, Gemini `wrong`; resolved to `wrong` because the quoted gate controls granting under s. 166.1(5), not applying under (1).
- `ITA-166.1-7` kind: Claude `contestable`, Gemini `ok`; resolved to `ok` as `applicationGate` under error-pattern 13 and the mirrored EN/FR gate text.
- `ITA-163-1-1` formula: Claude `ok`, Gemini `contestable`; resolved to `wrong` under the quoted general nil floor in s. 257.
- `ITA-169-1` conditions and `ITA-220-3-1` overrides: Gemini `wrong`, Claude `ok`; both `wrong`, for the branch and ranged-target reasons above.
- Independent fresh read added ITA-150-1-1 conditions and ITA-164-1 conditions; neither prior bilingual report identified these encoded-condition defects.
- The first 2026-12-10 run did not manually read the French full text; this run covered all 23 rules in both languages.

## Not checked

- Case law.
- Guidance divergence, including CRA IC07-1R1.
- Provisions outside the closure, including ITA ss. 150(1.2), 152(4.01)–(6.1), 166.1(5), 191.5(9), 257, and the Income Tax Regulations.
- Versions after the block’s pinned point-in-time date. The XML metadata’s newer `current-date` was recorded, but later legislative changes were not reviewed.

## Limitations

No amendment to the rules was made. A full `lake build CaLaw` was not launched because another worktree was already using the shared LeanLawBar build slot; the targeted boundary Lean check passed. Existing registry status says the committed boundary suite passes and combination properties are proved. This verification PR records defects only and does not amend rules.
