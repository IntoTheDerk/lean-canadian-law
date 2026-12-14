import CaLaw.Rules.EiSelfEmployedBenefits
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.EiSelfEmployedBenefitsProperties: self-employed benefit
properties proved over the full input range

Full-range constructive Lean 4 kernel proofs over the typed formulas
in `CaLaw.Rules.EiSelfEmployedBenefits` (Employment Insurance Act,
E-5.6, block `ei-self-employed-benefits`: Part VII.1, ss. 152.01 to
152.34), using `CaLaw.Rules.Properties`.

Properties proved here:

1. **Weekly benefit rates (`EIA-152.16-1`, `EIA-152.16-1E`):**
   the 55% standard rate and the 33% extended parental rate are
   non-negative on a non-negative weekly earnings amount and
   monotone in it.
2. **Family supplement caps (`EIA-152.17-4`, `EIA-152.17-5`):**
   the 25% maximum increase and the 55%-of-MYIE/52 maximum weekly
   rate are non-negative and monotone in their inputs.
3. **Earnings deduction (`EIA-152.18-2`):** non-negative whenever
   the week's earnings and the weekly earnings amount are
   non-negative (the 50% band term is a product of non-negative
   amounts and the over-threshold term is an excess, which is
   floored at zero).
4. **Excluded-day deductions (`EIA-152.19-1`, `EIA-152.19-2`):**
   non-negative for non-negative day counts and weekly rates, and
   monotone in the weekly rate.
5. **Premium base (`EIA-152.21-2`):** never more than the
   self-employed earnings and never more than the
   MYIE-minus-insurable-earnings amount (the two `lesser`
   branches), and monotone in the self-employed earnings.
6. **Premium payments (`EIA-152.25-2`, `EIA-152.25-3A`,
   `EIA-152.25-3B`):** the farmer two-thirds payment and the
   quarterly one-quarter payment are non-negative and monotone in
   the premium; the second-method September/December amount is
   non-negative and is zero whenever the preceding year premium
   does not exceed half the second preceding year premium.
7. **Late-filing penalty (`EIA-152.27-1`):** non-negative and
   monotone in the unpaid premium.
8. **Division caps (`EIA-152.05-13S`, `EIA-152.05-13E`,
   `EIA-152.06-8`, `EIA-152.061-9`, `EIA-152.062-7`):** combined
   divided weeks never exceed the combined cap (40, 69, 26, 35,
   15), and a single parental claimant (second claimant at zero
   weeks) never exceeds the per-claimant cap (35 standard, 61
   extended), which proves the sharing bonus requires two
   claimants.
-/

namespace CaLaw.Rules.EiSelfEmployedBenefitsProperties

open CaLaw.Rules
open CaLaw.Rules.EiSelfEmployedBenefits

private theorem ale_zero_lit {n : Int} {d : Nat} (hn : 0 ≤ n) :
    ale (Amount.ofInt 0) (⟨n, d⟩ : Amount) := by
  show (0 : Int) * (d : Int) ≤ n * (1 : Int)
  simpa using hn

private theorem pos_lit {n : Int} {d : Nat} (hd : 0 < d) :
    Pos (⟨n, d⟩ : Amount) := hd

private theorem add_zero_le_right {a c : Amount} (h : ale a c) :
    ale (amountAdd a ⟨0, 1⟩) c := by
  unfold amountAdd ale at *
  simp only [Int.zero_mul, Int.add_zero, Nat.mul_one] at *
  push_cast at *
  simp only [Int.mul_one] at *
  exact h

/-! ## 1. Weekly benefit rates (s. 152.16(1)) -/

private theorem weeklyRate_unfold (w : Amount) :
    weeklyRate w = amountMul (⟨55, 100⟩ : Amount) w := rfl

theorem weeklyRate_nonneg {w : Amount} (hw : ale (Amount.ofInt 0) w) :
    ale (Amount.ofInt 0) (weeklyRate w) := by
  rw [weeklyRate_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) hw

theorem weeklyRate_monotone {w1 w2 : Amount} (h : ale w1 w2) :
    ale (weeklyRate w1) (weeklyRate w2) := by
  rw [weeklyRate_unfold, weeklyRate_unfold]
  exact mul_mono_right (ale_zero_lit (by omega)) h

