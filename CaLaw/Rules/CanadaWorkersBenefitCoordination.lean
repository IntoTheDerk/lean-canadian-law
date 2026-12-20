import CaLaw.Rules.CanadaWorkersBenefit

namespace CaLaw.Rules.CanadaWorkersBenefit

/-- The legal restriction can be inapplicable, determined, or awaiting
a valid designation. An invalid supplied identifier is reported separately. -/
inductive ClaimRestriction where
  | inapplicable
  | only (claimant : Nat)
  | awaitingDesignation
  | invalidSelection
  deriving DecidableEq, Repr

/-- The ordinary claimant result is supplied independently of the restriction. -/
def ClaimRestriction.eligible (restriction : ClaimRestriction) (claimant : Nat)
    (ordinary : Bool) : Option Bool :=
  match restriction with
  | .inapplicable => some ordinary
  | .only selected => some (ordinary && selected == claimant)
  | .awaitingDesignation | .invalidSelection => if ordinary then none else some false

def selectedClaimant (candidates : List Nat) (selection : Option Nat) :
    ClaimRestriction :=
  match selection with
  | none => .awaitingDesignation
  | some n => if candidates.contains n then .only n else .invalidSelection

def multipleCandidates (candidates : List Nat) : Bool :=
  match candidates with
  | [] => false
  | first :: rest => rest.any (· != first)

/-- Subsection (5) concerns the base benefit. The candidate pair contains
the two eligible individuals before subsection (5) and is supplied only
when they meet its eligible-spouse condition. -/
def baseBenefitClaimant (couple : Option (Nat × Nat)) (agreement designation : Option Nat) :
    ClaimRestriction :=
  match couple with
  | none => .inapplicable
  | some (first, second) =>
    if first == second then .inapplicable
    else selectedClaimant [first, second] (agreement.or designation)

/-- Subsection (10) applies to one child for both the base benefit and
the supplement. Candidates are the otherwise eligible claimants for
that child. Repeating an identifier does not create a second claimant. -/
def dependantClaimant (candidates : List Nat) (agreement designation : Option Nat) :
    ClaimRestriction :=
  if multipleCandidates candidates then
    selectedClaimant candidates (agreement.or designation)
  else .inapplicable

/-- The reference within subsection (11) itself stays untouched. -/
def bankruptcyReferenceYear (ordinaryYear : TaxYear) (bankruptcyYear : Option Nat)
    (withinSubsection11 : Bool) : TaxYear :=
  if withinSubsection11 then ordinaryYear
  else bankruptcyYear.map (fun year => ⟨year⟩) |>.getD ordinaryYear

structure CwbIncomeTotals where
  workingIncome : Amount
  adjustedNetIncome : Amount
  deriving DecidableEq, Repr

/-- The January 1 period is supplied when subsection (11) applies.
The final period ends on December 31. Each amount is supplied before
the subsection (11) addition. -/
def bankruptcyIncomeTotals (yearEnd : CwbIncomeTotals)
    (januaryPeriod : Option CwbIncomeTotals) : CwbIncomeTotals :=
  match januaryPeriod with
  | none => yearEnd
  | some earlier =>
    ⟨amountAdd yearEnd.workingIncome earlier.workingIncome,
      amountAdd yearEnd.adjustedNetIncome earlier.adjustedNetIncome⟩

end CaLaw.Rules.CanadaWorkersBenefit
