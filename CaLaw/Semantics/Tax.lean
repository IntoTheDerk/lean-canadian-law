import CaLaw.Rules.CanadaWorkersBenefit
import CaLaw.Semantics.Amounts
import CaLaw.Semantics.Conditions

/-!
# CaLaw.Semantics.Tax: the Canada Workers Benefit pilot (ita-cwb)

Consumer-owned semantic adapter for Semantica Part II, Pilot A.

The reference function below was written from the statutory text
of Income Tax Act s. 122.7(2) (pinned snapshot 855cdfc, EN and FR,
see semantic/interpretations/ita-122.7-2.json), not by translating
the Lean formula back:

- A, single branch: the lesser of $1,395 and 27% of the amount, if
  any, by which working income exceeds $3,000.
- B, single branch: 15% of the amount, if any, by which adjusted
  net income exceeds $22,944.
- Deemed paid: A - B, as "the amount, if any" (floored at zero).

The theorem then proves the existing evaluator,
`benefit2Single`, computes exactly this reference on the actual
encoded rule's formula. Scope: this arithmetic only. Eligibility,
s. 122.7(5), filing, and the disability supplement are not in
scope; see semantic/reports/ita-cwb.md.
-/
namespace CaLaw.Semantics

open CaLaw.Rules

/-- The independent reference for s. 122.7(2), single branch,
    written from the statutory text. Dollars; exact amounts. -/
def cwbSingleReference (wi ani : Amount) : Amount :=
  amountExcess
    (amountMin ⟨1395, 1⟩ (amountMul ⟨27, 100⟩ (amountExcess wi ⟨3000, 1⟩)))
    (amountMul ⟨15, 100⟩ (amountExcess ani ⟨22944, 1⟩))

/-- The correspondence theorem: the existing `benefit2Single`
    evaluator computes the independent reference, for all inputs.
    This is the proof the route B binding
    `calaw-cwb-122.7-2-single-arithmetic` carries. -/
theorem benefit2Single_eq_reference (wi ani : Amount) :
    benefit2Single wi ani = cwbSingleReference wi ani := by
  unfold benefit2Single cwbSingleReference ruleFormula
    rule_CWB_122_7_2_single evalExpr lookupAmount env4
  rfl

/-- Environment completeness for the pilot formula: every
    variable the encoded s. 122.7(2) single formula reads is bound
    in `env4`. The missing-variable-is-zero branch of
    `lookupAmount` is therefore never reached by this evaluation,
    and the binding does not rely on that convention. The spouse
    variables are bound to zero by `env4` itself; the single
    formula does not read them (its vars are `wi` and `ani`). -/
theorem env4_complete_for_single (wi ani : Amount) :
    (varsOf (ruleFormula rule_CWB_122_7_2_single)).all
      (fun n => ((env4 wi (d 0) ani (d 0)).map Prod.fst).contains n) = true := by
  rfl

end CaLaw.Semantics