private theorem weeklyRateExt_unfold (w : Amount) :
    weeklyRateExt w = amountMul (⟨33, 100⟩ : Amount) w := rfl

theorem weeklyRateExt_nonneg {w : Amount} (hw : ale (Amount.ofInt 0) w) :
    ale (Amount.ofInt 0) (weeklyRateExt w) := by
  rw [weeklyRateExt_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) hw

theorem weeklyRateExt_monotone {w1 w2 : Amount} (h : ale w1 w2) :
    ale (weeklyRateExt w1) (weeklyRateExt w2) := by
  rw [weeklyRateExt_unfold, weeklyRateExt_unfold]
  exact mul_mono_right (ale_zero_lit (by omega)) h

theorem weeklyRateExt_le_weeklyRate {w : Amount}
    (hw : ale (Amount.ofInt 0) w) :
    ale (weeklyRateExt w) (weeklyRate w) := by
  have hw0 : 0 ≤ w.num := ale_zero_iff.mp hw
  rw [weeklyRate_unfold, weeklyRateExt_unfold]
  show (amountMul (⟨33, 100⟩ : Amount) w).num
      * ((amountMul (⟨55, 100⟩ : Amount) w).den : Int)
    ≤ (amountMul (⟨55, 100⟩ : Amount) w).num
      * ((amountMul (⟨33, 100⟩ : Amount) w).den : Int)
  show (33 * w.num) * ((100 * w.den : Nat) : Int) ≤
       (55 * w.num) * ((100 * w.den : Nat) : Int)
  have hcd : (0 : Int) ≤ ((100 * w.den : Nat) : Int) := Int.natCast_nonneg _
  have h1 : (33 : Int) * w.num ≤ 55 * w.num :=
    Int.mul_le_mul_of_nonneg_right (by omega) hw0
  exact Int.mul_le_mul_of_nonneg_right h1 hcd

/-! ## 2. Family supplement caps (ss. 152.17(4), 152.17(5)) -/

private theorem maxSupplementIncrease_unfold (w : Amount) :
    maxSupplementIncrease w = amountMul (⟨25, 100⟩ : Amount) w := rfl

theorem maxSupplementIncrease_nonneg {w : Amount}
    (hw : ale (Amount.ofInt 0) w) :
    ale (Amount.ofInt 0) (maxSupplementIncrease w) := by
  rw [maxSupplementIncrease_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) hw

theorem maxSupplementIncrease_monotone {w1 w2 : Amount} (h : ale w1 w2) :
    ale (maxSupplementIncrease w1) (maxSupplementIncrease w2) := by
  rw [maxSupplementIncrease_unfold, maxSupplementIncrease_unfold]
  exact mul_mono_right (ale_zero_lit (by omega)) h

private theorem maxWeeklyRate_unfold (m : Amount) :
    maxWeeklyRate m =
      amountMul (⟨55, 100⟩ : Amount) (amountMul (⟨1, 52⟩ : Amount) m) := rfl

theorem maxWeeklyRate_nonneg {m : Amount} (hm : ale (Amount.ofInt 0) m) :
    ale (Amount.ofInt 0) (maxWeeklyRate m) := by
  rw [maxWeeklyRate_unfold]
  exact mul_nonneg (ale_zero_lit (by omega))
    (mul_nonneg (ale_zero_lit (by omega)) hm)

theorem maxWeeklyRate_monotone {m1 m2 : Amount} (h : ale m1 m2) :
    ale (maxWeeklyRate m1) (maxWeeklyRate m2) := by
  rw [maxWeeklyRate_unfold, maxWeeklyRate_unfold]
  exact mul_mono_right (ale_zero_lit (by omega))
    (mul_mono_right (ale_zero_lit (by omega)) h)

/-! ## 3. Earnings deduction (s. 152.18(2)) -/

private theorem earningsDeduction_unfold (e w : Amount) :
    earningsDeduction e w =
      amountAdd
        (amountMul (⟨50, 100⟩ : Amount)
          (amountMin e (amountMul (⟨90, 100⟩ : Amount) w)))
        (amountExcess e (amountMul (⟨90, 100⟩ : Amount) w)) := rfl

