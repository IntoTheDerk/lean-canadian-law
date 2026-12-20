# cc-maid-suicide-organs: cross-family-judge run, 2026-12-13

- **Block:** `cc-maid-suicide-organs` (Criminal Code (C-46))
- **Judge:** independent blind bilingual judge, Google Gemini (google/gemini-4-neon, three blind sittings via Antigravity under @muzammilrahimi); cross-family to the recorded Anthropic Claude drafter (claude-opus-5-5)
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Google Gemini 4 Neon judging an Anthropic Claude Opus 5.5 block from statutory EN/FR packets and docs/rule-shape.md only (three blind sittings, zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 70 of 70 rules, 560 of 560 fields (all 8 fields per rule), English and French bilingual pass on all 70 rules (checkout `08e6405`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 539 |
| wrong | 1 |
| missing | 9 |
| contestable | 11 |

Rules right on all 8 fields: **53 of 70**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 1 wrong, 2 contestable; actor: 3 contestable; statement: 1 contestable; conditions: 4 missing, 3 contestable; amounts: 4 missing; overrides: 2 contestable; defLinks: 1 missing.

Bilingual pass (70 rules): **53** agree, **15** diverge-shared-meaning, **2** diverge-escalate. Gap calls: **16**. Escalations: **2**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-240.1-3` | `actor` | `contestable` | The encoded actor is 'a court sentencing a person who commits an offence under s. 240.1(1) or (2)', whereas the statutory text never names a court and instead imposes guilt and liability directly on the offender ('Everyone who commits an offence under subsection (1) or (2) is guilty ... and liable to imprisonment'). |
| `CC-240.1-3` | `amounts` | `missing` | The provision establishes an explicit statutory maximum imprisonment term ('not more than 14 years' / 'maximal de quatorze ans', comparator <= 14 years), but the structured amounts array is empty. |
| `CC-241-1-a` | `amounts` | `missing` | The chapeau of s. 241(1) fixes an explicit statutory maximum punishment ('not more than 14 years' / 'maximal de quatorze ans', comparator <= 14 years), but the structured amounts array is empty. |
| `CC-241-1-b` | `amounts` | `missing` | The chapeau of s. 241(1) governing paragraph (b) fixes an explicit statutory maximum punishment ('not more than 14 years' / 'maximal de quatorze ans', comparator <= 14 years), but the structured amounts array is empty. |
| `CC-241-3` | `conditions` | `contestable` | Splitting the statutory clause into a separate second condition ('the medical assistance in dying is provided in accordance with s. 241.2') converts the purpose-governed infinitive ('for the purpose of aiding [a practitioner] to provide ... in accordance with section 241.2') into an apparent requirement that MAID actually be provided, which could wrongly exclude a helper where MAID is later withdrawn or not completed. |
| `CC-241-5.1` | `overrides` | `contestable` | Unlike s. 241(2)-(5), s. 241(5.1) states unqualifiedly that the health care professional 'commits an offence' ('ne commet pas d’infraction') without restricting itself to s. 241(1). Encoding edges only to 241(1)(a) and 241(1)(b) without an unencoded edge to other offences omits its application to non-s. 241 offences (such as counselling culpable homicide under s. 22/s. 464 regarding clinician-administered MAID), even though the statement candidly notes that the subsection names no paragraph. |
| `CC-241.2-1` | `amounts` | `missing` | Paragraph (1)(b) sets an explicit statutory minimum age threshold ('at least 18 years of age' / 'âgée d’au moins dix-huit ans', comparator >= 18 years), but the structured amounts array is empty. |
| `CC-241.2-2.1` | `overrides` | `contestable` | The override edge uses kind 'deeming' with a provision designation target ('241.2(2)(a)') and targetEncoded=false; per docs/rule-shape.md, deeming edges carry a subject-matter target rather than a provision designation, and pointing to unencoded '241.2(2)(a)' leaves no kernel-resolved override edge from 241.2(2.1) to encoded rule CC-241.2-2 ('241.2(2)'), even though the marginal note is 'Exclusion' and CC-241.2-2 links back via defLinks. |
| `CC-241.2-3-b` | `conditions` | `contestable` | Subparagraphs (i) and (ii) are duplicated inside `conditions` phrased as 'the practitioner ensures that ...', which turns the operative duty itself into a self-referential precondition rather than stating only the conditions under which the duty applies (unlike the parallel rules for s. 241.2(3)(a), (c)–(f)). |
| `CC-241.2-3-h` | `conditions` | `missing` | The encoded `conditions` state only the chapeau's general timing ('the duty is met before the practitioner provides medical assistance in dying') and omit paragraph (3)(h)'s stricter statutory temporal condition that this duty be performed 'immediately before providing the medical assistance in dying'. |
| `CC-241.2-3.1-b` | `conditions` | `contestable` | Subparagraphs (i) and (ii) are duplicated inside `conditions` phrased as 'the practitioner ensures that ...', turning the operative duty itself into a self-referential precondition rather than stating only the conditions under which the duty applies (unlike the parallel rules for s. 241.2(3.1)(a), (c)–(f)). |
| `CC-241.2-3.1-k` | `conditions` | `missing` | The encoded `conditions` state only the chapeau's general timing ('the duty is met before the practitioner provides medical assistance in dying') and omit paragraph (3.1)(k)'s stricter statutory temporal condition that this duty be performed 'immediately before providing the medical assistance in dying'. |
| `CC-241.2-3.2` | `statement` | `contestable` | Describes s. 241.2(3)(h) solely as 'the express-consent requirement', omitting that paragraph (3)(h) also requires giving the person an opportunity to withdraw their request immediately before providing MAID (s. 241.2(3.2) waives paragraph (3)(h) as a whole); also omits in the summary of subparagraph (a)(iv) that the advance consent is specifically to administration 'by the medical practitioner or nurse practitioner' who entered into the written arrangement. |
| `CC-241.2-3.2` | `conditions` | `missing` | Condition (a)(iv) omits the statutory requirement that the person consented specifically to administration 'by the medical practitioner or nurse practitioner' (the same practitioner with whom the written arrangement was made, reinforced by French 'il lui administre'), stating only 'consented to the administration of a substance'. |
| `CC-241.2-3.2` | `defLinks` | `missing` | Omits `CC-241.2-3.3`, which is encoded as a definition rule explicitly clarifying what does not constitute a demonstration of refusal or resistance 'for the purposes of paragraph (3.2)(c)' (and which is linked in `defLinks` of `CC-241.2-3.4`). |
| `CC-241.2-5` | `kind` | `contestable` | The statutory operative text is permissive ('may act as an independent witness'), whereas the rule encodes it as a definition (noting the convention in statement). While s. 241.2(5) fixes who qualifies as an independent witness for ss. 241.2(3)(c) and (3.1)(c), encoding an explicit 'may act' rule as definition rather than permission is contestable under rule-shape.md. |
| `CC-241.2-5.1` | `kind` | `contestable` | The statutory operative text explicitly confers a permission ('is permitted to act as an independent witness') as a carved-out exception to paragraphs (5)(c) and (d), yet it is encoded as a definition to pair with s. 241.2(5). Encoding it as definition rather than permission (or exemption) is contestable under rule-shape.md. |
| `CC-241.2-9` | `kind` | `wrong` | Under rule-shape.md, 'exemption' means a class is taken out of a charge or a duty. Section 241.2(9) does not exempt a class from any duty imposed by s. 241.2; as its marginal note ('Clarification'), operative text ('For greater certainty, nothing in this section compels...'), and the rule's own override note state, s. 241.2 imposes no duty on anyone to provide or assist in providing MAID. Under rule-shape.md, a scope/clarification provision belongs in 'definition' (with its 'forGreaterCertainty' edge), not 'exemption'. |
| `CC-241.2-9` | `actor` | `contestable` | If s. 241.2(9) is encoded as a scope/clarification definition under rule-shape.md, its actor must be 'the Act' rather than 'an individual'; additionally, 'an individual' reflects the narrower EN text rather than FR 'quiconque'. |
| `CC-241.31-3` | `conditions` | `missing` | The conditions list compresses paragraph (a) and omits the explicit statutory consent conditions in subparagraphs (a)(i)(B) and (a)(i)(C) ('if the person consents to providing this/that information') as well as the internal carve-out in (a)(i)(C) ('other than information that must be provided in relation to the assessment of eligibility... and the application of safeguards'). Under rule-shape.md, conditions and carve-outs written inside the provision's own text belong in conditions. |
| `CC-241.4-3` | `actor` | `contestable` | The rule names 'a court sentencing a person who commits an offence under s. 241.4(1) or (2)' as the actor, whereas the statutory text mentions no court and makes the offender the subject bearing liability ('Everyone who commits an offence under subsection (1) or (2) is guilty of ... and liable to imprisonment...'), consistent with rule-shape.md's definition of penalty as 'liability to a penalty and its measure'. |

## Bilingual escalations

1. **`CC-241.31-3`** (`bilingual`):
   - Reading A: English s. 241.31(3)(b) omits intersectionality ('based on race, Indigenous identity, disability or other characteristics') and s. 241.31(3)(c) authorizes regulations respecting 'disposal' of information (a broader records-management concept that can include transfer or archiving as well as destruction).
   - Reading B: French s. 241.31(3)(b) expressly adds intersectionality ('soit sur l’intersection de telles caractéristiques') and s. 241.31(3)(c) narrows the regulatory head to 'la destruction de ces renseignements' (destruction only).
2. **`CC-243`** (`bilingual`):
   - Reading A: English s. 243 ('in any manner disposes of the dead body of a child') encompasses broadly discarding, abandoning, or parting with a child's dead body with intent to conceal the mother's delivery.
   - Reading B: French s. 243 ('de quelque manière, fait disparaître le cadavre d’un enfant') narrows the actus reus to making the body disappear (removing it from view or discovery); under R. v. Daoust and strict construction, this narrower French reading conflicts with broader English readings of 'disposes of'.

## Gap calls

- Structured amounts are unencoded (empty amounts arrays) on four rules that state explicit statutory numeric bounds with comparators: CC-240.1-3 (<= 14 years), CC-241-1-a (<= 14 years), CC-241-1-b (<= 14 years), and CC-241.2-1 (>= 18 years of age).
- CC-241-5.1 encodes forGreaterCertainty edges only to s. 241(1)(a) and s. 241(1)(b), omitting an unencoded edge for other Criminal Code offences (such as counselling culpable homicide under s. 22/s. 464 regarding clinician-administered MAID) covered by the unqualified phrase 'commits an offence' / 'ne commet pas d’infraction'.
- External statutory definitions relied on by rules 0..23 are not encoded in this slice: 'every one' (Criminal Code s. 2), 'party to' (s. 21), 'counsel' (s. 22(3)), and 'province' (Interpretation Act s. 35(1), which extends 'province' to Yukon, the Northwest Territories, and Nunavut).
- Statutory terms lacking Criminal Code definitions in rules 0..23 remain unencoded case-law or provincial-law gaps: 'organ', 'informed consent', 'consideration', 'recklessness' (s. 240.1); 'abet', 'aid', 'suicide', and the unwritten mens rea (s. 241(1)); 'explicit request' (s. 241(5)); 'health care professional' (s. 241(5.1)); 'reasonable but mistaken belief' (s. 241(6)); provincial licensing regimes for practitioners and pharmacists (s. 241.1); and 'health services funded by a government', 'capable of making decisions', 'voluntary request', 'palliative care', 'serious and incurable illness, disease or disability', 'advanced state of irreversible decline in capability', and 'mental illness' (s. 241.2(1)-(2.1)).
- Conditions across rules 0..23 remain encoded as prose strings rather than typed Lean Cond predicates (recorded as Design Plan v2 debt).
- External statutory definition of 'writing' (Criminal Code, s. 2) is relied on by s. 241.2(3)(b)(i), (3)(e), (3.1)(b)(i), (3.1)(e), (3.2)(a)(ii), and (3.2)(a)(iv) but not linked or noted as a gap in those rules.
- External statutory computation rule for '90 clear days' / 'quatre-vingt-dix jours francs' (Interpretation Act, s. 27(1)) lies outside this block (acknowledged in CC-241.2-3.1-i).
- Several undefined statutory standards used in these provisions are not flagged as gaps in their rule statements: 'difficulty communicating', 'all necessary measures', and 'reliable means' (s. 241.2(3)(g), (3.1)(j)); 'reasonable and available means' and 'serious consideration' (s. 241.2(3.1)(h)); 'imminent' and 'appropriate in the circumstances' (s. 241.2(3.1)(i)); and 'refusal' / 'resistance' beyond the involuntary-contact exclusion in s. 241.2(3.3) (s. 241.2(3.2)(c), (3.4)).
- All 23 rules carry prose conditions rather than typed Cond predicates (acknowledged as marked Design Plan v2 debt in every rule statement).
- CC-241.2-3.5: Statutory interaction gap—s. 241.2(3.5) does not expressly state whether the final-consent safeguard in s. 241.2(3)(h)/(3.1)(k) is waived (s. 241.3 refers only to s. 241.2(3.2)) or whether the refusal/resistance rules in ss. 241.2(3.2)(c), (3.3), and (3.4) apply to self-administration advance consent.
- CC-241.2-4 and CC-241.2-5: Undefined statutory phrases ('express direction', 'owner or operator of any health care facility', 'directly involved in providing health care services', 'directly provide personal care') are not marked as gaps in statement, and the statutory age threshold ('at least 18 years of age') is carried only in prose (amounts: []).
- CC-241.2-5.1: 'primary occupation' has no statutory definition and is not marked as a gap in statement.
- CC-241.31-3: Subparagraph (a)(i)'s 'or by a class of any of them' scope, the consent conditions in (a)(i)(B) and (C), and the eligibility/safeguards carve-out in (a)(i)(C) are omitted from conditions, and the EN 'disposal' vs FR 'destruction' divergence in paragraph (c) is not noted in statement.
- CC-241.31-3.1 and CC-241.31-6: Non-statutory death-certificate guidelines and the undefined discretionary trigger 'when appropriate' are not flagged as gaps.
- CC-241.3-SAFE, CC-241.31-4, CC-241.31-5, CC-241.4-3, CC-242, CC-243: Statutory maximum terms of imprisonment (five years / two years) live only in prose (amounts: []), and the s. 2 definition of 'every one' / 'person' (used in ss. 241.31(5), 241.4(1)-(3), and 243) is neither linked in defLinks nor noted as an external gap.
- CC-242: Undefined statutory phrases 'female person', 'about to be delivered', and 'permanently injured' are not listed among the marked case-law gaps in statement.

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 0): `accounting: 70 rules, 0 unaccounted items`
- `tools/check_design_rules.py` (exit 0): `design-rules: 76 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- comparator accounting, boundary suites, and combination properties: not applicable (block has 0 typed formulas)
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-07-18)
