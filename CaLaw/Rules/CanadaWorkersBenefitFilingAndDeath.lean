import CaLaw.Rules.CanadaWorkersBenefit

namespace CaLaw.Rules.CanadaWorkersBenefit

/-- Calendar year and zero-based calendar month of a known death. For a valid
calendar date, being after June 30 depends only on the month. -/
structure CwbDeathDate where
  year : Nat
  month : Fin 12
  deriving DecidableEq, Repr

def CwbDeathDate.afterJune (death : CwbDeathDate) : Bool :=
  6 ≤ death.month.val

/-- The result describes only the period from death through year-end.
The identifier is the Canadian place supplied for immediately before death. -/
structure CwbResidenceAfterDeath where
  canadianPlace : Option Nat
  deriving DecidableEq, Repr

def deemedResidenceAfterDeath (death : CwbDeathDate) (previousCanadianPlace : Option Nat) :
    Option CwbResidenceAfterDeath :=
  if death.afterJune then some ⟨previousCanadianPlace⟩ else none

def deemedAgeAfterDeath (death : CwbDeathDate) (birthYear : Nat) : Option Nat :=
  if death.afterJune then some (death.year - birthYear) else none

/-- Both facts concern the particular surviving person. The second concerns
that person's other relationships at year-end. -/
def deemedPartnerAfterDeath (death : CwbDeathDate)
    (cohabitedBeforeDeath survivorHasOtherPartner : Bool) : Bool :=
  death.afterJune && cohabitedBeforeDeath && !survivorHasOtherPartner

inductive CwbReturnKind where
  | ordinary
  | under70_2
  | under104_23
  | under128_2e
  | under150_4
  deriving DecidableEq, Repr

def countsAsCwbReturn (kind : CwbReturnKind)
    (required wouldBeRequiredIfTaxPayable : Bool) : Bool :=
  match kind with
  | .ordinary => required || wouldBeRequiredIfTaxPayable
  | _ => false

/-- Attribution under paragraph (12)(d) concerns an actual filing by the
deceased individual's legal representative. -/
def representativeFilingAttributed (death : CwbDeathDate) (legalRepresentativeFiled : Bool) :
    Bool :=
  legalRepresentativeFiled && death.afterJune

/-- Apply the return definition to a return filed by the individual or
attributed to the individual. These flags describe the same return in the
relevant year. Other attribution rules can be evaluated separately. -/
def cwbReturnFiled (kind : CwbReturnKind) (required wouldBeRequiredIfTaxPayable : Bool)
    (selfFiled : Bool) (death : Option CwbDeathDate) (legalRepresentativeFiled : Bool) : Bool :=
  let attributed := match death with
    | none => false
    | some date => representativeFilingAttributed date legalRepresentativeFiled
  (selfFiled || attributed) && countsAsCwbReturn kind required wouldBeRequiredIfTaxPayable

end CaLaw.Rules.CanadaWorkersBenefit
