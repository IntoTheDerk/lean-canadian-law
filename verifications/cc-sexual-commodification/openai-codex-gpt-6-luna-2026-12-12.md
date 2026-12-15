# CC sexual commodification — second-reading verdict

**Role:** independent lawyer agent  
**Runner:** OpenAI Codex (GPT-6 Luna)  
**Date:** 2026-12-12  
**Source:** Criminal Code (C-46), Justice Canada XML pinned 2026-07-18; current-date 2026-07-21, EN/FR  
**Layer:** second-reading; drafter family absent on main  
**Statement hash:** `stmt-fc509f1b`

## Mechanical outputs

- Golden: PASS; counts: PASS; Lean slice: PASS; full build: PASS (91 jobs).
- Accounting: one documented false positive at s. 286.2(3); comparators and boundary: n/a.
- French version: checked across all five provisions. Not checked: case law, guidance divergence, provisions outside the closure, versions after the pinned date.

## Escalations

- **CC-286.2-3, kind (contestable):** evidentiary presumption, not a definition; encoded as definition by documented lack-of-kind convention. Anchor: “in the absence of evidence to the contrary, proof that the person received ... benefit.”
- **CC-286.2-5, kind (contestable):** disables s. 286.2(4) exceptions on listed facts and better fits `applicationGate` than definition. Anchor: “Subsection (4) does not apply ... if ... (a)...(e).”

## Per-rule verdicts

| Rule | kind | actor | statement | conditions | amounts | formula | overrides | defLinks |
|---|---|---|---|---|---|---|---|---|
| CC-286.1-1 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.1-1-a-i | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.1-1-a-ii | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.1-1-b-i | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.1-1-b-ii | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.1-2 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.1-3 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.1-4 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.1-5 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.2-1 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.2-2 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.2-3 | contestable | ok | ok | ok | ok | ok | ok | ok |
| CC-286.2-4-a | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.2-4-b | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.2-4-c | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.2-4-d | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.2-5 | contestable | ok | ok | ok | ok | ok | ok | ok |
| CC-286.2-6 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.3-1 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.3-2 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.4 | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.5-1-a | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.5-1-b | ok | ok | ok | ok | ok | ok | ok | ok |
| CC-286.5-2 | ok | ok | ok | ok | ok | ok | ok | ok |

Every field has its tailored reason in the companion JSON verdict. Counts: 190 ok, 0 wrong, 0 missing, 2 contestable (both kind).

## Against prior runs

The registry records one earlier same-family second reading with aggregate rounds, but no per-field raw verdict file is committed or available. I make no itemized disagreement claim.

## Gap calls

- The draft’s gaps for cross-referenced s. 197(1), former s. 212(4), summary penalty s. 787(1), interpretive terms, and party-liability/conspiracy references are appropriately disclosed.
- No omitted s. 286.2(5)(e) edge: (e) is a trigger negating subsection (4) exceptions, not a separate exception target.
- No s. 286.5 immunity gap found: (1) covers 286.2/286.4 as stated; (2) covers enumerated secondary liability for 286.1–286.4, not principal liability.
