# Cross-family verification: cc-records-production

- **Block:** `cc-records-production` — Third-party and prosecutor records production
- **Layer:** `cross-family-judge`
- **Reviewer of record:** Independent lawyer agent; OpenAI Codex, GPT-6 Luna (`gpt-6-luna`)
- **Date:** 2026-12-15
- **Drafter family on `main`:** Google Gemini (`google/gemini-4-neon`), recorded in the block notes in `docs/rules-blocks.json` on `main`; this reviewer is a different family.
- **Claim / statement hash:** Claim #1014; `stmt-435b6c42` (verified in the block entry on `main`).
- **Source version:** Criminal Code (C-46), Justice Canada `laws-lois-xml` baseline `855cdfc65207a6906c414e09a77d7f93267c5356`; compared candidate `37bd482b1bbcff2da542853f6b14c7cf5b6f836f`; English and French consolidations dated 2026-07-22; `lims:pit-date` 2026-07-18 and `lims:current-date` 2026-07-21. English SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`; French SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`.
- **Applicable interval reviewed:** `[2026-07-18, 2026-07-22)`; the XML current-date of 2026-07-21 is inclusive. No claim is made beyond this pinned interval.

## Scope

Judged all 65 rules and all eight fields (kind, actor, statement, conditions, amounts, formula, overrides, and defLinks) against English and French text for all 19 live sections within ss. 278.1–278.28. The XML marks every scoped section in force from 2026-07-18 in both languages; no direct repealed placeholder occurs in the scoped sections. The amendments are cited as 2026, c. 19, s. 34. Transition or savings treatment for proceedings begun before 2026-07-18 is not established by the consolidated sections and is recorded as a gap call.

The packet includes each encoded record, full bilingual section text, definition closure and named gaps, override neighborhoods, golden-case inventory, and error-pattern library. There are no block-specific fact-pattern goldens. The rules contain no typed formulas.

## Mechanical layers

- `python3 tools/check_golden.py --committed-only`: PASS; every committed-file golden expectation reproduced, with 0 faults moved to the table class.
- `python3 tools/check_counts.py`: PASS; `counts.json` agrees with every recountable CSV.
- `tools/accounting.py`: not applicable; no `accounting-vars-cc-records-production.json` exists.
- `tools/comparators.py` and `tools/boundary.py`: not applicable; no typed formulas are present.
- Quote and override substring validation against pinned English XML: PASS; all 65 quotes and 14 override phrases are present, 0 failures.
- `lake build CaLaw`: PASS; the single throttled build completed successfully (150 jobs). It emitted only existing linter warnings in unrelated modules.

## Findings

Across 520 fields: **500 ok, 7 wrong, 10 missing, and 3 contestable**; 54 rules are ok on every field. Field totals:

| Field | Ok | Wrong | Missing | Contestable |
|---|---:|---:|---:|---:|
| kind | 64 | 0 | 0 | 1 |
| actor | 65 | 0 | 0 | 0 |
| statement | 59 | 4 | 0 | 2 |
| conditions | 59 | 2 | 4 | 0 |
| amounts | 65 | 0 | 0 | 0 |
| formula | 65 | 0 | 0 | 0 |
| overrides | 58 | 1 | 6 | 0 |
| defLinks | 65 | 0 | 0 | 0 |

