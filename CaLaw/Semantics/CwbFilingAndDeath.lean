import CaLaw.Rules.CanadaWorkersBenefitFilingAndDeath

namespace CaLaw.Semantics.CwbFilingAndDeath

open CaLaw.Rules.CanadaWorkersBenefit

def residenceReference (death : CwbDeathDate) (place : Option Nat) :
    Option CwbResidenceAfterDeath :=
  if death.month.val < 6 then none else some ⟨place⟩

theorem residence_eq (death : CwbDeathDate) (place : Option Nat) :
    deemedResidenceAfterDeath death place = residenceReference death place := by
  unfold deemedResidenceAfterDeath CwbDeathDate.afterJune residenceReference
  by_cases h : death.month.val < 6 <;> simp [h, Nat.not_le.mpr, Nat.le_of_not_gt]

def ageReference (death : CwbDeathDate) (birthYear : Nat) : Option Nat :=
  if death.month.val < 6 then none else some (death.year - birthYear)

theorem age_eq (death : CwbDeathDate) (birthYear : Nat) :
    deemedAgeAfterDeath death birthYear = ageReference death birthYear := by
  unfold deemedAgeAfterDeath CwbDeathDate.afterJune ageReference
  by_cases h : death.month.val < 6 <;> simp [h, Nat.not_le.mpr, Nat.le_of_not_gt]

def partnerReference (death : CwbDeathDate)
    (cohabitedBeforeDeath survivorHasOtherPartner : Bool) : Bool :=
  decide (death.month.val ≥ 6 ∧ cohabitedBeforeDeath = true ∧ survivorHasOtherPartner = false)

theorem partner_eq (death : CwbDeathDate)
    (cohabitedBeforeDeath survivorHasOtherPartner : Bool) :
    deemedPartnerAfterDeath death cohabitedBeforeDeath survivorHasOtherPartner =
      partnerReference death cohabitedBeforeDeath survivorHasOtherPartner := by
  cases cohabitedBeforeDeath <;> cases survivorHasOtherPartner <;>
    simp [deemedPartnerAfterDeath, CwbDeathDate.afterJune, partnerReference]

def filingAttributionReference (death : CwbDeathDate) (filed : Bool) : Bool :=
  decide (death.month.val ≥ 6 ∧ filed = true)

theorem filingAttribution_eq (death : CwbDeathDate) (filed : Bool) :
    representativeFilingAttributed death filed = filingAttributionReference death filed := by
  cases filed <;> simp [representativeFilingAttributed, CwbDeathDate.afterJune,
    filingAttributionReference]

def returnReference (kind : CwbReturnKind) (required wouldBeRequiredIfTaxPayable : Bool) :
    Bool :=
  decide (kind = .ordinary ∧ (required = true ∨ wouldBeRequiredIfTaxPayable = true))

theorem return_eq (kind : CwbReturnKind) (required wouldBeRequiredIfTaxPayable : Bool) :
    countsAsCwbReturn kind required wouldBeRequiredIfTaxPayable =
      returnReference kind required wouldBeRequiredIfTaxPayable := by
  cases kind <;> cases required <;> cases wouldBeRequiredIfTaxPayable <;> rfl

private def june : CwbDeathDate := ⟨2026, 5⟩
private def july : CwbDeathDate := ⟨2026, 6⟩

example : deemedResidenceAfterDeath june (some 42) = none := by decide
example : deemedResidenceAfterDeath july (some 42) = some ⟨some 42⟩ := by decide
example : deemedAgeAfterDeath july 2007 = some 19 := by decide
example : deemedPartnerAfterDeath july true true = false := by decide
example : cwbReturnFiled .ordinary false true false (some july) true = true := by decide
example : cwbReturnFiled .ordinary true true false (some june) true = false := by decide
example : cwbReturnFiled .under70_2 true true false (some july) true = false := by decide
example : cwbReturnFiled .under104_23 true true true none false = false := by decide
example : cwbReturnFiled .under128_2e true true true none false = false := by decide
example : cwbReturnFiled .under150_4 true true true none false = false := by decide

end CaLaw.Semantics.CwbFilingAndDeath
