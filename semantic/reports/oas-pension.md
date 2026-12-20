# Pilot B: Old Age Security pension (oas-pension)

Target named in the spec: `rule_OASP_7_2`, `rule_OASP_7_3`,
`fullPensionRatchet`, block `oas-pension-eligibility-amount`.
Binding: `calaw-oas-7-3-floor`, route A.
Source: Old Age Security Act s. 7, EN and FR, pinned snapshot
855cdfc. Spans and hashes: semantic/interpretations/oas-7.json.

## Verdict: interpretation VERIFIED, Lean side UNBOUND

- EN vs FR s. 7(3): VERIFIED over 25 worlds (indexed and
  previous each in {0, 250, 273, 300, 500} dollars).
  - EN reading: the amount payable "shall be not less than" the
    amount for the preceding three-month period:
    max(indexed, previous).
  - FR reading: subsection (2) "ne s'applique pas" where the
    adjustment would cause a decrease, so the previous amount
    stands: max(previous, indexed).
  - The mechanisms are worded differently (a floor in EN, a
    non-application of the adjustment in FR) and the formal
    terms agree on every world in the grid.
- Competing reading, "the indexed amount always applies":
  REFUTED at indexed = $0, previous = $250. Floor reading $250,
  indexed-always $0.
- Lean side: UNBOUND. The workspace bridge returns
  operational_error, "declaration not found in the consumer
  workspace", for `rule_OASP_7_3` in module
  CaLaw.Rules.OasPensionEligibilityAmount, because that module
  does not exist. Evidence:
  - No OasPensionEligibilityAmount module and no rule_OASP_*
    declaration exists in this repository at ac31ac8 (grep over
    CaLaw/, Rules/, tools/).
  - docs/rules-blocks.json lists the block as `oas-pension`
    (Part I, ss. 3-9), status unclaimed. There is no block named
    `oas-pension-eligibility-amount` in this repository.
  - The OAS modules that exist (OasGis, OasGeneralRecovery)
    cover Parts II and IV, not s. 7.
  No parallel replacement formalization was built. When the
  oas-pension block is encoded, `CaLaw.Semantics.oasFloorReference`
  (CaLaw/Semantics/Benefits.lean) is the reference its s. 7 rules
  bind to.

## The s. 7(2) / s. 7(3) relationship

- Status: declared in the text, checked at the interpretation
  level, unresolved at the Lean level.
- EN s. 7(3) opens "Notwithstanding subsection (2)": the text
  itself declares the priority. That is an override statement in
  the source, and this report records it as such. It is not
  treated as proof of the override's effect.
- The effect is what the EN/FR check above establishes: applying
  the s. 7(3) floor after the s. 7(2) adjustment gives
  max(indexed, previous) under both languages.
- s. 7(2)'s own computation (the CPI ratio, the adjustment
  "as may be prescribed by regulation") is an external input to
  this pilot, not formalized. s. 7(4) (CPI decrease
  carry-forward) and s. 7(5) (age 75 increase) are outside the
  bundle.
