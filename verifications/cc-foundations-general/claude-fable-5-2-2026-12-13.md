# cc-foundations-general: cross-family-judge run, 2026-12-13

- **Block:** `cc-foundations-general` (Criminal Code (C-46))
- **Judge:** independent blind bilingual judge, Anthropic Claude (claude-fable-5-2, two blind sittings via Claude Code CLI under @muzammilrahimi); cross-family to the recorded Meta Muse Spark drafter
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Anthropic Claude Fable 5.2 judging a Meta Muse Spark block from full Criminal Code Body EN/FR packets and docs/rule-shape.md only (two blind sittings, zero exposure to prior runs or registry summaries).
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 43 of 43 rules, 344 of 344 fields (all 8 fields per rule), English and French bilingual pass on all 43 rules (checkout `08e6405`).
- **Raw verdicts:** `claude-fable-5-2-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 306 |
| wrong | 10 |
| missing | 3 |
| contestable | 25 |

Rules right on all 8 fields: **17 of 43**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 4 wrong, 6 contestable; actor: 2 wrong; statement: 2 wrong, 5 contestable; conditions: 1 wrong, 1 missing, 5 contestable; amounts: 1 contestable; overrides: 1 wrong, 2 missing, 4 contestable; defLinks: 4 contestable.

Bilingual pass (43 rules): **18** agree, **23** diverge-shared-meaning, **2** diverge-escalate. Gap calls: **23**. Escalations: **2**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-2-AG` | `defLinks` | `contestable` | Paragraph (a) of the definition depends on the list of proceedings fixed by s. 2.3(1), which is encoded in this slice as a definition-kind rule (CC-2.3-1). CC-2.3-1 links back to CC-2-AG, but CC-2-AG carries no link forward to CC-2.3-1, so the dependency is recorded in one direction only. |
| `CC-2.2-2` | `kind` | `wrong` | The contract defines exemption as a class taken out of a charge or a duty, which relieves the class of a burden. Section 2.2(2) does the opposite: it withdraws an entitlement from a class (the accused, and a person found guilty, NCR or unfit). Section 2.2(1) is a permission, not a charge or duty. The carve-out from s. 2.2(1) is already carried by the exception edge, so the kind should state the norm itself, a disentitlement (prohibition: something may not happen), not an exemption. |
| `CC-2.3-1` | `statement` | `contestable` | The statement shortens the reference to 'a paragraph 83.01(1)(a) terrorist activity offence' and 'a paragraph 83.01(1)(b) terrorist activity'. The text refers to paragraph (a) or (b) of the definition 'terrorist activity' in s. 83.01(1), not to a paragraph 83.01(1)(a) or (b) of the Act, so the citation is inexact. In paragraph (e) the statement resolves 'he or she' to 'the Attorney General' without saying which one; in context it is the Attorney General of Canada. The statement also adopts the reading that the outside-Canada condition in paragraph (c) attaches only to the second limb, without recording that the English is ambiguous and the French settles it. |
| `CC-2.3-1` | `conditions` | `contestable` | The conditions list is empty, yet paragraphs (c), (d) and (e) each attach a condition in the provision's own text. The consent condition in paragraph (e) is a true precondition of that limb and is carried only inside the statement. |
| `CC-2.3-1` | `overrides` | `missing` | The rule carries a deeming edge for the incorporated s. 7 deeming in paragraph (c) but none for the parallel deeming words in paragraph (d), which it records only in the statement and the edge note. The contract says every deeming in a provision needs its own edge. Either both incorporations get an edge or neither does; one of two is inconsistent. |
| `CC-2.3-2` | `conditions` | `wrong` | The single condition says that for paragraphs (b), (c), (e) and (f) the proceeding 'arises out of conduct that relates, in whole or in part, to' a prosecutable offence. That nexus appears only in paragraphs (b) and (c). Paragraphs (e) and (f) use the looser nexus 'in relation to any offence', so the condition misstates them. It also omits the paragraph (d) condition ('made in the course of a proceeding commenced or conducted by him or her') and the chapeau's scope and carve-out (an offence referred to in subsection (1) or under any Act of Parliament other than this Act or the Canada Elections Act). |
| `CC-2.3-2` | `defLinks` | `contestable` | The power is scoped by the offences 'referred to in subsection (1)', which is encoded here as a definition-kind rule (CC-2.3-1), but only CC-2-AG is linked. The statement also names no external gap for 'criminal organization offence' or 'peace officer', both s. 2 defined terms used in paragraphs (b) and (e), although sibling rules name their unencoded s. 2 terms. |
| `CC-2.3-3` | `conditions` | `contestable` | The only condition repeats the 'subject to the Director of Public Prosecutions Act' limit that the subjectTo edge already carries, so the same words are encoded twice. The provision's real scope condition, that the offence is one under the Canada Elections Act, is not in the conditions list. |
| `CC-3.1-1` | `kind` | `contestable` | Section 3.1(1) fixes when a judicial act takes legal effect. It defines no term or computed amount and is not a purpose or scope provision, so it fits the definition convention only by strain. The contract requires a provision carried under a convention to record the strain in the statement or an edge note. CC-3 does that; this rule does not. |
| `CC-3.1-1` | `statement` | `wrong` | The gap note says s. 2 defines only specific courts and officers and that 'justice' in its generic use is undefined. Section 2 defines 'justice' generally, and the French version of s. 3.1 uses the defined term 'juge de paix'. The unencoded term should be named as an s. 2 definition gap, not as an undefined generic word. |
| `CC-3.1-1` | `overrides` | `contestable` | The opening words make the rule yield to any other provision or order. The rule carries them only as a prose condition. A yielding clause of this kind is arguably a subjectTo or exception edge with an unencoded target (other provisions, or a court order), which would make the subordination visible as a marked gap. |
| `CC-3.1-2` | `overrides` | `contestable` | Same point as CC-3.1-1: the yielding clause is carried only as a prose condition, where a subjectTo or exception edge with an unencoded target would mark the subordination to other provisions and orders. |
| `CC-4-1` | `overrides` | `missing` | Section 4(1) deems twice: the card or stamp is deemed a chattel, and it is deemed equal in value to its face amount. The rule carries one edge whose target is only 'a chattel'. The contract says a provision can deem more than once and every deeming needs its own edge. The value deeming has no edge of its own. |
| `CC-4-3` | `statement` | `contestable` | In the text 'knowingly' stands before subparagraphs (i) and (ii) and governs both. The statement flattens this to 'knowingly has it in the actual possession or custody of another person, or has it in any place', which can be read as limiting 'knowingly' to the first limb. The mental element of the second limb should be explicit. |
| `CC-4-5` | `overrides` | `contestable` | The 'notwithstanding' here is a concession about a fact, not an override of any rule: nothing is displaced. The French uses a plain concessive ('bien qu’') with no override word, so on the shared meaning there is no override at all. The contract allows unencoded fact targets, so the edge is permitted, but it marks as an override something that is part of the definition's content. |
| `CC-4-6` | `actor` | `wrong` | The permission 'may be proved' belongs to whoever has to prove service or notice in a proceeding (the party tendering the proof). The person who served and the peace officer are the sources of the evidence (witness, deponent, certifier), not the bearers of the norm. The sibling rule CC-4-61 uses 'a person proving service of documents', which is the right actor for both. |
| `CC-4-7` | `conditions` | `contestable` | Conditions are empty, yet the power is limited to a person who appears to have signed one of the proof documents and to examination on the proof-of-service issue. The contract puts extent limits in conditions; here they sit only in the statement. |
| `CC-4-8` | `conditions` | `missing` | The provision applies only if the offence has an element of communication whose means is not specified. That 'if' clause is a condition written in the provision's own text and the conditions list is empty. |
| `CC-4-8` | `defLinks` | `contestable` | The rule turns on 'means of telecommunication', a term whose meaning comes from outside this slice (the Interpretation Act defines telecommunications). No link and no named gap in the statement, unlike the other rules that name their external terms. |
| `CC-5` | `kind` | `wrong` | 'saving' is not one of the seven RuleKind values in docs/rule-shape.md, which lists it under 'Two kinds that do not exist yet'. The contract carries a saving as an exception edge on a rule of an existing kind (here definition, as a scope provision). If a later proposal added the kind, the contract page I was given does not show it. |
| `CC-6-2` | `conditions` | `contestable` | Conditions are empty, yet the bar applies only to an offence committed outside Canada. CC-13 and CC-15, which have the same 'no person shall be convicted' form, list their triggering fact as a condition; this rule does not. |
| `CC-6-3` | `statement` | `wrong` | The statement attaches 'or any regulation made thereunder' to paragraph (b) only and then declares a bilingual divergence. In the English text those words follow paragraph (b) after a break with no space, the mark of flush closing words that apply to both paragraphs. Read that way, a regulation under an Act of Parliament is an enactment in English too, which is what the French says expressly. The claimed divergence does not exist and the encoded English reading is too narrow. |
| `CC-10-1` | `defLinks` | `contestable` | The statement names 'provincial court judge' as an unencoded s. 2 term but is silent on 'justice', which is also an s. 2 defined term used in the same list. No link and no named gap. |
| `CC-10-3` | `kind` | `wrong` | 'applicationGate' is not one of the seven RuleKind values; docs/rule-shape.md says a gate is carried as a definition until a proposal adds the kind. The provision is also not a clean gate: its first limb fixes the appeal forum and its second incorporates Part XXI with modifications. |
| `CC-10-3` | `statement` | `contestable` | The statement says the applicationGate kind and the exception edge are 'per docs/rule-shape.md'. That page says the opposite on both points: carry a gate as a definition, with a subjectTo edge. The statement also joins two operative limbs (forum, and application of Part XXI) in one rule. |
| `CC-10-3` | `overrides` | `wrong` | The edge is typed 'exception', but the words extend Part XXI to s. 10 appeals; nothing is excepted or disapplied. The contract gives a gate a subjectTo edge, and treats a bare cross-reference as statement content with no edge because nothing is overridden. |
| `CC-11` | `kind` | `wrong` | 'saving' is not one of the seven RuleKind values in docs/rule-shape.md. The exception edge with a saving note is the prescribed carrier; the rule itself needs an existing kind. |
| `CC-12` | `kind` | `contestable` | The section has two operative limbs of different kinds: exposure to proceedings under any of the Acts, and a bar on double punishment. One 'prohibition' rule carries both. The contract asks for one operative statement per rule, and s. 6(1) was split in this same slice for the same reason. |
| `CC-12` | `conditions` | `contestable` | 'No contrary intention appears' is listed as a condition of the whole rule, which is kinded on the double-punishment bar. In the French the qualifier sits inside the first clause and the bar starts a fresh clause ('mais elle n'est pas'), so the qualifier most naturally limits only the exposure to proceedings. |
| `CC-13` | `kind` | `contestable` | The contract's own example of 'prohibition' is a 'no conviction' provision (CC s. 9), and CC-6-2 in this slice, with the same 'no person shall be convicted' wording, is a prohibition. 'Exemption' is defensible because a class is taken out of liability, but the slice is not consistent. |
| `CC-13` | `amounts` | `contestable` | The rule turns on a numeric age threshold with a strict comparator (under twelve). It is carried only as prose in the condition and 'amounts' is empty. The contract allows prose amounts for prose rules, so this is debt, not an error. |
| `CC-14` | `kind` | `contestable` | The section forbids no conduct. It denies legal effect to a consent and removes it as an answer to criminal responsibility, which reads as a principle (definition by convention) more than a prohibition. The compound actor shows the strain. |
| `CC-15` | `kind` | `contestable` | Same point as CC-13: a 'no person shall be convicted' provision is the contract's example of a prohibition and CC-6-2 is kinded that way. 'Exemption' is defensible but inconsistent within the slice. |
| `CC-16-3` | `kind` | `contestable` | The provision puts a burden on a party, which is a duty-shaped norm. Carrying it as a definition forces the actor departure the statement admits. |
| `CC-16-3` | `actor` | `wrong` | docs/rule-shape.md says definition rules carry "the Act" as actor. This rule is a definition with the actor 'the party that raises the issue'. Either the kind or the actor must change; a declared departure inside the block is the silent extension the contract rules out. |
| `CC-17` | `statement` | `contestable` | The statement restates the immediacy and presence requirements with no note that their constitutional force is fixed outside the text (R. v. Ruzic, 2001 SCC 24, held them of no force). The contract requires a named gap where meaning lives in case law; CC-16-1 names its case-law gap and this rule does not. |
| `CC-17` | `overrides` | `contestable` | The exception edge targets s. 17 itself and is marked encoded. The contract treats a carve-out written inside the provision's own text as a condition, and the rule already lists it there. A self-targeting edge overrides nothing and records the same limit twice. |
| `CC-20` | `statement` | `contestable` | The statement encodes 'executed' with no bilingual note. The French verb list has no equivalent of 'executed' and adds 'rendus' (made), so whether execution of a warrant on a holiday is covered differs between the versions. |

## Bilingual escalations

1. **`CC-2.3-2`** (`bilingual`):
   - Reading A: English, as encoded: under paragraphs (b) and (c) the Attorney General of Canada may prosecute a criminal organization offence, or an offence under s. 354, 355.2, 355.4 or 462.31, that arises out of conduct that merely 'relates, in whole or in part, to' an offence the Attorney General of Canada has power to prosecute. A loose connection between the conduct and the federal offence is enough.
   - Reading B: French: the conduct must itself constitute, in whole or in part, such an offence ('tout comportement constituant en tout ou en partie une infraction pour laquelle il dispose d’un pouvoir de poursuite'). This is narrower, and under the shared-meaning rule the narrower common meaning would normally prevail, which would shrink the encoded condition. Subsection (2) is 'for greater certainty' and its list is illustrative ('include' / 'notamment'), which may limit the practical effect, but the rule's condition and statement currently fix the broader English nexus with no note.
2. **`CC-20`** (`bilingual`):
   - Reading A: English: a warrant authorized by this Act may be executed on a holiday, as well as issued ('may be executed, issued, given or entered into'). This is the reading encoded.
   - Reading B: French: the listed instruments may be 'décernés, délivrés, remis, rendus ou contractés' on a holiday, that is issued, delivered, given, made or entered into. No verb covers execution, so on the narrower common meaning s. 20 does not validate executing a warrant on a holiday.

## Gap calls

- CC-2.3-2: 'criminal organization offence' (paragraph (b)) and 'peace officer' (paragraph (e)) are s. 2 defined terms used by the rule and are not named as external gaps in its statement, unlike the sibling rules.
- CC-2.3-2: the paragraph (d) condition ('made in the course of a proceeding commenced or conducted by him or her') and the chapeau carve-out ('other than this Act or the Canada Elections Act') are not in the conditions list.
- CC-3.1-1 and CC-3.1-2: 'justice' is an s. 2 defined term (FR 'juge de paix') used by both rules. CC-3.1-1 wrongly says it is undefined; CC-3.1-2 does not name it at all. 'Provincial court judge', which the 'justice' definition relies on, is not named either.
- CC-2.2-1: 'relative' and 'dependant' are undefined terms left to interpretation; only 'spouse' is named as an external gap.
- CC-2-PROP and CC-2-VS: the English 'includes' against the French bare list is not recorded in either rule's statement, although other rules in the chunk carry bilingual notes for smaller differences.
- CC-2.3-1: the paragraph (c) attachment ambiguity (whether the outside-Canada condition qualifies the s. 7(3.71) limb) is resolved silently in the statement.
- Deeming edge targets in CC-3, CC-4-1, CC-4-3 and CC-4-6 name only the deemed result ('a chattel', 'a statement made under oath'), not the subject matter deemed. The contract's example names both ('a trust, deemed an individual in respect of the trust property').
- CC-2-CLP: the one-year minimum cohabitation period is carried only in prose (statement and quote); the amounts list is empty. The contract permits this for prose rules, but the threshold and its comparator ('at least' / 'au moins') are not machine-visible.
- CC-2.1 bundles 18 cross-referenced terms in one rule, while the contract says one rule per defined term. Acceptable as a single cross-reference provision, but none of the 18 terms resolves to a definition rule in this chunk.
- Quotes in CC-2-CLP, CC-2.1 and CC-2.3-3 contain a space before a comma (for example 'Act , the') that does not appear in the packet's section text. This is presumably the checker's whitespace normalisation around XML tags; it could not be confirmed as verbatim against the packet text alone.
- Subsections 4(7) and 4(8) appear in the packet's section text but have no rule among rules 0..21. Whether they are encoded later in the block cannot be determined from this packet. The same holds for s. 2 terms other than the six encoded here.
- CC-2.2-2 relies on a statement that 'mental disorder' is encoded elsewhere as CC-2-MD; this could not be checked under the blindness rule.
- CC-5, CC-11, CC-10-3: the kinds 'saving' and 'applicationGate' are not among the seven RuleKind values in docs/rule-shape.md, which says both 'do not exist yet'. Either a proposal added them and the contract page is stale, or the three rules need an existing kind.
- CC-6-3: the English closing words 'or any regulation made thereunder' apply to paragraphs (a) and (b) alike. The encoding limits them to (b), so regulations under an Act of Parliament are left out of 'enactment', and CC-6-1 and CC-6-1B inherit the narrow reach through their shared condition.
- CC-4-8: the 'if' clause is not in conditions, and 'means of telecommunication' (Interpretation Act) is neither linked nor named as an external gap.
- CC-10-1: 'justice' is an s. 2 term used in the provision and is not named as an unencoded term, though 'provincial court judge' is.
- CC-10-3: the forum limb (appeal lies to the court of appeal of the province where the proceedings take place) has no rule of its own; it rides inside a rule kinded and edged as a gate on Part XXI.
- CC-12: the exposure to proceedings under any of the Acts is an operative limb with no rule of its own, and the 'contrary intention' qualifier is attached to the whole rule.
- CC-14: the override that disapplies s. 14 for medical assistance in dying sits in another provision outside this slice and is not named in the statement.
- CC-17: the statement does not name the case-law limit on the 'immediate' and 'present' requirements (R. v. Ruzic, 2001 SCC 24).
- CC-16-1: the French 'juger de' against the English 'appreciating' is not recorded in the rule's bilingual note.
- CC-20: the rule records no bilingual note although the French verb list lacks 'executed'.
- CC-13: the age threshold and its strict comparator are carried in prose only.

## Mechanical layers

- `tools/check_golden.py --committed-only` (exit 0): `GOLDEN CHECK PASSED (committed-only): every committed-file golden expectation reproduced (0 fault(s) moved to the table class, listed above)`
- `tools/check_counts.py` (exit 0): `COUNTS CHECK PASSED: counts.json agrees with every recountable CSV (sections, subdivisions and tombstones exist only in counts.json and are unchecked here)`
- `tools/accounting.py` (exit 1): `CC-2-VICTIM [defLinks/D1] defined term 'property' is used in the provision text but its definition (CC-2-PROP, CC-4-1) is not linked`
- `tools/check_design_rules.py` (exit 0): `design-rules: 76 warning(s), 0 error(s)`

## Not checked

- Lean build: lake build CaLaw was not run for this read-only verification run; slice kernel theorems are checked by repository CI
- comparator accounting, boundary suites, and combination properties: not applicable (block has 0 typed formulas)
- case law
- guidance divergence
- provisions outside the closure
- versions after the pinned date (lims:pit-date 2026-07-18)
