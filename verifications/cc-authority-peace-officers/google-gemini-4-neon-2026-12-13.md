# cc-authority-peace-officers: cross-family-judge run, 2026-12-13

- **Block:** `cc-authority-peace-officers` (Criminal Code (C-46))
- **Judge:** independent blind bilingual judge, Google Gemini (google/gemini-4-neon, two blind sittings via Antigravity under @muzammilrahimi); cross-family to the recorded Anthropic Claude drafter (claude-opus-5-5)
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Google Gemini 4 Neon judging an Anthropic Claude Opus 5.5 block from full Criminal Code Body EN/FR packets and docs/rule-shape.md only (two blind sittings, zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 47 of 47 rules, 376 of 376 fields (all 8 fields per rule), English and French bilingual pass on all 47 rules (checkout `6d5088d`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 352 |
| wrong | 2 |
| missing | 18 |
| contestable | 4 |

Rules right on all 8 fields: **28 of 47**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 1 contestable; actor: 1 wrong; statement: 1 wrong, 2 contestable; conditions: 4 missing; overrides: 1 missing; defLinks: 13 missing, 1 contestable.

Bilingual pass (47 rules): **28** agree, **17** diverge-shared-meaning, **2** diverge-escalate. Gap calls: **12**. Escalations: **2**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-25.1-6-NOTIFY` | `defLinks` | `contestable` | Includes CC-25.1-1-PO ('public officer'), which does not appear in this operative sentence (or in the rule's actor, statement, or conditions); only 'senior official' and 'competent authority' appear in the second sentence of s. 25.1(6), with 'public officer' appearing only in the first sentence encoded as CC-25.1-6. |
| `CC-25.1-8` | `conditions` | `missing` | The third condition omits the statutory non-exhaustive mandatory considerations in paragraph 25.1(8)(c) — specifically having regard to such matters as the nature of the act or omission, the nature of the investigation, and the reasonable availability of other means for carrying out law enforcement duties. |
| `CC-25.1-9` | `statement` | `contestable` | Condenses paragraph 25.1(9)(a) to 'believes on reasonable grounds that it is reasonable and proportional', omitting both the statutory comparator ('as compared to the nature of the offence or criminal activity being investigated') and the mandatory considerations ('having regard to such matters as the nature of the act or omission, the nature of the investigation and the reasonable availability of other means...'). |
| `CC-25.1-9` | `conditions` | `missing` | The second condition omits from paragraph 25.1(9)(a) the statutory comparator ('as compared to the nature of the offence or criminal activity being investigated') and the mandatory non-exhaustive factors ('having regard to such matters as the nature of the act or omission, the nature of the investigation and the reasonable availability of other means for carrying out the public officer’s law enforcement duties'). |
| `CC-25.3-1` | `statement` | `contestable` | Item (e) in the statement says only 'the nature of the acts or omissions committed', omitting the statutory scope limitation that paragraph (e) covers specifically acts or omissions committed under the s. 25.1(6) designations (a), under the s. 25.1(9)(a) authorizations (b), and in the manner described in s. 25.1(9)(b) (c) — not all acts/omissions justified under s. 25.1(8) generally. |
| `CC-25.4-2` | `statement` | `wrong` | Paragraph (b) in the statement omits the statutory qualifier 'under the direction and control of a public officer' after 'a person acting covertly', materially broadening the third protected class beyond the statutory text. |
| `CC-26` | `kind` | `contestable` | Section 26 establishes criminal responsibility for excess force according to the nature and quality of the act rather than enacting a standalone prohibition; as the statement itself notes, a liability/scope-limiting reading (penalty or definition) is equally plausible. |
| `CC-27-a` | `defLinks` | `missing` | 'property' is a defined term in Criminal Code s. 2 relied on by s. 27(a)(ii), but is neither linked in defLinks nor marked as an unencoded gap in the statement. |
| `CC-27.1-1` | `conditions` | `missing` | The conditions refer to 'the offence' without stating the statutory limitation that it must be 'an offence against this Act or another Act of Parliament' (excluding provincial or foreign offences). |
| `CC-27.1-1` | `defLinks` | `missing` | 'in flight' (defined for aircraft in Criminal Code s. 7(8)) and 'property' (defined in s. 2) are statutory defined terms relied on here, but are neither linked in defLinks nor marked as gaps in the statement. |
| `CC-27.1-2` | `overrides` | `missing` | Per docs/rule-shape.md, an application gate requires a subjectTo override edge on the gate provision pointing to the gated rule (27.1(1)), where the gating words appear; overrides is empty. |
| `CC-27.1-2` | `defLinks` | `missing` | 'in flight' is defined for aircraft in Criminal Code s. 7(8) and governs this territorial gate, but is neither linked in defLinks nor named as a gap in the statement. |
| `CC-28-2-b` | `actor` | `wrong` | The actor states 'required to receive and detain a person arrested under the warrant', dropping 'who he believes has been' and thereby stating as fact the very point on which the keeper may be mistaken. |
| `CC-28-2-b` | `conditions` | `missing` | The conditions omit the opening chapeau precondition of s. 28(2), 'Where a person is authorized to execute a warrant to arrest', which governs paragraph (b) as well as paragraph (a). |
| `CC-28-2-b` | `defLinks` | `missing` | 'prison' is a defined term in Criminal Code s. 2 relied on by 'keeper of a prison', but is neither linked in defLinks nor marked as an unencoded gap in the statement. |
| `CC-30` | `defLinks` | `missing` | 'peace officer' is a defined term in Criminal Code s. 2 relied on here, but is neither linked in defLinks nor marked as an unencoded gap in the statement. |
| `CC-31-1` | `defLinks` | `missing` | 'peace officer' is a defined term in Criminal Code s. 2 central to this rule, but is neither linked in defLinks nor marked as an unencoded gap in the statement. |
| `CC-31-2` | `defLinks` | `missing` | 'peace officer' is a defined term in Criminal Code s. 2 central to this rule, but is neither linked in defLinks nor marked as an unencoded gap in the statement. |
| `CC-32-1` | `defLinks` | `missing` | 'peace officer' is a defined term in Criminal Code s. 2 central to this rule, but is neither linked in defLinks nor marked as an unencoded gap in the statement (unlike 'riot, s. 64'). |
| `CC-32-2` | `defLinks` | `missing` | 'military law' is a defined term in Criminal Code s. 2 governing who is covered by s. 32(2), but is neither linked in defLinks nor marked as an unencoded gap in the statement. |
| `CC-32-3` | `defLinks` | `missing` | 'peace officer' is a defined term in Criminal Code s. 2 relied on here, but is neither linked in defLinks nor marked as an unencoded gap in the statement. |
| `CC-32-4` | `defLinks` | `missing` | 'peace officer' is a defined term in Criminal Code s. 2 relied on here, but is neither linked in defLinks nor marked as an unencoded gap in the statement. |
| `CC-33-1` | `defLinks` | `missing` | 'peace officer' is a defined term in Criminal Code s. 2 central to this duty, but is neither linked in defLinks nor marked as an unencoded gap in the statement (unlike ss. 67 and 68). |
| `CC-33-2` | `defLinks` | `missing` | 'peace officer' is a defined term in Criminal Code s. 2 central to this immunity, but is neither linked in defLinks nor marked as an unencoded gap in the statement. |

## Bilingual escalations

1. **`CC-25.1-6`** (`bilingual`):
   - Reading A: English text places 'if the senior official is of the opinion that' in the chapeau governing both (a) and (b), making exigent-circumstances infeasibility in (a) a subjective-opinion test with a stricter 'not feasible' standard, and does not expressly require the senior official to act personally.
   - Reading B: French text places 'le fonctionnaire supérieur estime' only in paragraph (b), making paragraph (a) an objective condition with a softer threshold ('l’autorité compétente peut difficilement le désigner'), requires the senior official to act personally ('peut lui-même désigner'), and frames (b) as 'un fonctionnaire public est justifié' without 'in the circumstances of the case'.
2. **`CC-25.4-1`** (`bilingual`):
   - Reading A: English text requires written notification to any person whose property was 'lost or seriously damaged' as a result of the s. 25.1(9) act or omission, covering non-destructive loss of property (consistent with s. 25.1(9)'s 'loss of or serious damage to property' / 'la perte de biens ou des dommages importants').
   - Reading B: French text requires written notification only where property was destroyed or seriously damaged ('ont été détruits ou ont subi des dommages importants'), excluding property that was lost (e.g., stolen or diverted) without being physically destroyed — creating a conflict between the narrower shared meaning (step 1 of R. v. Daoust) and the surrounding statutory scheme (step 2).

## Gap calls

- External Criminal Code s. 2 and Part definitions relied on by reference but not encoded in this chunk: 'peace officer', 'public officer' (s. 2 base definition), 'bodily harm', 'indictable offence', and criminal negligence / obstructing justice concepts in s. 25.1(11).
- External statutory regimes excluded or preserved by reference: Part I of the Controlled Drugs and Substances Act and its regulations and Division 1 of Part 1 of the Cannabis Act (s. 25.1(14)); common-law and statutory protections/defences/immunities (s. 25.1(12)); and other legal requirements governing collection of evidence (s. 25.1(13)).
- Prose conditions debt under Design Plan v2: conditions across CC-25-2, CC-25.1-3.1, CC-25.1-4, CC-25.1-6, CC-25.1-6-NOTIFY, CC-25.1-8, CC-25.1-9, CC-25.1-10, CC-25.1-11, CC-25.1-14, CC-25.2-REPORT, CC-25.3-2, and CC-25.4-1 remain untyped prose strings.
- Section 25.4(2) (competent authority's power to delay s. 25.4(1) written notification) appears in the packet's section 25.4 text and is referenced by CC-25.4-1, but is not encoded in rules 0..23 (gap if not encoded in a subsequent chunk of the block).
- CC s. 2 definition of 'peace officer' is relied on by ss. 30, 31(1), 31(2), 32(1), 32(3), 32(4), 33(1), and 33(2), but is neither linked in defLinks nor named as an unencoded gap in their statements.
- CC s. 7(8) definition of 'in flight' (for aircraft) is relied on by ss. 27.1(1) and 27.1(2), but is neither linked in defLinks nor named as an unencoded gap.
- CC s. 2 definition of 'prison' is relied on by s. 28(2)(b) ('keeper of a prison'), but is neither linked in defLinks nor named as an unencoded gap.
- CC s. 2 definition of 'military law' is relied on by s. 32(2), but is neither linked in defLinks nor named as an unencoded gap.
- CC s. 2 definition of 'property' is relied on by ss. 27(a) and 27.1(1), but is neither linked in defLinks nor named as an unencoded gap.
- CC ss. 494–495 (arrest without warrant powers) are substantively incorporated by s. 27(a)(i) ('might be arrested without warrant') and are not encoded or named as a gap in CC-27-a.
- External statutory dependencies named in statements remain unencoded: Aeronautics Act regulations (s. 27.1(2)), definition of 'riot' in CC s. 64 (s. 32), and riot proclamation/offences in CC ss. 67 and 68(a)–(b) (s. 33(1)).
- All prose conditions across this chunk remain marked debt pending stage 4a typed Cond predicates (Design Plan v2); open-textured case-law standards ('reasonable grounds', 'good faith', 'reasonably necessary', 'manifestly unlawful') also live outside the statute book.

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 1): `CC-25.1-7 [overrides/T1] trigger 'subject to' in the provision text is not covered by any override edge's words: ...s (7) a designation under subsection (3) or (6) may be made subject to conditions, including conditions limiting (a) the duration of the des...`
- `tools/check_design_rules.py` (exit 0): `design-rules: 77 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- comparator accounting, boundary suites, and combination properties: not applicable (block has 0 typed formulas)
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-07-18)
