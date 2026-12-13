# csfa-loans-agreements: cross-family judge run, 2026-12-13

- **Block:** csfa-loans-agreements (Canada Student Financial Assistance Act, ss. 2 to 6.5)
- **Judge:** independent blind bilingual judge, Anthropic Claude Fable 5.2 (claude-fable-5-2)
- **Layer:** cross-family-judge. The block's registry entry records the drafter's family in its notes: "Independent blind bilingual second reading (Muse Spark, same family as drafter Muse Spark; no cross-family judge yet)". The drafter is Muse Spark; this judge is a different family.
- **Date:** 2026-12-13
- **Source version:** S-22.7.xml, English and French, lims:pit-date 2026-03-26, from laws-lois-xml commit 37bd482b1bbcff2da542853f6b14c7cf5b6f836f (Laws Site Update 2026-12-11). The registry entry names the file but records no consolidation date. All 46 quotes and all 5 edge words are verbatim in this snapshot.
- **Scope:** 46 of 46 rules, 368 of 368 fields, each judged against the English and the French text. Bilingual pass on all 46 rules.
- **Raw verdicts:** `anthropic-claude-fable-5-2-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 355 |
| wrong | 7 |
| missing | 5 |
| contestable | 1 |

Defects by field: statement 6 wrong; conditions 1 wrong and 3 missing; overrides 1 missing; defLinks 1 missing; actor 1 contestable. Kind, amounts and formula have none.

Bilingual pass: 35 rules agree, 11 diverge with a shared meaning, none escalated. Gap calls: 29. Escalations: 1.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| CSFA-D-FINANCIAL-ASSISTANCE | statement | wrong | Says the term is "Used by sections 3 to 6.5 throughout"; ss. 3, 4, 6, 6.1 and 6.3 do not use it (pattern 25). |
| CSFA-D-STUDENT-LOAN | statement | wrong | Says the term is "Used by sections 4 to 6.5 throughout"; ss. 4, 6, 6.31, 6.4 and 6.5 do not use it (pattern 25). |
| CSFA-3-1A | statement | wrong | Gives every authority the power over institutions both in and outside Canada; the text ties each power to the paragraph the authority was designated under. |
| CSFA-3-1A | conditions | missing | Empty; the paragraph (a) and paragraph (b) limits on each authority's power are not recorded (patterns 28, 30). |
| CSFA-3-2 | conditions | missing | Empty; "in the case of a designation of a class" and the "made by it" limit are in the statement only (pattern 32). |
| CSFA-5A | statement | wrong | Its summary drops the before-April 1, 2023 limit from (i) and (ii) and clauses (C) and (D) from (viii); the conditions carry the full text (pattern 23). |
| CSFA-5C | actor | contestable | Names the lender; the permission belongs to the parties who make the agreement, as the sibling rules have it. Escalated. |
| CSFA-5C | statement | wrong | Says section 12 "is encoded in block csfa-loans-certificates-limits"; the registry shows that block unclaimed, with no rules. |
| CSFA-5C | overrides | missing | "subject to the regulations" has no edge, though CSFA-6 carries one for the same form of words (pattern 18). |
| CSFA-D-SERVICE-PROVIDER | statement | wrong | Adds "for the purposes of section 6.2"; the text has no such scope words (French "ci-après") and s. 14 uses the term. |
| CSFA-6.2-2 | conditions | missing | Leaves out that the provider is one "that has entered into an agreement under subsection (1)" (pattern 32). |
| CSFA-6.2-2 | defLinks | missing | No link to the business day definition in s. 6.2(3) (pattern 17); the student loan link is surplus, since the text says "guaranteed student loan" under the Canada Student Loans Act (pattern 19). |
| CSFA-6.5 | conditions | wrong | Shortens ground (a) to "would facilitate an offence", dropping who commits it and under which Acts. |

Notes that are not defects:

- The designated educational institution rule marks its bilingual point "contestable pending the bilingual layer". On my reading the two versions give the same extension (English "means ... and includes", French "ou"), so no escalation is needed.
- French s. 6.1(2) requires approval "au préalable"; English is silent on timing. The rule follows English. Worth a note in the statement.
- French s. 3(2) lacks "made by it". The rule follows the narrower English text. Worth a note in the statement.
- The second condition on each of the 12 s. 2(2) rules ("The regulatory text itself is a named gap") and the seven listed matters in CSFA-6.2-1's conditions are not conditions the provision attaches. I recorded both as marked debt, not defects.

## Accounting layer

`tools/accounting.py` was run without a vars file, because this block has none. It exits 1 with 11 unaccounted items. They are attached in the raw file as findings of that layer and were not re-decided:

- defLinks, 4: Minister on CSFA-3-1A and on CSFA-D-SERVICE-PROVIDER; qualifying student on CSFA-5; business day on CSFA-6.2-2.
- overrides, 7: "subject to" on CSFA-5 and on CSFA-6.1-2; "deemed" twice on CSFA-5, twice on CSFA-5A and once on CSFA-5B.

Two of these coincide with my own findings: the business day link on CSFA-6.2-2, and the "subject to the regulations" words, which I place on CSFA-5C.

## Gap calls and escalation

29 gap calls, all for text outside the packet: the regulatory definitions behind the 12 s. 2(2) terms; the Canada Student Loans Act, Bank Act, Immigration and Refugee Protection Act, Indian Act, Financial Administration Act, Bankruptcy and Insolvency Act and Statutory Instruments Act; the Receipt and Deposit of Public Money Regulations, 1997; ss. 7, 10, 11, 12 and 15 of the Act; and the meaning of "holiday" in s. 6.2(3), which the block does not name as a gap.

One escalation, CSFA-5C actor. Reading A: the actor is the parties who make the agreement ("such an agreement may ... provide for"). Reading B: the actor is the lender, whom the agreed term binds ("the lender is, on application, required to provide financial assistance").

## Disagreements with earlier runs

The only earlier run is the Muse Spark second reading described in the registry notes. It filed no raw file and no entry in the verifications array, and it judged the rules before the fixes the notes describe, so every comparison below is inferred from the notes.

| Rule | Field | This run | Earlier run |
|---|---|---|---|
| CSFA-4-3 | kind | ok | not ok: it held that applicationGate is not a kind (recorded as not sustained) |
| CSFA-6.1-2 | kind | ok | not ok, same point |
| CSFA-6.2-2 | defLinks | missing | ok: its 21 findings were all in statement, conditions and overrides |
| CSFA-5C | actor | contestable | ok or contestable: its 2 contestable verdicts are not located |
| CSFA-D-PRESCRIBED, CSFA-3-2, CSFA-5A, CSFA-6.1-2, CSFA-D-SERVICE-PROVIDER | bilingual status | diverge with shared meaning | agree: not among its 5 diverging provisions |
| CSFA-3-1A | bilingual status | diverge with shared meaning | not judged as a separate rule (created by the later split of s. 3(1)) |

For my other 11 findings in statement, conditions and overrides, the notes do not say which rules that run's findings were on, so I cannot tell whether we disagree.

## Not checked

- Lean build: `lake build CaLaw` was not run in this environment (the operator skipped it). The slice's kernel theorems, its 5 golden theorems and its 5 combination theorems were read but not re-checked.
- The block's own golden check, for the same reason. `tools/check_golden.py --committed-only` passed but reports nothing specific to this block.
- Accounting as a block layer: no vars file exists for this block. The tool's 11 flags are attached, not re-decided.
- Comparator accounting, boundary suites, combination properties and boundary evaluation: not applicable, the block has no typed formulas.
- French version of the definition of "prescribed": none exists. The French version of every other rule was judged.
- Case law.
- Guidance divergence.
- Provisions outside the closure: the regulations, the other Acts listed under gap calls, and ss. 7, 10, 11, 12 and 15 of the Act. Section 14 was read only to see whether "service provider" is used outside s. 6.2.
- Versions after the pinned date (lims:pit-date 2026-03-26).

## Bottom line

The block is sound on kind, amounts and formula, and 37 of 46 rules are ok on all eight fields. Nine rules carry 13 findings that should go back to the drafter. The ones that change what the rule says about the law are CSFA-3-1A (statement and conditions), CSFA-6.5 (conditions), CSFA-D-SERVICE-PROVIDER (scope), CSFA-6.2-2 (conditions and links) and CSFA-5C (missing edge). The rest are inaccurate notes or summaries in statements. No rule was edited in this run.
