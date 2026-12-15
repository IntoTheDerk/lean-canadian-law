/-!
# CaLaw.Semantics.Criminal: homicide and causation pilot (cc-homicide-causation)

Status at ac31ac8: UNBOUND, deliberately narrow.

The Part II spec names `rule_CC_222_1` and a `HomicideCond`
predicate family. Neither exists in this repository: the Criminal
Code rules slice (Rules/CriminalCode.lean, CaLaw/Rules pilot in
tools/rules_pilot.py) covers ss. 2, 8, 9, 19, 21, 22, 25, 34, 46,
47, 235, 264, 380, 718, not s. 222, and conditions in this
repository are prose strings, not a typed `Cond` family.

What this file carries is the declared-fact shape of the
s. 222(1) interpretation, from the pinned text (snapshot 855cdfc;
semantic/interpretations/cc-222.json): homicide is declared to
hold exactly when the declared causation fact holds. The
causation fact is opaque. No certificate is issued from this
file in this pilot, and no claim is made that the declared fact
captures any legal causation test: direct and indirect causation
and the case-law tests are unresolved dependencies, recorded in
semantic/reports/cc-homicide-causation.md.
-/

namespace CaLaw.Semantics

/-- The declared facts the s. 222(1) interpretation reads. One
    field only: the opaque causation fact. -/
structure DeclaredCausationFacts where
  causesDeathOfHumanBeing : Bool
  deriving DecidableEq, Repr

/-- The declared s. 222(1) predicate shape: homicide holds iff
    the declared causation fact holds. This is a statement about
    the interpretation's shape, not a legal conclusion. -/
def homicideDeclared (f : DeclaredCausationFacts) : Bool :=
  f.causesDeathOfHumanBeing

/-- The shape correspondence, stated and proved for what it is:
    the declared predicate is the declared fact, by definition.
    Its narrowness is the point; see the pilot report. -/
theorem homicideDeclared_iff (f : DeclaredCausationFacts) :
    homicideDeclared f = f.causesDeathOfHumanBeing := rfl

end CaLaw.Semantics
