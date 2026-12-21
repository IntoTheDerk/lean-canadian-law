# Verification: disposition hearing records

- **Block:** `cc-mental-disorder-hearing-records` (claim issue #1416)
- **Layer:** second-reading. The block entry on `main` does not record the drafter’s model family, so the registry rule requires this layer.
- **Drafter’s model family:** not recorded in the block entry on `main`; whether this run is same-family cannot be established from that entry. The prior verification identifies its reviewer as same-family, but that does not establish the drafter’s family.
- **Reviewer of record:** independent lawyer-agent second reading, OpenAI Codex GPT-6 Luna
- **Date:** 2026-12-19
- **Claim statement hash:** `stmt-1ef89170` (published parent claim hash recorded in the block entry; the note separately records computed child hash `stmt-8d08cd81`)
- **Source:** Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`; Criminal Code C-46, EN/FR, point-in-time 2026-07-18, XML current-date 2026-07-21. EN SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; FR SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.
- **Applicable intervals checked:** s. 672.51 `[2014-07-11, 2026-07-19)`; s. 672.52 `[2006-01-02, 2026-07-19)`; s. 672.53 `[2003-01-01, 2026-07-19)`, with commencement recorded as 1992-02-04. Applicability and commencement evidence are in [source-applicability.md](source-applicability.md).
- **Scope:** all 22 rules and all eight fields per rule (176 field verdicts), bilingual operative Body ss. 672.51–672.53.

## Findings

Three contestable bilingual scope issues affect six fields:

- **s. 672.51(7)(b), statement and conditions:** the French text says serious prejudice outweighs the public interest in disclosure of the whole record (`ce préjudice l’emporte sur l’intérêt public à la communication de tout le dossier`). The draft states that protection takes precedence over the public interest in disclosure, without preserving that comparator and object. The shared scope needs adjudication.
- **s. 672.51(8), statement and conditions:** the draft encodes the English inspection restriction. The French additionally bars delivery of the record segment and communication of its contents (`ne peut être remise … et son contenu ne peut leur être communiqué`). The draft mentions this as a reserved access-mode difference but does not carry it into the operative scope.
- **s. 672.52(2), statement and conditions:** the draft follows the English list of transcript, related documents/information and filed exhibits. The French instead names the hearing record (`procès-verbal`) and related information or exhibits. The material categories and shared meaning need adjudication.

Counts by field and class: statement — 3 contestable; conditions — 3 contestable. No other field defects were found. No amounts or typed formulas occur in this block.

The detailed readings, statutory anchors, gap calls and escalation alternatives are in the [raw verdict file](openai-codex-gpt-6-luna-2026-12-19.json). No prior-run reasoning was used. The disagreement list compares the three contestable calls with the prior final reread, which marked the overall rules as passing while retaining bilingual reservations.

## Mechanical and compiler checks

- Golden corpus: PASS, committed-only; every committed-file expectation reproduced.
- Counts: PASS; every recountable CSV agrees with `counts.json`.
- Accounting: PASS; 22 rules, 0 unaccounted items.
- Comparators and boundary suites: not applicable; there are no typed formulas.
- Targeted Lean check: PASS, `lake env lean CaLaw/Rules/CcMentalDisorderHearingRecords.lean`.
- Full build: PASS, `lake build CaLaw` (251 jobs; existing linter warnings only).
- `sorry` / `native_decide` scan in `CaLaw` and `Rules`: no matches.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

The French version was checked rule by rule. Applicability evidence and the stated source coverage were checked; no claims are made for later versions or events outside the pinned intervals.
