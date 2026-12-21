# cc-appeals-indictable-powers: Layer 5 adversarial bilingual pass

Agent role: Layer 5 adversarial bilingual EN/FR verifier and third-family adjudicator of prior quoted disagreements. Model family/version: OpenAI Codex (GPT-6 Luna). Review date: 16 Dec 2026. Source: Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, point-in-time 2026-07-18/current to 2026-07-21; `eng/acts/C-46.xml` SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; `fra/lois/C-46.xml` SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.

## Scope and mechanical pre-pass

Reviewed all 48 current encoded rules in Criminal Code ss. 686-689 and all nine rule fields, including quote (432 field positions), with adversarial attention to every entry in `docs/error-patterns.md`. The file pair matches the pinned source revision and digests.

- Golden corpus: PASS (`python3 tools/check_golden.py`).
- Counts: PASS (`python3 tools/check_counts.py`).
- Accounting: 48 rules, one trigger flag. The s. 686(5.2) “deemed” phrase is covered by `CC-686-5.2-DEEM`; the registry already records this trigger as adjudicated, not a defect.
- Comparator accounting: not applicable (zero typed formulas), zero flags.
- Boundary suite: not applicable (zero typed formulas), zero theorems.
- Full `lake build CaLaw`: PASS (187 jobs) on the current upstream main revision, including `CaLaw.Rules.CcAppealsIndictablePowers`; run through the LeanLawBar lake shim.

## Findings

Three statement fields are wrong because each appends explanatory reviewer commentary to the operative statement (error pattern 95). The conditions already identify the bilingual differences. I accept the English-specific narrower reading as a defensible common meaning: the French wording is broader and does not exclude the English subset. The statements should carry the operative rule only, with the language qualification recorded in conditions:

1. **CC-686-4-b-ii.statement.** English says “but for the error in law.” French says “l’infraction dont, à son avis, l’accusé aurait dû être déclaré coupable,” with no equivalent error-in-law qualification. The condition already labels this an English-only limit. The English condition is the narrower common reading; the problem is the appended explanatory note, not the statutory rule itself.
2. **CC-686-5.01-b.statement.** English specifies the Court of Appeal of Nunavut directing that the new trial be before the original judge. French says “sauf ordonnance contraire de la cour d’appel.” The condition records the wording difference. The broader French exception encompasses the English-specific direction; the common narrow reading is defensible, while the appended explanation is not operative text.
3. **CC-686-5.01-d.statement.** Same issue: English specifies the direction to return the trial to the original judge; French says “sauf ordonnance contraire de la Cour d’appel.” The condition discloses the difference. The broader French exception encompasses the English-specific direction; the common narrow reading is defensible, while the appended explanation is not operative text.

The round 2 and round 3 readers both accepted the English-specific limits as the narrower common meaning and required the language difference to be recorded in the condition. This pass agrees with that substantive reading under the Daoust shared-meaning method. The distinct finding is that the three statements redundantly include reviewer commentary after the operative rule, even though the conditions already carry the language note. Round 4-7 address later s. 688 revisions and do not revisit these statements. The quoted adjudication is in the JSON.

One **contestable** point remains: the French s. 686(5.01) chapeau adds “S’agissant de procédures criminelles au Nunavut,” with no English counterpart. The prior round 3 says this necessarily coincides with the English Court of Appeal of Nunavut trigger in practice. The French text states this scope expressly; the two prior readings say it is coextensive in practice, but their quoted materials do not establish that jurisdictional premise. This question affects all four (5.01) rules and is recorded for adjudication rather than silently resolved. An isolated fresh reader also suggested that s. 686(5)(a)-(d) wrongly says “under Part XXI”; that reading conflates the source’s “proceedings under Part XIX” with “new trial under this Part.” Since s. 686 sits in Part XXI, the encoded Part XXI reference is correct.

No new missing override edge, definition link, amount or formula defect was found. The block has no formulas; amount/formula error patterns are inapplicable. I checked the applicable structural, norm-kind, chapeau, conditions, override-direction and bilingual patterns, including patterns 13-15, 17-19, 23-32, 41-55, 63-76, 79-81 and 93-100, as well as the unnumbered entries. No CBCA or provincial Securities Act intersection arises in this Criminal Code block; the corporate tax, securities and insolvency steering priorities are outside its subject.

## Bilingual review

- Sections 686(1)-686(3), 686(5), and 686(6)-686(8): operative limbs reviewed as materially corresponding across English and French.
- Section 686(4)(b)(ii): divergence on “but for the error in law”; the English limit remains expressly English-only in the condition.
- Section 686(5.01): French-only Nunavut proceedings chapeau, plus broader wording “sauf ordonnance contraire” in paragraphs (b) and (d); no assumption that those differences disappear in practice.
- Sections 687-689: operative conditions checked against both texts; no material EN/FR mismatch identified in the encoded sentence-appeal powers, presence/appearance provisions, written argument rules, or suspended compensation/restitution/forfeiture orders.

## Not checked

- Case law.
- Guidance divergence.
- Provisions outside the closure.
- Versions after the pinned consolidation.

A fresh isolated reader also reviewed the current draft. Its proposed s. 686(5)(a)-(d) Part XXI mismatch was rejected because “under this Part” in s. 686 is Part XXI; the reader’s bilingual observations on s. 686(4)(b)(ii) and s. 686(5.01) are recorded and adjudicated in the JSON. Current upstream main adds definition links and round 4-7 verification records, also reviewed after rebasing. The full machine-readable findings, field reasons, escalation and source metadata are in [openai-codex-gpt-6-luna-2026-12-16.json](openai-codex-gpt-6-luna-2026-12-16.json).
