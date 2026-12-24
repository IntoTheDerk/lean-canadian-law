import CaLaw.Rules.CcMailProperty

/-!
# Criminal Code sections 345 and 356: mail conveyances and mail property

Each of the eleven generated rules in the `cc-mail-property` block stores one
typed condition. An evaluator below runs the condition stored in the generated
rule, so a rule whose condition is changed or removed no longer satisfies its
theorem. Each reference is written from the bilingual statute text over the
raw fact fields, and the theorem states that the two agree on every case.

The English and French versions of paragraph 356(1)(a.1) can be read
differently. In English, "a copy of" most naturally attaches to the Canada
Post lock key only, so an original key to a mail receptacle is caught. In
French, "une copie d'une clef ... ou d'une clef ..." attaches "copie" to both
kinds of key. The rules that do not depend on (a.1) are proved for an
arbitrary reading. The rules that do depend on it, (a.1) itself, subsection
(1) and both penalty paragraphs of subsection (3), get one correspondence per
reading. The file takes no position on which reading a court would adopt.

What the case type cannot express is listed at the end of the file.
-/

namespace CaLaw.Semantics.CcMailPropertyMeaning

open CaLaw.Rules

/-- The facts of a case together with the reading of paragraph (a.1) under
    which the generated condition is evaluated. -/
structure Input where
  facts : MailPropertyCase
  reading : MailKeyCopyReading

/-- The derived `==` on custody stages agrees with equality. Used to
    simplify the generated conditions. -/
theorem custodyStage_beq (a b : MailCustodyStage) : (a == b) = decide (a = b) := by
  cases a <;> cases b <;> rfl

/-- The derived `==` on readings agrees with equality. -/
theorem keyCopyReading_beq (a b : MailKeyCopyReading) : (a == b) = decide (a = b) := by
  cases a <;> cases b <;> rfl

/-! ## Custody of a postal item as an ordered sequence

Subparagraph 356(1)(a)(i) describes a window in time. The reference states it
as an ordering of stages, where the generated code lists the two stages that
fall inside the window. -/

/-- Position of a custody stage in the life of a postal item: 0 before deposit
    at a post office, 1 after deposit and before delivery, 2 after delivery
    and before receipt, 3 once the addressee or a person reasonably considered
    authorized by the addressee has possession. An unspecified stage is no
    finding and has no position. -/
def custodyPosition : MailCustodyStage → Option Nat
  | .unspecified => none
  | .beforeDeposit => some 0
  | .depositedBeforeDelivery => some 1
  | .deliveredBeforeReceipt => some 2
  | .receivedByAddresseeOrAuthorizedPerson => some 3

/-- Position at which the item has been deposited at a post office. -/
def depositPosition : Nat := 1

/-- Position at which the addressee or an authorized person has possession. -/
def receiptPosition : Nat := 3

/-- "after it is deposited at a post office and before it is delivered, or
    after it is delivered but before it is in the possession of the addressee
    or of a person who may reasonably be considered to be authorized by the
    addressee to receive mail". The two branches together cover every found
    stage from deposit up to, but not including, receipt. -/
def withinProtectedCustody (stage : MailCustodyStage) : Prop :=
  ∃ position, custodyPosition stage = some position ∧
    depositPosition ≤ position ∧ position < receiptPosition

/-! ## Section 345: stopping a mail conveyance -/

namespace CC_345

def evaluate (x : Input) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_345.mailPropertyCond.any
    (MailPropertyCond.eval x.facts x.reading)

/-- "stops a mail conveyance with intent to rob or search it" / "arrête un
    transport du courrier avec l'intention de le voler ou de le fouiller". -/
def reference (x : Input) : Prop :=
  x.facts.stopsMailConveyance = true ∧
    (x.facts.intendsToRobConveyance = true ∨ x.facts.intendsToSearchConveyance = true)

