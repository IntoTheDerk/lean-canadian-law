# Verification: `eta-admin-return-interest`

## Run

- Agent role: independent lawyer agent, cross-family judge
- Model: OpenAI Codex, gpt-6-luna
- Date: 2026-12-15
- Layer: `cross-family-judge`
- Drafter family recorded on `main`: Grok, in the block notes (“same model family as the drafter, Grok”) and the recorded verifier description. This run is a different family.
- Source: Excise Tax Act (E-15), Justice Canada XML snapshot `855cdfc65207a6906c414e09a77d7f93267c5356`; EN/FR LIMS pit date 2026-10-29; consolidation 2026-10-30.
- EN SHA-256: `a7177f17c66f30b37dc47c9bc38f672540840dd3fb86714b90cecaf49c9fbbac`; FR SHA-256: `442c23e426c2eba8989870e11078136c0960f623043de1c950cb065cbe192c61`.
- Priority-area intersection: no direct CBCA or provincial Securities Act intersection was identified in this federal ETA provisions packet.
- Applicable-period limit: the consolidation says application provisions are omitted for ss. 279, 280.1, 280.2 and 280.3. This run judges the pinned consolidation text only and does not assert those provisions’ effective dates.

## Scope

- 22/22 rules; 176/176 fields across kind, actor, statement, conditions, amounts, formula, overrides and defLinks. English and French provision text read for every rule.
- Packet: [packet file](packets-openai-codex-gpt-6-luna-r2-2026-12-15.json).

## Findings

- Non-OK fields: kind: contestable 1; actor: contestable 1; statement: wrong 7, contestable 1; conditions: missing 2; amounts: wrong 1; overrides: contestable 1, wrong 1; defLinks: wrong 1, missing 3.
- Field totals: 157 `ok`, 10 `wrong`, 5 `missing`, 4 `contestable` (19 non-OK).
- Defect classes: narrowed defined-term scope; reviewer commentary embedded in statements; incomplete `subject to` edge; unrelated/missing definition links; $25 upper limit labeled as a minimum; missing s. 280.3 trigger conditions; compound kind and EN/FR extinguishment trigger escalations.
- Gap calls include ss. 221, Bank Act s. 524(2), prescribed manner/rate, ss. 228(2.1), 237(1), 238(2.1), 264, 281, FAA s. 155.1, Interest and Administrative Charges Regulations Part II, and omitted application provisions.
- Escalations: ETA-279-A actor; ETA-278p1-1 bilingual scope; ETA-278p1-3 edge coverage; ETA-280p3-2 compound kind and “paid” / « versé » trigger. No rules changed.

## Mechanical layers

- Golden: passed, 0 faults.
- Counts: passed.
- Accounting: 22 rules, 5 flags, all documented in block notes.
- Comparators: 2 formula rules, 2 documented month-count cap flags for ETA-280p1.
- Boundary generator: 10 theorems over 2 formula rules; the s. 280.1 cap flip and threshold shift are discriminated; s. 280(3) has no literal comparator. The generated Lean file check is still queued behind the global LeanLawBar build slot.

## Disagreements with prior runs

All status disagreements against the five prior raw verdict files are itemized in the raw JSON field `priorRunDisagreements` (122 field-level differences across the comparisons). The summary below lists every differing field and both verdicts.

### `openai-codex-gpt-6-luna-2026-12-13.json` — 29 differences

- ETA-278-01.statement: this run `wrong`, earlier run `ok`
- ETA-278-2.overrides: this run `ok`, earlier run `wrong`
- ETA-278-3.conditions: this run `ok`, earlier run `wrong`
- ETA-278-3.overrides: this run `ok`, earlier run `wrong`
- ETA-278p1-1.statement: this run `contestable`, earlier run `ok`
- ETA-278p1-2.statement: this run `ok`, earlier run `wrong`
- ETA-278p1-21.statement: this run `ok`, earlier run `wrong`
- ETA-278p1-3.statement: this run `ok`, earlier run `wrong`
- ETA-278p1-3.overrides: this run `contestable`, earlier run `wrong`
- ETA-279-A.actor: this run `contestable`, earlier run `ok`
- ETA-279-A.statement: this run `ok`, earlier run `wrong`
- ETA-279-B.statement: this run `ok`, earlier run `wrong`
- ETA-280-1.overrides: this run `wrong`, earlier run `ok`
- ETA-280-11.statement: this run `wrong`, earlier run `ok`
- ETA-280-11.conditions: this run `ok`, earlier run `wrong`
- ETA-280-11.defLinks: this run `missing`, earlier run `ok`
- ETA-280-2.conditions: this run `ok`, earlier run `wrong`
- ETA-280-3.conditions: this run `ok`, earlier run `wrong`
- ETA-280-3.defLinks: this run `missing`, earlier run `ok`
- ETA-280-401.conditions: this run `ok`, earlier run `wrong`
- ETA-280-401.defLinks: this run `missing`, earlier run `ok`
- ETA-280-41.conditions: this run `ok`, earlier run `wrong`
- ETA-280-7.statement: this run `ok`, earlier run `wrong`
- ETA-280p1.statement: this run `wrong`, earlier run `ok`
- ETA-280p1.conditions: this run `ok`, earlier run `wrong`
- ETA-280p3-1.conditions: this run `missing`, earlier run `wrong`
- ETA-280p3-2.kind: this run `contestable`, earlier run `ok`
- ETA-280p3-2.statement: this run `wrong`, earlier run `ok`
- ETA-280p3-2.conditions: this run `missing`, earlier run `wrong`

