import CaLaw.Rules.EiBenefitRepayment
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.EiBenefitRepaymentProperties: the s. 145(1) benefit
repayment, proved over the full input range

Combination properties for the ei-benefit-repayment slice
(Employment Insurance Act, Part VII), stated on the slice's own
evaluation function `repayment` (benefits counted, income, maximum
yearly insurable earnings) and proved for every input, using the
property layer in CaLaw.Rules.Properties.

The claims the encoding makes:

1. The repayment never exceeds 30% of the benefits counted, nor 30%
   of the income above 1.25 times the maximum yearly insurable
   earnings (repayment_le_benefits, repayment_le_excess).
2. On nonnegative benefits it is never negative (repayment_nonneg).
3. At or below the threshold it is nil: s. 145(1) does not apply
   there, and the formula agrees (repayment_nil_at_or_below).
4. It never falls as income rises, nor as the benefits counted rise
   (repayment_mono_income, repayment_mono_benefits).

Limits recorded: the s. 145(2) exception (regular benefits for less
than one week in the ten years before the year) is an exception edge
and a condition, not part of the formula; the inputs (income under
s. 144 and the Income Tax Act, the benefits counted, and the maximum
yearly insurable earnings under s. 4) are variables, and no property
is claimed about how they are computed.
-/

namespace CaLaw.Rules

open CaLaw.Rules.EiBenefitRepayment

/-- The 30% rate and the 1.25 multiple are nonnegative genuine amounts. -/
private theorem eibr_rate_nonneg : ale (Amount.ofInt 0) ⟨30, 100⟩ := by
  unfold ale Amount.ofInt; decide

private theorem eibr_pos_rate : Pos ⟨30, 100⟩ := by unfold Pos; decide
private theorem eibr_pos_mult : Pos ⟨125, 100⟩ := by unfold Pos; decide

/-! ## The encoded formula, as amount algebra -/

theorem repayment_eq (b i m : Amount) :
    repayment b i m
      = amountMul ⟨30, 100⟩
          (amountMin b (amountExcess i (amountMul ⟨125, 100⟩ m))) := by rfl

/-! ## Caps -/

theorem repayment_le_benefits (b i m : Amount) :
    ale (repayment b i m) (amountMul ⟨30, 100⟩ b) := by
  rw [repayment_eq]
  exact mul_mono_right eibr_rate_nonneg min_le_left

theorem repayment_le_excess (b i m : Amount) :
    ale (repayment b i m)
      (amountMul ⟨30, 100⟩ (amountExcess i (amountMul ⟨125, 100⟩ m))) := by
  rw [repayment_eq]
  exact mul_mono_right eibr_rate_nonneg min_le_right

/-! ## Never negative, and nil at or below the threshold -/

theorem repayment_nonneg {b : Amount} (i m : Amount)
    (hb : ale (Amount.ofInt 0) b) :
    ale (Amount.ofInt 0) (repayment b i m) := by
  rw [repayment_eq]
  exact mul_nonneg eibr_rate_nonneg (min_nonneg hb excess_nonneg)

theorem repayment_nil_at_or_below {b i m : Amount} (pi : Pos i) (pm : Pos m)
    (h : ale i (amountMul ⟨125, 100⟩ m)) :
    ale (repayment b i m) (Amount.ofInt 0) := by
  have pthr : Pos (amountMul ⟨125, 100⟩ m) := pos_mul eibr_pos_mult pm
  have pex : Pos (amountExcess i (amountMul ⟨125, 100⟩ m)) := pos_excess pi pthr
  have hz : ale (amountExcess i (amountMul ⟨125, 100⟩ m)) (Amount.ofInt 0) :=
    (ale_of_amountEq (excess_eq_zero h)).1
  have h2 : ale (amountMul ⟨30, 100⟩ (amountExcess i (amountMul ⟨125, 100⟩ m)))
      (amountMul ⟨30, 100⟩ (Amount.ofInt 0)) :=
    mul_mono_right eibr_rate_nonneg hz
  have h3 : ale (amountMul ⟨30, 100⟩ (Amount.ofInt 0)) (Amount.ofInt 0) := by
    unfold ale amountMul Amount.ofInt; decide
  exact ale_trans (pos_mul eibr_pos_rate pex) (repayment_le_excess b i m)
    (ale_trans (pos_mul eibr_pos_rate (show Pos (Amount.ofInt 0) from Nat.one_pos)) h2 h3)

/-! ## Monotone in income and in the benefits counted -/

theorem repayment_mono_income {b i1 i2 m : Amount} (pi1 : Pos i1) (pi2 : Pos i2)
    (pm : Pos m) (h : ale i1 i2) :
    ale (repayment b i1 m) (repayment b i2 m) := by
  rw [repayment_eq, repayment_eq]
  have pthr : Pos (amountMul ⟨125, 100⟩ m) := pos_mul eibr_pos_mult pm
  exact mul_mono_right eibr_rate_nonneg
    (min_mono_right (pos_excess pi1 pthr) (excess_mono_left pi2 pthr h))

theorem repayment_mono_benefits {b1 b2 i m : Amount} (pb1 : Pos b1)
    (h : ale b1 b2) :
    ale (repayment b1 i m) (repayment b2 i m) := by
  rw [repayment_eq, repayment_eq]
  exact mul_mono_right eibr_rate_nonneg (min_mono_left pb1 h)

end CaLaw.Rules
