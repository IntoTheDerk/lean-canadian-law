import CaLaw.Rules.CppPostRetirementSharing
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.CppPostRetirementSharingProperties: properties of the
typed formulas in `CaLaw.Rules.CppPostRetirementSharing` (Canada
Pension Plan, C-8, block `cpp-post-retirement-sharing`), proved
over the full input range

Full-range constructive Lean 4 kernel proofs over the typed
formulas of the drop-out, credit-splitting, post-retirement
benefit and pension-sharing computations, using
`CaLaw.Rules.Properties`.

Properties proved here:

1. **Equal division (`CPP-55-4`, `equalDivision55`):**
   non-negative on non-negative earnings
   (`equalDivision55_nonneg`) and monotone in the first spouse's
   earnings (`equalDivision55_monotone_first`).
2. **Total after division (`CPP-55-5`, `totalUPE55`):**
   non-negative on non-negative attributions
   (`totalUPE55_nonneg`) and monotone in the s. 55 attribution
   (`totalUPE55_monotone`).
3. **Post-65 drop-out (`CPP-48-3`, `dropoutMonths48`):**
   never more than the months after 65
   (`dropoutMonths48_le_after65`), never more than the excess of
   the months remaining over the basic number
   (`dropoutMonths48_le_excess`), and non-negative when the
   months after 65 are (`dropoutMonths48_nonneg`).
4. **Post-retirement benefit (`CPP-59p1-1`, `prbAmount`):**
   non-negative on non-negative portions (`prbAmount_nonneg`)
   and monotone in the base portion (`prbAmount_monotone_base`).
5. **Adjusted A (`CPP-59p1-2`, `adjustedBaseUPE591`):**
   always non-negative (`adjustedBaseUPE591_nonneg`), monotone
   in the unadjusted pensionable earnings
   (`adjustedBaseUPE591_monotone_upe`), and zero whenever the
   earnings do not exceed the prorated maximum
   (`adjustedBaseUPE591_eq_zero`).
6. **Assignable portion (`CPP-65p1-9`, `assignablePortion`):**
   non-negative on non-negative paragraph amounts
   (`assignablePortion_nonneg`) and monotone in the base
   paragraph amount (`assignablePortion_monotone_base`).
7. **Prorated basic exemption (`CPP-53p3-3`,
   `basicExemptionProp533`):** non-negative on non-negative
   inputs (`basicExemptionProp533_nonneg`).
-/

namespace CaLaw.Rules.CppPostRetirementSharingProperties

open CaLaw.Rules
open CaLaw.Rules.CppPostRetirementSharing

private theorem ale_zero_lit {n : Int} {d : Nat} (hn : 0 ≤ n) :
    ale (Amount.ofInt 0) (⟨n, d⟩ : Amount) := by
  show (0 : Int) * (d : Int) ≤ n * (1 : Int)
  simpa using hn

private theorem add_nonneg {a b : Amount}
    (ha : ale (Amount.ofInt 0) a) (hb : ale (Amount.ofInt 0) b) :
    ale (Amount.ofInt 0) (amountAdd a b) := by
  rw [ale_zero_iff] at ha hb ⊢
  show 0 ≤ a.num * (b.den : Int) + b.num * (a.den : Int)
  exact Int.add_nonneg (Int.mul_nonneg ha (Int.natCast_nonneg _))
    (Int.mul_nonneg hb (Int.natCast_nonneg _))

/-! ## 1. Equal division (s. 55(4)) -/

private theorem equalDivision55_unfold (a b : Amount) :
    equalDivision55 a b = amountMul (⟨1, 2⟩ : Amount) (amountAdd a b) := rfl

theorem equalDivision55_nonneg {a b : Amount}
    (ha : ale (Amount.ofInt 0) a) (hb : ale (Amount.ofInt 0) b) :
    ale (Amount.ofInt 0) (equalDivision55 a b) := by
  rw [equalDivision55_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) (add_nonneg ha hb)

theorem equalDivision55_monotone_first {a1 a2 b : Amount}
    (h : ale a1 a2) :
    ale (equalDivision55 a1 b) (equalDivision55 a2 b) := by
  rw [equalDivision55_unfold, equalDivision55_unfold]
  exact mul_mono_right (ale_zero_lit (by omega)) (add_mono_left h)

/-! ## 2. Total after division (s. 55(5)) -/

private theorem totalUPE55_unfold (x y : Amount) :
    totalUPE55 x y = amountAdd x y := rfl

theorem totalUPE55_nonneg {x y : Amount}
    (hx : ale (Amount.ofInt 0) x) (hy : ale (Amount.ofInt 0) y) :
    ale (Amount.ofInt 0) (totalUPE55 x y) := by
  rw [totalUPE55_unfold]
  exact add_nonneg hx hy

theorem totalUPE55_monotone {x1 x2 y : Amount} (h : ale x1 x2) :
    ale (totalUPE55 x1 y) (totalUPE55 x2 y) := by
  rw [totalUPE55_unfold, totalUPE55_unfold]
  exact add_mono_left h

