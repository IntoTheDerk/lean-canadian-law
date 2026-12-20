import CaLaw.Rules.EtaAdminPenaltySpecialRegimes
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.EtaAdminPenaltySpecialRegimesProperties: the special
penalty formulas of Excise Tax Act ss. 285.02, 285.03 and 285.1,
proved over the full input range

Combination properties for the eta-admin-penalty-special-regimes
slice, stated on the slice's own evaluation functions and proved for
every input, using the property layer in CaLaw.Rules.Properties.

The claims the encoding makes:

1. s. 285.02: the penalty is never less than $250, nor less than 50%
   of the tax evaded, and it never falls as the tax evaded rises
   (falseInfo_ge_minimum, falseInfo_ge_half, falseInfo_mono).
2. s. 285.03(2): the penalty never exceeds 50% of the amount whose
   joint and several liability was sought to be avoided, nor $100,000
   plus the gross entitlements (avoidance_le_half, avoidance_le_cap).
3. s. 285.1(3)(a): the planner penalty is never less than $1,000, nor
   less than the gross entitlements (planner_ge_minimum,
   planner_ge_entitlements).
4. s. 285.1(5): the preparer penalty is never less than $1,000, and
   never more than the greater of $1,000 and $100,000 plus the gross
   compensation (preparer_ge_minimum, preparer_le_cap).
5. s. 285.1(14): the maximum payable for one statement is at least
   the total under each of s. 285.1(2) and (4) (both_ge_planner,
   both_ge_preparer).

Limits recorded: the fixed amounts of s. 285.01 and s. 285.1(3)(b)
carry no formula, so no property is claimed for them; the inputs
(tax evaded, the amount sought to be avoided, gross entitlements and
gross compensation after the s. 285.1(12) exclusions, net tax, tax
payable and rebates with and without the false statement) are
variables, and no property is claimed about how they are computed;
which paragraph of s. 285.01 or s. 285.1(3) applies is a condition,
not part of any formula.
-/

namespace CaLaw.Rules

open CaLaw.Rules.EtaAdminPenaltySpecialRegimes

/-! ## Two small facts about the maximum -/

private theorem etasp_le_max_left {a b : Amount} : ale a (amountMax a b) := by
  by_cases h1 : amountLe a b = true
  · rw [max_eq_right_of_le h1]
    exact (le_iff a b).mp h1
  · rw [max_eq_left_of_not_le h1]
    exact ale_refl a

private theorem etasp_le_max_right {a b : Amount} : ale b (amountMax a b) := by
  by_cases h1 : amountLe a b = true
  · rw [max_eq_right_of_le h1]
    exact ale_refl b
  · rw [max_eq_left_of_not_le h1]
    have h1' : ¬ ale a b := fun hh => h1 ((le_iff a b).mpr hh)
    exact Int.le_of_lt (lt_of_not_ale h1')

private theorem etasp_half_nonneg : ale (Amount.ofInt 0) ⟨50, 100⟩ := by
  unfold ale Amount.ofInt; decide

private theorem etasp_pos_half : Pos ⟨50, 100⟩ := by unfold Pos; decide

/-! ## The encoded formulas, as amount algebra -/

theorem falseInfo_eq (t : Amount) :
    falseInfoPenalty t = amountMax ⟨250, 1⟩ (amountMul ⟨50, 100⟩ t) := by rfl

theorem avoidance_eq (a e : Amount) :
    avoidancePlanningPenalty a e
      = amountMin (amountMul ⟨50, 100⟩ a) (amountAdd ⟨100000, 1⟩ e) := by rfl

theorem planner_eq (e : Amount) :
    plannerPenalty e = amountMax ⟨1000, 1⟩ e := by rfl

theorem preparer_eq (c nt ntT tp tpT rbT rb : Amount) :
    preparerPenalty c nt ntT tp tpT rbT rb
      = amountMax ⟨1000, 1⟩
          (amountMin (amountAdd ⟨100000, 1⟩ c)
            (amountMul ⟨50, 100⟩
              (amountAdd (amountAdd (amountExcess nt ntT) (amountExcess tp tpT))
                (amountExcess rbT rb)))) := by rfl

theorem both_eq (t2 t4 : Amount) :
    bothPenaltiesMaximum t2 t4 = amountMax t2 t4 := by rfl

/-! ## s. 285.02 -/

theorem falseInfo_ge_minimum (t : Amount) : ale ⟨250, 1⟩ (falseInfoPenalty t) := by
  rw [falseInfo_eq]; exact etasp_le_max_left

theorem falseInfo_ge_half (t : Amount) :
    ale (amountMul ⟨50, 100⟩ t) (falseInfoPenalty t) := by
  rw [falseInfo_eq]; exact etasp_le_max_right

theorem falseInfo_mono {t1 t2 : Amount} (p2 : Pos t2) (h : ale t1 t2) :
    ale (falseInfoPenalty t1) (falseInfoPenalty t2) := by
  rw [falseInfo_eq, falseInfo_eq]
  exact max_mono_right (pos_mul etasp_pos_half p2) (mul_mono_right etasp_half_nonneg h)

/-! ## s. 285.03(2) -/

theorem avoidance_le_half (a e : Amount) :
    ale (avoidancePlanningPenalty a e) (amountMul ⟨50, 100⟩ a) := by
  rw [avoidance_eq]; exact min_le_left

theorem avoidance_le_cap (a e : Amount) :
    ale (avoidancePlanningPenalty a e) (amountAdd ⟨100000, 1⟩ e) := by
  rw [avoidance_eq]; exact min_le_right

/-! ## s. 285.1(3)(a) -/

theorem planner_ge_minimum (e : Amount) : ale ⟨1000, 1⟩ (plannerPenalty e) := by
  rw [planner_eq]; exact etasp_le_max_left

theorem planner_ge_entitlements (e : Amount) : ale e (plannerPenalty e) := by
  rw [planner_eq]; exact etasp_le_max_right

/-! ## s. 285.1(5) -/

theorem preparer_ge_minimum (c nt ntT tp tpT rbT rb : Amount) :
    ale ⟨1000, 1⟩ (preparerPenalty c nt ntT tp tpT rbT rb) := by
  rw [preparer_eq]; exact etasp_le_max_left

theorem preparer_le_cap {c : Amount} (pc : Pos c) (nt ntT tp tpT rbT rb : Amount) :
    ale (preparerPenalty c nt ntT tp tpT rbT rb)
      (amountMax ⟨1000, 1⟩ (amountAdd ⟨100000, 1⟩ c)) := by
  rw [preparer_eq]
  have pcap : Pos (amountAdd ⟨100000, 1⟩ c) := pos_add (by unfold Pos; decide) pc
  exact max_mono_right pcap min_le_left

/-! ## s. 285.1(14) -/

theorem both_ge_planner (t2 t4 : Amount) : ale t2 (bothPenaltiesMaximum t2 t4) := by
  rw [both_eq]; exact etasp_le_max_left

theorem both_ge_preparer (t2 t4 : Amount) : ale t4 (bothPenaltiesMaximum t2 t4) := by
  rw [both_eq]; exact etasp_le_max_right

end CaLaw.Rules