### `openai-codex-gpt-6-luna-2026-12-14.json` — 27 differences

- ETA-278-01.statement: this run `wrong`, earlier run `ok`
- ETA-278-2.overrides: this run `ok`, earlier run `wrong`
- ETA-278-3.conditions: this run `ok`, earlier run `wrong`
- ETA-278-3.overrides: this run `ok`, earlier run `missing`
- ETA-278p1-1.statement: this run `contestable`, earlier run `ok`
- ETA-278p1-2.statement: this run `ok`, earlier run `wrong`
- ETA-278p1-21.statement: this run `ok`, earlier run `wrong`
- ETA-278p1-3.statement: this run `ok`, earlier run `wrong`
- ETA-278p1-3.overrides: this run `contestable`, earlier run `wrong`
- ETA-279-A.actor: this run `contestable`, earlier run `ok`
- ETA-279-A.statement: this run `ok`, earlier run `wrong`
- ETA-279-A.overrides: this run `ok`, earlier run `missing`
- ETA-279-B.statement: this run `ok`, earlier run `wrong`
- ETA-280-1.overrides: this run `wrong`, earlier run `ok`
- ETA-280-11.statement: this run `wrong`, earlier run `ok`
- ETA-280-11.conditions: this run `ok`, earlier run `missing`
- ETA-280-11.defLinks: this run `missing`, earlier run `ok`
- ETA-280-2.conditions: this run `ok`, earlier run `missing`
- ETA-280-3.conditions: this run `ok`, earlier run `missing`
- ETA-280-3.defLinks: this run `missing`, earlier run `ok`
- ETA-280-401.conditions: this run `ok`, earlier run `missing`
- ETA-280-401.defLinks: this run `missing`, earlier run `ok`
- ETA-280-41.conditions: this run `ok`, earlier run `missing`
- ETA-280-7.statement: this run `ok`, earlier run `wrong`
- ETA-280p1.statement: this run `wrong`, earlier run `ok`
- ETA-280p1.conditions: this run `ok`, earlier run `missing`
- ETA-280p3-2.statement: this run `wrong`, earlier run `contestable`

### `openai-codex-gpt-6-luna-2026-12-15.json` — 37 differences