theorem correct (x : Input) : reference x ↔ evaluate x = true := by
  simp [reference, evaluate, CaLaw.Rules.CcMailProperty.rule_CC_345, MailPropertyCond.eval]

end CC_345

/-! ## Paragraph 356(1)(a): theft -/

namespace CC_356_1_A_I

def evaluate (x : Input) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_I.mailPropertyCond.any
    (MailPropertyCond.eval x.facts x.reading)

/-- "steals anything sent by post, after it is deposited at a post office and
    ... before it is in the possession of the addressee or of a person who may
    reasonably be considered to be authorized by the addressee to receive
    mail" / "vole une chose envoyée par la poste, après son dépôt ...". -/
def reference (x : Input) : Prop :=
  x.facts.stealsItem = true ∧ x.facts.itemSentByPost = true ∧
    withinProtectedCustody x.facts.custodyStage

theorem correct (x : Input) : reference x ↔ evaluate x = true := by
  rcases x with ⟨facts, reading⟩
  cases h : facts.custodyStage <;>
    simp [reference, evaluate, withinProtectedCustody, custodyPosition, depositPosition,
      receiptPosition, CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_I, MailPropertyCond.eval,
      MailPropertyCase.stealsPostalItem, custodyStage_beq, h]

end CC_356_1_A_I

namespace CC_356_1_A_II

def evaluate (x : Input) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_II.mailPropertyCond.any
    (MailPropertyCond.eval x.facts x.reading)

/-- "steals a bag, sack or other container or covering in which mail is
    conveyed, whether or not it contains mail". Whether the container holds
    mail is not asked, as the text directs. -/
def reference (x : Input) : Prop :=
  x.facts.stealsItem = true ∧ x.facts.isMailConveyingContainerOrCovering = true

theorem correct (x : Input) : reference x ↔ evaluate x = true := by
  simp [reference, evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_II,
    MailPropertyCond.eval, MailPropertyCase.stealsMailContainer]

end CC_356_1_A_II

namespace CC_356_1_A_III

def evaluate (x : Input) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_III.mailPropertyCond.any
    (MailPropertyCond.eval x.facts x.reading)

/-- "steals a key suited to a lock adopted for use by the Canada Post
    Corporation" / "une clef correspondant à un cadenas ou à une serrure
    adoptés pour l'usage de la Société canadienne des postes". A key to a
    mail receptacle is not named here. -/
def reference (x : Input) : Prop :=
  x.facts.stealsItem = true ∧ x.facts.isKeySuitedToCanadaPostLock = true

theorem correct (x : Input) : reference x ↔ evaluate x = true := by
  simp [reference, evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_III,
    MailPropertyCond.eval, MailPropertyCase.stealsCanadaPostKey]

end CC_356_1_A_III

/-! ## Paragraph 356(1)(a.1): keys, under each reading -/

namespace CC_356_1_A1_en

def evaluate (x : MailPropertyCase) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_1_A1.mailPropertyCond.any
    (MailPropertyCond.eval x .english)

/-- "with intent to commit an offence under paragraph (a), makes, possesses or
    uses a copy of a key suited to a lock adopted for use by the Canada Post
    Corporation, or a key suited to obtaining access to a receptacle or device
    provided for the receipt of mail". "Copy" is attached to the lock key only. -/
def reference (x : MailPropertyCase) : Prop :=
  x.intendsParagraphAOffence = true ∧ x.makesPossessesOrUsesKey = true ∧
    ((x.keyIsCopy = true ∧ x.isKeySuitedToCanadaPostLock = true) ∨
      x.isKeySuitedToMailReceptacleOrDevice = true)

theorem correct (x : MailPropertyCase) : reference x ↔ evaluate x = true := by
  simp [reference, evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_1_A1,
    MailPropertyCond.eval, MailPropertyCase.keyWithIntent, keyCopyReading_beq]
  grind

end CC_356_1_A1_en

namespace CC_356_1_A1_fr

