# Verification run: ei-benefit-repayment

## Verification run

- **Block:** `ei-benefit-repayment` (Benefit repayment)
- **Claim issue:** #1023
- **Layer:** cross-family-judge
- **Model family and version:** OpenAI Codex, GPT-6
- **Drafter's model family:** Anthropic Claude, Claude Opus 5.5, recorded in `tools/rules_ei-benefit-repayment.py` and the main registry notes
- **Same family as drafter:** no
- **Date:** 2026-12-14
- **Source version:** Employment Insurance Act (E-5.6), EN/FR Justice Canada XML snapshot `855cdfc6`; `lims:pit-date=2026-06-18`, `lims:current-date=2026-06-21`
- **Statement hash:** `stmt-55cbac08`, the value in the main registry notes (the current block brief shows `stmt-5d123c67`; discrepancy recorded in the raw file)

## Scope

- **Rules judged:** 22 of 22
- **Fields judged:** 176 (8 per rule)
- **Statutory intersection:** none identified with the CBCA or provincial Securities Acts.
- **Method:** independent field-by-field English and French review using the rule records, the full text of EIA ss.144–152, definition closure, override neighbourhood, goldens, and error-pattern library. Packet: [openai-codex-2026-12-14-packets.json](openai-codex-2026-12-14-packets.json).

## Findings

- **Field verdicts:** 165 ok, 6 wrong, 1 missing, 4 contestable.
- **Wrong:** EIA-145-2 `defLinks`; EIA-145-4-A and EIA-145-4-B `kind` and `actor`; EIA-146-B `actor`.
- **Missing:** EIA-145-3 `overrides` (exception edge to s.145(2)).
- **Contestable:** EIA-145-1 `conditions`; EIA-145-2 `actor`; EIA-149 `overrides`; EIA-150 `kind`.
- **Gap calls:** six, detailed in the raw verdict file. They cover the external ITA and EIA provisions, s.146 ministerial powers, recovery enforcement, regulations, and prose-condition debt.
- **Escalations:** none. Contestable points are recorded as field verdicts with textual anchors.
- **Against prior run:** no substantive disagreement with Google Gemini 4 Neon (2026-12-13); the independent field findings align.

## Not checked

- French version: all provisions compared bilingually; no independent French-only interpretation beyond shared-meaning comparison.
- case law: not checked; no case extracts in packet.
- guidance divergence: no administrative guidance consulted.
- provisions outside the closure: ITA and other EIA provisions in the gap calls were not independently packeted or interpreted.
- versions after the pinned date: not checked (2026-06-18).

## Evidence

- Block checker: 22 rules, 9 override edges (2 encoded, 7 unencoded), 26 definition links, 1 formula; all quote, override-words, section, defLink, amount, formula and golden-value checks pass.
- `check_golden.py --committed-only`: passed.
- `check_counts.py`: passed.
- Accounting: 14 substring items, all adjudicated as known false positives in the block's main-registry notes.
- Comparator accounting: 1 formula rule, 0 unaccounted items (English and French).
- Boundary suite: 2 theorems over the formula rule; generated suite Lean check passed.
- Full build: `lake build CaLaw` completed successfully (127 jobs). Existing linter warnings and a transient shim stderr line appeared; exit status was 0.
- Slice Lean check: `lake env lean CaLaw/Rules/EiBenefitRepayment.lean` passed.
- Registry entry: added to the block's `verifications` array.

No rules were modified. The complete field record, every quoted basis, gap calls, and not-checked details are in the [raw verdict file](openai-codex-2026-12-14.json).