/-! ## 3. Post-65 drop-out (s. 48(3)) -/

private theorem dropoutMonths48_unfold (m r b : Amount) :
    dropoutMonths48 m r b = amountMin m (amountExcess r b) := rfl

theorem dropoutMonths48_le_after65 {m r b : Amount} :
    ale (dropoutMonths48 m r b) m := by
  rw [dropoutMonths48_unfold]
  exact min_le_left

theorem dropoutMonths48_le_excess {m r b : Amount} :
    ale (dropoutMonths48 m r b) (amountExcess r b) := by
  rw [dropoutMonths48_unfold]
  exact min_le_right

theorem dropoutMonths48_nonneg {m r b : Amount}
    (hm : ale (Amount.ofInt 0) m) :
    ale (Amount.ofInt 0) (dropoutMonths48 m r b) := by
  rw [dropoutMonths48_unfold]
  exact min_nonneg hm excess_nonneg

/-! ## 4. Post-retirement benefit aggregate (s. 59.1(1)) -/

private theorem prbAmount_unfold (x y z : Amount) :
    prbAmount x y z = amountAdd (amountAdd x y) z := rfl

theorem prbAmount_nonneg {x y z : Amount}
    (hx : ale (Amount.ofInt 0) x) (hy : ale (Amount.ofInt 0) y)
    (hz : ale (Amount.ofInt 0) z) :
    ale (Amount.ofInt 0) (prbAmount x y z) := by
  rw [prbAmount_unfold]
  exact add_nonneg (add_nonneg hx hy) hz

theorem prbAmount_monotone_base {x1 x2 y z : Amount} (h : ale x1 x2) :
    ale (prbAmount x1 y z) (prbAmount x2 y z) := by
  rw [prbAmount_unfold, prbAmount_unfold]
  exact add_mono_left (add_mono_left h)

/-! ## 5. Adjusted A in the retirement year (s. 59.1(2)) -/

private theorem adjustedBaseUPE591_unfold (u y m : Amount) :
    adjustedBaseUPE591 u y m
      = amountExcess u (amountMul y (amountMul (⟨1, 12⟩ : Amount) m)) := rfl

theorem adjustedBaseUPE591_nonneg {u y m : Amount} :
    ale (Amount.ofInt 0) (adjustedBaseUPE591 u y m) := by
  rw [adjustedBaseUPE591_unfold]
  exact excess_nonneg

theorem adjustedBaseUPE591_monotone_upe {u1 u2 y m : Amount}
    (hu2 : Pos u2) (hy : Pos y) (hm : Pos m) (h : ale u1 u2) :
    ale (adjustedBaseUPE591 u1 y m) (adjustedBaseUPE591 u2 y m) := by
  rw [adjustedBaseUPE591_unfold, adjustedBaseUPE591_unfold]
  exact excess_mono_left hu2
    (pos_mul hy (pos_mul
      (by show (0 : Nat) < (⟨1, 12⟩ : Amount).den; decide) hm)) h

theorem adjustedBaseUPE591_eq_zero {u y m : Amount}
    (h : ale u (amountMul y (amountMul (⟨1, 12⟩ : Amount) m))) :
    amountEq (adjustedBaseUPE591 u y m) (Amount.ofInt 0) = true := by
  rw [adjustedBaseUPE591_unfold]
  exact excess_eq_zero h

/-! ## 6. Assignable portion aggregate (s. 65.1(9)) -/

private theorem assignablePortion_unfold (x y z : Amount) :
    assignablePortion x y z = amountAdd (amountAdd x y) z := rfl

theorem assignablePortion_nonneg {x y z : Amount}
    (hx : ale (Amount.ofInt 0) x) (hy : ale (Amount.ofInt 0) y)
    (hz : ale (Amount.ofInt 0) z) :
    ale (Amount.ofInt 0) (assignablePortion x y z) := by
  rw [assignablePortion_unfold]
  exact add_nonneg (add_nonneg hx hy) hz

theorem assignablePortion_monotone_base {x1 x2 y z : Amount}
    (h : ale x1 x2) :
    ale (assignablePortion x1 y z) (assignablePortion x2 y z) := by
  rw [assignablePortion_unfold, assignablePortion_unfold]
  exact add_mono_left (add_mono_left h)

/-! ## 7. Prorated basic exemption (s. 53.3(3)) -/

private theorem basicExemptionProp533_unfold (y m : Amount) :
    basicExemptionProp533 y m
      = amountMul y (amountMul (⟨1, 12⟩ : Amount) m) := rfl

theorem basicExemptionProp533_nonneg {y m : Amount}
    (hy : ale (Amount.ofInt 0) y) (hm : ale (Amount.ofInt 0) m) :
    ale (Amount.ofInt 0) (basicExemptionProp533 y m) := by
  rw [basicExemptionProp533_unfold]
  exact mul_nonneg hy (mul_nonneg (ale_zero_lit (by omega)) hm)

end CaLaw.Rules.CppPostRetirementSharingProperties
