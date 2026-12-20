import CaLaw.Rules.EtaImportedTaxableSupplies
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.EtaImportedTaxableSuppliesProperties: imported taxable
supply properties proved over the full input range

Full-range constructive Lean 4 kernel proofs over the typed formulas
in `CaLaw.Rules.EtaImportedTaxableSupplies` (Excise Tax Act, E-15,
block `eta-imported-taxable-supplies`: ss. 217, 218, 218.01,
218.1(1)), using `CaLaw.Rules.Properties`.

Properties proved here:

1. **External charge / qualifying consideration (`ITS-217-EC`,
   `chargeAB`):** always non-negative (`chargeAB_nonneg`), never
   more than A (`chargeAB_le_left`), and zero whenever A does not
   exceed B (`chargeAB_eq_zero`). The formula is the floored
   subtraction the comparator scan's nil-floor check requires.
2. **Section 218 tax (`ITS-218-1`, `tax218`):** non-negative on a
   non-negative consideration (`tax218_nonneg`) and monotone in
   the consideration (`tax218_monotone`).
3. **Section 218.01(a) base (`ITS-218.01-1`, `base21801`):**
   non-negative on non-negative totals (`base21801_nonneg`) and
   monotone in each total (`base21801_monotone_internal`,
   `base21801_monotone_external`).
4. **Section 218.1(1) tax (`ITS-218.1-1A`, `tax2181`):**
   non-negative for non-negative rate, consideration and extent
   (`tax2181_nonneg`) and monotone in the consideration for a
   non-negative rate and extent (`tax2181_monotone_consideration`).
-/

namespace CaLaw.Rules.EtaImportedTaxableSuppliesProperties

open CaLaw.Rules
open CaLaw.Rules.EtaImportedTaxableSupplies

private theorem ale_zero_lit {n : Int} {d : Nat} (hn : 0 ≤ n) :
    ale (Amount.ofInt 0) (⟨n, d⟩ : Amount) := by
  show (0 : Int) * (d : Int) ≤ n * (1 : Int)
  simpa using hn

/-! ## 1. External charge / qualifying consideration (`ITS-217-EC`) -/

private theorem chargeAB_unfold (a b : Amount) :
    chargeAB a b = amountExcess a b := rfl

theorem chargeAB_nonneg {a b : Amount} :
    ale (Amount.ofInt 0) (chargeAB a b) := by
  rw [chargeAB_unfold]
  exact excess_nonneg

theorem chargeAB_le_left {a b : Amount}
    (ha : ale (Amount.ofInt 0) a) (hb : ale (Amount.ofInt 0) b) :
    ale (chargeAB a b) a := by
  rw [chargeAB_unfold]
  exact excess_le_left ha hb

theorem chargeAB_eq_zero {a b : Amount} (h : ale a b) :
    amountEq (chargeAB a b) (Amount.ofInt 0) = true := by
  rw [chargeAB_unfold]
  exact excess_eq_zero h

/-! ## 2. Section 218 tax (`ITS-218-1`) -/

private theorem tax218_unfold (v : Amount) :
    tax218 v = amountMul (⟨5, 100⟩ : Amount) v := rfl

theorem tax218_nonneg {v : Amount} (hv : ale (Amount.ofInt 0) v) :
    ale (Amount.ofInt 0) (tax218 v) := by
  rw [tax218_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) hv

theorem tax218_monotone {v1 v2 : Amount} (h : ale v1 v2) :
    ale (tax218 v1) (tax218 v2) := by
  rw [tax218_unfold, tax218_unfold]
  exact mul_mono_right (ale_zero_lit (by omega)) h

/-! ## 3. Section 218.01(a) base (`ITS-218.01-1`) -/

private theorem base21801_unfold (i e : Amount) :
    base21801 i e = amountAdd i e := rfl

theorem base21801_nonneg {i e : Amount}
    (hi : ale (Amount.ofInt 0) i) (he : ale (Amount.ofInt 0) e) :
    ale (Amount.ofInt 0) (base21801 i e) := by
  rw [base21801_unfold, ale_zero_iff]
  show 0 ≤ i.num * (e.den : Int) + e.num * (i.den : Int)
  have hi0 : 0 ≤ i.num := ale_zero_iff.mp hi
  have he0 : 0 ≤ e.num := ale_zero_iff.mp he
  exact Int.add_nonneg (Int.mul_nonneg hi0 (Int.natCast_nonneg _))
    (Int.mul_nonneg he0 (Int.natCast_nonneg _))

theorem base21801_monotone_internal {i1 i2 e : Amount}
    (h : ale i1 i2) :
    ale (base21801 i1 e) (base21801 i2 e) := by
  rw [base21801_unfold, base21801_unfold]
  exact add_mono_left h

theorem base21801_monotone_external {i e1 e2 : Amount}
    (h : ale e1 e2) :
    ale (base21801 i e1) (base21801 i e2) := by
  rw [base21801_unfold, base21801_unfold]
  exact add_mono_right h

/-! ## 4. Section 218.1(1) tax (`ITS-218.1-1A`) -/

private theorem tax2181_unfold (r c x : Amount) :
    tax2181 r c x = amountMul (amountMul r c) x := rfl

theorem tax2181_nonneg {r c x : Amount}
    (hr : ale (Amount.ofInt 0) r) (hc : ale (Amount.ofInt 0) c)
    (hx : ale (Amount.ofInt 0) x) :
    ale (Amount.ofInt 0) (tax2181 r c x) := by
  rw [tax2181_unfold]
  exact mul_nonneg (mul_nonneg hr hc) hx

theorem tax2181_monotone_consideration {r c1 c2 x : Amount}
    (hr : ale (Amount.ofInt 0) r) (hx : ale (Amount.ofInt 0) x)
    (h : ale c1 c2) :
    ale (tax2181 r c1 x) (tax2181 r c2 x) := by
  rw [tax2181_unfold, tax2181_unfold]
  have hr' : 0 ≤ r.num := ale_zero_iff.mp hr
  have hx' : 0 ≤ x.num := ale_zero_iff.mp hx
  have h' : c1.num * (c2.den : Int) ≤ c2.num * (c1.den : Int) := h
  show (amountMul (amountMul r c1) x).num
      * ((amountMul (amountMul r c2) x).den : Int)
    ≤ (amountMul (amountMul r c2) x).num
      * ((amountMul (amountMul r c1) x).den : Int)
  simp only [amountMul, natCast_mul']
  have hK : (0 : Int) ≤ r.num * x.num * (r.den * (x.den : Int)) :=
    Int.mul_nonneg (Int.mul_nonneg hr' hx')
      (Int.mul_nonneg (Int.natCast_nonneg _) (Int.natCast_nonneg _))
  have hmul := Int.mul_le_mul_of_nonneg_right h' hK
  have e1 : r.num * c1.num * x.num * (r.den * c2.den * x.den)
      = c1.num * (c2.den : Int) * (r.num * x.num * (r.den * (x.den : Int))) := by
    ac_rfl
  have e2 : r.num * c2.num * x.num * (r.den * c1.den * x.den)
      = c2.num * (c1.den : Int) * (r.num * x.num * (r.den * (x.den : Int))) := by
    ac_rfl
  omega

end CaLaw.Rules.EtaImportedTaxableSuppliesProperties