- **Kind:** One contestable classification at `CC-278.13-2`: permission captures the right to appear and make submissions, while the same subsection separately says participants “are not compellable as witnesses.” An isolated adjudication confirmed the distinct effect but could not settle how the one-kind record should represent both.
- **Statements:** Wrong at `CC-278.11-1` and `CC-278.2-1`: “listed sexual offences (or historical equivalents)” omits paragraph (a)’s other-Act sexual-offence / sexual-purpose catchall and paragraph (b)’s test that the alleged conduct would be an offence under paragraph (a) if it occurred on or after the relevant day. Wrong at `CC-278.13-2` and `CC-278.22-2`: each paraphrase limits related persons to those connected to “the record,” while its provision expressly covers “the record or therapeutic record.” Contestable at `CC-278.18-1.1` and `CC-278.27-1.1`: “without ... identifying another protected person” may or may not carry the separate safeguard against revealing particulars likely to identify that person.
- **Conditions:** Wrong at `CC-278.11-1` and `CC-278.2-1` for the same omitted offence-list scope and historical-conduct test. Missing at `CC-278.15-3`, `CC-278.18-1.1`, `CC-278.24-3`, and `CC-278.27-1.1`, where the hearing event or disclosure pathways are carried in the statement but not the conditions field.
- **Overrides:** Wrong at `CC-278.28`: the deeming target should be the determination treated as a question of law, not ss. 675 and 676 (the purpose provisions). Missing at `CC-278.11-1` and `CC-278.2-1`: the ranged exceptions leave 29 and 28 encoded target provisions without individual edges (57 total; error pattern 52). Missing at `CC-278.12-7` and `CC-278.21-7`: the personal-service exceptions have no edge to their encoded service requirements. Missing at `CC-278.15-3` and `CC-278.24-3`: each directly applies three encoded provisions to a second hearing, but no override edges record the positive application relation. The isolated adjudication found no existing override kind represents that relation without changing its meaning; this is a schema gap.
- **Actor, amounts, formula, and defLinks:** all 260 fields in these categories are ok.

### Escalations and adjudications

Five questions were sent for isolated same-runner fallback adjudication because `gpt-6.2-sol` was unavailable. The fallback used draft records, statutory text, and `docs/rule-shape.md` only. It is recorded as a same-family fallback, not cross-family adjudication credit.

1. `CC-278.13-2`: the permission and non-compellability effects are distinct; whether the single-kind record can represent both remains contestable.
2. `CC-278.18-1.1` and `CC-278.27-1.1`: the paraphrase may cover indirect identification, but the statutory identity and particulars limbs are separately stated; retain contestable findings.
3. `CC-278.15-3` and `CC-278.24-3`: neither `exception`, `forGreaterCertainty`, `subjectTo`, `notwithstanding`, nor `deeming` faithfully represents the positive “apply in the case of a hearing” relation. Record a schema gap pending a distinct application relation.

Gap calls also identify external definitions/procedure and penalties (s. 2, Part XXII Form 16.1, s. 787(1)), appellate procedure (ss. 675–676), predicate offences, sibling admissibility rules (ss. 278.29–278.38), case-law application of statutory standards, and transition/savings treatment before 2026-07-18.

## Bilingual review

The English and French versions materially agree on 63 rules. Two wording differences have a shared meaning: s. 278.21(7)'s English source phrase omits “on,” while French confirms the personal service is on the complainant; s. 278.25(6)'s retention period is expressed as the later of appeal events in English and exhaustion of appeal avenues in French. No unresolved bilingual divergence remains.

## Comparison with the prior run

The registry records a same-family Google Gemini second reading; its raw verdict file is not present here, so field-by-field comparison is unavailable. This run disagrees with the registry’s report that the range-target findings on `CC-278.11-1` and `CC-278.2-1` were resolved: the current edges still use the ranged provision as one unencoded target, while pattern 52 calls for edges to each encoded provision in that range. The second-reading summary does not mention the offence-list scope omissions, participant-class omissions, or the other override findings above.

## Not checked

- **French version:** checked for all 65 rules.
- **Case law:** not checked; statutory-standard gap calls are recorded.
- **Guidance divergence:** not checked; no administrative guidance was consulted.
- **Provisions outside the closure:** not checked beyond the named external references and dependencies listed above.
- **Versions after the pinned date:** not checked.

CBCA or provincial Securities Act intersection: none identified in this Criminal Code procedural-records block.

## Evidence

- Raw verdicts: [openai-codex-gpt-6-luna-2026-12-15.json](openai-codex-gpt-6-luna-2026-12-15.json)
- Packet and pinned source text: [openai-codex-gpt-6-luna-2026-12-15-packet.json](openai-codex-gpt-6-luna-2026-12-15-packet.json)
