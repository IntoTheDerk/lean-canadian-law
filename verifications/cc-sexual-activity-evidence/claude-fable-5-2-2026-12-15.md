# cc-sexual-activity-evidence: cross-family-judge run, 2026-12-15

- **Block:** `cc-sexual-activity-evidence` (Criminal Code (C-46))
- **Judge:** independent cross-family lawyer agent (Anthropic Claude Fable 5.2, judging Google Gemini 4 Neon draft; operated by @muzammilrahimi)
- **Layer:** `cross-family-judge` — Anthropic Claude Fable 5.2 judging Google Gemini 4 Neon draft
- **Date:** 2026-12-15
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 47 of 47 rules, 376 of 376 fields (all 8 fields per rule), English and French bilingual pass on all 47 rules (checkout `5522c92`).
- **Raw verdicts:** `claude-fable-5-2-2026-12-15.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 364 |
| wrong | 0 |
| missing | 0 |
| contestable | 12 |

Rules right on all 8 fields: **37 of 47**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 4 contestable; actor: 2 contestable; statement: 1 contestable; conditions: 4 contestable; amounts: 1 contestable.

Bilingual pass (47 rules): **29** agree, **18** diverge-shared-meaning, **0** diverge-escalate. Gap calls: **13**. Escalations: **0**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-276-2` | `statement` | `contestable` | The statement repeats a phrase ('is relevant to an issue is relevant to an issue at trial'). The statute lists the relevance criterion once. The substance is otherwise faithful. |
| `CC-276.01-4` | `amounts` | `contestable` | The amount label says 'before hearing', but s. 276.01(4) says only '60 days previously' / 'auparavant' with no stated reference point. Compare s. 276.06(4), which says 'before the hearing'. The label reads in a reference event the text leaves open. The value 60 is correct. |
| `CC-276.03-1.1` | `conditions` | `contestable` | The para. (b) condition names only another protected person's identity. It drops the second limb, revealing particulars likely to identify that person, which the statement field does carry. |
| `CC-276.03-2` | `kind` | `contestable` | Subs. (2) does not prohibit conduct; subs. (1) does that. It creates the summary conviction offence and liability for contravention, so an offence or penalty kind fits better than 'prohibition'. |
| `CC-276.07-1.1` | `conditions` | `contestable` | The condition for para. (b) mentions only revealing another protected person's identity and drops the second limb, revealing particulars likely to identify that person. The statement includes it, so the conditions field is narrower than the text. |
| `CC-276.07-2` | `kind` | `contestable` | Subsection (2) creates the offence and its mode of prosecution for breach of the ban; the prohibition itself is in subsection (1) and is already encoded as CC-276.07-1. An offence or penalty kind would fit better than a second prohibition. |
| `CC-276.1-7` | `kind` | `contestable` | The subsection confirms a right held by the complainant; it does not define a term. A permission or right kind fits better than 'definition', even with the for-greater-certainty override. |
| `CC-276.1-7` | `actor` | `contestable` | The holder of the right is the complainant, not 'the Act'. |
| `CC-276.11-1.1` | `conditions` | `contestable` | The condition for para. (b) mentions only revealing another protected person's identity and drops the second limb, revealing particulars likely to identify that person. The statement includes it, so the conditions field is narrower than the text. |
| `CC-276.11-2` | `kind` | `contestable` | Subsection (2) creates the offence and its mode of prosecution for breach of the ban; the prohibition itself is in subsection (1) and is already encoded as CC-276.11-1. An offence or penalty kind would fit better than a second prohibition. |
| `CC-278` | `actor` | `contestable` | The grammatical subject is the spouse who may be charged, and the provision removes marital immunity rather than conferring a power on a named actor. A charge may be laid by any informant, so 'the Crown or a prosecutor' is narrower than the text. |
| `CC-278` | `conditions` | `contestable` | The conditions array is empty although the provision is limited to offences under ss. 271, 272 or 273 committed in respect of the accused's spouse. Those limits appear only in the statement, unlike CC-277 where the listed offences are encoded as conditions. |

## Bilingual notes (divergences)

