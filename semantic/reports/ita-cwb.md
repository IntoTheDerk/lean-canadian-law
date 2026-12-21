# Pilot A: Canada Workers Benefit (ita-cwb)

[Current block status and outstanding work](ita-cwb-status.md).

Target: `rule_CWB_122_7_2_single` and `benefit2Single`
(CaLaw/Rules/CanadaWorkersBenefit.lean, module
CaLaw.Rules.CanadaWorkersBenefit, declarations at top level).
Binding: `calaw-cwb-122.7-2-single-arithmetic`, route B.
Source: Income Tax Act s. 122.7(2), EN and FR, pinned snapshot
855cdfc. Spans and hashes: semantic/interpretations/ita-122.7-2.json.
Runner: tools/semantics/run_pilots.py. Full machine record:
semantic/reports/pilot-run.json.

## Verdict

- Route B (proof-carrying adapter, the authoritative check):
  VERIFIED at the declared scope.
  - The theorem `CaLaw.Semantics.benefit2Single_eq_reference`
    proves, for all Amount inputs, that the existing evaluator
    `benefit2Single` computes the independent reference
    `CaLaw.Semantics.cwbSingleReference`.
  - The reference was written from the statutory text (EN and FR
    s. 122.7(2) para. A(a) and B(a)) before the comparison, not
    translated back from the Lean formula.
  - Axioms: [Quot.sound], inside the permitted set.
  - Proof identity: 0b28c43a9bc59bf93825cade9e33dba58d73ddae7feeba5352d03b1964a9d88d
  - Certificate envelope:
    semantic/certificates/calaw-cwb-122.7-2-single-arithmetic.json
    Replay through the public SDK: ok, no problems.
- SIR kernel check (Semantica side, declared probe grid):
  VERIFIED over 72 worlds (wi in {0, 2999, 3000, 3001, 8000,
  8166, 8167, 20000, 40000} dollars, ani in {0, 22943, 22944,
  22945, 30000, 32244, 32245, 50000} dollars). The grid covers
  the phase-in threshold ($3,000), the cap point ($8,166.67),
  the phase-out threshold ($22,944), and the phase-out end
  ($32,244). The candidate term in this check is a transcription
  of the encoded formula; the route B proof above is the check
  on the actual declaration.
- Route A (automatic extraction) on `benefit2Single`:
  unsupported, reason "structure projection outside the
  fragment". Expected: the Amount evaluator sits outside the
  exporter fragment on v4.23.0, which is why this pilot uses
  route B.

## Mutations, each REFUTED with a counterexample

- Phase-out threshold $22,944 -> $24,944: REFUTED at
  wi = $3,001, ani = $22,945. Reference $0.12, mutated $0.27.
- Phase-in rate 27% -> 25%: REFUTED at wi = $3,001, ani = $0.
  Reference $0.27, mutated $0.25.
- Lesser-of cap swapped to greater-of: REFUTED at wi = $0,
  ani = $0. Reference $0, mutated $1,395.

## Adapter audit findings

- `lookupAmount` (CaLaw/Rules.lean) returns 0 for an unbound
  variable. This pilot does not rely on it: completeness of
  `env4` for the encoded single formula is proved in Lean
  (`CaLaw.Semantics.Tax.env4_complete_for_single`), and the
  formula reads only `wi` and `ani`. The spouse variables are
  bound to zero by `env4` itself; the single branch is defined
  by having neither an eligible spouse nor an eligible
  dependant, and its formula does not read them.
- `ruleFormula` maps a rule with no formula to the literal 0.
  Silent convention, recorded in CaLaw/Semantics/Conditions.lean.
  Not used by this pilot's rule, which carries a formula.
- `Amount` has no denominator invariant: when both amounts
  have den = 0, both cross products are 0, so `amountEq`
  equates any two such amounts (proved by decide in
  CaLaw/Semantics/Amounts.lean). With den = 0 on only one
  side, the equation does not collapse in general. The adapter therefore declares
  den > 0 as a restriction. Every amount in this formula
  satisfies it.
- This repository has no Taxpayer structure and no boolean Cond
  evaluator, so the default-false-fact pattern has no instance
  here. Conditions are prose strings. No finding was imported
  from a different repository.

## What is NOT covered

- Eligibility: the s. 122.7(1) definitions (eligible individual,
  eligible spouse, eligible dependant, adjusted net income,
  working income) are not verified by this pilot.
- s. 122.7(5): the single-claimant restriction. The Lean rule
  carries a subjectTo override edge to 122.7(5) with
  targetEncoded = false. Unresolved.
- Filing requirement, deemed-payment timing, the family branch,
  the disability supplement (s. 122.7(3)), and advance payments
  (s. 122.72) are outside the declared scope.
- Whole-provision coverage of s. 122.7 is not claimed.