def evaluate (x : MailPropertyCase) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_1_A1.mailPropertyCond.any
    (MailPropertyCond.eval x .french)

/-- "dans l'intention de commettre une infraction prévue à l'alinéa a), fait,
    a en sa possession ou utilise une copie d'une clef correspondant à un
    cadenas ou à une serrure adoptés ... ou d'une clef pouvant donner accès à
    un contenant ou dispositif prévu pour le dépôt du courrier". The thing
    must be a copy, and it may be a copy of either kind of key. -/
def reference (x : MailPropertyCase) : Prop :=
  x.intendsParagraphAOffence = true ∧ x.makesPossessesOrUsesKey = true ∧
    x.keyIsCopy = true ∧
    (x.isKeySuitedToCanadaPostLock = true ∨ x.isKeySuitedToMailReceptacleOrDevice = true)

theorem correct (x : MailPropertyCase) : reference x ↔ evaluate x = true := by
  simp [reference, evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_1_A1,
    MailPropertyCond.eval, MailPropertyCase.keyWithIntent, keyCopyReading_beq]
  grind

end CC_356_1_A1_fr

/-! ## Paragraphs 356(1)(b) and (c) -/

namespace CC_356_1_B

def evaluate (x : Input) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_1_B.mailPropertyCond.any
    (MailPropertyCond.eval x.facts x.reading)

/-- "has in their possession anything that they know has been used to commit
    an offence under paragraph (a) or (a.1) or anything in respect of which
    they know that such an offence has been committed". Stated as the two
    kinds of thing, each possessed with its own knowledge. -/
def reference (x : Input) : Prop :=
  (x.facts.possessesItem = true ∧ x.facts.knowsItemUsedInParagraphAOrA1Offence = true) ∨
    (x.facts.possessesItem = true ∧
      x.facts.knowsParagraphAOrA1OffenceCommittedInRespectOfItem = true)

theorem correct (x : Input) : reference x ↔ evaluate x = true := by
  simp [reference, evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_1_B,
    MailPropertyCond.eval, MailPropertyCase.knowingPossession]
  grind

end CC_356_1_B

namespace CC_356_1_C

def evaluate (x : Input) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_1_C.mailPropertyCond.any
    (MailPropertyCond.eval x.facts x.reading)

/-- "fraudulently redirects, or causes to be redirected, anything sent by
    post" / "réexpédie ou fait réexpédier frauduleusement une chose envoyée
    par la poste". Stated as the two ways of committing it. -/
def reference (x : Input) : Prop :=
  (x.facts.fraudulentlyRedirectsItem = true ∧ x.facts.itemSentByPost = true) ∨
    (x.facts.fraudulentlyCausesRedirectionOfItem = true ∧ x.facts.itemSentByPost = true)

theorem correct (x : Input) : reference x ↔ evaluate x = true := by
  simp [reference, evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_1_C,
    MailPropertyCond.eval, MailPropertyCase.fraudulentRedirection]
  grind

end CC_356_1_C

/-! ## Subsection 356(1) as a whole, under each reading -/

namespace CC_356_1_en

def evaluate (x : MailPropertyCase) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_1.mailPropertyCond.any
    (MailPropertyCond.eval x .english)

/-- "Everyone commits an offence who (a) steals (i) ... (ii) ... or (iii) ...;
    (a.1) ...; (b) ...; or (c) ...". Built from the paragraph references, with
    the English reading of paragraph (a.1). -/
def reference (x : MailPropertyCase) : Prop :=
  CC_356_1_A_I.reference ⟨x, .english⟩ ∨ CC_356_1_A_II.reference ⟨x, .english⟩ ∨
    CC_356_1_A_III.reference ⟨x, .english⟩ ∨ CC_356_1_A1_en.reference x ∨
    CC_356_1_B.reference ⟨x, .english⟩ ∨ CC_356_1_C.reference ⟨x, .english⟩

