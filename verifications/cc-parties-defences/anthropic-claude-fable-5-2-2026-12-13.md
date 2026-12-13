# cc-parties-defences: cross-family-judge run, 2026-12-13

- **Block:** `cc-parties-defences` (Criminal Code (C-46))
- **Judge:** @muzammilrahimi (Anthropic Claude Fable 5.2, independent blind bilingual cross-family judge)
- **Layer:** `cross-family-judge` — The block's registry entry on main explicitly records 'Drafter of record: Steward run, Muse Spark (Meta family), 2026-12-12'; this judge is Anthropic Claude Fable 5.2 (different family).
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 22 of 22 rules, 176 of 176 fields (all 8 fields per rule), English and French bilingual pass on all 22 rules (checkout `d876e6a`).
- **Raw verdicts:** `anthropic-claude-fable-5-2-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 163 |
| wrong | 5 |
| missing | 1 |
| contestable | 7 |

Rules right on all 8 fields: **14 of 22**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 2 wrong, 1 contestable; statement: 1 wrong, 2 contestable; conditions: 1 contestable; overrides: 2 wrong, 2 contestable; defLinks: 1 missing, 1 contestable.

Bilingual pass (22 rules): **12** agree, **9** diverge-shared-meaning, **1** diverge-escalate. Gap calls: **10**. Escalations: **2**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-2-ORG` | `defLinks` | `contestable` | Paragraph (a) of the definition uses 'municipality', which s. 2 defines. The term is neither encoded nor named as an external gap, unlike 'firearm' on CC-2-WPN. |
| `CC-22.2-FAULT` | `conditions` | `contestable` | The third condition encodes the EN wording of limb (b). FR requires the mental state in the offence's definition, which is the narrower reading and the one Daoust would usually prefer. The statement flags the divergence, but the condition as written rests on an unadjudicated choice. |
| `CC-23.1-FGC` | `overrides` | `contestable` | The three forGreaterCertainty edges are sound. The fourth edge treats 'notwithstanding the fact that' as an override of a fact. Rule-shape reserves a non-provision target for the deeming edge only, and otherwise requires a provision or the words that name the target. The target string is a paraphrase ('aided, abetted, counselled...'), not the provision's words. The fact fits better in the statement. |
| `CC-33.1-1` | `overrides` | `contestable` | The provision has no 'notwithstanding' words, and the edge's target is a legal requirement, neither a provision nor words naming one. The drafter says so in the note. A reviewer could as well carry the displacement in the statement with no edge. Recording it as a notwithstanding edge stretches OverrideKind without a proposal. |
| `CC-33.1-3` | `kind` | `contestable` | Rule-shape lists scope provisions under definition, but it also says new rules use applicationGate where a provision fixes when another rule applies. Subsection (3) fixes when s. 33.1(1) applies. Either kind is defensible, and applicationGate with an edge to 33.1(1) is the newer convention. |
| `CC-35-1` | `statement` | `wrong` | The statement says 'property' has no definition in s. 2. Section 2 defines it (FR 'biens ou propriété'). The gap note must read that the s. 2 definition exists and is not encoded in this slice. |
| `CC-35-1` | `defLinks` | `missing` | The definition closure for s. 35 includes the s. 2 definition of 'property'. No rule encodes it and no link exists. It must be encoded, or named correctly as an external gap. |
| `CC-35-2` | `kind` | `wrong` | The provision fixes when s. 35(1) applies. Rule-shape says new rules use applicationGate for that case, and that definition was the pilot's stopgap before the kind existed. The statement's appeal to rule-shape for the definition kind misreads it. |
| `CC-35-2` | `statement` | `contestable` | The legal content is accurate. The convention claim ('carried as a definition ... per docs/rule-shape.md, with the gate carried as the subjectTo edge') contradicts the applicationGate and exception-edge convention. |
| `CC-35-2` | `overrides` | `wrong` | Rule-shape assigns the words 'does not apply' to the exception edge, and a gate's exception edge points to the gated subsection. A subjectTo edge on 35(2) aimed at 35(1) says 35(2) is subject to 35(1), which inverts the relationship. The edge should be exception with target 35(1). |
| `CC-35-3` | `kind` | `wrong` | Same defect as CC-35-2: this is a gate on s. 35(1), and new rules use applicationGate. The slice also now differs from the pilot's treatment of the mirror s. 34(3) as a prohibition. |
| `CC-35-3` | `statement` | `contestable` | The legal content is accurate. The claim that rule-shape supports definition plus a subjectTo edge is not. |
| `CC-35-3` | `overrides` | `wrong` | The words 'does not apply' call for an exception edge targeting 35(1). The subjectTo edge runs in the wrong direction. |

