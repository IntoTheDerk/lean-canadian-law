import CaLaw.Rules.CppAdminFinance
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.CppAdminFinanceProperties: CPP administration finance,
properties proved over the full input range

Full-range constructive Lean 4 kernel proofs over the five typed
formulas in `CaLaw.Rules.CppAdminFinance` (Canada Pension Plan, C-8,
block `cpp-admin-finance`: ss. 108(4), 108.1(1), 108.2(4), 108.3(1),
and 113(2)), using `CaLaw.Rules.Properties`.

Properties proved here:

1. **Section 108(4) base payment ceiling (`CPP-108-4`, `baseCap108`):**
   monotone in account balance (`baseCap108_mono_bal`), monotone in
   Investment Board assets (`baseCap108_mono_assets`), and antitone in
   Investment Board liabilities (`baseCap108_anti_liab`).
2. **Section 108.1(1) base sweep (`CPP-108.1-1`, `baseSweep1081`):**
   always non-negative (`baseSweep1081_nonneg`), zero whenever the
   account balance does not exceed immediate obligations
   (`baseSweep1081_eq_zero`), never exceeds the balance when
   obligations are non-negative (`baseSweep1081_le_bal`), monotone in
   balance (`baseSweep1081_mono_bal`), and antitone in obligations
   (`baseSweep1081_anti_oblig`).
3. **Section 108.2(4) additional payment ceiling (`CPP-108.2-4`, `addCap1082`):**
   monotone in balance (`addCap1082_mono_bal`), monotone in assets
   (`addCap1082_mono_assets`), and antitone in liabilities
   (`addCap1082_anti_liab`).
4. **Section 108.3(1) additional sweep (`CPP-108.3-1`, `addSweep1083`):**
   always non-negative (`addSweep1083_nonneg`), zero when balance does
   not exceed obligations (`addSweep1083_eq_zero`), monotone in balance
   (`addSweep1083_mono_bal`), and antitone in obligations
   (`addSweep1083_anti_oblig`).
5. **Section 113(2) opting-out transfer (`CPP-113-2`, `optOutAmount113`):**
   monotone in provincial contributions (`optOutAmount113_mono_contrib`),
   monotone in derived net return and interest (`optOutAmount113_mono_ret`),
   antitone in avoided benefits (`optOutAmount113_anti_ben`), and
   antitone in proportional admin costs (`optOutAmount113_anti_admin`).
-/

namespace CaLaw.Rules.CppAdminFinanceProperties

open CaLaw.Rules
open CaLaw.Rules.CppAdminFinance

/-! ## 1. Section 108(4) base payment ceiling (`CPP-108-4`) -/

private theorem baseCap108_unfold (bal assets liab : Amount) :
    baseCap108 bal assets liab = amountAdd bal (amountSub assets liab) := rfl

theorem baseCap108_mono_bal {b1 b2 a l : Amount} (h : ale b1 b2) :
    ale (baseCap108 b1 a l) (baseCap108 b2 a l) := by
  rw [baseCap108_unfold, baseCap108_unfold]
  exact add_mono_left h

theorem baseCap108_mono_assets {b a1 a2 l : Amount} (h : ale a1 a2) :
    ale (baseCap108 b a1 l) (baseCap108 b a2 l) := by
  rw [baseCap108_unfold, baseCap108_unfold]
  exact add_mono_right (sub_mono_left h)

theorem baseCap108_anti_liab {b a l1 l2 : Amount} (h : ale l1 l2) :
    ale (baseCap108 b a l2) (baseCap108 b a l1) := by
  rw [baseCap108_unfold, baseCap108_unfold]
  exact add_mono_right (sub_anti_right h)

/-! ## 2. Section 108.1(1) base Account sweep (`CPP-108.1-1`) -/

private theorem baseSweep1081_unfold (bal oblig : Amount) :
    baseSweep1081 bal oblig = amountExcess bal oblig := rfl

theorem baseSweep1081_nonneg {bal oblig : Amount} :
    ale (Amount.ofInt 0) (baseSweep1081 bal oblig) := by
  rw [baseSweep1081_unfold]
  exact excess_nonneg

theorem baseSweep1081_eq_zero {bal oblig : Amount} (h : ale bal oblig) :
    amountEq (baseSweep1081 bal oblig) (Amount.ofInt 0) = true := by
  rw [baseSweep1081_unfold]
  exact excess_eq_zero h

theorem baseSweep1081_le_bal {bal oblig : Amount}
    (hb : ale (Amount.ofInt 0) bal) (ho : ale (Amount.ofInt 0) oblig) :
    ale (baseSweep1081 bal oblig) bal := by
  rw [baseSweep1081_unfold]
  exact excess_le_left hb ho

