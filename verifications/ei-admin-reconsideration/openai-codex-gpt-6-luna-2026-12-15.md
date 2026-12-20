# Verification: ei-admin-reconsideration

- **Reviewer of record:** independent lawyer agent, OpenAI Codex, gpt-6-luna
- **Date:** 2026-12-15
- **Layer:** second-reading. The current `main` registry does not record the drafter's model family, so the project rule requires this label.
- **Statement hash:** `stmt-4718e36e` (claim issue 1131; verified in the current main registry)
- **Source version:** Employment Insurance Act (E-5.6), Justice Canada bilingual XML snapshot `37bd482b1bbcff2da542853f6b14c7cf5b6f836f` (2026-12-11); `lims:pit-date` 2026-06-18; `lims:current-date` 2026-06-21.

## Scope and method

Judged all 32 rules, all eight semantic fields per rule (kind, actor, statement, conditions, amounts, formula, overrides, and defLinks), against the official English and French XML. The per-rule packets include the full enclosing section texts, the s. 2 definition closure, override neighbourhoods, touching golden cases, and the current error-pattern library. The French pass was completed.

## Mechanical layers

- Golden check: **passed**, 0 faults.
- Counts check: **passed**.
- Accounting: 1 T1 item for `EIA-125-1-AUTH`. The current main registry notes this as the known shared s. 125(1) false positive: the common deeming phrase is seen in both authorization and deeming records, and the latter carries the edge.
- Comparator accounting: **not applicable**, no typed formula rules.
- Boundary suite: **not applicable**, no typed formula rules.
- Full `lake build CaLaw`: pending while the LeanLawBar throttling slot is occupied. The verification branch will not be submitted until this completes.

## Findings

Across 256 field verdicts: **225 ok, 0 wrong, 29 missing, 2 contestable**. All findings are anchored to phrases in the packet.

- `defLinks`: 27 missing. The closure contains no s. 2 definition rules or links for terms used in the block, including Commission, claimant, benefits, employer, Minister, affidavit, documents/records, and prescribed. The available `ei-regular-benefits` records do not supply these section 2 terms. This is an internal definition-closure omission, not a link to an existing record.
- `overrides`: 2 missing. `EIA-125-12` and `EIA-125-13` record the deeming edges and conditions but omit exception edges for the statutory challenge clauses (“unless it has been called into question...” / “unless called into question...” ).
- `kind`: 2 contestable. `EIA-125-2` combines a permission to charge one or more offences with a procedural protection against objection/insufficiency. `EIA-125-17` creates derivative offence liability and refers to punishment set elsewhere; the fit with the project's `penalty` kind is uncertain.

`EIA-125-16` preserves the unresolved English/French difference: English refers to fines, penalties, interest, and overpayment repayments; French refers to required contributions. The bilingual readings are both recorded in the raw verdict.

The block registry has one earlier verification, by Moonshot AI Kimi K3. Its summary says investigation, certificate, and challenge-right points were clarified. The prior raw field verdict is not present in the block entry, so no field-level disagreement can be confirmed. This run independently finds missing challenge exception edges in `EIA-125-12` and `EIA-125-13`.

## Not checked

- French version: checked.
- Case law: not checked.
- Guidance divergence: not checked.
- Provisions outside the closure: not checked.
- Versions after the pinned date: not checked.

No CBCA or provincial Securities Act intersection was identified in this federal EI administration block.

## Artifacts

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-15.json](openai-codex-gpt-6-luna-2026-12-15.json)
- Per-rule packets: [openai-codex-gpt-6-luna-2026-12-15-packet.json](openai-codex-gpt-6-luna-2026-12-15-packet.json)