- ETA-278-01.statement: this run `wrong`, earlier run `ok`
- ETA-278-2.overrides: this run `ok`, earlier run `contestable`
- ETA-278-3.statement: this run `wrong`, earlier run `ok`
- ETA-278p1-1.statement: this run `contestable`, earlier run `ok`
- ETA-278p1-3.overrides: this run `contestable`, earlier run `ok`
- ETA-279-A.actor: this run `contestable`, earlier run `ok`
- ETA-279-A.defLinks: this run `ok`, earlier run `contestable`
- ETA-279-B.conditions: this run `ok`, earlier run `contestable`
- ETA-280-1.actor: this run `ok`, earlier run `contestable`
- ETA-280-1.statement: this run `wrong`, earlier run `ok`
- ETA-280-1.conditions: this run `ok`, earlier run `contestable`
- ETA-280-1.overrides: this run `wrong`, earlier run `contestable`
- ETA-280-11.statement: this run `wrong`, earlier run `ok`
- ETA-280-2.conditions: this run `ok`, earlier run `contestable`
- ETA-280-3.statement: this run `ok`, earlier run `contestable`
- ETA-280-3.conditions: this run `ok`, earlier run `contestable`
- ETA-280-3.formula: this run `ok`, earlier run `contestable`
- ETA-280-3.defLinks: this run `missing`, earlier run `ok`
- ETA-280-4.statement: this run `ok`, earlier run `contestable`
- ETA-280-4.overrides: this run `ok`, earlier run `contestable`
- ETA-280-401.statement: this run `ok`, earlier run `contestable`
- ETA-280-401.conditions: this run `ok`, earlier run `contestable`
- ETA-280-401.overrides: this run `ok`, earlier run `contestable`
- ETA-280-41.statement: this run `ok`, earlier run `contestable`
- ETA-280-41.conditions: this run `ok`, earlier run `contestable`
- ETA-280-41.overrides: this run `ok`, earlier run `contestable`
- ETA-280-7.statement: this run `ok`, earlier run `contestable`
- ETA-280p1.actor: this run `ok`, earlier run `contestable`
- ETA-280p1.statement: this run `wrong`, earlier run `contestable`
- ETA-280p1.conditions: this run `ok`, earlier run `contestable`
- ETA-280p1.defLinks: this run `ok`, earlier run `contestable`
- ETA-280p2.statement: this run `ok`, earlier run `contestable`
- ETA-280p2.conditions: this run `ok`, earlier run `contestable`
- ETA-280p2.defLinks: this run `ok`, earlier run `contestable`
- ETA-280p3-1.statement: this run `ok`, earlier run `contestable`
- ETA-280p3-1.overrides: this run `ok`, earlier run `contestable`
- ETA-280p3-2.overrides: this run `ok`, earlier run `contestable`

### `openai-codex-gpt-6-luna-cross-family-2026-12-14.json` — 12 differences

- ETA-278-01.statement: this run `wrong`, earlier run `ok`
- ETA-278-3.statement: this run `wrong`, earlier run `ok`
- ETA-278p1-1.statement: this run `contestable`, earlier run `ok`
- ETA-278p1-3.overrides: this run `contestable`, earlier run `ok`
- ETA-279-B.defLinks: this run `wrong`, earlier run `ok`
- ETA-280-1.statement: this run `wrong`, earlier run `ok`
- ETA-280-1.overrides: this run `wrong`, earlier run `ok`
- ETA-280-11.statement: this run `wrong`, earlier run `ok`
- ETA-280-3.conditions: this run `ok`, earlier run `missing`
- ETA-280-3.defLinks: this run `missing`, earlier run `ok`
- ETA-280p1.statement: this run `wrong`, earlier run `ok`
- ETA-280p3-1.conditions: this run `missing`, earlier run `ok`

### `openai-codex-gpt-6-luna-independent-reading-2026-12-14.json` — 17 differences

- ETA-278-01.statement: this run `wrong`, earlier run `ok`
- ETA-278-1.statement: this run `wrong`, earlier run `ok`
- ETA-278-3.statement: this run `wrong`, earlier run `ok`
- ETA-278p1-1.statement: this run `contestable`, earlier run `ok`
- ETA-278p1-3.overrides: this run `contestable`, earlier run `ok`
- ETA-279-B.defLinks: this run `wrong`, earlier run `ok`
- ETA-280-1.statement: this run `wrong`, earlier run `ok`
- ETA-280-1.overrides: this run `wrong`, earlier run `ok`
- ETA-280-11.statement: this run `wrong`, earlier run `ok`
- ETA-280-11.defLinks: this run `missing`, earlier run `ok`
- ETA-280-3.defLinks: this run `missing`, earlier run `ok`
- ETA-280-401.defLinks: this run `missing`, earlier run `ok`
- ETA-280p1.statement: this run `wrong`, earlier run `ok`
- ETA-280p3-1.conditions: this run `missing`, earlier run `ok`
- ETA-280p3-2.kind: this run `contestable`, earlier run `ok`
- ETA-280p3-2.statement: this run `wrong`, earlier run `ok`
- ETA-280p3-2.conditions: this run `missing`, earlier run `ok`

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure (named dependencies are gap calls)
- Versions after the pinned date

French version was checked for all 22 rules; prior raw runs also report bilingual coverage, so no previously unchecked menu item was newly covered.

## Evidence

- Raw verdicts: [JSON](openai-codex-gpt-6-luna-r2-2026-12-15.json)
 - Statement hash: `stmt-4f0fd5bf` (verified against registry entry on `main`).
- Run record added to `docs/rules-blocks.json`.

The complete field counts and all anchored reasons are in the raw record.
