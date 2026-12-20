import LawLib.Deontic.KD
import LawLib.Reasoning.Defeasible
import LawLib.Temporal

/-! Canada Labour Code s. 230. All findings are supplied, including whether
the regulation displaces deeming. See semantic/labour.md for the domain. -/
namespace CaLaw.Labour
open LawLib

structure Employment where
  terminated : Bool
  laidOff : Bool
  exceptionApplies : Option Bool

/-- A strict termination fact survives defeat of the layoff default.
    Unknown applicability withholds the default, without asserting its opposite. -/
def terminationQuery (q : Employment) : Defeasible.Query :=
  let goal : Defeasible.Literal := ⟨2, true⟩
  let facts := (if q.terminated then [goal] else []) ++
    (if q.laidOff && q.exceptionApplies.isSome then [⟨0, true⟩] else []) ++
    (if q.exceptionApplies == some true then [⟨1, true⟩] else [])
  ⟨facts, [⟨1, .defaultRule, [⟨0, true⟩], goal⟩,
           ⟨2, .defeater, [⟨1, true⟩], Defeasible.opposite goal⟩], [], goal⟩

def covered (q : Employment) : Bool := Defeasible.check (terminationQuery q)

def termination (q : Employment) : Prop :=
  q.terminated = true ∨ (q.laidOff = true ∧ q.exceptionApplies = some false)

theorem covered_iff (q : Employment) : termination q ↔ covered q = true := by
  unfold termination
  rcases q with ⟨a,b,c⟩
  cases c with
  | none => cases a <;> cases b <;> decide
  | some x => cases a <;> cases b <;> cases x <;> decide

/-- Completed consecutive months. None means no modelled tier. -/
def minimumWeeks (months : Nat) : Option Nat :=
  if months < 3 then none else some (min 8 (max 2 (months / 12)))

structure Period where
  months : Nat
  weeks : Nat

def matchesTier (q : Period) : Bool := minimumWeeks q.months == some q.weeks

def schedule (q : Period) : Prop :=
  (3 ≤ q.months ∧ q.months < 36 ∧ q.weeks = 2) ∨
  (36 ≤ q.months ∧ q.months < 48 ∧ q.weeks = 3) ∨
  (48 ≤ q.months ∧ q.months < 60 ∧ q.weeks = 4) ∨
  (60 ≤ q.months ∧ q.months < 72 ∧ q.weeks = 5) ∨
  (72 ≤ q.months ∧ q.months < 84 ∧ q.weeks = 6) ∨
  (84 ≤ q.months ∧ q.months < 96 ∧ q.weeks = 7) ∨
  (96 ≤ q.months ∧ q.weeks = 8)

theorem tier_iff (q : Period) : schedule q ↔ matchesTier q = true := by
  unfold matchesTier minimumWeeks schedule
  split <;> simp <;> omega

structure Offer where
  employment : Employment
  months : Nat
  writtenNoticeWeeks : Nat
  regularPayWeeks : Nat

/-- The actual world records credited performance. Only the ideal world
    is accessible. The obligation concerns the disjunction of alternatives. -/
def duty (performed : Bool) : Deontic.KD.Query :=
  ⟨⟨[0,1], fun _ v => v == 1⟩, 0, fun v => v == 1 || performed⟩

def violation (q : Offer) : Bool :=
  covered q.employment && (minimumWeeks q.months).any fun n =>
    let model := duty (decide (n ≤ q.writtenNoticeWeeks + q.regularPayWeeks))
    Deontic.KD.valid model && Deontic.KD.violated model

def shortfall (q : Offer) : Prop :=
  termination q.employment ∧ ∃ n, schedule ⟨q.months, n⟩ ∧
    ¬ (n ≤ q.writtenNoticeWeeks ∨ n ≤ q.regularPayWeeks ∨
       n ≤ q.writtenNoticeWeeks + q.regularPayWeeks)

private theorem violationModel (b : Bool) :
    (Deontic.KD.valid (duty b) && Deontic.KD.violated (duty b)) = !b := by
  cases b <;> decide

theorem violation_iff (q : Offer) : shortfall q ↔ violation q = true := by
  simp [shortfall, covered_iff, tier_iff, matchesTier, violation, violationModel,
        Option.any_eq_true]
  intro _
  constructor
  · rintro ⟨n,e,_,_,l⟩
    exact ⟨n,e,l⟩
  · rintro ⟨n,e,l⟩
    exact ⟨n,e,by omega,by omega,l⟩

inductive Route where
  | notice
  | wages
  | combination (noticeDay : Nat)

/-- Dates use an arbitrary origin at least 14 days before termination.
    A combination notice day must be on or before termination. -/
structure Statement where
  fortnightBefore : Nat
  route : Route
  now : Nat
  delivered : Option Nat

def due (q : Statement) : Nat :=
  match q.route with
  | .notice => q.fortnightBefore
  | .wages => q.fortnightBefore + 14
  | .combination d => max q.fortnightBefore d

def window (q : Statement) : Temporal.Query :=
  ⟨0, q.fortnightBefore + 15, q.now, due q, q.delivered, true⟩

def missed (q : Statement) : Bool :=
  decide (due q ≤ q.fortnightBefore + 14) && Temporal.check (window q)

def late (q : Statement) : Prop :=
  let after := fun d => d < q.now ∧ ¬ ∃ t, q.delivered = some t ∧ t ≤ d
  match q.route with
  | .notice => after q.fortnightBefore
  | .wages => after (q.fortnightBefore + 14)
  | .combination d => d ≤ q.fortnightBefore + 14 ∧
      (if d + 14 > q.fortnightBefore + 14 then after d else after q.fortnightBefore)

theorem missed_iff (q : Statement) : late q ↔ missed q = true := by
  rcases q with ⟨f,r,n,t⟩
  cases r <;> cases t <;>
    simp [missed, ← Temporal.correct, Temporal.holds, Temporal.valid,
          Temporal.cutoff, window, due, late] <;> first | omega | split <;> omega

-- One week of notice plus two weeks of wages for three years of service.
example : violation ⟨⟨false,true,some false⟩,36,1,2⟩ = false := by decide
example : violation ⟨⟨false,true,some false⟩,36,1,1⟩ = true := by decide
example : violation ⟨⟨false,true,some true⟩,36,1,1⟩ = false := by decide
example : violation ⟨⟨true,true,some true⟩,36,1,1⟩ = true := by decide
example : covered ⟨false,true,none⟩ = false := by decide
example : minimumWeeks 2 = none := by decide
example : minimumWeeks 3 = some 2 := by decide
example : minimumWeeks 120 = some 8 := by decide
example : missed ⟨16,.combination 23,30,some 23⟩ = false := by decide
example : missed ⟨16,.combination 23,30,some 24⟩ = true := by decide
example : missed ⟨16,.combination 16,17,none⟩ = true := by decide
example : missed ⟨16,.wages,30,none⟩ = false := by decide
example : missed ⟨16,.wages,31,none⟩ = true := by decide
example : missed ⟨16,.notice,17,some 17⟩ = true := by decide
end CaLaw.Labour
