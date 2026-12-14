# Pilot C: Homicide and causation (cc-homicide-causation)

Target named in the spec: `rule_CC_222_1` and the causation
predicate in a `HomicideCond` family.
Binding: `calaw-cc-222-1-homicide`, route C.
Source: Criminal Code s. 222, EN and FR, pinned snapshot
855cdfc. Spans and hashes: semantic/interpretations/cc-222.json.

## Verdict: narrow interpretation result, Lean side UNBOUND

- EN and FR s. 222(1) have the same declared shape: a person
  commits homicide when, directly or indirectly, by any means,
  he causes the death of a human being. The declared predicate
  is `causesDeathOfHumanBeing`, opaque. The shape is carried in
  CaLaw/Semantics/Criminal.lean as an interpretation artifact.
  No certificate is issued from it, and no Lean correspondence
  is claimed.
- Competing reading, the s. 222(6) exception added as a
  conjunct (homicide iff causes-death and not
  false-evidence-procurement): the competing-interpretation
  check returns AMBIGUOUS, with the disagreeing world
  causesDeath = true, falseEvidenceProcurement = true. The
  ambiguity is recorded, not resolved: whether s. 222(6) limits
  the s. 222(1) predicate in a given case is a legal question
  the source text of s. 222(1) alone does not settle.
- Lean side: UNBOUND. The workspace bridge returns
  operational_error, "declaration not found in the consumer
  workspace", for module CaLaw.Rules.HomicideCausation.
  Evidence: no such module, no rule_CC_222_1, and no HomicideCond
  type exists in this repository at ac31ac8. The Criminal Code
  rules slice covers ss. 2, 8, 9, 19, 21, 22, 25, 34, 46, 47,
  235, 264, 380, 718, not s. 222. No parallel replacement
  formalization was built.

## Unresolved dependencies (the honest core of this pilot)

- Direct vs indirect causation: s. 222(1) names both and
  analyses neither. The case-law causation tests are not in the
  statutory text and are not formalized here.
- Culpable homicide (s. 222(4) and (5)): murder, manslaughter,
  infanticide, and the (5) means (unlawful act, criminal
  negligence, threats or deception, wilfully frightening a
  child or sick person) are separate predicates, outside the
  s. 222(1) scope.
- s. 222(6): the false-evidence exception, recorded above as a
  live competing reading.
- A formal model that preserves the declared predicate proves
  only that the model matches the declaration. It does not
  establish that the declaration captures the legal causation
  test. This pilot claims the first and refuses the second.