theorem correct (x : MailPropertyCase) : reference x ↔ evaluate x = true := by
  unfold reference
  rw [CC_356_1_A_I.correct, CC_356_1_A_II.correct, CC_356_1_A_III.correct,
    CC_356_1_A1_en.correct, CC_356_1_B.correct, CC_356_1_C.correct]
  simp [evaluate, CC_356_1_A_I.evaluate, CC_356_1_A_II.evaluate, CC_356_1_A_III.evaluate,
    CC_356_1_A1_en.evaluate, CC_356_1_B.evaluate, CC_356_1_C.evaluate,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1, CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_I,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_II,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_III,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1_A1, CaLaw.Rules.CcMailProperty.rule_CC_356_1_B,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1_C, MailPropertyCond.eval, or_assoc]

end CC_356_1_en

namespace CC_356_1_fr

def evaluate (x : MailPropertyCase) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_1.mailPropertyCond.any
    (MailPropertyCond.eval x .french)

/-- "Commet une infraction quiconque, selon le cas : a) vole : (i) soit ...,
    (ii) soit ..., (iii) soit ...; a.1) ...; b) ...; c) ...". Built from the
    paragraph references, with the French reading of paragraph a.1). -/
def reference (x : MailPropertyCase) : Prop :=
  CC_356_1_A_I.reference ⟨x, .french⟩ ∨ CC_356_1_A_II.reference ⟨x, .french⟩ ∨
    CC_356_1_A_III.reference ⟨x, .french⟩ ∨ CC_356_1_A1_fr.reference x ∨
    CC_356_1_B.reference ⟨x, .french⟩ ∨ CC_356_1_C.reference ⟨x, .french⟩

theorem correct (x : MailPropertyCase) : reference x ↔ evaluate x = true := by
  unfold reference
  rw [CC_356_1_A_I.correct, CC_356_1_A_II.correct, CC_356_1_A_III.correct,
    CC_356_1_A1_fr.correct, CC_356_1_B.correct, CC_356_1_C.correct]
  simp [evaluate, CC_356_1_A_I.evaluate, CC_356_1_A_II.evaluate, CC_356_1_A_III.evaluate,
    CC_356_1_A1_fr.evaluate, CC_356_1_B.evaluate, CC_356_1_C.evaluate,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1, CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_I,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_II,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1_A_III,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1_A1, CaLaw.Rules.CcMailProperty.rule_CC_356_1_B,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1_C, MailPropertyCond.eval, or_assoc]

end CC_356_1_fr

/-! ## Subsection 356(2): value need not be alleged or proved -/

namespace CC_356_2

def evaluate (x : Input) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_2.mailPropertyCond.any
    (MailPropertyCond.eval x.facts x.reading)

/-- "In proceedings for an offence under this section it is not necessary to
    allege in the indictment or to prove on the trial that anything ... had
    any value." The relief applies exactly when the proceedings are for an
    offence under section 356. -/
def reference (x : Input) : Prop :=
  x.facts.proceedingsUnderSection356 = true

theorem correct (x : Input) : reference x ↔ evaluate x = true := by
  simp [reference, evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_2, MailPropertyCond.eval]

end CC_356_2

/-! ## Subsection 356(3): punishment, under each reading

Both paragraphs apply to "everyone who commits an offence under subsection
(1)", so each reference is the subsection (1) reference for the same reading. -/

namespace CC_356_3_A_en

def evaluate (x : MailPropertyCase) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_3_A.mailPropertyCond.any
    (MailPropertyCond.eval x .english)

/-- "Everyone who commits an offence under subsection (1) (a) is guilty of an
    indictable offence and liable to imprisonment for a term of not more than
    10 years". English reading of paragraph (1)(a.1). -/
def reference (x : MailPropertyCase) : Prop :=
  CC_356_1_en.reference x

