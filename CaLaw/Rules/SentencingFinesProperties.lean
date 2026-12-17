import CaLaw.Rules.SentencingFines
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.SentencingFinesProperties: the s. 734.8(1) penalty of the
Criminal Code, proved over the full input range

Combination properties for the cc-sentencing-dispositions-fines slice,
stated on the slice's own evaluation function and proved for every
input, using the property layer in CaLaw.Rules.Properties.

The claims the encoding makes:

1. s. 734.8(1): the penalty is the fine plus the costs and charges of
   committing and conveying the defaulter to prison (penalty_eq).
2. It never falls as the fine or the costs rise (penalty_mono_fine,
   penalty_mono_costs).
3. On nonnegative costs it is never less than the fine, and on a
   nonnegative fine never less than the costs (penalty_ge_fine,
   penalty_ge_costs).

Limits recorded: the s. 734(5)(a) default term (a fraction rounded down
to whole days, over eight times the provincial minimum hourly wage) and
the s. 734.8(2) proportional reduction carry no formula, because the
formula language has no division by a variable and no rounding, so no
property is claimed for them; the fine and the costs are variables, the
costs being set by provincial regulation under s. 734(7).
-/

namespace CaLaw.Rules

open CaLaw.Rules.SentencingFines

private theorem fines_pos_zero : Pos (Amount.ofInt 0) := by
  unfold Pos Amount.ofInt; decide

theorem penalty_eq (f c : Amount) : penaltyOf f c = amountAdd f c := by rfl

theorem penalty_mono_fine {f1 f2 : Amount} (c : Amount) (h : ale f1 f2) :
    ale (penaltyOf f1 c) (penaltyOf f2 c) := by
  rw [penalty_eq, penalty_eq]; exact add_mono_left h

theorem penalty_mono_costs (f : Amount) {c1 c2 : Amount} (h : ale c1 c2) :
    ale (penaltyOf f c1) (penaltyOf f c2) := by
  rw [penalty_eq, penalty_eq]; exact add_mono_right h

theorem penalty_ge_fine {f c : Amount} (pf : Pos f) (hc : ale (Amount.ofInt 0) c) :
    ale f (penaltyOf f c) := by
  rw [penalty_eq]
  exact ale_trans (pos_add pf fines_pos_zero)
    (ale_of_amountEq add_zero_amountEq).2 (add_mono_right hc)

theorem penalty_ge_costs {f c : Amount} (pc : Pos c) (hf : ale (Amount.ofInt 0) f) :
    ale c (penaltyOf f c) := by
  rw [penalty_eq]
  exact ale_trans (pos_add fines_pos_zero pc)
    (ale_of_amountEq zero_add_amountEq).2 (add_mono_left hf)

end CaLaw.Rules
