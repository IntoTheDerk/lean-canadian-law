# OAS rebind: Old Age Security s. 7(3) floor

Project revision: 6d5088d (current main when this run started;
PR #1070 merge is 8359468, main has moved since).
Binding: `calaw-oas-7-3-floor`, now route B.
Source: Old Age Security Act s. 7, EN and FR, pinned snapshot
855cdfc. Spans and hashes: semantic/interpretations/oas-7.json.
Pilot report: semantic/reports/oas-pension.md.

## Verdict: VERIFIED at the declared scope

The pilot left this binding unbound because the target module
did not exist at ac31ac8. The oas-pension-eligibility-amount
block has since been encoded (48 rules, status done in
docs/rules-blocks.json), so the binding now has a real target.

- What was bound: the s. 7(3) no-decrease floor interpretation,
  `CaLaw.Semantics.oasFloorReference` (max(indexed, previous),
  written from the EN and FR text), to the code that applies the
  encoded s. 7(3) rule: `fullPensionRatchet` in
  CaLaw/Rules/OasPensionEligibilityAmount.lean, which evaluates
  `rule_OASP_7_3`'s formula
  `Expr.greater (Expr.var "indexedFullPension") (Expr.var "prevFullPension")`
  under an environment binding both variables.
- Route: B, the proof-carrying adapter route, with the same
  Amount adapter as the Canada Workers Benefit binding
  (`calaw-amount-expr-adapter`, CaLaw/Semantics/Amounts.lean).
- Proof: `CaLaw.Semantics.fullPensionRatchet_eq_reference`,
  CaLaw/Semantics/Benefits.lean:52, proves
  `fullPensionRatchet indexed previous = oasFloorReference indexed previous`
  for all Amount inputs, by definitional unfolding of the encoded
  rule and the evaluator. Both variables the formula reads are
  bound in the evaluator's environment, so the
  missing-variable-is-zero branch of `lookupAmount` is never used.
- Axiom check: `#print axioms` reports
  `fullPensionRatchet_eq_reference` depends on axioms
  [Quot.sound] only. No sorryAx. Quot.sound is inside the
  permitted set for the proof routes (propext, Classical.choice,
  Quot.sound).
- Checker elaboration: the checker module the Semantica route B
  verifier constructs for this binding (import
  CaLaw.Semantics.Benefits; the expected statement
  `∀ (indexed previous : CaLaw.Rules.Amount), (fullPensionRatchet indexed previous = oasFloorReference indexed previous)`
  assigned to the proof theorem; the axiom print) was elaborated
  with `lake env lean` in this workspace and passed, exit code 0.
  Proof identity under the semantica-leanproof/1 formula:
  56c32b8a0f057c43bc886d6a03080a3ac85d6abe6574d42ca2485c3611f433e8.
- Build: `lake build CaLawSemantics` passes, 12 of 12 jobs,
  including CaLaw.Rules and
  CaLaw.Rules.OasPensionEligibilityAmount rebuilt on this
  revision.
- One limit on the evidence: the Semantica runner's own first
  step is a full `lake build` of the default target, and a full
  CaLaw build cannot complete in this machine (four large modules
  each need about 5,500 MB compiled alone). That step was not
  run. The parts of the route B check that decide the verdict,
  the expected-statement elaboration and the axiom gate, were run
  exactly as the verifier constructs them. No certificate
  envelope was exported in this run, for the same reason.

## The s. 7(2) / s. 7(3) relationship

Settled at the Lean level for the encoded formulas, by
`CaLaw.Semantics.ratchet_after_indexation_eq_reference`
(CaLaw/Semantics/Benefits.lean:71; axioms [Quot.sound]): applying
the encoded s. 7(3) ratchet to the output of the encoded s. 7(2)
indexation gives the reference floor applied to that indexed
amount, for all inputs. The pilot could only record the
"Notwithstanding subsection (2)" override as a statement in the
text; the composition of the two encoded rules is now proved to
be the floor the interpretation declares.

## What remains uncovered

- The indexed amount itself. s. 7(2) computes it from the
  Consumer Price Index ratio, in the manner prescribed by
  regulation. The CPI values and the prescribed manner are
  external inputs to this binding; the encoded s. 7(2) rule takes
  a precomputed `cpiRatio`, and this binding treats the indexed
  amount as an input, exactly as the pilot did.
- s. 7(4): after a CPI decrease, no adjustment is made and the
  pre-drop quarter becomes the baseline when indexation resumes.
  It is encoded as its own rule (`rule_OASP_7_4`) and is not
  composed with s. 7(2) or s. 7(3) in this binding.
- s. 7(5), the age-75 increase, is outside this binding.
- Amounts with denominator 0 carry no rational reading under the
  adapter (the restriction recorded in
  CaLaw/Semantics/Amounts.lean). The theorem is an equality of
  Amount values and holds for all inputs; the floor reading of
  those values as money is certified for well-formed amounts
  (denominator above 0), which is what the encoded rules and any
  real pension amount use.
