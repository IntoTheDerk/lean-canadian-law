import CaLaw.Rules.CsfaLoansCertificatesLimits
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.CsfaLoansCertificatesLimitsProperties: the
certificate caps and the alternative payment costs, proved over
the full input range

Combination properties for the csfa-loans-certificates-limits
slice (CSFA ss. 12 to 14), stated on the slice's own encoded
formulas and proved for every input, using the property layer
in CaLaw.Rules.Properties.

The claims the encoding makes:

1. The s. 12(4) maximum for a full-time student never exceeds
   the prescribed amount for the province, and never exceeds
   the determined need multiplied by the prescribed percentage
   (cert_max12_le_prescribed, cert_max12_le_need_product). On
   nonnegative inputs it is itself nonnegative
   (cert_max12_nonneg).
2. Net costs and total program net costs, as determined under
   s. 14(6) with the s. 14(8) floor, are never negative
   (cert_net_costs_nonneg, cert_prog_costs_nonneg), and each is
   zero whenever its (C + D) side is at least its (A + B) side
   (cert_net_costs_eq_zero, cert_prog_costs_eq_zero).
3. The s. 14(4) alternative amount does not rise when the
   province's net costs rise (cert_alt_anti_net_costs), and
   does not fall when the 1990 net per capita base rises, on
   nonnegative population and escalator inputs
   (cert_alt_mono_base).

Limits recorded: the s. 14(5) escalator and the s. 14(6) net
per capita costs are quotients of two computed amounts; the
expression language has no division of one computed amount by
another, so neither carries a typed formula and no property is
stated over them. The s. 14(4) difference is bare, because the
text states no floor for the alternative amount, so no
nonnegativity property is claimed for it; its sign rests on
the quantities the Minister determines. The generated boundary
suite's cases do not discriminate this block's comparators,
because no encoded formula carries a literal threshold; the
discriminating evaluations of record are the slice's golden
cases (the prescribed cap binding, the need product binding,
the s. 14(8) floor binding).
-/

namespace CaLaw.Rules

open CaLaw.Rules.CsfaLoansCertificatesLimits

/-! ## The encoded formulas, as amount algebra -/

theorem cert_max12_eq (p n q : Amount) :
    evalExpr [("prescribedMaxFullTime", p), ("amountNeeded", n),
        ("prescribedPercentage", q)] (ruleFormula rule_CSFA_12_4)
      = amountMin p (amountMul n q) := rfl

theorem cert_net_costs_eq (a b c d : Amount) :
    evalExpr [("netCostsA", a), ("netCostsB", b), ("netCostsC", c),
        ("netCostsD", d)] (ruleFormula rule_CSFA_D_NET_COSTS)
      = amountExcess (amountAdd a b) (amountAdd c d) := rfl

theorem cert_prog_costs_eq (a b c d : Amount) :
    evalExpr [("progCostsA", a), ("progCostsB", b), ("progCostsC", c),
        ("progCostsD", d)] (ruleFormula rule_CSFA_D_TOTAL_PROG_NET_COSTS)
      = amountExcess (amountAdd a b) (amountAdd c d) := rfl

theorem cert_alt_eq (x m e c : Amount) :
    evalExpr [("npcBase1990", x), ("popProvince1824", m),
        ("escalatorProduct", e), ("netCostsProvince", c)]
        (ruleFormula rule_CSFA_14_4)
      = amountSub (amountMul x (amountMul m e)) c := rfl

/-! ## The s. 12(4) cap -/

theorem cert_max12_le_prescribed (p n q : Amount) :
    ale (evalExpr [("prescribedMaxFullTime", p), ("amountNeeded", n),
        ("prescribedPercentage", q)] (ruleFormula rule_CSFA_12_4)) p := by
  rw [cert_max12_eq]; exact min_le_left

theorem cert_max12_le_need_product (p n q : Amount) :
    ale (evalExpr [("prescribedMaxFullTime", p), ("amountNeeded", n),
        ("prescribedPercentage", q)] (ruleFormula rule_CSFA_12_4))
      (amountMul n q) := by
  rw [cert_max12_eq]; exact min_le_right

