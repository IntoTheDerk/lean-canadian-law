# Independent second reading: cc-forgery-documents

Reviewer of record: independent blind second reader, OpenAI Codex (GPT-6 Luna), 2026-12-15. Source: Justice Canada Criminal Code XML, commit `855cdfc65207a6906c414e09a77d7f93267c5356`, pit-date 2026-06-18, English and French. Fresh isolated run; same model family as drafting, so no cross-family credit.

The reader saw only the draft results JSON, full official provision text for ss. 366–378, and `docs/rule-shape.md`. Final reread of the corrected 55-rule slice found no unresolved defects across all 12 live sections. All quotes are present; encoded override edges and definition links resolve.

## Field tally

| Field | OK | Wrong | Missing | Contestable |
|---|---:|---:|---:|---:|
| id | 55 | 0 | 0 | 0 |
| provision | 55 | 0 | 0 | 0 |
| section | 55 | 0 | 0 | 0 |
| sectionLabel | 55 | 0 | 0 | 0 |
| kind | 55 | 0 | 0 | 0 |
| actor | 55 | 0 | 0 | 0 |
| statement | 55 | 0 | 0 | 0 |
| conditions | 55 | 0 | 0 | 0 |
| overrides | 55 | 0 | 0 | 0 |
| quote | 55 | 0 | 0 | 0 |
| formula | 55 | 0 | 0 | 0 |
| amounts | 55 | 0 | 0 | 0 |
| defLinks | 55 | 0 | 0 | 0 |

Kinds: {'prohibition': 30, 'definition': 9, 'exemption': 2, 'penalty': 14}. Conditions: 49 nonempty / 6 empty; all nonempty-condition rules carry the prose debt marker. Formula nonnull: 0; amount records: 11; definition links: 13; override edges: 7 (6 encoded, 1 external); combination theorems: 7; golden cases: 3.

## Pre-fix and final tallies

The first blind pass covered 53 rules and recorded rule-specific findings on 6 distinct IDs; 47/53 had no rule-specific finding. The final corrected packet contains 55 rules and was independently re-judged clean field by field (55/55).

## Correction reconciliation

11 findings were sustained and applied; 2 were not sustained; 0 sustained findings remain unapplied. The initial findings and dispositions are itemized in the adjacent JSON file.

Applied corrections include explicit prejudice/intent and communication-mode wording; separate conduct/penalty records; removal of false standalone s. 376 definition entries; mark/stamp/election-document links; the s. 25.1(1) public-officer gap; expanded quotes; the `sectionLabel` key; s. 366 notwithstanding edges; and prose-condition debt markers.

The suggestion to remove `CC-377-1-PENALTY`’s `CC-377-2` link was not sustained. The penalty applies to subsection (1) as a whole, including paragraphs (c) and (d); the rule condition explains that defined-term scope, and the official accounting scan passes. Sections 370, 371 and 373 are repealed in the pinned source, so they are not live-scope omissions.