## Bilingual escalations

1. **`CC-22.2-FAULT`** (`conditions`):
   - Reading A: EN: the senior officer must have 'the mental state required to be a party to the offence'. This covers any mode of participation under ss. 21 and 22, including the intent of an aider, abettor or counsellor.
   - Reading B: FR: the senior officer must be 'dans l’état d’esprit requis par la définition de l’infraction', which is the mens rea in the offence's own definition. This is the narrower reading and the one the Daoust shared-meaning step would ordinarily prefer, yet the slice encodes EN.
2. **`CC-22.2-FAULT`** (`conditions`):
   - Reading A: EN limbs (b) and (c): the officer 'directs the work of other representatives' (plural, a supervisory act) and fails to take 'all reasonable measures'.
   - Reading B: FR limbs (b) and (c): the officer 'fait en sorte ... qu’un agent de l’organisation accomplisse le fait' (any causing, one agent suffices, which is broader than EN) and fails to take 'les mesures voulues' (the requisite measures, a different and arguably lower standard than all reasonable measures). No single version is narrower across both limbs.

## Gap calls

- The s. 2 definition of 'property' ('biens ou propriété') exists, is used by s. 35 and is not encoded. CC-35-1 wrongly says no such definition exists.
- The s. 2 definition of 'municipality' is used in the 'organization' definition and is neither encoded nor named as a gap.
- The s. 2 definition of 'every one, person and owner' (includes Her Majesty and an organization) is not encoded. It is the textual hook that lets 'every one' and 'a person' in ss. 22, 24, 34 and 35 reach organizations under ss. 22.1 and 22.2.
- The s. 2 definition of 'firearm' is not encoded. CC-2-WPN names this correctly.
- Sections 22(1), 22(3), 34(1), 34(3) and 46(1) to (3) are said to be encoded in pilot-cc. Those rules are not in the packet and were not judged. The block's reliance on them is unverified here.
- Section 22(3) diverges between the languages: EN 'counsel includes procure, solicit or incite' (inclusive, three verbs), FR 'conseiller s’entend d’amener et d’inciter' (exhaustive 's’entend', two verbs, plus a definition of 'conseil'). This affects CC-22-2 and CC-23.1-FGC through the pilot rule CC-22-3 and should have a Daoust note there.
- The slice is internally inconsistent on defences: s. 35(1) and s. 45 are exemption, s. 43 is permission, and the s. 35(2) and (3) gates are definition while the pilot's s. 34(3) is prohibition. One convention should be chosen.
- CC-23.1-FGC and CC-33.1-1 use notwithstanding edges with a fact or a legal requirement as target. Rule-shape reserves non-provision targets for deeming edges, so this needs a proposal or removal.
- Amounts and formula are empty on all 22 rules. That is correct: none of these provisions states an amount, threshold or computation.
- The case-law content of ss. 43, 34(2) and 33.1 is outside the text. The statements for ss. 43 and 34(2) say so; CC-33.1-1 carries no such note.

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 0): `accounting: 22 rules, 0 unaccounted items`
- `tools/check_design_rules.py` (exit 0): `design-rules: 76 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- comparator accounting, boundary suites, and combination properties: not applicable (block has 0 typed formulas)
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-07-18)