theorem cert_max12_nonneg {p n q : Amount}
    (hp : ale (Amount.ofInt 0) p) (hn : ale (Amount.ofInt 0) n)
    (hq : ale (Amount.ofInt 0) q) :
    ale (Amount.ofInt 0)
      (evalExpr [("prescribedMaxFullTime", p), ("amountNeeded", n),
        ("prescribedPercentage", q)] (ruleFormula rule_CSFA_12_4)) := by
  rw [cert_max12_eq]; exact min_nonneg hp (mul_nonneg hn hq)

/-! ## The s. 14(6) costs and the s. 14(8) floor -/

theorem cert_net_costs_nonneg (a b c d : Amount) :
    ale (Amount.ofInt 0)
      (evalExpr [("netCostsA", a), ("netCostsB", b), ("netCostsC", c),
        ("netCostsD", d)] (ruleFormula rule_CSFA_D_NET_COSTS)) := by
  rw [cert_net_costs_eq]; exact excess_nonneg

theorem cert_prog_costs_nonneg (a b c d : Amount) :
    ale (Amount.ofInt 0)
      (evalExpr [("progCostsA", a), ("progCostsB", b), ("progCostsC", c),
        ("progCostsD", d)]
        (ruleFormula rule_CSFA_D_TOTAL_PROG_NET_COSTS)) := by
  rw [cert_prog_costs_eq]; exact excess_nonneg

theorem cert_net_costs_eq_zero {a b c d : Amount}
    (h : ale (amountAdd a b) (amountAdd c d)) :
    amountEq (evalExpr [("netCostsA", a), ("netCostsB", b),
        ("netCostsC", c), ("netCostsD", d)]
        (ruleFormula rule_CSFA_D_NET_COSTS)) (Amount.ofInt 0) = true := by
  rw [cert_net_costs_eq]; exact excess_eq_zero h

theorem cert_prog_costs_eq_zero {a b c d : Amount}
    (h : ale (amountAdd a b) (amountAdd c d)) :
    amountEq (evalExpr [("progCostsA", a), ("progCostsB", b),
        ("progCostsC", c), ("progCostsD", d)]
        (ruleFormula rule_CSFA_D_TOTAL_PROG_NET_COSTS))
      (Amount.ofInt 0) = true := by
  rw [cert_prog_costs_eq]; exact excess_eq_zero h

/-! ## The s. 14(4) alternative amount -/

theorem cert_alt_anti_net_costs {x m e c1 c2 : Amount}
    (h : ale c1 c2) :
    ale (evalExpr [("npcBase1990", x), ("popProvince1824", m),
        ("escalatorProduct", e), ("netCostsProvince", c2)]
        (ruleFormula rule_CSFA_14_4))
      (evalExpr [("npcBase1990", x), ("popProvince1824", m),
        ("escalatorProduct", e), ("netCostsProvince", c1)]
        (ruleFormula rule_CSFA_14_4)) := by
  rw [cert_alt_eq, cert_alt_eq]; exact sub_anti_right h

/-- Amount multiplication commutes, by the commutativity of
    integer and natural multiplication on the components. -/
theorem cert_mul_comm (a b : Amount) :
    amountMul a b = amountMul b a := by
  cases a with | mk an ad =>
  cases b with | mk bn bd =>
  simp only [amountMul, Int.mul_comm an bn, Nat.mul_comm ad bd]

theorem cert_alt_mono_base {x1 x2 m e c : Amount}
    (hm : ale (Amount.ofInt 0) m) (he : ale (Amount.ofInt 0) e)
    (h : ale x1 x2) :
    ale (evalExpr [("npcBase1990", x1), ("popProvince1824", m),
        ("escalatorProduct", e), ("netCostsProvince", c)]
        (ruleFormula rule_CSFA_14_4))
      (evalExpr [("npcBase1990", x2), ("popProvince1824", m),
        ("escalatorProduct", e), ("netCostsProvince", c)]
        (ruleFormula rule_CSFA_14_4)) := by
  rw [cert_alt_eq, cert_alt_eq,
    cert_mul_comm x1 (amountMul m e), cert_mul_comm x2 (amountMul m e)]
  exact sub_mono_left (mul_mono_right (mul_nonneg hm he) h)

end CaLaw.Rules
