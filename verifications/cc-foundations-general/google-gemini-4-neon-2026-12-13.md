# cc-foundations-general: cross-family-judge run, 2026-12-13

- **Block:** `cc-foundations-general` (Criminal Code (C-46))
- **Judge:** @muzammilrahimi (Google Gemini 4 Neon, independent blind bilingual cross-family judge)
- **Layer:** `cross-family-judge` — The block's registry entry on main explicitly records 'Drafter of record: Steward run, Muse Spark (Meta family), 2026-12-13'; this judge is Google Gemini 4 Neon (different family), clearing the block's first cross-family verification.
- **Date:** 2026-12-13
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 43 of 43 rules, 344 of 344 fields (all 8 fields per rule), English and French bilingual pass on all 43 rules (checkout `d876e6a`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-13.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 311 |
| wrong | 5 |
| missing | 11 |
| contestable | 17 |

Rules right on all 8 fields: **17 of 43**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 1 wrong, 3 contestable; actor: 2 wrong, 4 contestable; statement: 5 contestable; conditions: 2 wrong, 6 missing, 3 contestable; overrides: 4 missing; defLinks: 1 missing, 2 contestable.

Bilingual pass (43 rules): **29** agree, **10** diverge-shared-meaning, **4** diverge-escalate. Gap calls: **8**. Escalations: **4**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-2-AG` | `defLinks` | `contestable` | Paragraph (a) expressly cross-references subsection 2.3(1), which is encoded in this block as a definition rule (CC-2.3-1), yet defLinks is empty. Marked contestable rather than missing because s. 2.3(1) lists proceedings rather than defining a named term and linking both directions would form a CC-2-AG <-> CC-2.3-1 cycle. |
| `CC-2-PROP` | `defLinks` | `missing` | Paragraphs (b) and (c) rely on 'in the possession', and 'possession' is defined for the purposes of the Act in-block by CC-4-3 (s. 4(3)), yet defLinks is empty. |
| `CC-2.2-2` | `kind` | `wrong` | Per docs/rule-shape.md, 'exemption' removes a class from a charge or a duty. Section 2.2(2) instead disqualifies/bars certain individuals from exercising the s. 2.2(1) permission ('is not entitled to act' / 'N’a pas le droit d’agir'); it should be encoded as 'prohibition' or 'applicationGate' (gating s. 2.2(1) via its exception edge). |
| `CC-2.3-1` | `overrides` | `missing` | Paragraphs (c) and (d) both incorporate s. 7 deemings by reference; having chosen to emit a deeming edge for paragraph (c), omitting the parallel deeming edge for paragraph (d) violates docs/rule-shape.md ('a provision can deem more than once, and every deeming in it needs its own edge'). |
| `CC-2.3-2` | `statement` | `contestable` | Reproduces the broader English text ('relates, in whole or in part, to') in paragraphs (b) and (c) and includes a bilingual note flagging only paragraph (f), silently omitting the substantive EN/FR divergence in (b) and (c) where French requires conduct 'constituant en tout ou en partie' a predicate offence. |
| `CC-2.3-2` | `conditions` | `wrong` | Misstates the statutory condition for paragraphs (e) and (f) by lumping them under 'arises out of conduct that relates, in whole or in part, to...' (when (e) and (f) only require 'in relation to any offence for which he or she has the power to commence and to conduct a proceeding'), and omits both the chapeau predicate condition and paragraph (d)'s condition ('made in the course of a proceeding commenced or conducted by him or her'). |
| `CC-2.3-2` | `defLinks` | `contestable` | Links CC-2-AG, but omits CC-2.3-1 even though s. 2.3(2) expressly depends on 'an offence referred to in subsection (1)' and CC-2.3-1 is encoded in this block with kind 'definition'. |
| `CC-2.3-3` | `conditions` | `missing` | Lists only 'subject to the Director of Public Prosecutions Act' and omits the core statutory scope condition 'in respect of an offence under the Canada Elections Act'. |
| `CC-3` | `conditions` | `missing` | conditions is empty, omitting the explicit 'Where...' applicability trigger of s. 3 (contrast CC-4-2, CC-4-4, and CC-6-1, which extract their 'Where...' conditions). |
| `CC-3.1-1` | `statement` | `contestable` | The operative rule text is faithful, but the external-gaps note inaccurately claims 'justice' is in generic use because 's. 2 defines only specific courts and officers'; in fact, 'justice' ('juge de paix') is expressly defined in s. 2 of the Criminal Code. |
| `CC-3.1-1` | `overrides` | `missing` | Omits an override/subordination edge (subjectTo or exception, targetEncoded = false) for the explicit statutory subordination words 'Unless otherwise provided or ordered' ('sauf disposition contraire ou décision contraire'). |
| `CC-3.1-2` | `overrides` | `missing` | Omits an override/subordination edge (subjectTo or exception, targetEncoded = false) for the explicit subordination clause 'Unless otherwise provided or ordered' ('sauf disposition ou décision contraires'). |
| `CC-4-1` | `overrides` | `missing` | Section 4(1) enacts two distinct deemings — deeming the card or stamp (1) to be a chattel and (2) to be equal in value to the face amount — but only one deeming edge (target: 'a chattel') is encoded, omitting the second deeming edge contrary to docs/rule-shape.md ('a provision can deem more than once, and every deeming in it needs its own edge'). |
| `CC-4-3` | `statement` | `contestable` | Flattening subparagraphs (i) and (ii) into 'or knowingly has it in the actual possession or custody of another person, or has it in any place...' without repeating 'knowingly' before 'has it in any place' introduces ambiguity as to whether the load-bearing mens rea word 'knowingly' ('sciemment') still modifies limb (a)(ii). |
| `CC-4-6` | `actor` | `wrong` | Identifies 'the person claiming to have served, given or sent the document or notice, or a peace officer' as the actor, confusing the witness/affiant/certifier (the evidentiary instrument) with the party proving service (contrast CC-4-61, which correctly identifies 'a person proving service of documents' for the identical passive verb 'may be proved'). |
| `CC-4-8` | `conditions` | `missing` | The provision contains an explicit statutory condition and negative carve-out (the offence elements contain an explicit or implicit element of communication, and do not specify the means of communication), but conditions is left empty. |
| `CC-6-1` | `conditions` | `contestable` | Captures the chapeau condition ('an enactment creates an offence and authorizes a punishment...'), but leaves out the temporal extent limit ('until he is convicted or discharged under section 730 of the offence') from conditions. |
| `CC-6-1B` | `actor` | `contestable` | The convicted or discharged person is the grammatical subject and beneficiary shielded from extra-statutory punishment, whereas a court or sentencing authority is the actor bound by a prohibition against imposing unprescribed punishment. |
| `CC-6-2` | `actor` | `contestable` | 'a person' is the passive grammatical subject ('no person shall be convicted or discharged'), whereas a court is the actor prohibited from entering a conviction or discharge. |
| `CC-6-2` | `conditions` | `missing` | conditions is empty, omitting the core territorial condition that the offence was committed outside Canada. |
| `CC-6-3` | `statement` | `contestable` | Although the statement commendably flags a bilingual escalation, it asserts that a federal regulation is 'not' an enactment on the English text and encodes that narrower reading, whereas in statutory layout 'or any regulation made thereunder' can read as a concluding wrap-around clause modifying both (a) and (b), and under R. v. Daoust the clear French text resolves that ambiguity to include federal regulations. |
| `CC-10-1` | `conditions` | `missing` | Omits the convicting-authority condition ('a court, judge, justice or provincial court judge'), which is the key statutory distinction between s. 10(1) and s. 10(2). |
| `CC-10-2` | `conditions` | `missing` | Omits the convicting-authority condition ('a court or judge'), which materially narrows s. 10(2) compared to s. 10(1). |
| `CC-10-3` | `conditions` | `contestable` | conditions is empty despite the statutory gate condition ('for the purposes of this section', i.e., an appeal under s. 10) and the modification extent limit ('with such modifications as the circumstances require'). |
| `CC-12` | `kind` | `contestable` | Bundles two distinct norms — subjection to proceedings under any of the Acts (unless a contrary intention appears) and the bar on double punishment — into a single prohibition rule, obscuring which norm the carve-out qualifies. |
| `CC-12` | `actor` | `contestable` | 'a person who does the act or makes the omission' is the grammatical subject and beneficiary of the double-punishment bar, whereas courts/prosecutors are the actors constrained by a prohibition against punishing more than once. |
| `CC-12` | `conditions` | `wrong` | Attaches 'no contrary intention appears' as an unqualified condition of the entire rule carried as a double-punishment prohibition, whereas both English and French syntax (made unmistakable by French's two separate clauses 'devient, à moins que l’intention contraire ne soit manifeste, assujettie aux procédures ..., mais elle n’est pas susceptible d’être punie plus d’une fois') confine 'unless a contrary intention appears' to the first limb (subjection to proceedings under any Act), not to the double-punishment bar. |
| `CC-13` | `actor` | `wrong` | 'a person under the age of twelve years' inaccurately restricts the actor to someone currently under 12, whereas s. 13 exempts any person (including an adult tried years later) from conviction for an act or omission committed while that person was under 12. |
| `CC-14` | `kind` | `contestable` | The first limb bars entitlement to consent (reasonably carried as prohibition/incapacity), while the second limb ('such consent does not affect the criminal responsibility...') functions as a saving preserving criminal responsibility despite consent. |
| `CC-16-2` | `conditions` | `contestable` | conditions is empty, omitting the statutory rebuttal/extent limit ('until the contrary is proved on the balance of probabilities'). |
| `CC-16-3` | `kind` | `contestable` | Allocating a burden of proof to a named party is closer to a procedural duty than a definition, and carrying it as definition forces a departure from rule-shape.md's actor convention for definition rules. |
| `CC-16-3` | `actor` | `contestable` | Although 'the party that raises the issue' is the actor named by the statute, carrying this actor on a rule of kind 'definition' departs from rule-shape.md's explicit rule that 'Definition rules carry "the Act"'. |
| `CC-20` | `statement` | `contestable` | Reproduces the English text ('executed, issued, given or entered into') accurately, but fails to detect or note the material bilingual divergence that the French text ('décernés, délivrés, remis, rendus ou contractés') omits 'exécutés' (execution on a holiday) while adding 'rendus'. |

## Bilingual escalations

1. **`CC-2.3-2`** (`statement`):
   - Reading A: English text of s. 2.3(2)(b) and (c): the Attorney General of Canada may commence and conduct proceedings for a criminal organization offence or a s. 354, 355.2, 355.4 or 462.31 offence arising out of conduct that 'relates, in whole or in part, to' any offence for which the AG of Canada has prosecutorial power (broader relational nexus).
   - Reading B: French text of s. 2.3(2)(b) and (c): 'qui découlent de tout comportement constituant en tout ou en partie une infraction pour laquelle il dispose d’un pouvoir de poursuite' — the conduct must actually 'constitute, in whole or in part,' an offence within the AG of Canada's prosecutorial power (narrower nexus; candidate shared meaning under R. v. Daoust).
2. **`CC-6-3`** (`statement`):
   - Reading A: English flattened text confines 'or any regulation made thereunder' to paragraph (b) (provincial Acts creating Part XXVII offences), excluding federal regulations from 'enactment' under paragraph (a) — the narrower reading described as the English meaning in CC-6-3's statement.
   - Reading B: French paragraph (a) ('une loi fédérale ou un règlement d’application de celle-ci') unambiguously includes federal regulations within 'enactment'/'disposition', resolving the wrap-around ambiguity in English under R. v. Daoust so that s. 6(1)'s presumption of innocence and legality of punishment apply to federal regulatory offences.
3. **`CC-17`** (`statement`):
   - Reading A: English 'threats of immediate death or bodily harm' attaches the adjective 'immediate' to both 'death' and 'bodily harm', requiring threats of immediate bodily harm as well as immediate death.
   - Reading B: French 'menaces de mort immédiate ou de lésions corporelles' uses feminine singular 'immédiate' after 'mort' with a repeated preposition 'de' before plural 'lésions corporelles', grammatically confining the immediacy requirement to threats of death and covering non-immediate threats of bodily harm.
4. **`CC-20`** (`statement`):
   - Reading A: English 'may be executed, issued, given or entered into, as the case may be, on a holiday' expressly validates executing a warrant or other listed instrument on a holiday (consistent with statutory history and purpose).
   - Reading B: French 'Peuvent être décernés, délivrés, remis, rendus ou contractés un jour férié' omits 'exécutés' (executed) entirely while adding 'rendus' (made), literally covering only issuance, delivery, giving, making, and entering into — not execution — of the listed instruments on a holiday.

## Gap calls

- Unencoded s. 2 defined terms used across rules 0..21 (several not listed in rule statements): 'Act' (CC-2-AG, CC-2.3-2, CC-3, CC-4-4), 'person' / 'every one' (CC-2-CLP, CC-2-PROP, CC-2-VICTIM, CC-2-VS, CC-2.3-2, CC-4-3, CC-4-6), 'document of title to lands' and 'document of title to goods' (CC-2-VS), 'writing' (CC-2-VS, CC-3.1-1, CC-3.1-2, CC-4-6), 'justice' (CC-3.1-1, CC-3.1-2 — mischaracterized in CC-3.1-1 as undefined generic use), 'clerk of the court' (CC-3.1-2), 'unfit to stand trial' (CC-2.2-2), 'recognizance' (CC-2.3-1), 'criminal organization offence' (CC-2.3-2), and 'peace officer' (CC-2.3-2, CC-4-6).
- Cross-block / external definitions relied on: 'mental disorder' (encoded in pilot-cc as CC-2-MD, used in CC-2.2-2), the 18 firearms terms in s. 84(1) (cross-referenced by CC-2.1), 'spouse' (no s. 2 definition, used in CC-2.2-1), and external statutory regimes (Director of Public Prosecutions Act, Canada Elections Act, provincial laws on provincial offences).
- Section 2 partial coverage: only 6 of the ~75 defined terms in s. 2 are encoded in cc-foundations-general; remaining s. 2 definitions are deferred to other blocks.
- CC-10-1: 'justice' is an s. 2 defined term used in s. 10(1) ('court, judge, justice or provincial court judge') that is not encoded in this slice and is omitted from CC-10-1's external-gap note (which mentions only 'provincial court judge').
- CC-17: In R. v. Ruzic, 2001 SCC 24, the Supreme Court of Canada declared the 'immediate' and 'present' requirements of s. 17 unconstitutional under s. 7 of the Charter, leaving common-law duress operating alongside the severed statutory text; unlike CC-16-1, CC-17 does not mark this extra-statutory constitutional/case-law gap.
- CC-17: 'weapon' is an s. 2 defined term appearing inside the excluded offence descriptions ('sexual assault with a weapon', 'assault with a weapon') and is not encoded in this slice or listed in CC-17's external-gap note.
- CC-14: Statutory text is unqualified on its face, while Medical Assistance in Dying exemptions in s. 241.2 (outside this block's scope) limit its operation in practice; not noted as an external interaction.
- CC-4-8, CC-6-1, CC-6-1B, CC-10-1, CC-10-2, CC-13, CC-15: Carry prose conditions (or omit conditions) without the 'Prose conditions marked debt (Design Plan v2)' notice that other rules in the same slice include.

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