theorem correct (x : MailPropertyCase) : reference x ↔ evaluate x = true := by
  unfold reference
  rw [CC_356_1_en.correct]
  simp [evaluate, CC_356_1_en.evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_3_A,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1]

end CC_356_3_A_en

namespace CC_356_3_A_fr

def evaluate (x : MailPropertyCase) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_3_A.mailPropertyCond.any
    (MailPropertyCond.eval x .french)

/-- "Quiconque commet une infraction prévue au paragraphe (1)" is liable on
    indictment to imprisonment for not more than 10 years. French reading of
    paragraph (1)a.1). -/
def reference (x : MailPropertyCase) : Prop :=
  CC_356_1_fr.reference x

theorem correct (x : MailPropertyCase) : reference x ↔ evaluate x = true := by
  unfold reference
  rw [CC_356_1_fr.correct]
  simp [evaluate, CC_356_1_fr.evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_3_A,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1]

end CC_356_3_A_fr

namespace CC_356_3_B_en

def evaluate (x : MailPropertyCase) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_3_B.mailPropertyCond.any
    (MailPropertyCond.eval x .english)

/-- "Everyone who commits an offence under subsection (1) ... (b) is guilty of
    an offence punishable on summary conviction." English reading of
    paragraph (1)(a.1). -/
def reference (x : MailPropertyCase) : Prop :=
  CC_356_1_en.reference x

theorem correct (x : MailPropertyCase) : reference x ↔ evaluate x = true := by
  unfold reference
  rw [CC_356_1_en.correct]
  simp [evaluate, CC_356_1_en.evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_3_B,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1]

end CC_356_3_B_en

namespace CC_356_3_B_fr

def evaluate (x : MailPropertyCase) : Bool :=
  CaLaw.Rules.CcMailProperty.rule_CC_356_3_B.mailPropertyCond.any
    (MailPropertyCond.eval x .french)

/-- "Quiconque commet une infraction prévue au paragraphe (1)" is guilty of
    an offence punishable on summary conviction. French reading of
    paragraph (1)a.1). -/
def reference (x : MailPropertyCase) : Prop :=
  CC_356_1_fr.reference x

theorem correct (x : MailPropertyCase) : reference x ↔ evaluate x = true := by
  unfold reference
  rw [CC_356_1_fr.correct]
  simp [evaluate, CC_356_1_fr.evaluate, CaLaw.Rules.CcMailProperty.rule_CC_356_3_B,
    CaLaw.Rules.CcMailProperty.rule_CC_356_1]

end CC_356_3_B_fr

/-! ## How the two readings relate -/

/-- Whatever the French reading of paragraph (a.1) catches, the English
    reading catches too. -/
theorem a1_french_implies_english (x : MailPropertyCase) :
    CC_356_1_A1_fr.reference x → CC_356_1_A1_en.reference x := by
  simp only [CC_356_1_A1_fr.reference, CC_356_1_A1_en.reference]
  grind

/-- The readings of paragraph (a.1) part ways in one situation only: a key to
    a mail receptacle that is not a copy, made, possessed or used with the
    intent. A key that is not a copy cannot qualify under the Canada Post lock
    branch in either reading, so no further condition is needed. -/
theorem a1_english_not_french_iff (x : MailPropertyCase) :
    (CC_356_1_A1_en.reference x ∧ ¬ CC_356_1_A1_fr.reference x) ↔
      (x.intendsParagraphAOffence = true ∧ x.makesPossessesOrUsesKey = true ∧
        x.isKeySuitedToMailReceptacleOrDevice = true ∧ x.keyIsCopy = false) := by
  simp only [CC_356_1_A1_fr.reference, CC_356_1_A1_en.reference]
  grind

/-- The same statement for the generated condition: the two evaluations of
    paragraph (a.1) disagree exactly for an original receptacle key made,
    possessed or used with the intent. -/
