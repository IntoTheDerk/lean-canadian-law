# cc-kidnapping-trafficking-abduction: cross-family-judge run, 2026-12-13

- **Block:** `cc-kidnapping-trafficking-abduction` (Criminal Code (C-46))
- **Judge:** @muzammilrahimi (Google Gemini 4 Neon, independent blind bilingual cross-family judge)
- **Layer:** `cross-family-judge` — The block's registry entry on main explicitly records 'same-family: Anthropic Claude (claude-opus-5-5) in Claude Code' (and generator header '# Drafter: Anthropic Claude (Claude Code, Opus 5.5)'); this judge is Google Gemini 4 Neon (different family), clearing the block's first cross-family verification.
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 40 of 40 rules, 320 of 320 fields (all 8 fields per rule), English and French bilingual pass on all 40 rules (checkout `d876e6a`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 294 |
| wrong | 0 |
| missing | 17 |
| contestable | 9 |

Rules right on all 8 fields: **18 of 40**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 3 contestable; actor: 4 contestable; conditions: 1 missing, 2 contestable; amounts: 13 missing; overrides: 1 missing; defLinks: 2 missing.

Bilingual pass (40 rules): **31** agree, **5** diverge-shared-meaning, **4** diverge-escalate. Gap calls: **10**. Escalations: **4**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-279-1.1-a` | `actor` | `contestable` | The statutory chapeau addresses the offender ('Every person who commits an offence under subsection (1) is guilty ... and liable'), not the sentencing court (contrast s. 279(1.21), which expressly names 'the court'). |
| `CC-279-1.1-a` | `conditions` | `missing` | Omits the statutory tiering conditions in subparagraphs (i) and (ii) that distinguish the 5-year minimum ('in the case of a first offence') from the 7-year minimum ('in the case of a second or subsequent offence'). |
| `CC-279-1.1-a.1` | `actor` | `contestable` | The statutory chapeau subject is the offender ('Every person who commits an offence under subsection (1)'), not the sentencing court. |
| `CC-279-1.1-a.2` | `actor` | `contestable` | The statutory chapeau subject is the offender ('Every person who commits an offence under subsection (1)'), not the sentencing court. |
| `CC-279-1.1-a.2` | `amounts` | `missing` | Captures the 5-year minimum term but omits the statutory victim age threshold of 16 years ('under 16 years of age'). |
| `CC-279-1.1-b` | `actor` | `contestable` | The statutory chapeau subject is the offender ('Every person who commits an offence under subsection (1)'), not the sentencing court. |
| `CC-279-1.2` | `conditions` | `contestable` | The second condition commits to the English boundary ('10 years have not elapsed', i.e. < 10 years) over the French boundary ('précédant de plus de dix ans', under which an earlier conviction at exactly 10 years still counts); while defensible under penal strict construction, the bilingual conflict is unresolved. |
| `CC-279-1.2` | `defLinks` | `missing` | Omits in-block definition rule CC-279-1.3, which is expressly enacted 'For the purposes of subsection (1.2)' to govern what counts as an earlier conviction (sequence of convictions only). |
| `CC-279-2` | `amounts` | `missing` | Omits the statutory 10-year maximum term of imprisonment on indictment. |
| `CC-279.01-1-b` | `amounts` | `missing` | Captures the 4-year minimum term but omits the statutory 14-year maximum term of imprisonment in the same paragraph. |
| `CC-279.01-2` | `kind` | `contestable` | Subsection (2) does not define 'consent'; it bars/invalidates the consent defence for charges under s. 279.01(1), functioning as an applicationGate (or prohibition) rather than a definition, and no convention strain is recorded per rule-shape.md. |
| `CC-279.01-3` | `overrides` | `missing` | Per rule-shape.md, a provision that directs one thing be treated as another (here, treating cohabitation/habitual company as proof of control/direction/influence for the purpose of exploitation, absent contrary evidence) requires a deeming override edge with targetEncoded = false. |
| `CC-279.011-1-a` | `amounts` | `missing` | Captures the 6-year mandatory minimum but omits the statutory victim age threshold of 18 years ('under the age of eighteen years'). |
| `CC-279.011-1-b` | `amounts` | `missing` | Captures the 5-year minimum term but omits both the statutory 14-year maximum term of imprisonment and the 18-year victim age threshold. |
| `CC-279.011-2` | `kind` | `contestable` | Subsection (2) bars/invalidates the consent defence for charges under s. 279.011(1) rather than defining 'consent', functioning as an applicationGate (or prohibition) with no convention strain recorded per rule-shape.md. |
| `CC-279.02-1` | `amounts` | `missing` | Omits the statutory 10-year maximum term of imprisonment on indictment. |
| `CC-279.02-2` | `amounts` | `missing` | Captures the 2-year mandatory minimum but omits the statutory 14-year maximum term of imprisonment. |
| `CC-279.03-1` | `amounts` | `missing` | Omits the statutory 5-year maximum term of imprisonment on indictment. |
| `CC-279.03-2` | `amounts` | `missing` | Captures the 1-year mandatory minimum but omits the statutory 10-year maximum term of imprisonment. |
| `CC-279.1-2.1` | `defLinks` | `missing` | Missing in-block definition link to CC-279.1-2.2 (s. 279.1(2.2)), which explicitly governs s. 279.1(2.1) by defining how 'earlier' convictions are determined (sequence of convictions only). |
| `CC-280-1` | `amounts` | `missing` | Omitted statutory numeric thresholds from amounts: victim age cutoff of 16 years ('under the age of 16 years') and maximum indictable imprisonment of 5 years ('not more than five years'), even though this block populates amounts for minimum terms and the 10-year lapse. |
| `CC-281` | `amounts` | `missing` | Omitted statutory numeric thresholds from amounts: victim age cutoff of 14 years ('under the age of 14 years') and maximum indictable imprisonment of 10 years ('not more than 10 years'). |
| `CC-282-1` | `amounts` | `missing` | Omitted statutory numeric thresholds from amounts: victim age cutoff of 14 years ('under the age of 14 years') and maximum indictable imprisonment of 10 years ('not exceeding ten years'). |
| `CC-283-1` | `amounts` | `missing` | Omitted statutory numeric thresholds from amounts: victim age cutoff of 14 years ('under the age of 14 years') and maximum indictable imprisonment of 10 years ('not exceeding ten years'). |
| `CC-286` | `kind` | `contestable` | Section 286 bars a defence in criminal proceedings under ss. 280-283 rather than defining a term, computation, purpose, or scope; 'prohibition' (something may not happen, cf. CC s. 9 in docs/rule-shape.md) fits better than 'definition'. |
| `CC-286` | `conditions` | `contestable` | Conditions is empty despite the express applicability scope ('In proceedings in respect of an offence under sections 280 to 283') and the excluded defence fact ('that a young person consented to or suggested any conduct of the accused'), unlike CC-284 and CC-285 which encode the ss. 280-283 proceeding trigger in conditions. |

## Bilingual escalations

1. **`CC-279-1.2`** (`conditions`):
   - Reading A: English text ('if 10 years have elapsed', >= 10 years excluding custody time) excludes a prior conviction at exactly 10 years, sparing the offender the 7-year mandatory minimum (aligned with strict construction of penal statutes).
   - Reading B: French text ('précédant de plus de dix ans', > 10 years excluding custody time) still counts a prior conviction at exactly 10 years as an earlier offence triggering the 7-year minimum.
2. **`CC-279.1-1`** (`statement`):
   - Reading A: English text of s. 279.1(1): narrows the target of inducement to 'any person, other than the hostage', includes 'or cause to be committed', covers 'utters, conveys or causes any person to receive a threat' with passive 'will be caused', and uses defined term 'bodily harm'.
   - Reading B: French text of s. 279.1(1): omits 'other than the hostage' ('une personne'), omits 'or cause to be committed' and 'causes any person to receive a threat', uses active 'menace de causer la mort ... ou de la blesser' instead of 'lésions corporelles'.
3. **`CC-279.1-2.1`** (`conditions`):
   - Reading A: English text ('if 10 years have elapsed', >= 10 years excluding custody time) excludes a prior conviction at exactly 10 years (5-year mandatory minimum).
   - Reading B: French text ('précédant de plus de dix ans', > 10 years excluding custody time) still counts a prior conviction at exactly 10 years as an earlier offence (7-year mandatory minimum).
4. **`CC-284`** (`statement`):
   - Reading A: English text of s. 284 extends valid consent to any 'other person having the lawful possession, care or charge' of 'any young person'.
   - Reading B: French text of s. 284 ('l’autre personne qui avait la garde ou la charge légale de la personne âgée de moins de quatorze ans en question') omits 'lawful possession' (narrower defence / broader liability) and specifies age under 14.

## Gap calls

- Systematic omission of maximum imprisonment terms from `amounts` across ss. 279(2) (10 years), 279.01(1)(b) (14 years), 279.011(1)(b) (14 years), 279.02(1) (10 years), 279.02(2) (14 years), 279.03(1) (5 years), and 279.03(2) (10 years), even while mandatory minimums are encoded in `amounts` on the same provisions.
- Systematic omission of statutory victim age thresholds from `amounts` in s. 279(1.1)(a.2) (under 16 years) and s. 279.011(1)(a)-(b) (under 18 years).
- Missing deeming override edge on CC-279.01-3 for the statutory rebuttable presumption in s. 279.01(3).
- Missing defLink from CC-279-1.2 to in-block interpretive rule CC-279-1.3 (which expressly governs s. 279(1.2)).
- External Criminal Code definitions relied on by ss. 279-279.03 without in-block definition rules: s. 2 ('every one'/'person', 'firearm', 'criminal organization'), s. 84(1) ('restricted firearm', 'prohibited firearm'), s. 467.1(1) ('criminal organization'), s. 268 ('aggravated assault'), s. 273 ('aggravated sexual assault'), and the predicate offences referenced in s. 279(1.2)(b)-(c) (ss. 85(1)-(2), 220, 236, 239, 244, 244.2, 272, 273, 344, 346).
- Systematic omission in amounts across CC-280-1, CC-281, CC-282-1, and CC-283-1: victim age cutoffs (16 years in s. 280(1); 14 years in ss. 281, 282(1), 283(1)) and maximum indictable imprisonment terms (5 years in s. 280(1); 10 years in ss. 281, 282(1), 283(1)) are left out of the structured amounts field even though minimum terms and the 10-year recidivism lapse are populated.
- CC-279.1-2.1 omits in-block definition link CC-279.1-2.2 (s. 279.1(2.2)), which directly governs how earlier convictions are sequenced for s. 279.1(2.1).
- External statutory definitions relied on by reference outside this slice: bodily harm, firearm, criminal organization, Attorney General (s. 2); restricted firearm, prohibited firearm (s. 84(1)); listed predicate offences in s. 279.1(2.1)(b)-(c) (ss. 85(1)/(2), 220, 236, 239, 244, 244.2, 272, 273, 344, 346); custody order and parenting order under federal/provincial family law (ss. 282-283).
- Undefined statutory and case-law terms in ss. 279.04, 279.1, and 280-286: labour or a service, organ or tissue (s. 279.04); confines, imprisons, forcibly seizes, detains (s. 279.1(1)); lawful authority, possession, lawful care or charge, unlawfully, imminent harm, young person (undefined in Part VIII EN text for ss. 284-286), and guardian in s. 284 (outside s. 280(2)'s express scope of ss. 280 to 283).
- Prose conditions across rules 20..39 remain marked debt under Design Plan v2 (pending typed Cond predicates).

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 1): `CC-279-1.1-a.2 [defLinks/D1] defined term 'guardian' is used in the provision text but its definition (CC-280-2) is not linked`
- `tools/check_design_rules.py` (exit 0): `design-rules: 76 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- comparator accounting, boundary suites, and combination properties: not applicable (block has 0 typed formulas)
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-07-18)
