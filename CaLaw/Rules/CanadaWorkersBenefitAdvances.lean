import CaLaw.Rules.CanadaWorkersBenefit

namespace CaLaw.Rules.CanadaWorkersBenefit

/-- A month numbered from January (0) through December (11). -/
structure AdvanceMonth where
  year : Nat
  month : Fin 12
  deriving DecidableEq, Repr

def specifiedMonths (year : Nat) : List AdvanceMonth :=
  [⟨year, 6⟩, ⟨year, 9⟩, ⟨year + 1, 0⟩]

/-- The later-month finding is whether it is reasonable to conclude that
each later statutory amount would be under the threshold. -/
def smallAdvanceApplies (current : Amount) (laterExpectedSmall : Bool) : Bool :=
  let threshold := lookupAmount rule_CWB_122_72_2.amounts "small-payment threshold"
  !amountLe threshold current && laterExpectedSmall

/-- The particular month's amount followed by all later specified amounts.
An absent payment occupies its month with an amount of zero. -/
structure RemainingAdvances where
  current : Amount
  later : List Amount
  deriving DecidableEq, Repr

def consolidatedAdvance (remaining : RemainingAdvances) : Amount :=
  List.foldr amountAdd (d 0) (remaining.current :: remaining.later)

/-- After a full consolidation, the original ledger is still available for
subsection (3)'s own calculation. Other calculations see only the new payment. -/
structure AdvancePaymentView where
  original : RemainingAdvances
  deemedPaid : RemainingAdvances
  deriving DecidableEq, Repr

def applyAdvanceConsolidation (applies : Bool) (remaining : RemainingAdvances) :
    AdvancePaymentView :=
  ⟨remaining, if applies then
    ⟨consolidatedAdvance remaining, remaining.later.map (fun _ => d 0)⟩
  else remaining⟩

/-- Confinement days describe one qualifying kind of confinement period.
The date flags include equality with the first day where the text does. -/
structure AdvanceDisqualification where
  diedInYearBeforeJuly : Bool
  confinementDaysInYear : Nat
  confinementStartedByMonth : Bool
  ceasedResidenceInYearByMonth : Bool

def advanceDisqualified (facts : AdvanceDisqualification) : Bool :=
  let minimum := lookupAmount rule_CWB_122_72_5.amounts "prison confinement period"
  facts.diedInYearBeforeJuly ||
    (facts.confinementStartedByMonth && amountLe minimum (d facts.confinementDaysInYear)) ||
    facts.ceasedResidenceInYearByMonth

inductive AdvanceNoticeEvent where
  | death | lossOfResidence | confinement (daysInYear : Nat)
  deriving DecidableEq, Repr

inductive AdvanceNotifier where
  | individual | legalRepresentative
  deriving DecidableEq, Repr

structure AdvanceNotice where
  notifier : AdvanceNotifier
  deadlineMonth : AdvanceMonth
  deriving DecidableEq, Repr

/-- The first two flags are independent findings computed without subsection
(5). The partner finding uses the relationship at the preceding year-end.
The event month is in the relevant taxation year. The deadline is before
the end of the returned month. -/
def advanceNotice (individualWouldReceive partnerWouldReceive : Bool)
    (event : AdvanceNoticeEvent) (month : AdvanceMonth) : Option AdvanceNotice :=
  let minimum := lookupAmount rule_CWB_122_72_6.amounts "prison confinement period"
  let reportable := match event with
    | .death | .lossOfResidence => true
    | .confinement days => amountLe minimum (d days)
  let notifier := if event = .death then .legalRepresentative else .individual
  let next := if h : month.month.val + 1 < 12 then
    ⟨month.year, ⟨month.month.val + 1, h⟩⟩
  else ⟨month.year + 1, 0⟩
  if (individualWouldReceive || partnerWouldReceive) && reportable then
    some ⟨notifier, next⟩
  else none

/-- Select the eligible-spouse fact fed into the prior-year benefit
calculation for this month's advance. The disqualification flag comes
from subsection (5) for the spouse and for the same specified month. -/
def advanceUsesSpouse (hadEligibleSpouse spouseDisqualified : Bool) : Bool :=
  if spouseDisqualified then false else hadEligibleSpouse

/-- Apply the gate to the unconsolidated ledger and retain both views. -/
def advancePayments (remaining : RemainingAdvances) (laterExpectedSmall : Bool) :
    AdvancePaymentView :=
  applyAdvanceConsolidation (smallAdvanceApplies remaining.current laterExpectedSmall) remaining

/-- The caller recomputes the prior-year total under section 122.7 with the
supplied spouse fact, keeping any other relevant facts in the calculation. -/
def advanceWithSpouseRule (hadEligibleSpouse spouseDisqualified : Bool)
    (priorTotal : Bool → Amount) : Amount :=
  advanceMonthly (priorTotal (advanceUsesSpouse hadEligibleSpouse spouseDisqualified))

end CaLaw.Rules.CanadaWorkersBenefit
