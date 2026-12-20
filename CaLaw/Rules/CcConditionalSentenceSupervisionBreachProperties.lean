import CaLaw.Rules.CcConditionalSentenceSupervisionBreach
import CaLaw.Rules.Properties

/-!
These properties concern the additional deemed time under subsection 742.6(15).
Both arguments are eligible durations established by the statute. The formula
does not determine which periods qualify or how calendar time is measured.
-/
namespace CaLaw.Rules.CcConditionalSentenceSupervisionBreach

open CaLaw.Rules

theorem additionalCredit_nonnegative {suspended runningDetention : Amount}
    (hs : ale (Amount.ofInt 0) suspended)
    (hd : ale (Amount.ofInt 0) runningDetention) :
    ale (Amount.ofInt 0) (additionalCredit suspended runningDetention) := by
  apply ale_zero_iff.mpr
  change 0 ≤ suspended.num * ((2 * runningDetention.den : Nat) : Int) +
    (1 * runningDetention.num) * (suspended.den : Int)
  exact Int.add_nonneg
    (Int.mul_nonneg (ale_zero_iff.mp hs) (Int.ofNat_zero_le _))
    (Int.mul_nonneg
      (Int.mul_nonneg (by decide) (ale_zero_iff.mp hd))
      (Int.ofNat_zero_le _))

theorem additionalCredit_monotone_suspension {a b runningDetention : Amount}
    (h : ale a b) :
    ale (additionalCredit a runningDetention) (additionalCredit b runningDetention) :=
  add_mono_left h

theorem additionalCredit_monotone_runningDetention {suspended a b : Amount}
    (h : ale a b) :
    ale (additionalCredit suspended a) (additionalCredit suspended b) :=
  add_mono_right (mul_mono_right (r := ⟨1, 2⟩) (ale_zero_iff.mpr (by decide)) h)

theorem additionalCredit_without_runningDetention (suspended : Amount) :
    amountEq (additionalCredit suspended (Amount.ofInt 0)) suspended = true := by
  rw [amountEq_iff]
  change (amountAdd suspended (amountMul ⟨1, 2⟩ (Amount.ofInt 0))).num *
      (suspended.den : Int) =
    suspended.num *
      ((amountAdd suspended (amountMul ⟨1, 2⟩ (Amount.ofInt 0))).den : Int)
  simp [amountAdd, amountMul, Amount.ofInt] <;> ac_rfl

end CaLaw.Rules.CcConditionalSentenceSupervisionBreach