theorem a1_evaluations_differ_iff (x : MailPropertyCase) :
    CC_356_1_A1_en.evaluate x ≠ CC_356_1_A1_fr.evaluate x ↔
      (x.intendsParagraphAOffence = true ∧ x.makesPossessesOrUsesKey = true ∧
        x.isKeySuitedToMailReceptacleOrDevice = true ∧ x.keyIsCopy = false) := by
  rw [← a1_english_not_french_iff, CC_356_1_A1_en.correct, CC_356_1_A1_fr.correct]
  have h := a1_french_implies_english x
  rw [CC_356_1_A1_en.correct, CC_356_1_A1_fr.correct] at h
  grind

/-- When the key is a copy, the two readings of paragraph (a.1) agree. -/
theorem a1_readings_agree_for_copy (x : MailPropertyCase) (copy : x.keyIsCopy = true) :
    CC_356_1_A1_en.reference x ↔ CC_356_1_A1_fr.reference x := by
  simp only [CC_356_1_A1_fr.reference, CC_356_1_A1_en.reference]
  grind

/-- An offence under the French reading of subsection (1) is an offence under
    the English reading. -/
theorem offence_french_implies_english (x : MailPropertyCase) :
    CC_356_1_fr.reference x → CC_356_1_en.reference x := by
  have h := a1_french_implies_english x
  simp only [CC_356_1_fr.reference, CC_356_1_en.reference, CC_356_1_A_I.reference,
    CC_356_1_A_II.reference, CC_356_1_A_III.reference, CC_356_1_B.reference,
    CC_356_1_C.reference]
  grind

/-- When the key is a copy, the English and French readings of subsection (1)
    find an offence in the same cases. -/
theorem offence_readings_agree_for_copy (x : MailPropertyCase) (copy : x.keyIsCopy = true) :
    CC_356_1_en.reference x ↔ CC_356_1_fr.reference x := by
  have h := a1_readings_agree_for_copy x copy
  simp only [CC_356_1_fr.reference, CC_356_1_en.reference, CC_356_1_A_I.reference,
    CC_356_1_A_II.reference, CC_356_1_A_III.reference, CC_356_1_B.reference,
    CC_356_1_C.reference]
  grind

/-- The generated evaluations of subsection (1) agree in the same cases. -/
theorem offence_evaluations_agree_for_copy (x : MailPropertyCase) (copy : x.keyIsCopy = true) :
    CC_356_1_en.evaluate x = CC_356_1_fr.evaluate x := by
  have h := offence_readings_agree_for_copy x copy
  rw [CC_356_1_en.correct, CC_356_1_fr.correct] at h
  grind

/-! ## Other checks on the generated rules -/

/-- Paragraph 356(3)(a): "imprisonment for a term of not more than 10 years".
    The generated rule records one amount, a maximum of 10 years. -/
theorem indictable_maximum_is_ten_years :
    CaLaw.Rules.CcMailProperty.rule_CC_356_3_A.amounts =
      [("maximum imprisonment, years", ⟨10, 1⟩)] := rfl

/-- Paragraph 356(3)(b) states no term, and the generated rule records none. -/
theorem summary_rule_records_no_amount :
    CaLaw.Rules.CcMailProperty.rule_CC_356_3_B.amounts = [] := rfl

/-- A stage with no finding is outside the protected window. -/
theorem unspecified_stage_not_protected : ¬ withinProtectedCustody .unspecified := by
  simp [withinProtectedCustody, custodyPosition]

/-- Stealing a receptacle key that is not also a Canada Post lock key is not
    theft under subparagraph (a)(iii), whichever reading is used. -/
theorem receptacle_key_alone_not_a_iii (x : Input)
    (notLockKey : x.facts.isKeySuitedToCanadaPostLock = false) :
    ¬ CC_356_1_A_III.reference x := by
  simp [CC_356_1_A_III.reference, notLockKey]

/-! ## Boundary cases

Each evaluator is run on cases that meet its provision and cases that fall short
of it. -/

