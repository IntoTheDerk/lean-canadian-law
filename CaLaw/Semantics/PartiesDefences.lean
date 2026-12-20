import CaLaw.Rules.PartiesDefences

namespace CaLaw.Semantics.PartiesDefences

open CaLaw.Rules CaLaw.Rules.PartiesDefences

/-- The three findings are about the same counselling and resulting offence. -/
def reference (caseFacts : CcPdCase) : Prop :=
  caseFacts.facts.contains .counselsAnotherToBeParty = true ∧
  caseFacts.facts.contains .otherCommitsOffenceInConsequenceOfCounselling = true ∧
  caseFacts.facts.contains .knewOrOughtToHaveKnownOffenceLikely = true

theorem correct (caseFacts : CcPdCase) :
    reference caseFacts ↔ evalRuleCcPdCond rule_CC_22_2 caseFacts = true := by
  simp [reference, evalRuleCcPdCond, rule_CC_22_2, evalCcPdCond,
    ccPdFactHolds, Bool.and_eq_true, and_assoc]

open CcPdFact in
example : evalRuleCcPdCond rule_CC_22_2 ⟨[
    counselsAnotherToBeParty, otherCommitsOffenceInConsequenceOfCounselling,
    knewOrOughtToHaveKnownOffenceLikely]⟩ = true := by decide

open CcPdFact in
example : evalRuleCcPdCond rule_CC_22_2 ⟨[
    otherCommitsOffenceInConsequenceOfCounselling,
    knewOrOughtToHaveKnownOffenceLikely]⟩ = false := by decide

open CcPdFact in
example : evalRuleCcPdCond rule_CC_22_2 ⟨[
    counselsAnotherToBeParty,
    knewOrOughtToHaveKnownOffenceLikely]⟩ = false := by decide

open CcPdFact in
example : evalRuleCcPdCond rule_CC_22_2 ⟨[
    counselsAnotherToBeParty,
    otherCommitsOffenceInConsequenceOfCounselling]⟩ = false := by decide

end CaLaw.Semantics.PartiesDefences
