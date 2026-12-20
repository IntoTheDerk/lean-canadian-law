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

/-- A(b) and B(b) use household totals. With no eligible spouse the
caller supplies zero for both spouse inputs. -/
def cwbFamilyReference (wi wiS ani aniS : Amount) : Amount :=
  let a := amountMin ⟨2403, 1⟩
    (amountMul ⟨27, 100⟩ (amountExcess (amountAdd wi wiS) ⟨3000, 1⟩))
  let b := amountMul ⟨15, 100⟩ (amountExcess (amountAdd ani aniS) ⟨26177, 1⟩)
  amountExcess a b

theorem benefit2Family_eq_reference (wi wiS ani aniS : Amount) :
    benefit2Family wi wiS ani aniS = cwbFamilyReference wi wiS ani aniS := by
  rfl

theorem env4_complete_for_family (wi wiS ani aniS : Amount) :
    (varsOf (ruleFormula rule_CWB_122_7_2_family)).all
      (fun n => ((env4 wi wiS ani aniS).map Prod.fst).contains n) = true := by
  rfl

/-- C under subsection (3) depends only on the claimant's working income. -/
def cwbDisabilityAddition (wi : Amount) : Amount :=
  amountMin ⟨720, 1⟩ (amountMul ⟨27, 100⟩ (amountExcess wi ⟨1150, 1⟩))

def cwbSuppSingleReference (wi ani : Amount) : Amount :=
  amountExcess (cwbDisabilityAddition wi)
    (amountMul ⟨15, 100⟩ (amountExcess ani ⟨32244, 1⟩))

def cwbSuppFamilyReference (wi ani aniS : Amount) : Amount :=
  amountExcess (cwbDisabilityAddition wi)
    (amountMul ⟨15, 100⟩ (amountExcess (amountAdd ani aniS) ⟨42197, 1⟩))

def cwbSuppSpouseReference (wi ani aniS : Amount) : Amount :=
  amountExcess (cwbDisabilityAddition wi)
    (amountMul ⟨75, 1000⟩ (amountExcess (amountAdd ani aniS) ⟨42197, 1⟩))

theorem supp3Single_eq_reference (wi ani : Amount) :
    supp3Single wi ani = cwbSuppSingleReference wi ani := rfl

theorem supp3Family_eq_reference (wi wiS ani aniS : Amount) :
    supp3Family wi wiS ani aniS = cwbSuppFamilyReference wi ani aniS := rfl

theorem supp3SpouseDTC_eq_reference (wi wiS ani aniS : Amount) :
    supp3SpouseDTC wi wiS ani aniS = cwbSuppSpouseReference wi ani aniS := rfl

/-- Given the income of the selected person, subtract their working income
    up to $14,000 and floor the result at zero. -/
def cwbSecondaryEarnerReference (ani wi : Amount) : Amount :=
  amountExcess ani (amountMin wi ⟨14000, 1⟩)

def deemedAniClaimant (ani wi : Amount) : Amount :=
  evalExpr [("ani", ani), ("wi", wi)] (ruleFormula rule_CWB_122_7_1_3a)

theorem deemedAniClaimant_eq_reference (ani wi : Amount) :
    deemedAniClaimant ani wi = cwbSecondaryEarnerReference ani wi := rfl

theorem deemedAniSpouse_eq_reference (aniS wiS : Amount) :
    deemedAniSpouse aniS wiS = cwbSecondaryEarnerReference aniS wiS := rfl

def cwbAdvanceReference (prev : Amount) : Amount :=
  amountMul ⟨1, 6⟩ prev

theorem advanceMonthly_eq_reference (prev : Amount) :
    advanceMonthly prev = cwbAdvanceReference prev := rfl

/-- The age, partner and parent conditions are alternatives. The residency
    and exclusion gates apply to the entire disjunction. -/
def cwbEligibleReference (t : Taxpayer) : Bool :=
  (t.residency == .residentThroughout) && !t.ineligibleIndividual &&
    (decide (t.ageAtYearEnd ≥ 19) || t.hasCohabitingSpouseOrPartner ||
      t.isParentOfResidentChild)