theorem earningsDeduction_nonneg {e w : Amount}
    (he : ale (Amount.ofInt 0) e) (hw : ale (Amount.ofInt 0) w) :
    ale (Amount.ofInt 0) (earningsDeduction e w) := by
  rw [earningsDeduction_unfold, ale_zero_iff]
  have ht : ale (Amount.ofInt 0) (amountMul (⟨90, 100⟩ : Amount) w) :=
    mul_nonneg (ale_zero_lit (by omega)) hw
  have h1 : ale (Amount.ofInt 0)
      (amountMul (⟨50, 100⟩ : Amount)
        (amountMin e (amountMul (⟨90, 100⟩ : Amount) w))) :=
    mul_nonneg (ale_zero_lit (by omega)) (min_nonneg he ht)
  have h2 : ale (Amount.ofInt 0)
      (amountExcess e (amountMul (⟨90, 100⟩ : Amount) w)) :=
    excess_nonneg
  have h1n : 0 ≤ (amountMul (⟨50, 100⟩ : Amount)
      (amountMin e (amountMul (⟨90, 100⟩ : Amount) w))).num :=
    ale_zero_iff.mp h1
  have h2n : 0 ≤ (amountExcess e
      (amountMul (⟨90, 100⟩ : Amount) w)).num :=
    ale_zero_iff.mp h2
  show 0 ≤ (amountAdd _ _).num
  unfold amountAdd
  exact Int.add_nonneg (Int.mul_nonneg h1n (Int.natCast_nonneg _))
    (Int.mul_nonneg h2n (Int.natCast_nonneg _))

/-! ## 4. Excluded-day deductions (s. 152.19) -/

private theorem excludedDayDeduction_unfold (n r : Amount) :
    excludedDayDeduction n r =
      amountMul n (amountMul (⟨1, 5⟩ : Amount) r) := rfl

theorem excludedDayDeduction_nonneg {n r : Amount}
    (hn : ale (Amount.ofInt 0) n) (hr : ale (Amount.ofInt 0) r) :
    ale (Amount.ofInt 0) (excludedDayDeduction n r) := by
  rw [excludedDayDeduction_unfold]
  exact mul_nonneg hn (mul_nonneg (ale_zero_lit (by omega)) hr)

theorem excludedDayDeduction_monotone_rate {n r1 r2 : Amount}
    (hn : ale (Amount.ofInt 0) n) (h : ale r1 r2) :
    ale (excludedDayDeduction n r1) (excludedDayDeduction n r2) := by
  rw [excludedDayDeduction_unfold, excludedDayDeduction_unfold]
  exact mul_mono_right hn (mul_mono_right (ale_zero_lit (by omega)) h)

private theorem disentitledDayDeduction_unfold (n r : Amount) :
    disentitledDayDeduction n r =
      amountMul n (amountMul (⟨1, 5⟩ : Amount) r) := rfl

theorem disentitledDayDeduction_nonneg {n r : Amount}
    (hn : ale (Amount.ofInt 0) n) (hr : ale (Amount.ofInt 0) r) :
    ale (Amount.ofInt 0) (disentitledDayDeduction n r) := by
  rw [disentitledDayDeduction_unfold]
  exact mul_nonneg hn (mul_nonneg (ale_zero_lit (by omega)) hr)

/-! ## 5. Premium base (s. 152.21(2)) -/

private theorem premiumBase_unfold (s m i : Amount) :
    premiumBase s m i = amountMin s (amountSub m i) := rfl

theorem premiumBase_le_earnings (s m i : Amount) :
    ale (premiumBase s m i) s := by
  rw [premiumBase_unfold]
  exact min_le_left

theorem premiumBase_le_cap (s m i : Amount) :
    ale (premiumBase s m i) (amountSub m i) := by
  rw [premiumBase_unfold]
  exact min_le_right

theorem premiumBase_monotone_earnings {s1 s2 m i : Amount}
    (hs1 : Pos s1) (h : ale s1 s2) :
    ale (premiumBase s1 m i) (premiumBase s2 m i) := by
  rw [premiumBase_unfold, premiumBase_unfold]
  exact min_mono_left hs1 h

/-! ## 6. Premium payments (s. 152.25) -/

