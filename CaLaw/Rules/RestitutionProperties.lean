import CaLaw.Rules.Restitution
import CaLaw.Rules.Properties

namespace CaLaw.Rules.Restitution

/-- The calculation in s. 738(1)(a) is a raw upper bound on the
    discretionary payment. Ascertainability, valuation dates and whether
    a court makes an order remain in the rule's statutory conditions. -/
def propertyCeiling (replacementValue returnedPartValue : Amount) : Amount :=
  evalExpr [("replacementValueAtOrder", replacementValue),
    ("returnedPartValueAtReturn", returnedPartValue)]
    (rule_CC_738_1_A.formula.getD (.lit (Amount.ofInt 0)))

theorem ceiling_monotone_in_replacement {low high returned : Amount} (h : ale low high) :
    ale (propertyCeiling low returned) (propertyCeiling high returned) :=
  sub_mono_left h

theorem ceiling_antitone_in_return {replacement low high : Amount} (h : ale low high) :
    ale (propertyCeiling replacement high) (propertyCeiling replacement low) :=
  sub_anti_right h

theorem ceiling_nonnegative_when_return_at_most_replacement {replacement returned : Amount}
    (h : ale returned replacement) :
    ale (Amount.ofInt 0) (propertyCeiling replacement returned) :=
  sub_nonneg_of_le h

theorem ceiling_adjacent_to_equal_valuation :
    amountEq (propertyCeiling ⟨900, 1⟩ ⟨89999, 100⟩) ⟨1, 100⟩ = true ∧
    amountEq (propertyCeiling ⟨900, 1⟩ ⟨900, 1⟩) ⟨0, 1⟩ = true ∧
    amountEq (propertyCeiling ⟨900, 1⟩ ⟨90001, 100⟩) ⟨-1, 100⟩ = true := by
  decide

end CaLaw.Rules.Restitution
