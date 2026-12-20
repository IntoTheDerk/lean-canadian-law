import CaLaw.Rules.EtaInterprovincialImports
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.EtaInterprovincialImportsProperties: property and
services brought into a participating province, properties proved
over the full input range

Full-range constructive Lean 4 kernel proofs over the typed
formulas in `CaLaw.Rules.EtaInterprovincialImports` (Excise Tax
Act, E-15, block `eta-interprovincial-imports`: ss. 220.06(1),
220.07(1), 220.09(3)), using `CaLaw.Rules.Properties`.

Properties proved here:

1. **Section 220.06(1) tax (`IPI-220.06-1`, `tax22006`):**
   non-negative on non-negative inputs (`tax22006_nonneg`), and
   never more than the tax on the consideration alone
   (`tax22006_le_consideration`), because the para. (a) base is
   the lesser of the consideration and the fair market value.
2. **Section 220.07(1) tax (`IPI-220.07-1`, `tax22007`):**
   non-negative on non-negative inputs (`tax22007_nonneg`) and
   monotone in the value of the vehicle or goods
   (`tax22007_monotone_value`).
3. **Section 220.09(3) net amount (`IPI-220.09-3`, `net22009`):**
   always non-negative (`net22009_nonneg`), never more than the
   tax payable (`net22009_le_tax`), zero whenever the deduction
   is at least the tax payable (`net22009_eq_zero`), monotone in
   the tax payable (`net22009_mono_tax`) and antitone in the
   deduction (`net22009_anti_deduction`).
-/

namespace CaLaw.Rules.EtaInterprovincialImportsProperties

open CaLaw.Rules
open CaLaw.Rules.EtaInterprovincialImports

/-! ## 1. Section 220.06(1) tax (`IPI-220.06-1`) -/

private theorem tax22006_unfold (r c f : Amount) :
    tax22006 r c f = amountMul r (amountMin c f) := rfl

theorem tax22006_nonneg {r c f : Amount}
    (hr : ale (Amount.ofInt 0) r) (hc : ale (Amount.ofInt 0) c)
    (hf : ale (Amount.ofInt 0) f) :
    ale (Amount.ofInt 0) (tax22006 r c f) := by
  rw [tax22006_unfold]
  exact mul_nonneg hr (min_nonneg hc hf)

theorem tax22006_le_consideration {r c f : Amount}
    (hr : ale (Amount.ofInt 0) r) :
    ale (tax22006 r c f) (amountMul r c) := by
  rw [tax22006_unfold]
  exact mul_mono_right hr min_le_left

/-! ## 2. Section 220.07(1) tax (`IPI-220.07-1`) -/

private theorem tax22007_unfold (r v : Amount) :
    tax22007 r v = amountMul r v := rfl

theorem tax22007_nonneg {r v : Amount}
    (hr : ale (Amount.ofInt 0) r) (hv : ale (Amount.ofInt 0) v) :
    ale (Amount.ofInt 0) (tax22007 r v) := by
  rw [tax22007_unfold]
  exact mul_nonneg hr hv

theorem tax22007_monotone_value {r v1 v2 : Amount}
    (hr : ale (Amount.ofInt 0) r) (h : ale v1 v2) :
    ale (tax22007 r v1) (tax22007 r v2) := by
  rw [tax22007_unfold, tax22007_unfold]
  exact mul_mono_right hr h

/-! ## 3. Section 220.09(3) net amount (`IPI-220.09-3`) -/

private theorem net22009_unfold (t dd : Amount) :
    net22009 t dd = amountExcess t dd := rfl

theorem net22009_nonneg {t dd : Amount} :
    ale (Amount.ofInt 0) (net22009 t dd) := by
  rw [net22009_unfold]
  exact excess_nonneg

theorem net22009_le_tax {t dd : Amount}
    (ht : ale (Amount.ofInt 0) t) (hd : ale (Amount.ofInt 0) dd) :
    ale (net22009 t dd) t := by
  rw [net22009_unfold]
  exact excess_le_left ht hd

theorem net22009_eq_zero {t dd : Amount} (h : ale t dd) :
    amountEq (net22009 t dd) (Amount.ofInt 0) = true := by
  rw [net22009_unfold]
  exact excess_eq_zero h

theorem net22009_mono_tax {t1 t2 dd : Amount}
    (ht2 : Pos t2) (hd : Pos dd) (h : ale t1 t2) :
    ale (net22009 t1 dd) (net22009 t2 dd) := by
  rw [net22009_unfold, net22009_unfold]
  exact excess_mono_left ht2 hd h

theorem net22009_anti_deduction {t d1 d2 : Amount}
    (ht : Pos t) (hd1 : Pos d1) (h : ale d1 d2) :
    ale (net22009 t d2) (net22009 t d1) := by
  rw [net22009_unfold, net22009_unfold]
  exact excess_anti_right ht hd1 h

end CaLaw.Rules.EtaInterprovincialImportsProperties