private theorem farmerPayment_unfold (p : Amount) :
    farmerPayment p = amountMul (⟨2, 3⟩ : Amount) p := rfl

theorem farmerPayment_nonneg {p : Amount} (hp : ale (Amount.ofInt 0) p) :
    ale (Amount.ofInt 0) (farmerPayment p) := by
  rw [farmerPayment_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) hp

theorem farmerPayment_monotone {p1 p2 : Amount} (h : ale p1 p2) :
    ale (farmerPayment p1) (farmerPayment p2) := by
  rw [farmerPayment_unfold, farmerPayment_unfold]
  exact mul_mono_right (ale_zero_lit (by omega)) h

private theorem quarterlyPayment_unfold (p : Amount) :
    quarterlyPayment p = amountMul (⟨1, 4⟩ : Amount) p := rfl

theorem quarterlyPayment_nonneg {p : Amount}
    (hp : ale (Amount.ofInt 0) p) :
    ale (Amount.ofInt 0) (quarterlyPayment p) := by
  rw [quarterlyPayment_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) hp

theorem quarterlyPayment_monotone {p1 p2 : Amount} (h : ale p1 p2) :
    ale (quarterlyPayment p1) (quarterlyPayment p2) := by
  rw [quarterlyPayment_unfold, quarterlyPayment_unfold]
  exact mul_mono_right (ale_zero_lit (by omega)) h

private theorem secondMethodPayment_unfold (p s : Amount) :
    secondMethodPayment p s =
      amountMul (⟨1, 2⟩ : Amount)
        (amountExcess p (amountMul (⟨1, 2⟩ : Amount) s)) := rfl

theorem secondMethodPayment_nonneg (p s : Amount) :
    ale (Amount.ofInt 0) (secondMethodPayment p s) := by
  rw [secondMethodPayment_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) excess_nonneg

theorem secondMethodPayment_eq_zero {p s : Amount}
    (h : ale p (amountMul (⟨1, 2⟩ : Amount) s)) :
    amountEq (secondMethodPayment p s) (Amount.ofInt 0) = true := by
  rw [secondMethodPayment_unfold]
  have hz : amountEq (amountExcess p (amountMul (⟨1, 2⟩ : Amount) s))
      (Amount.ofInt 0) = true := excess_eq_zero h
  rw [amountEq_iff] at hz
  have hx : (amountExcess p (amountMul (⟨1, 2⟩ : Amount) s)).num = 0 := by
    simp only [Amount.ofInt] at hz
    omega
  have hnum : (amountMul (⟨1, 2⟩ : Amount)
      (amountExcess p (amountMul (⟨1, 2⟩ : Amount) s))).num = 0 := by
    show (1 : Int) * (amountExcess p (amountMul (⟨1, 2⟩ : Amount) s)).num = 0
    rw [hx, Int.mul_zero]
  rw [amountEq_iff]
  show (amountMul (⟨1, 2⟩ : Amount)
      (amountExcess p (amountMul (⟨1, 2⟩ : Amount) s))).num * (1 : Int)
    = 0 * _
  rw [hnum]
  simp

/-! ## 7. Late-filing penalty (s. 152.27(1)) -/

private theorem lateFilingPenalty_unfold (u : Amount) :
    lateFilingPenalty u = amountMul (⟨5, 100⟩ : Amount) u := rfl

theorem lateFilingPenalty_nonneg {u : Amount}
    (hu : ale (Amount.ofInt 0) u) :
    ale (Amount.ofInt 0) (lateFilingPenalty u) := by
  rw [lateFilingPenalty_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) hu

theorem lateFilingPenalty_monotone {u1 u2 : Amount} (h : ale u1 u2) :
    ale (lateFilingPenalty u1) (lateFilingPenalty u2) := by
  rw [lateFilingPenalty_unfold, lateFilingPenalty_unfold]
  exact mul_mono_right (ale_zero_lit (by omega)) h

/-! ## 8. Division caps (ss. 152.05(13), 152.06(8), 152.061(9), 152.062(7)) -/

private theorem combinedParentalStd_unfold (a b : Amount) :
    combinedParentalStd a b =
      amountMin (amountAdd (amountMin a ⟨35, 1⟩) (amountMin b ⟨35, 1⟩))
        ⟨40, 1⟩ := rfl

