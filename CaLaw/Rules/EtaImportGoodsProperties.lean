import CaLaw.Rules.EtaImportGoods
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.EtaImportGoodsProperties: import tax properties proved
over the full input range

Full-range constructive Lean 4 kernel proofs over the typed formulas
in `CaLaw.Rules.EtaImportGoods` (Excise Tax Act, E-15, block
`eta-import-goods`: ss. 212, 212.1, 214.1, 215(1), 216(6)), using
`CaLaw.Rules.Properties`.

Properties proved here:

1. **Import tax (`IMP-212-1`, `importTax`):**
   - Non-negative on a non-negative value (`importTax_nonneg`) and
     monotone in the value of the goods (`importTax_monotone`).
2. **Participating province tax (`IMP-212.1-2`, `provincialImportTax`):**
   - Non-negative for a non-negative rate and value
     (`provincialImportTax_nonneg`) and monotone in the value for a
     non-negative rate (`provincialImportTax_monotone_value`).
3. **Value of goods (`IMP-215-1`, `valueOfGoods215`):**
   - Non-negative on non-negative inputs (`valueOfGoods215_nonneg`)
     and monotone in each input (`valueOfGoods215_monotone_customs`,
     `valueOfGoods215_monotone_duties`).
4. **Amount payable after the s. 214.1 deduction (`IMP-214.1-1`,
   `amountPayable2141`):**
   - Monotone in the s. 212.1 tax (`amountPayable2141_monotone_tax`)
     and antitone in the prescribed deduction
     (`amountPayable2141_antitone_deduction`). No non-negativity is
     claimed: the formula is the statute's bare subtraction, and the
     deduction is by its terms a portion of the tax, a fact about
     the inputs that the formula does not carry.
5. **Rebate of the excess (`IMP-216-6`, `rebateExcess216`):**
   - Always non-negative (`rebateExcess216_nonneg`), never more
     than the tax paid (`rebateExcess216_le_paid`), and zero
     whenever the tax paid does not exceed the tax required
     (`rebateExcess216_eq_zero`).
-/

namespace CaLaw.Rules.EtaImportGoodsProperties

open CaLaw.Rules
open CaLaw.Rules.EtaImportGoods

private theorem ale_zero_lit {n : Int} {d : Nat} (hn : 0 ≤ n) :
    ale (Amount.ofInt 0) (⟨n, d⟩ : Amount) := by
  show (0 : Int) * (d : Int) ≤ n * (1 : Int)
  simpa using hn

/-! ## 1. Import tax (`IMP-212-1`) -/

private theorem importTax_unfold (v : Amount) :
    importTax v = amountMul (⟨5, 100⟩ : Amount) v := rfl

theorem importTax_nonneg {v : Amount} (hv : ale (Amount.ofInt 0) v) :
    ale (Amount.ofInt 0) (importTax v) := by
  rw [importTax_unfold]
  exact mul_nonneg (ale_zero_lit (by omega)) hv

theorem importTax_monotone {v1 v2 : Amount} (h : ale v1 v2) :
    ale (importTax v1) (importTax v2) := by
  rw [importTax_unfold, importTax_unfold]
  exact mul_mono_right (ale_zero_lit (by omega)) h

/-! ## 2. Participating province tax (`IMP-212.1-2`) -/

private theorem provincialImportTax_unfold (r v : Amount) :
    provincialImportTax r v = amountMul r v := rfl

theorem provincialImportTax_nonneg {r v : Amount}
    (hr : ale (Amount.ofInt 0) r) (hv : ale (Amount.ofInt 0) v) :
    ale (Amount.ofInt 0) (provincialImportTax r v) := by
  rw [provincialImportTax_unfold]
  exact mul_nonneg hr hv

theorem provincialImportTax_monotone_value {r v1 v2 : Amount}
    (hr : ale (Amount.ofInt 0) r) (h : ale v1 v2) :
    ale (provincialImportTax r v1) (provincialImportTax r v2) := by
  rw [provincialImportTax_unfold, provincialImportTax_unfold]
  exact mul_mono_right hr h

/-! ## 3. Value of goods (`IMP-215-1`) -/

private theorem valueOfGoods215_unfold (c d : Amount) :
    valueOfGoods215 c d = amountAdd c d := rfl

theorem valueOfGoods215_nonneg {c d : Amount}
    (hc : ale (Amount.ofInt 0) c) (hd : ale (Amount.ofInt 0) d) :
    ale (Amount.ofInt 0) (valueOfGoods215 c d) := by
  rw [valueOfGoods215_unfold, ale_zero_iff]
  show 0 ≤ c.num * (d.den : Int) + d.num * (c.den : Int)
  have hc0 : 0 ≤ c.num := ale_zero_iff.mp hc
  have hd0 : 0 ≤ d.num := ale_zero_iff.mp hd
  exact Int.add_nonneg (Int.mul_nonneg hc0 (Int.natCast_nonneg _))
    (Int.mul_nonneg hd0 (Int.natCast_nonneg _))

theorem valueOfGoods215_monotone_customs {c1 c2 d : Amount}
    (h : ale c1 c2) :
    ale (valueOfGoods215 c1 d) (valueOfGoods215 c2 d) := by
  rw [valueOfGoods215_unfold, valueOfGoods215_unfold]
  exact add_mono_left h

theorem valueOfGoods215_monotone_duties {c d1 d2 : Amount}
    (h : ale d1 d2) :
    ale (valueOfGoods215 c d1) (valueOfGoods215 c d2) := by
  rw [valueOfGoods215_unfold, valueOfGoods215_unfold]
  exact add_mono_right h

/-! ## 4. Amount payable after the s. 214.1 deduction (`IMP-214.1-1`) -/

private theorem amountPayable2141_unfold (t d : Amount) :
    amountPayable2141 t d = amountSub t d := rfl

theorem amountPayable2141_monotone_tax {t1 t2 d : Amount}
    (h : ale t1 t2) :
    ale (amountPayable2141 t1 d) (amountPayable2141 t2 d) := by
  rw [amountPayable2141_unfold, amountPayable2141_unfold]
  exact sub_mono_left h

theorem amountPayable2141_antitone_deduction {t d1 d2 : Amount}
    (h : ale d1 d2) :
    ale (amountPayable2141 t d2) (amountPayable2141 t d1) := by
  rw [amountPayable2141_unfold, amountPayable2141_unfold]
  exact sub_anti_right h

/-! ## 5. Rebate of the excess (`IMP-216-6`) -/

private theorem rebateExcess216_unfold (p q : Amount) :
    rebateExcess216 p q = amountExcess p q := rfl

theorem rebateExcess216_nonneg {p q : Amount} :
    ale (Amount.ofInt 0) (rebateExcess216 p q) := by
  rw [rebateExcess216_unfold]
  exact excess_nonneg

theorem rebateExcess216_le_paid {p q : Amount}
    (hp : ale (Amount.ofInt 0) p) (hq : ale (Amount.ofInt 0) q) :
    ale (rebateExcess216 p q) p := by
  rw [rebateExcess216_unfold]
  exact excess_le_left hp hq

theorem rebateExcess216_eq_zero {p q : Amount} (h : ale p q) :
    amountEq (rebateExcess216 p q) (Amount.ofInt 0) = true := by
  rw [rebateExcess216_unfold]
  exact excess_eq_zero h

end CaLaw.Rules.EtaImportGoodsProperties
