import CaLaw.Rules.CppSurvivorDeathAmounts
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.CppSurvivorDeathAmountsProperties: the survivor and death
benefit amounts, proved over the full input range

Combination properties for the cpp-survivor-death-amounts slice
(Canada Pension Plan, ss. 46(5), 57, 58 and 70.1(9)), stated on the
slice's own evaluation functions and proved for every input, using the
property layer in CaLaw.Rules.Properties.

The claims the encoding makes:

1. The s. 57(1)(a) death benefit never exceeds six times the
   contributor's pension, nor ten per cent of the Year's Maximum
   Pensionable Earnings (before2019_le_six_times,
   before2019_le_ten_percent); with s. 57(1.1) it never exceeds $2,500,
   nor the s. 57(1)(a) amount (capped_le_2500, capped_le_amount).
2. The s. 58(1)(b) survivor's pension at 65 is never negative on
   nonnegative portions and never falls as a portion rises
   (survivor65_nonneg, survivor65_mono_base); the s. 58(1)(a.1)
   pension is never below the flat rate benefit on nonnegative
   portions (survivorUnder65_ge_flat); the s. 58(1)(a) pension, after
   the age reductions, is never negative (survivorPre2019_nonneg).
3. The s. 58(2)(b) pension never exceeds the flat rate benefit plus
   37.5% of the contributor's portion (combinedPre1998_le).
4. The combined-benefit amounts of s. 58(6), (6.2), (8) and (8.1) are
   never negative (they are encoded as the excess of the aggregate
   over the other pension).
5. The s. 70.1(9) amount is never below the indexed earlier amount nor
   the amount otherwise computed, and never falls as the earlier amount
   rises (reinstated_ge_prior, reinstated_ge_computed,
   reinstated_mono_prior).

Limits recorded: the s. 58(1)(a) reduced basic amount is floored at
zero (the two age reductions can together pass 120 months); beyond
never being negative (survivorPre2019_nonneg), no property is claimed
for it beyond the sampled theorems. The C - D and A - B terms of
s. 58(2)(a) and (c) are bare differences that stay nonnegative
because D is at most 40% of C; not proved here. The s. 58(6.1)
amount is a bare difference whose sign rests on the rule's own
condition (the two pensions together fall short of the stand-alone
disability pension). The s. 57(2), (3.1) to (3.5) and s. 58(1.1)(b)
amounts are plain products; no property is claimed for them beyond
the sampled theorems in the slice.
-/

namespace CaLaw.Rules

open CaLaw.Rules.CppSurvivorDeathAmounts

/-! ## Two small facts about the maximum -/

theorem cppsda_le_max_left {a b : Amount} : ale a (amountMax a b) := by
  by_cases h1 : amountLe a b = true
  · rw [max_eq_right_of_le h1]
    exact (le_iff a b).mp h1
  · rw [max_eq_left_of_not_le h1]
    exact ale_refl a

