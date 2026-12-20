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

open CaLaw.Rules.OasPensionEligibilityAmount

/-- Observe both stages so the floor cannot mask incorrect indexation. -/
def pensionStages (previous ratio : Amount) : Amount × Amount :=
  let indexed := indexedFullMonthlyPension previous ratio
  (indexed, fullPensionRatchet indexed previous)

def pensionReference (previous ratio : Amount) : Amount × Amount :=
  let indexed := amountMul previous ratio
  (indexed, oasFloorReference indexed previous)

theorem pensionStages_eq_reference (previous ratio : Amount) :
    pensionStages previous ratio = pensionReference previous ratio := by
  exact Prod.ext rfl (ratchet_after_indexation_eq_reference previous ratio)

/-!
## Section 3(3): amount of a partial monthly pension

The reference side was written from the pinned text of s. 3(3) and
s. 3(4) (snapshot 855cdfc; see
semantic/interpretations/interp-oas-3-3-partial-pension-v1.json):

- FR s. 3(3): the partial pension "correspond aux n/40 du montant de
  la pleine pension", n being the total number of years of residence,
  rounded under subsection (4).
- EN s. 3(3): the partial pension "shall bear the same relation to"
  the full pension as the aggregate period of residence "bears to 40
  years".
- s. 3(4), both languages: the aggregate period is rounded down to a
  whole number of years, so n is a natural number.

Scope: this arithmetic only, over a supplied whole-year count and a
supplied full monthly pension. Whether a partial pension is payable
(s. 3(2)), how residence is counted and rounded, how the full pension
for the month is fixed (s. 2.1(1), s. 7) and the s. 7.1(3)
greatest-of selection are outside it.
-/

/-- Reference only, from the French text of s. 3(3): n/40 of the full
    monthly pension, as one exact fraction. The whole-year count `years`
    is the s. 3(4) rounded aggregate period and is an input here. This is
    written directly as numerator and denominator and does not call
    `evalExpr` or `amountMul`. -/
def partialPensionReference (years : Nat) (full : Amount) : Amount :=
  ⟨(years : Int) * full.num, 40 * full.den⟩

/-- The English text of s. 3(3) as a proportion, cross-multiplied so
    that no division by the full pension is needed: partial is to full
    as years is to 40 exactly when partial × 40 = years × full. -/
def bearsSameRelation (partialAmount full : Amount) (years : Nat) : Prop :=
  amountEq (amountMul partialAmount (Amount.ofInt 40))
    (amountMul (Amount.ofInt years) full) = true

/-- The correspondence theorem: the existing `partialMonthlyPension`
    evaluator, which evaluates the encoded s. 3(3) rule
    (`rule_OASP_3_3`, whose formula is
    `Expr.mul (Expr.rate ⟨1, 40⟩ (Expr.var "yearsResidedRounded")) (Expr.var "fullMonthlyPension")`),
    computes the independent reference for every whole-year count and
    every full pension amount. Both variables the formula reads are
    bound in the evaluator's environment, so the
    missing-variable-is-zero branch of `lookupAmount` is never reached.
    This is the proof the route B binding
    `calaw-oas-3-3-partial-pension` carries. -/
theorem partialMonthlyPension_eq_reference (years : Nat) (full : Amount) :
    partialMonthlyPension (Amount.ofInt years) full
      = partialPensionReference years full := by
  simp [partialMonthlyPension, partialPensionReference, ruleFormula,
    rule_OASP_3_3, evalExpr, lookupAmount, amountMul, Amount.ofInt]

/-- The two language versions agree: an amount stands in the English
    proportion to the full pension exactly when it has the same exact
    value as the French n/40 reference. No positivity assumption is
    needed for this identity; a positive denominator is what licenses
    reading either side as a rational value. -/
theorem bearsSameRelation_iff_reference (partialAmount full : Amount) (years : Nat) :
    bearsSameRelation partialAmount full years ↔
      amountEq partialAmount (partialPensionReference years full) = true := by
  simp [bearsSameRelation, partialPensionReference, amountEq, amountMul,
    Amount.ofInt, Int.natCast_mul, Int.mul_comm, Int.mul_left_comm]

/-- The evaluator's result therefore satisfies the English proportion. -/
theorem partialMonthlyPension_bearsSameRelation (years : Nat) (full : Amount) :
    bearsSameRelation (partialMonthlyPension (Amount.ofInt years) full) full years := by
  rw [bearsSameRelation_iff_reference, partialMonthlyPension_eq_reference]
  exact amountEq_refl _

-- Ten of forty years is a quarter of the full pension.
example : amountEq (partialPensionReference 10 ⟨700, 1⟩) ⟨175, 1⟩ = true := by decide
-- Nineteen fortieths of $727.67, kept exact (no rounding to cents).
example : amountEq (partialPensionReference 19 ⟨72767, 100⟩) ⟨1382573, 4000⟩ = true := by decide
-- Forty fortieths returns the full pension; zero years returns zero.
example : amountEq (partialPensionReference 40 ⟨72767, 100⟩) ⟨72767, 100⟩ = true := by decide
example : amountEq (partialPensionReference 0 ⟨72767, 100⟩) ⟨0, 1⟩ = true := by decide
-- An amount that is not n/40 of the full pension fails the proportion.
example : ¬ bearsSameRelation ⟨176, 1⟩ ⟨700, 1⟩ 10 := by
  unfold bearsSameRelation
  decide

end CaLaw.Semantics