theorem eligibleIndividual_eq_reference (t : Taxpayer) :
    condHolds rule_CWB_D_EIND t = cwbEligibleReference t := by
  let resident := t.residency == .residentThroughout
  let allowed := !t.ineligibleIndividual
  let adult := decide (19 ≤ t.ageAtYearEnd)
  let partner := t.hasCohabitingSpouseOrPartner
  let parent := t.isParentOfResidentChild
  change (allowed && (resident && (adult || (partner || parent)))) =
    (resident && allowed && (adult || partner || parent))
  rw [← Bool.and_assoc, Bool.and_comm allowed resident, Bool.or_assoc]

/-- Common eligibility, filing and disability gates in subsection (3).
    The taxpayer fields carry the corresponding statutory findings. -/
def cwbDisabilityClaimant (t : Taxpayer) : Bool :=
  cwbEligibleReference t && (t.filesReturn && t.mayDeductDisabilityAmount)

theorem supp3Single_condition (t : Taxpayer) :
    condHolds rule_CWB_122_7_3a t =
      (cwbEligibleReference t &&
        (t.filesReturn && (t.mayDeductDisabilityAmount &&
          (!t.hasEligibleSpouse && !t.hasEligibleDependant)))) := by
  rw [← eligibleIndividual_eq_reference]
  rfl

theorem supp3Family_condition (t : Taxpayer) :
    condHolds rule_CWB_122_7_3b t =
      (cwbEligibleReference t &&
        (t.filesReturn && (t.mayDeductDisabilityAmount &&
          ((t.hasEligibleSpouse && !t.spouseMayDeductDisabilityAmount) ||
            t.hasEligibleDependant)))) := by
  rw [← eligibleIndividual_eq_reference]
  rfl

theorem supp3SpouseDTC_condition (t : Taxpayer) :
    condHolds rule_CWB_122_7_3c t =
      (cwbEligibleReference t &&
        (t.filesReturn && (t.mayDeductDisabilityAmount &&
          (t.hasEligibleSpouse && t.spouseMayDeductDisabilityAmount)))) := by
  rw [← eligibleIndividual_eq_reference]
  rfl

/-- On the literal branches, a claimant can satisfy both tests. This
    statement records the overlap without assigning branch priority. -/
theorem cwbDisabilityOverlap (t : Taxpayer) :
    (condHolds rule_CWB_122_7_3b t && condHolds rule_CWB_122_7_3c t) =
      (cwbDisabilityClaimant t && t.hasEligibleDependant &&
        t.hasEligibleSpouse && t.spouseMayDeductDisabilityAmount) := by
  rw [supp3Family_condition, supp3SpouseDTC_condition]
  unfold cwbDisabilityClaimant
  cases cwbEligibleReference t <;> cases t.filesReturn <;>
    cases t.mayDeductDisabilityAmount <;> cases t.hasEligibleDependant <;>
    cases t.hasEligibleSpouse <;> cases t.spouseMayDeductDisabilityAmount <;> rfl

theorem supp3Single_branch_and_amount (wi ani : Amount) (t : Taxpayer) :
    (supp3Single wi ani = cwbSuppSingleReference wi ani) ∧
    (condHolds rule_CWB_122_7_3a t =
      (cwbEligibleReference t && (t.filesReturn && (t.mayDeductDisabilityAmount && (!t.hasEligibleSpouse && !t.hasEligibleDependant))))) :=
  And.intro (supp3Single_eq_reference wi ani) (supp3Single_condition t)

theorem supp3Family_branch_and_amount (wi wiS ani aniS : Amount) (t : Taxpayer) :
    (supp3Family wi wiS ani aniS = cwbSuppFamilyReference wi ani aniS) ∧
    (condHolds rule_CWB_122_7_3b t =
      (cwbEligibleReference t && (t.filesReturn && (t.mayDeductDisabilityAmount && ((t.hasEligibleSpouse && !t.spouseMayDeductDisabilityAmount) || t.hasEligibleDependant))))) :=
  And.intro (supp3Family_eq_reference wi wiS ani aniS) (supp3Family_condition t)

theorem supp3SpouseDTC_branch_and_amount (wi wiS ani aniS : Amount) (t : Taxpayer) :
    (supp3SpouseDTC wi wiS ani aniS = cwbSuppSpouseReference wi ani aniS) ∧
    (condHolds rule_CWB_122_7_3c t =
      (cwbEligibleReference t && (t.filesReturn && (t.mayDeductDisabilityAmount && (t.hasEligibleSpouse && t.spouseMayDeductDisabilityAmount))))) :=
  And.intro (supp3SpouseDTC_eq_reference wi wiS ani aniS) (supp3SpouseDTC_condition t)

end CaLaw.Semantics