theorem cppsda_le_max_right {a b : Amount} : ale b (amountMax a b) := by
  by_cases h1 : amountLe a b = true
  · rw [max_eq_right_of_le h1]
    exact ale_refl b
  · rw [max_eq_left_of_not_le h1]
    have h1' : ¬ ale a b := fun hh => h1 ((le_iff a b).mpr hh)
    exact Int.le_of_lt (lt_of_not_ale h1')

theorem cppsda_add_nonneg {a b : Amount} (ha : ale (Amount.ofInt 0) a)
    (hb : ale (Amount.ofInt 0) b) (hpa : Pos a) (hpb : Pos b) :
    ale (Amount.ofInt 0) (amountAdd a b) := by
  have ha' : 0 ≤ a.num := ale_zero_iff.mp ha
  have hb' : 0 ≤ b.num := ale_zero_iff.mp hb
  apply ale_zero_iff.mpr
  show 0 ≤ a.num * (b.den : Int) + b.num * (a.den : Int)
  have := Int.mul_nonneg ha' (Int.natCast_nonneg b.den)
  have := Int.mul_nonneg hb' (Int.natCast_nonneg a.den)
  omega

theorem cppsda_le_add_of_nonneg {a x : Amount} (hx : 0 ≤ x.num) :
    ale a (amountAdd a x) := by
  unfold amountAdd ale
  have h1 : a.num * ((a.den * x.den : Nat) : Int)
          = a.num * (x.den : Int) * (a.den : Int) := by
    push_cast; ac_rfl
  have h2 : (a.num * (x.den : Int) + x.num * (a.den : Int)) * (a.den : Int)
          = a.num * (x.den : Int) * (a.den : Int) + x.num * ((a.den : Int) * (a.den : Int)) := by
    rw [Int.add_mul]; congr 1; ac_rfl
  rw [h1, h2]
  have hnn : 0 ≤ x.num * ((a.den : Int) * (a.den : Int)) :=
    Int.mul_nonneg hx (Int.mul_nonneg (Int.natCast_nonneg a.den) (Int.natCast_nonneg a.den))
  omega

/-! ## The encoded formulas, as amount algebra -/

theorem before2019_eq (p y : Amount) :
    deathBenefitBefore2019 p y
      = amountMin (amountMul ⟨6, 1⟩ p) (amountMul ⟨10, 100⟩ y) := by rfl

theorem capped_eq (b : Amount) :
    deathBenefitCapped b = amountMin b ⟨2500, 1⟩ := by rfl

theorem survivor65_eq (b f s : Amount) :
    survivor65 b f s = amountMul ⟨60, 100⟩ (amountAdd (amountAdd b f) s) := by rfl

theorem survivorUnder65_eq (fl b f s : Amount) :
    survivorUnder65 fl b f s
      = amountAdd fl (amountMul ⟨375, 1000⟩ (amountAdd (amountAdd b f) s)) := by rfl

theorem combinedPre1998_eq (fl base own avg : Amount) :
    combinedPre1998 fl base own avg
      = amountAdd fl (amountMin (amountMul ⟨375, 1000⟩ base)
          (amountExcess (amountMul ⟨25, 100⟩ (amountMul ⟨1, 12⟩ avg)) own)) := by rfl

theorem reinstated_eq (c p : Amount) :
    reinstatedAmount c p = amountMax c p := by rfl

/-! ## s. 57: the death benefit -/

theorem before2019_le_six_times (p y : Amount) :
    ale (deathBenefitBefore2019 p y) (amountMul ⟨6, 1⟩ p) := by
  rw [before2019_eq]; exact min_le_left

theorem before2019_le_ten_percent (p y : Amount) :
    ale (deathBenefitBefore2019 p y) (amountMul ⟨10, 100⟩ y) := by
  rw [before2019_eq]; exact min_le_right

theorem capped_le_2500 (b : Amount) :
    ale (deathBenefitCapped b) ⟨2500, 1⟩ := by
  rw [capped_eq]; exact min_le_right

theorem capped_le_amount (b : Amount) :
    ale (deathBenefitCapped b) b := by
  rw [capped_eq]; exact min_le_left

/-! ## s. 58(1): the survivor's pension with no retirement pension -/

theorem survivor65_nonneg {b f s : Amount}
    (hb : ale (Amount.ofInt 0) b) (hf : ale (Amount.ofInt 0) f)
    (hs : ale (Amount.ofInt 0) s) (pb : Pos b) (pf : Pos f) (ps : Pos s) :
    ale (Amount.ofInt 0) (survivor65 b f s) := by
  rw [survivor65_eq]
  exact mul_nonneg (by unfold ale Amount.ofInt; decide)
    (cppsda_add_nonneg (cppsda_add_nonneg hb hf pb pf) hs (pos_add pb pf) ps)

theorem survivor65_mono_base {b1 b2 f s : Amount} (h : ale b1 b2) :
    ale (survivor65 b1 f s) (survivor65 b2 f s) := by
  rw [survivor65_eq, survivor65_eq]
  exact mul_mono_right (by unfold ale Amount.ofInt; decide)
    (add_mono_left (add_mono_left h))

theorem survivorUnder65_ge_flat {fl b f s : Amount}
    (hb : ale (Amount.ofInt 0) b) (hf : ale (Amount.ofInt 0) f)
    (hs : ale (Amount.ofInt 0) s) (pb : Pos b) (pf : Pos f) (ps : Pos s) :
    ale fl (survivorUnder65 fl b f s) := by
  rw [survivorUnder65_eq]
  have hx : ale (Amount.ofInt 0)
      (amountMul ⟨375, 1000⟩ (amountAdd (amountAdd b f) s)) :=
    mul_nonneg (by unfold ale Amount.ofInt; decide)
      (cppsda_add_nonneg (cppsda_add_nonneg hb hf pb pf) hs (pos_add pb pf) ps)
  exact cppsda_le_add_of_nonneg (ale_zero_iff.mp hx)

theorem survivorPre2019_nonneg (env : List (String × Amount)) :
    ale (Amount.ofInt 0) (ev rule_CPP_58_1_A env) := by
  unfold ev
  exact excess_nonneg

/-! ## s. 58(2)(b): the combined pension before 1998 -/

theorem combinedPre1998_le (fl base own avg : Amount) :
    ale (combinedPre1998 fl base own avg)
      (amountAdd fl (amountMul ⟨375, 1000⟩ base)) := by
  rw [combinedPre1998_eq]
  exact add_mono_right min_le_left

/-! ## s. 58(6), (6.2), (8) and (8.1): never negative -/

theorem disabilityWithSurvivor_nonneg (env : List (String × Amount)) :
    ale (Amount.ofInt 0) (disabilityWithSurvivor env) := by
  unfold disabilityWithSurvivor ev
  exact excess_nonneg

theorem disabilityOtherCase_nonneg (env : List (String × Amount)) :
    ale (Amount.ofInt 0) (disabilityOtherCase env) := by
  unfold disabilityOtherCase ev
  exact excess_nonneg

theorem survivorWithProvincial_nonneg (env : List (String × Amount)) :
    ale (Amount.ofInt 0) (survivorWithProvincial env) := by
  unfold survivorWithProvincial ev
  exact excess_nonneg

theorem survivorWithProvincialOther_nonneg (env : List (String × Amount)) :
    ale (Amount.ofInt 0) (survivorWithProvincialOther env) := by
  unfold survivorWithProvincialOther ev
  exact excess_nonneg

/-! ## s. 70.1(9): the floor on a reinstated pension -/

theorem reinstated_ge_prior (c p : Amount) :
    ale p (reinstatedAmount c p) := by
  rw [reinstated_eq]; exact cppsda_le_max_right

theorem reinstated_ge_computed (c p : Amount) :
    ale c (reinstatedAmount c p) := by
  rw [reinstated_eq]; exact cppsda_le_max_left

theorem reinstated_mono_prior {c p1 p2 : Amount} (hp2 : Pos p2)
    (h : ale p1 p2) :
    ale (reinstatedAmount c p1) (reinstatedAmount c p2) := by
  rw [reinstated_eq, reinstated_eq]; exact max_mono_right hp2 h

end CaLaw.Rules