-- calaw-cc-345
#guard CC_345.evaluate { facts := { stopsMailConveyance := true, intendsToSearchConveyance := true }, reading := .english } == true
#guard CC_345.evaluate { facts := { stopsMailConveyance := true, intendsToRobConveyance := true }, reading := .french } == true
#guard CC_345.evaluate { facts := { stopsMailConveyance := true }, reading := .english } == false
#guard CC_345.evaluate { facts := { intendsToRobConveyance := true, intendsToSearchConveyance := true }, reading := .french } == false

-- calaw-cc-356-1-a-i
#guard CC_356_1_A_I.evaluate { facts := { stealsItem := true, itemSentByPost := true, custodyStage := .depositedBeforeDelivery }, reading := .english } == true
#guard CC_356_1_A_I.evaluate { facts := { stealsItem := true, itemSentByPost := true, custodyStage := .deliveredBeforeReceipt }, reading := .french } == true
#guard CC_356_1_A_I.evaluate { facts := { stealsItem := true, itemSentByPost := true, custodyStage := .beforeDeposit }, reading := .english } == false
#guard CC_356_1_A_I.evaluate { facts := { stealsItem := true, itemSentByPost := true, custodyStage := .receivedByAddresseeOrAuthorizedPerson }, reading := .english } == false
#guard CC_356_1_A_I.evaluate { facts := { stealsItem := true, itemSentByPost := true, custodyStage := .unspecified }, reading := .french } == false
#guard CC_356_1_A_I.evaluate { facts := { stealsItem := true, custodyStage := .depositedBeforeDelivery }, reading := .english } == false

-- calaw-cc-356-1-a-ii
#guard CC_356_1_A_II.evaluate { facts := { stealsItem := true, isMailConveyingContainerOrCovering := true }, reading := .english } == true
#guard CC_356_1_A_II.evaluate { facts := { isMailConveyingContainerOrCovering := true }, reading := .french } == false

-- calaw-cc-356-1-a-iii
#guard CC_356_1_A_III.evaluate { facts := { stealsItem := true, isKeySuitedToCanadaPostLock := true }, reading := .french } == true
#guard CC_356_1_A_III.evaluate { facts := { stealsItem := true, isKeySuitedToMailReceptacleOrDevice := true }, reading := .english } == false
#guard CC_356_1_A_III.evaluate { facts := { stealsItem := true, isKeySuitedToMailReceptacleOrDevice := true }, reading := .french } == false

-- calaw-cc-356-1-a1-en
#guard CC_356_1_A1_en.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true } == true
#guard CC_356_1_A1_en.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToCanadaPostLock := true, keyIsCopy := true } == true
#guard CC_356_1_A1_en.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToCanadaPostLock := true } == false
#guard CC_356_1_A1_en.evaluate { makesPossessesOrUsesKey := true, isKeySuitedToMailReceptacleOrDevice := true } == false

-- calaw-cc-356-1-a1-fr
#guard CC_356_1_A1_fr.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true, keyIsCopy := true } == true
#guard CC_356_1_A1_fr.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToCanadaPostLock := true, keyIsCopy := true } == true
#guard CC_356_1_A1_fr.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true } == false
#guard CC_356_1_A1_fr.evaluate { intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true, keyIsCopy := true } == false

-- calaw-cc-356-1-b
#guard CC_356_1_B.evaluate { facts := { possessesItem := true, knowsItemUsedInParagraphAOrA1Offence := true }, reading := .english } == true
#guard CC_356_1_B.evaluate { facts := { possessesItem := true, knowsParagraphAOrA1OffenceCommittedInRespectOfItem := true }, reading := .french } == true
#guard CC_356_1_B.evaluate { facts := { possessesItem := true }, reading := .english } == false
#guard CC_356_1_B.evaluate { facts := { knowsItemUsedInParagraphAOrA1Offence := true }, reading := .french } == false