theorem baseSweep1081_mono_bal {b1 b2 o : Amount}
    (hb2 : Pos b2) (ho : Pos o) (h : ale b1 b2) :
    ale (baseSweep1081 b1 o) (baseSweep1081 b2 o) := by
  rw [baseSweep1081_unfold, baseSweep1081_unfold]
  exact excess_mono_left hb2 ho h

theorem baseSweep1081_anti_oblig {b o1 o2 : Amount}
    (hb : Pos b) (ho1 : Pos o1) (h : ale o1 o2) :
    ale (baseSweep1081 b o2) (baseSweep1081 b o1) := by
  rw [baseSweep1081_unfold, baseSweep1081_unfold]
  exact excess_anti_right hb ho1 h

/-! ## 3. Section 108.2(4) additional payment ceiling (`CPP-108.2-4`) -/

private theorem addCap1082_unfold (bal assets liab : Amount) :
    addCap1082 bal assets liab = amountAdd bal (amountSub assets liab) := rfl

theorem addCap1082_mono_bal {b1 b2 a l : Amount} (h : ale b1 b2) :
    ale (addCap1082 b1 a l) (addCap1082 b2 a l) := by
  rw [addCap1082_unfold, addCap1082_unfold]
  exact add_mono_left h

theorem addCap1082_mono_assets {b a1 a2 l : Amount} (h : ale a1 a2) :
    ale (addCap1082 b a1 l) (addCap1082 b a2 l) := by
  rw [addCap1082_unfold, addCap1082_unfold]
  exact add_mono_right (sub_mono_left h)

theorem addCap1082_anti_liab {b a l1 l2 : Amount} (h : ale l1 l2) :
    ale (addCap1082 b a l2) (addCap1082 b a l1) := by
  rw [addCap1082_unfold, addCap1082_unfold]
  exact add_mono_right (sub_anti_right h)

/-! ## 4. Section 108.3(1) additional Account sweep (`CPP-108.3-1`) -/

private theorem addSweep1083_unfold (bal oblig : Amount) :
    addSweep1083 bal oblig = amountExcess bal oblig := rfl

theorem addSweep1083_nonneg {bal oblig : Amount} :
    ale (Amount.ofInt 0) (addSweep1083 bal oblig) := by
  rw [addSweep1083_unfold]
  exact excess_nonneg

theorem addSweep1083_eq_zero {bal oblig : Amount} (h : ale bal oblig) :
    amountEq (addSweep1083 bal oblig) (Amount.ofInt 0) = true := by
  rw [addSweep1083_unfold]
  exact excess_eq_zero h

theorem addSweep1083_mono_bal {b1 b2 o : Amount}
    (hb2 : Pos b2) (ho : Pos o) (h : ale b1 b2) :
    ale (addSweep1083 b1 o) (addSweep1083 b2 o) := by
  rw [addSweep1083_unfold, addSweep1083_unfold]
  exact excess_mono_left hb2 ho h

theorem addSweep1083_anti_oblig {b o1 o2 : Amount}
    (hb : Pos b) (ho1 : Pos o1) (h : ale o1 o2) :
    ale (addSweep1083 b o2) (addSweep1083 b o1) := by
  rw [addSweep1083_unfold, addSweep1083_unfold]
  exact excess_anti_right hb ho1 h

/-! ## 5. Section 113(2) provincial opting-out transfer (`CPP-113-2`) -/

private theorem optOutAmount113_unfold (c r b a : Amount) :
    optOutAmount113 c r b a = amountSub (amountAdd c r) (amountAdd b a) := rfl

theorem optOutAmount113_mono_contrib {c1 c2 r b a : Amount} (h : ale c1 c2) :
    ale (optOutAmount113 c1 r b a) (optOutAmount113 c2 r b a) := by
  rw [optOutAmount113_unfold, optOutAmount113_unfold]
  exact sub_mono_left (add_mono_left h)

theorem optOutAmount113_mono_ret {c r1 r2 b a : Amount} (h : ale r1 r2) :
    ale (optOutAmount113 c r1 b a) (optOutAmount113 c r2 b a) := by
  rw [optOutAmount113_unfold, optOutAmount113_unfold]
  exact sub_mono_left (add_mono_right h)

theorem optOutAmount113_anti_ben {c r b1 b2 a : Amount} (h : ale b1 b2) :
    ale (optOutAmount113 c r b2 a) (optOutAmount113 c r b1 a) := by
  rw [optOutAmount113_unfold, optOutAmount113_unfold]
  exact sub_anti_right (add_mono_left h)

theorem optOutAmount113_anti_admin {c r b a1 a2 : Amount} (h : ale a1 a2) :
    ale (optOutAmount113 c r b a2) (optOutAmount113 c r b a1) := by
  rw [optOutAmount113_unfold, optOutAmount113_unfold]
  exact sub_anti_right (add_mono_right h)

end CaLaw.Rules.CppAdminFinanceProperties
