# Verification: Defamatory libel (cc-defamatory-libel)

- **Reviewer of record:** independent lawyer agent, OpenAI Codex (gpt-6-luna)
- **Layer:** second-reading. The block entry on `upstream/main` does not record the drafter’s model family; the source-file comment is not registry metadata.
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), Justice Canada EN+FR XML, `lims:pit-date` 2026-07-18.
- **Statement hash:** `stmt-fc509f1b` (from the block registry).
- **Scope:** all 35 rules and all 8 fields per rule (280 field verdicts); operative phrase and edge-direction review; bilingual comparison.

## Mechanical layers

- Golden expectations: passed (committed-only; 0 faults moved).
- Counts: passed.
- Accounting: 35 rules, 0 unaccounted items.
- Comparators: 0 typed formula rules, 0 findings; not applicable.
- Boundary suite: not applicable (no typed formulas).
- Targeted Lean slice check: passed. Full `lake build CaLaw`: passed (96 jobs).

## Findings

- **Conditions — 2 contestable:** CC-298-2 leaves the alternative forms of expression out of `conditions` although its statement carries them; CC-303-2’s “not proved …, or …” wording is ambiguous against the statute’s “unless it is proved that (a)…; or (b)…”.
- **Overrides — 17 contestable:** CC-303-3, CC-304-1, and CC-305 through CC-315 point exception edges to CC-299. The connection is plausible because s. 299 defines publishing, but these provisions do not cite s. 299 expressly.
- **Other fields:** no wrong or missing verdicts. 261 fields are OK; 19 are contestable. No formulas are encoded; the s. 297 31-day threshold is recorded in amounts.
- **Gap calls:** case-law boundaries named in the rules and the Charter status of s. 301 remain outside this statutory-text review.
- **Escalations:** clarify CC-303-2’s alternative-proof condition; clarify whether the repeated publication exceptions are formal edges to CC-299.
- **Bilingual pass:** all 35 rules compared; no operative EN/FR divergence identified.
- **Guidance:** no practice guidance was used or compared.
- **Jurisdictional intersection:** no CBCA or provincial Securities Act intersection identified.

## Against prior runs

`upstream/main` has aggregate round counts, but earlier raw per-field verdicts are not committed. I could not verify field-level disagreements. The aggregate record does not show whether the contestable calls above appeared in prior rounds.

## Not checked

- French version: checked for all 35 provisions.
- Case law.
- Guidance divergence.
- Provisions outside the closure.
- Versions after the pinned date.

The block-specific agent URL returned HTTP 404; `docs/lawyer-agent.md` governed this run.

**Raw verdicts:** [openai-codex-gpt-6-luna-2026-12-13.json](openai-codex-gpt-6-luna-2026-12-13.json)