theorem combinedParentalStd_le_40 (a b : Amount) :
    ale (combinedParentalStd a b) ⟨40, 1⟩ := by
  rw [combinedParentalStd_unfold]
  exact min_le_right

theorem combinedParentalStd_single_le_35 {a : Amount} (ha : Pos a) :
    ale (combinedParentalStd a ⟨0, 1⟩) ⟨35, 1⟩ := by
  rw [combinedParentalStd_unfold]
  have hz : amountMin (⟨0, 1⟩ : Amount) ⟨35, 1⟩ = ⟨0, 1⟩ := by decide
  rw [hz]
  have hpos : Pos (amountAdd (amountMin a ⟨35, 1⟩) ⟨0, 1⟩) :=
    pos_add (pos_min ha (pos_lit (by decide))) (pos_lit (by decide))
  exact ale_trans hpos min_le_left (add_zero_le_right min_le_right)

private theorem combinedParentalExt_unfold (a b : Amount) :
    combinedParentalExt a b =
      amountMin (amountAdd (amountMin a ⟨61, 1⟩) (amountMin b ⟨61, 1⟩))
        ⟨69, 1⟩ := rfl

theorem combinedParentalExt_le_69 (a b : Amount) :
    ale (combinedParentalExt a b) ⟨69, 1⟩ := by
  rw [combinedParentalExt_unfold]
  exact min_le_right

theorem combinedParentalExt_single_le_61 {a : Amount} (ha : Pos a) :
    ale (combinedParentalExt a ⟨0, 1⟩) ⟨61, 1⟩ := by
  rw [combinedParentalExt_unfold]
  have hz : amountMin (⟨0, 1⟩ : Amount) ⟨61, 1⟩ = ⟨0, 1⟩ := by decide
  rw [hz]
  have hpos : Pos (amountAdd (amountMin a ⟨61, 1⟩) ⟨0, 1⟩) :=
    pos_add (pos_min ha (pos_lit (by decide))) (pos_lit (by decide))
  exact ale_trans hpos min_le_left (add_zero_le_right min_le_right)

private theorem combinedCompassionate_unfold (a b : Amount) :
    combinedCompassionate a b = amountMin (amountAdd a b) ⟨26, 1⟩ := rfl

theorem combinedCompassionate_le_26 (a b : Amount) :
    ale (combinedCompassionate a b) ⟨26, 1⟩ := by
  rw [combinedCompassionate_unfold]
  exact min_le_right

theorem combinedCompassionate_nonneg {a b : Amount}
    (ha : ale (Amount.ofInt 0) a) (hb : ale (Amount.ofInt 0) b) :
    ale (Amount.ofInt 0) (combinedCompassionate a b) := by
  rw [combinedCompassionate_unfold]
  have hadd : ale (Amount.ofInt 0) (amountAdd a b) := by
    rw [ale_zero_iff]
    have ha0 : 0 ≤ a.num := ale_zero_iff.mp ha
    have hb0 : 0 ≤ b.num := ale_zero_iff.mp hb
    show 0 ≤ (amountAdd a b).num
    unfold amountAdd
    exact Int.add_nonneg (Int.mul_nonneg ha0 (Int.natCast_nonneg _))
      (Int.mul_nonneg hb0 (Int.natCast_nonneg _))
  exact min_nonneg hadd (ale_zero_lit (by omega))

private theorem combinedChild_unfold (a b : Amount) :
    combinedChild a b = amountMin (amountAdd a b) ⟨35, 1⟩ := rfl

theorem combinedChild_le_35 (a b : Amount) :
    ale (combinedChild a b) ⟨35, 1⟩ := by
  rw [combinedChild_unfold]
  exact min_le_right

private theorem combinedAdult_unfold (a b : Amount) :
    combinedAdult a b = amountMin (amountAdd a b) ⟨15, 1⟩ := rfl

theorem combinedAdult_le_15 (a b : Amount) :
    ale (combinedAdult a b) ⟨15, 1⟩ := by
  rw [combinedAdult_unfold]
  exact min_le_right

end CaLaw.Rules.EiSelfEmployedBenefitsProperties
