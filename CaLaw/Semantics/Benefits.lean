import CaLaw.Rules
import CaLaw.Rules.OasPensionEligibilityAmount
import CaLaw.Semantics.Amounts

/-!
# CaLaw.Semantics.Benefits: Old Age Security pilot (oas-pension)

Status: the s. 7(3) floor is BOUND (route B) at project revision
6d5088d. The pilot at ac31ac8 left it UNBOUND because the target
module did not exist then. The oas-pension-eligibility-amount
block has since been encoded (48 rules), and
`CaLaw.Rules.OasPensionEligibilityAmount.fullPensionRatchet` is
the evaluator that applies the encoded s. 7(3) rule. The theorem
below proves it computes exactly the reference interpretation.

The reference side was written from the pinned statutory text
(snapshot 855cdfc; see semantic/interpretations/oas-7.json):

- EN s. 7(3): the amount payable "shall be not less than" the
  amount payable for the preceding three-month period.
- FR s. 7(3): subsection (2) "ne s'applique pas" where the
  adjustment would decrease the pension, so the previous amount
  stands.

Both readings give the floor term below. Scope of the binding:
the s. 7(3) floor only, over the two amounts. The s. 7(2) CPI
ratio and the regulation-prescribed manner of adjustment are
inputs, not formalized; s. 7(4) and s. 7(5) are outside the
binding. See semantic/reports/oas-rebind.md.
-/
namespace CaLaw.Semantics

open CaLaw.Rules

/-- Reference only, from s. 7(3) EN and FR: the pension after the
    quarterly adjustment is the greater of the indexed amount and
    the previous amount. `indexed` is an input here; the s. 7(2)
    CPI ratio and the regulation-prescribed manner of adjustment
    are not formalized. -/
def oasFloorReference (indexed previous : Amount) : Amount :=
  amountMax indexed previous

/-- The correspondence theorem: the existing `fullPensionRatchet`
    evaluator, which evaluates the encoded s. 7(3) rule
    (`rule_OASP_7_3`, whose formula is
    `Expr.greater (Expr.var "indexedFullPension") (Expr.var "prevFullPension")`),
    computes the independent reference, for all inputs. Both
    variables the formula reads are bound in the evaluator's
    environment, so the missing-variable-is-zero branch of
    `lookupAmount` is never reached. This is the proof the
    route B binding `calaw-oas-7-3-floor` carries. -/
theorem fullPensionRatchet_eq_reference (indexed previous : Amount) :
    CaLaw.Rules.OasPensionEligibilityAmount.fullPensionRatchet indexed previous
      = oasFloorReference indexed previous := by
  unfold CaLaw.Rules.OasPensionEligibilityAmount.fullPensionRatchet
    oasFloorReference
    CaLaw.Rules.OasPensionEligibilityAmount.ruleFormula
    CaLaw.Rules.OasPensionEligibilityAmount.rule_OASP_7_3
    evalExpr lookupAmount
  rfl

/-- The s. 7(2) / s. 7(3) relationship at the Lean level, for the
    encoded formulas: applying the encoded s. 7(3) ratchet to the
    output of the encoded s. 7(2) indexation gives the reference
    floor applied to that same indexed amount. The encoded s. 7(2)
    formula is `prevFullPension * cpiRatio`, so the indexed amount
    here is `amountMul previous ratio`. What this does not cover:
    s. 7(4), which changes which adjustment quarter counts as the
    baseline after a CPI decrease, is a separate encoded rule and
    is not composed here. -/
theorem ratchet_after_indexation_eq_reference (previous ratio : Amount) :
    CaLaw.Rules.OasPensionEligibilityAmount.fullPensionRatchet
        (CaLaw.Rules.OasPensionEligibilityAmount.indexedFullMonthlyPension
          previous ratio)
        previous
      = oasFloorReference (amountMul previous ratio) previous := by
  rw [fullPensionRatchet_eq_reference]
  congr 1

end CaLaw.Semantics