-- calaw-cc-356-1-c
#guard CC_356_1_C.evaluate { facts := { itemSentByPost := true, fraudulentlyRedirectsItem := true }, reading := .english } == true
#guard CC_356_1_C.evaluate { facts := { itemSentByPost := true, fraudulentlyCausesRedirectionOfItem := true }, reading := .french } == true
#guard CC_356_1_C.evaluate { facts := { fraudulentlyRedirectsItem := true }, reading := .english } == false
#guard CC_356_1_C.evaluate { facts := { itemSentByPost := true }, reading := .french } == false

-- calaw-cc-356-1-en
#guard CC_356_1_en.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true } == true
#guard CC_356_1_en.evaluate { stealsItem := true, isMailConveyingContainerOrCovering := true } == true
#guard CC_356_1_en.evaluate { stealsItem := true, isKeySuitedToMailReceptacleOrDevice := true } == false
#guard CC_356_1_en.evaluate { stealsItem := true, itemSentByPost := true, custodyStage := .beforeDeposit } == false

-- calaw-cc-356-1-fr
#guard CC_356_1_fr.evaluate { stealsItem := true, itemSentByPost := true, custodyStage := .deliveredBeforeReceipt } == true
#guard CC_356_1_fr.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true, keyIsCopy := true } == true
#guard CC_356_1_fr.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true } == false
#guard CC_356_1_fr.evaluate { stealsItem := true, itemSentByPost := true, custodyStage := .receivedByAddresseeOrAuthorizedPerson } == false

-- calaw-cc-356-2
#guard CC_356_2.evaluate { facts := { proceedingsUnderSection356 := true }, reading := .english } == true
#guard CC_356_2.evaluate { facts := { proceedingsUnderSection356 := true }, reading := .french } == true
#guard CC_356_2.evaluate { facts := {}, reading := .english } == false

-- calaw-cc-356-3-a-en
#guard CC_356_3_A_en.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true } == true
#guard CC_356_3_A_en.evaluate { itemSentByPost := true, fraudulentlyRedirectsItem := true } == true
#guard CC_356_3_A_en.evaluate {} == false

-- calaw-cc-356-3-a-fr
#guard CC_356_3_A_fr.evaluate { stealsItem := true, isKeySuitedToCanadaPostLock := true } == true
#guard CC_356_3_A_fr.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true } == false

-- calaw-cc-356-3-b-en
#guard CC_356_3_B_en.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true } == true
#guard CC_356_3_B_en.evaluate { possessesItem := true } == false

-- calaw-cc-356-3-b-fr
#guard CC_356_3_B_fr.evaluate { possessesItem := true, knowsItemUsedInParagraphAOrA1Offence := true } == true
#guard CC_356_3_B_fr.evaluate { makesPossessesOrUsesKey := true, intendsParagraphAOffence := true, isKeySuitedToMailReceptacleOrDevice := true } == false

/-!
## Limits of the case type

* A case describes one thing and one accused. Paragraph (b) speaks of a thing
  used in, or the subject of, an earlier offence under (a) or (a.1). That
  earlier offence is not modelled: the case carries only the accused's
  knowledge as two findings.
* "Steals", "sent by post", "fraudulently", "mail conveyance" and "authorized
  by the addressee" are findings supplied to the case. The file does not
  derive them from the definitions in sections 2 and 322.
* "With intent to commit an offence under paragraph (a)" is one finding. It
  is not tied to the theft fields of the same case.
* The custody stage is a single finding. An unspecified stage satisfies
  neither branch of subparagraph (a)(i).
* Subsection (2) is modelled only as the condition under which the relief
  applies. Subsection (3) is modelled as the condition for liability plus the
  recorded maximum. The Crown's choice between indictment and summary
  conviction is not modelled.
* The life term in section 345 is carried in the rule's prose only. The
  generated rule records no amount for it.
-/

end CaLaw.Semantics.CcMailPropertyMeaning