| Rule | Status | Note |
|---|---|---|
| `CC-276-3` | `diverge-shared-meaning` | Para. (c): EN 'reasonable prospect that the evidence will assist in arriving at a just determination' against the looser FR 'la possibilité, dans de bonnes conditions, de parvenir, grâce à elle, à une décision juste'. Under Daoust the shared meaning is a reasonable prospect that the evidence helps reach a just result, which the encoding adopts. Para. (b): 'sexual assault offences' and 'agressions sexuelles' agree. |
| `CC-276-4` | `diverge-shared-meaning` | FR opens with 'Il est entendu que' (marginal note 'Précision'), framing subs. (4) as a for-greater-certainty clarification. EN has no such words (marginal note 'Interpretation'). The operative content is the same inclusive extension ('includes' / 's’entend notamment de'), so the shared meaning is an inclusive definition limited to s. 276. Leaving out a forGreaterCertainty override is defensible on the EN text. |
| `CC-276.01-2` | `diverge-shared-meaning` | EN 'detailed particulars of the evidence that the accused seeks to adduce' against FR 'toutes précisions utiles au sujet de la preuve en cause' (all useful particulars). The shared meaning is particulars detailed enough to identify the evidence and its relevance, which the encoding reflects. |
| `CC-276.01-4` | `diverge-shared-meaning` | EN 'capable of being admissible under subsection 276(2)' against FR 'il y a des possibilités que la preuve en cause soit admissible', which does not repeat the s. 276(2) reference at that point. The shared meaning is a low threshold of possible admissibility under s. 276(2). The 60-day figure matches ('soixante jours auparavant'). |
| `CC-276.02-4` | `diverge-shared-meaning` | EN para. (a) applies only 'if not all of the evidence is to be admitted'. FR para. (a) requires 'les éléments de la preuve retenus' without that condition. Under Daoust the narrower EN duty is common to both, and FR adds nothing of substance when all evidence is admitted. The encoding follows EN. |
| `CC-276.02-5` | `diverge-shared-meaning` | EN states the alternative trigger expressly ('if the proceedings are not recorded'). FR uses the elliptical 'à défaut'. The shared meaning is written reasons where there is no record of proceedings. |
| `CC-276.03-1` | `diverge-shared-meaning` | EN 'publish in any document, or broadcast or transmit in any way' against FR 'publier ou de diffuser de quelque façon que ce soit', which has no 'document' or 'transmit'. EN para. (b) 'evidence taken, the information given or the representations made' against FR 'tout ce qui a été dit ou déposé'. The shared meaning is a ban on any form of public dissemination of everything said or filed. The encoding is consistent with it. |
| `CC-276.03-1.1` | `diverge-shared-meaning` | Para. (b): EN uses a conduct and fault test ('they did not intentionally or recklessly reveal'). FR is phrased as purpose ('n’a pas été faite pour révéler') but keeps 'intentionnellement ou avec insouciance', so recklessness is caught in both. The shared meaning under Daoust is that the exemption is lost on intentional or reckless revelation of another protected person's identity or identifying particulars, as the encoder's note says. A purely purposive FR reading would narrow penal liability. I rejected it because it leaves 'avec insouciance' with no work to do, but that reading is arguable and is the one point here a second judge might escalate. The opening words also differ in structure (EN 'disclosure ... is' against FR 'dans l’un ou l’autre des cas suivants') with no change in substance. |
| `CC-276.06-2` | `diverge-shared-meaning` | EN 'detailed particulars of the evidence that the prosecutor seeks to adduce' against FR 'toutes précisions utiles au sujet de la preuve en cause'. The shared meaning is sufficiently detailed particulars of the evidence and its relevance to an issue at trial. |
| `CC-276.06-6` | `diverge-shared-meaning` | EN limits non-compellability to 'at the hearing'; FR says without qualifier that the complainant cannot be compelled to testify. Under Daoust the shared, narrower meaning is the EN one (non-compellable at the s. 276.06 hearing), which the placement of the FR subsection within the hearing provisions confirms. The rule encodes that meaning but does not record the divergence. |
| `CC-276.06-7` | `diverge-shared-meaning` | EN para. (a) requires the reasons to state the admitted part only 'if not all of the evidence is to be admitted'; FR requires stating the retained elements without that condition. EN para. (c) speaks of the manner in which the evidence 'is expected to be relevant'; FR of how it 'est en rapport'. The shared meaning is that the reasons identify what is admitted, the s. 276(3) factors relied on and the relevance to an issue at trial; the rule's EN-based statement fits it. |
| `CC-276.07-1.1` | `diverge-shared-meaning` | Para. (b): EN 'about that complainant or witness and their particulars' and 'they did not intentionally or recklessly reveal' (a result test) against FR 'concernent cette personne ou ses détails' and 'n'a pas été faite pour révéler, intentionnellement ou avec insouciance' (framed as purpose). The shared meaning is self-disclosure that does not intentionally or recklessly reveal another protected person's identity or identifying particulars. The rule's own bilingual note is accurate. |
| `CC-276.1-2` | `diverge-shared-meaning` | Para. (c): EN 'any information the applicants consider necessary' against FR 'tout renseignement que les parties estiment utile' (necessary against useful; applicants against parties). FR also frames writing and signature as a relative clause rather than an express 'must'. The shared meaning is a written, signed application containing the listed particulars plus whatever further information the three applicants judge is needed for the s. 276(3) factors. The rule follows EN, which is consistent with it, but records no bilingual note. |
| `CC-276.1-4` | `diverge-shared-meaning` | The 30-day limit and the consideration in the applicants' absence without a hearing match. As in s. 276.06(7), EN para. (a) is conditional ('if not all of the evidence is to be admitted') while FR requires stating the retained elements unconditionally, and EN para. (c) says 'expected to be relevant' where FR says 'est en rapport'. The shared meaning is the same content of reasons; the rule's statement fits it. |
| `CC-276.1-6` | `diverge-shared-meaning` | EN triggers when evidence of sexual activity 'is determined to be admissible'; FR when the judge 'accorde la demande'. Within s. 276.1 a determination of admissibility is made by granting the joint application (a refusal leads to a s. 276.02 hearing), so the shared meaning is a granted joint application, in whole or in part. The rule's own bilingual note is accurate. |
| `CC-276.11-1.1` | `diverge-shared-meaning` | Same para. (b) divergence as s. 276.07(1.1): EN 'and their particulars' with a result test ('did not intentionally or recklessly reveal') against FR 'ou ses détails' with a purpose framing ('n'a pas été faite pour révéler'). The shared meaning is self-disclosure that does not intentionally or recklessly reveal another protected person's identity or identifying particulars. The rule's own bilingual note is accurate. |
| `CC-277` | `diverge-shared-meaning` | EN adds 'whether general or specific'; FR has no equivalent qualifier. The EN words only confirm breadth, so both versions exclude all sexual reputation evidence tendered to challenge or support the complainant's credibility. The list of offences is identical. The rule's own bilingual note is accurate. |
| `CC-278` | `diverge-shared-meaning` | EN 'A husband or wife ... his or her spouse' against FR gender-neutral 'Un conjoint ... l'autre conjoint'. The shared meaning is that either married spouse may be charged in respect of the other, whether or not they were cohabiting at the time. The rule's own bilingual note is accurate. |

## Escalations

None.

## Gaps

- s. 276.06(5) to (8) appear in the packet text but have no rule among the 24 in this chunk: exclusion of jury and public from the prosecutor's hearing, complainant not compellable, determination and reasons, record of reasons. Confirm they are encoded in another chunk.
- def_ids CC-276.09, CC-276.1-7 and CC-276.13 are listed in the packet, but neither their rules nor their section text are included, so they could not be checked. No Chunk A rule links to them.
- CC-276.03-1.1 conditions omit the 'particulars likely to identify' limb of para. (b), although the statement field has it.
- CC-276-2 statement contains a duplicated phrase ('is relevant to an issue is relevant to an issue at trial').
- CC-276.01-4 amount label says 'before hearing' where s. 276.01(4) says only '60 days previously' / 'auparavant', with no reference event.
- CC-276.03-2 is typed 'prohibition' although it is the offence-creating provision; the prohibition is s. 276.03(1).
- CC-276-5 second forGreaterCertainty override (target 276(2)) has an empty note.
- Statute-level observation, not an encoding error: s. 276.03(1)(b) and (d), s. 276.04 and s. 276.05 refer only to s. 276.01 and s. 276.02 proceedings and s. 276.02(4) determinations. They do not mention prosecutor applications or s. 276.06(7) determinations. The encoding correctly does not extend them.
- Subsections 276.06(1) to (4) are in the packet's section text but have no rule in this chunk (the chunk starts at 276.06(5)); presumably they are in Chunk A, which this blind review could not confirm.
- The power of the judge, provincial court judge or justice in ss. 276.07(1)(c) and 276.11(1)(c) to order that the determination and reasons may be published, after taking into account the complainant's right of privacy and the interests of justice, is encoded only as a carve-out inside the prohibition conditions, not as a separate permission rule.
- The packet lists def_ids CC-276-4, CC-276-5 and CC-276.05 without their text, so the defLinks on CC-276.1-5 and CC-276.1-6 were checked only for existence in def_ids, not for whether the linked definitions fit the term 'evidence of sexual activity'.
- CC-276.06-6 and CC-276.1-2 carry no bilingual note in the statement although the EN and FR texts differ (FR s. 276.06(6) omits 'at the hearing'; FR s. 276.1(2)(c) says 'parties' and 'utile').
- Most statements end with the non-statutory marker 'Prose conditions marked debt (Design Plan v2).'; it was ignored for the statement verdicts but is not part of either official text.
