# cc-theft-robbery: cross-family-judge run, 2026-12-15

- **Block:** `cc-theft-robbery` (Criminal Code (C-46))
- **Judge:** independent blind bilingual judge, Google Gemini (google/gemini-4-neon, via Antigravity under @muzammilrahimi); cross-family to the recorded Anthropic Claude / Muse Spark drafter
- **Layer:** `cross-family-judge` — Layer 4 cross-family blind bilingual judge: independent Google Gemini 4 Neon judging the Anthropic Claude / Muse Spark cc-theft-robbery block (43 rules, Criminal Code Part IX ss. 321-355) blind from full Body EN/FR XML packets only.
- **Date:** 2026-12-15
- **Source version:** Criminal Code (C-46), C-46.xml, English and French, lims:pit-date 2026-07-18, lims:current-date 2026-07-21, src-data/laws-lois-xml
- **Scope:** 43 of 43 rules, 344 of 344 fields (all 8 fields per rule), English and French bilingual pass on all 43 rules (checkout `c85757a`).
- **Raw verdicts:** `google-gemini-4-neon-2026-12-15.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 322 |
| wrong | 3 |
| missing | 19 |
| contestable | 0 |

Rules right on all 8 fields: **26 of 43**. Verbatim XML anchor failures: **0**.

Defects by field: statement: 1 wrong; conditions: 6 missing; amounts: 4 missing; defLinks: 2 wrong, 9 missing.

Bilingual pass (43 rules): **38** agree, **4** diverge-shared-meaning, **1** diverge-escalate. Gap calls: **8**. Escalations: **1**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `CC-322-1` | `conditions` | `missing` | Condition 1 omits the statutory conversion element 'to his use or to the use of another person' ('à son propre usage ou à l’usage d’une autre personne') present in the enacted text and statement, broadening conversion beyond the statute; condition 3 also condenses limb (a) by omitting 'of the thing or of his property or interest in it'. |
| `CC-322-1` | `defLinks` | `missing` | Pattern 17 (dropped definition/deeming links): defLinks is empty, omitting CC-322-5 (s. 322(5) expressly deems a 'special property or interest' for the purposes of s. 322) as well as s. 322's encoded definition rules CC-322-2 (when theft is completed), CC-322-3 (fraudulent taking/conversion without secrecy), and CC-322-4 (conversion immateriality), all in def_ids. |
| `CC-333_1-1` | `conditions` | `missing` | conditions records only theft of a motor vehicle and omits the statutory conditions triggering the six-month mandatory minimum punishment under paragraph (a): prosecution by way of indictment and a third or subsequent offence under s. 333.1(1) (cf. CC-344-1, which explicitly states its paragraph (a) minimum conditions). |
| `CC-333_1-1` | `defLinks` | `missing` | Pattern 17 (dropped definition link): defLinks is empty, omitting CC-333_1-2 (s. 333.1(2), in def_ids), which defines what prior convictions count as an earlier offence for determining a 'third or subsequent offence' under s. 333.1(1). |
| `CC-334-A` | `amounts` | `missing` | amounts records only the 10-year maximum imprisonment term and omits the statutory $5,000 value threshold ('more than $5,000' / 'dépasse cinq mille dollars') that triggers paragraph (a) for non-testamentary property. |
| `CC-334-B` | `amounts` | `missing` | amounts records only the 2-year maximum imprisonment term and omits the statutory $5,000 value threshold ('not more than $5,000' / 'ne dépasse pas cinq mille dollars') that defines paragraph (b). |
| `CC-344-1` | `defLinks` | `missing` | Pattern 17 (dropped definition link): defLinks is empty, omitting CC-344-2 (s. 344(2), in def_ids), which expressly defines 'for the purpose of paragraph (1)(a), whether a convicted person has committed a second or subsequent offence'. |
| `CC-344-2` | `defLinks` | `missing` | Pattern 17 (dropped definition link): defLinks is empty, omitting CC-344-3 (s. 344(3), in def_ids), which expressly governs s. 344(2) ('For the purposes of subsection (2), the only question to be considered is the sequence of convictions...') in determining whether an earlier conviction counts. |
| `CC-346-1_1` | `defLinks` | `missing` | Error Pattern 17 (dropped definition link): s. 346(1.1)(a)(ii) imposes a 7-year minimum 'in the case of a second or subsequent offence', which is expressly defined for paragraph (1.1)(a) by in-slice definition rule CC-346-1_2 (s. 346(1.2), present in def_ids), yet defLinks is empty. |
| `CC-346-1_2` | `statement` | `wrong` | Silently encodes only the English boundary comparator ('if 10 years have elapsed', >= 10 years excluded) without recording the conflicting French comparator ('précédant de plus de dix ans', > 10 years excluded) at the exact 10-year boundary (see bilingual escalation). |
| `CC-346-1_2` | `conditions` | `missing` | Leaves conditions empty while omitting both the firearm-use condition attached to paragraph (c) predicate offences and the 10-year lapse carve-out (excluding time in custody) written inside the provision's own text. |
| `CC-346-1_2` | `defLinks` | `missing` | Error Pattern 17 (dropped definition link): in-slice rule CC-346-1_3 (s. 346(1.3), present in def_ids) expressly governs how s. 346(1.2) evaluates earlier convictions ('For the purposes of subsection (1.2), the only question to be considered is the sequence of convictions'), yet defLinks is empty. |
| `CC-348-1` | `defLinks` | `missing` | Error Pattern 17 (dropped definition links): s. 350(a) (CC-350-A, defining when a person 'enters') and s. 350(b) (CC-350-B, deeming when a person has 'broken and entered') are both in def_ids and expressly apply 'For the purposes of sections 348 and 349', yet CC-348-1 omits both CC-350-A and CC-350-B (even though CC-349-1 links both). |
| `CC-348-1D` | `defLinks` | `wrong` | Error Pattern 19 (surplus definition links): paragraph (d) turns solely on whether the s. 348(1) offence was committed in relation to a 'dwelling-house' and never uses the terms 'break' (CC-321-BREAK) or 'place' (CC-348-3), which appear in paragraphs (a)-(c) and (e) respectively. |
| `CC-348-1E` | `defLinks` | `wrong` | Error Pattern 19 (surplus definition link): paragraph (e) uses 'place' (CC-348-3) but does not use 'break' (CC-321-BREAK), which belongs to the offence elements in CC-348-1 rather than the penalty branch in paragraph (e). |
| `CC-348-2` | `conditions` | `missing` | Omits the essential statutory rebuttal condition 'in the absence of evidence to the contrary' / 'in the absence of any evidence to the contrary' from conditions, making the evidentiary presumption appear unconditional in the conditions field. |
| `CC-348-2` | `defLinks` | `missing` | Error Pattern 17 (dropped definition links): s. 348(2) governs proceedings under s. 348 and turns on 'broke and entered' and 'entering', yet omits CC-350-A and CC-350-B (both in def_ids and expressly applying 'For the purposes of sections 348 and 349'). |
| `CC-349-2` | `conditions` | `missing` | Omits the essential statutory rebuttal condition 'in the absence of any evidence to the contrary' from conditions, leaving the presumption unqualified in the conditions field. |
| `CC-350-B` | `defLinks` | `missing` | Error Pattern 17 (dropped definition link): paragraph (b)(ii) turns on whether the person 'entered without lawful justification or excuse by a permanent or temporary opening', which relies on the coordinate definition of when a person 'enters' in CC-350-A (s. 350(a), in def_ids), yet defLinks only links CC-321-BREAK and omits CC-350-A. |
| `CC-354-2` | `conditions` | `missing` | Omits the essential statutory rebuttal condition 'in the absence of any evidence to the contrary' from conditions, leaving the VIN evidentiary presumption unqualified in the conditions field. |
| `CC-355-A` | `amounts` | `missing` | Drops the statutory $5,000 value threshold ('more than $5,000' / 'dépasse cinq mille dollars') from amounts, recording only the 10-year maximum imprisonment term. |
| `CC-355-B` | `amounts` | `missing` | Drops the statutory $5,000 value threshold ('not more than $5,000' / 'ne dépasse pas cinq mille dollars') from amounts, recording only the 2-year maximum imprisonment term. |

## Bilingual notes (divergences)

| Rule | Status | Note |
|---|---|---|
| `CC-321-CREDIT-CARD` | `diverge-shared-meaning` | EN uses an exhaustive form with catch-all ('means any card, plate, coupon book or other device issued or otherwise distributed') whereas FR uses an open-ended inclusive form ('Désigne notamment les cartes, plaquettes ou coupons délivrés'), omitting 'book' and 'or otherwise distributed'. Under R. v. Daoust, the shared meaning covers cards, plates, coupons, or similar devices issued/supplied to obtain credit or automated banking services, with FR's 'notamment' mirroring EN's 'or other device' and FR's narrower 'délivrés' reconciling with EN's distribution phrase. |
| `CC-344-2` | `diverge-shared-meaning` | The predicate offences in (a)-(c) match across EN and FR, but the 10-year lapse exclusion exhibits a boundary-comparator discordance: EN ('if 10 years have elapsed') excludes an earlier conviction at >= 10 non-custody years, whereas FR ('précédant de plus de dix ans') excludes it only at strictly > 10 non-custody years. Under R. v. Daoust Step 1, both versions share the narrower meaning that convictions preceding by > 10 non-custody years are excluded (differing only at the exact 10-year anniversary, where Step 2 strict construction of penal provisions would also apply). |
| `CC-346-1_2` | `diverge-escalate` | Boundary comparator divergence at exactly 10 years (excluding custody time): English excludes an earlier offence 'if 10 years have elapsed' (>= 10 years -> 5-year minimum), whereas French excludes convictions 'précédant de plus de dix ans' (strictly > 10 years -> at exactly 10 years, 7-year minimum still applies). Under R. v. Daoust, 2004 SCC 6, the shared meaning diverges depending on whether the exclusion (> 10 years) or penal liability (< 10 years, favoured by strict penal construction at Step 2) is taken as narrower; requires adjudication. |
| `CC-354-2` | `diverge-shared-meaning` | English unambiguously restricts the motor-vehicle-part branch to 'a part of a motor vehicle being a part bearing a vehicle identification number that has been wholly or partially removed or obliterated', whereas French 'un véhicule à moteur, ou toute pièce d’un tel véhicule, dont le numéro d’identification a été totalement ou partiellement enlevé ou oblitéré' is syntactically capable of also covering a non-numbered part taken from a vehicle whose VIN was obliterated. Under R. v. Daoust, 2004 SCC 6, Step 1 selects the unambiguous narrower English meaning shared by both versions, which the encoded statement adopts. |
| `CC-354-4` | `diverge-shared-meaning` | English unambiguously specifies 'in the execution of the peace officer’s duties', whereas French 'dans l’accomplissement de ses autres fonctions' has a syntactically ambiguous possessive ('ses') that could refer either to the peace officer or to the person acting under the peace officer's direction (and omits 'by reason only'). Under R. v. Daoust, 2004 SCC 6, Step 1 resolves the French ambiguity to the clearer English shared meaning ('the peace officer's duties'), which the rule encodes. |

## Escalations

- **`CC-346-1_2` (`statement`):** Reading A: English s. 346(1.2) ('if 10 years have elapsed between the day on which the person was convicted of the earlier offence and the day on which the person was convicted of the offence for which sentence is being imposed, not taking into account any time in custody'): an earlier conviction is excluded once 10 years have elapsed (>= 10 years), so at exactly 10 years (excluding custody time) the 7-year subsequent-offence minimum does not apply. | Reading B: French s. 346(1.2) ('il n’est pas tenu compte des condamnations précédant de plus de dix ans la condamnation à l’égard de laquelle la peine doit être déterminée, compte non tenu du temps passé sous garde'): an earlier conviction is excluded only if it preceded the current conviction by strictly more than 10 years (> 10 years), so at exactly 10 years (excluding custody time) the earlier conviction still counts toward the 7-year subsequent-offence minimum.

## Gaps

- Dropped intra-slice definition/deeming links (Pattern 17) across non-s.321 rules: CC-322-1 omits defLinks to CC-322-2, CC-322-3, CC-322-4, and CC-322-5; CC-333_1-1 omits CC-333_1-2; CC-344-1 omits CC-344-2; CC-344-2 omits CC-344-3.
- Missing statutory monetary threshold in amounts: both CC-334-A and CC-334-B omit the $5,000 theft value threshold from their amounts lists.
- Unmarked external definition gaps in rule statements: CC-333_1-3 and CC-333_1-4 do not note the external gap for 'motor vehicle' (unlike CC-333_1-1); CC-343 does not note external gaps for 'steals', 'offensive weapon', and 'assaults'; CC-322-1 does not note external gaps for s. 2 terms ('every one', 'property'); and CC-344-1 attributes firearm classes to 's. 2' rather than Part III (s. 84(1)) alongside s. 2.
- CC-344-2's statement follows EN ('if 10 years have elapsed', >= 10 years) without noting the FR boundary comparator ('précédant de plus de dix ans', > 10 years).
- CC-334-A and CC-334-B both carry provision '334' rather than '334(a)' and '334(b)' (permitted by rule-shape.md, though less specific).
- Unencoded external statutory definitions used without explicit external-gap notes in rule statements: 'firearm' (s. 2), 'restricted firearm' (s. 84(1)), 'prohibited firearm' (s. 84(1)), and 'criminal organization' (s. 467.1(1)) in CC-346-1_1 and CC-346-1_2; 'property' (s. 2) and 'possession' (s. 4(3)) in CC-354-1 and CC-354-4; 'motor vehicle' (s. 2) in CC-354-2 and CC-354-3; 'testamentary instrument' (s. 2) in CC-355-A; 'dwelling-house' (s. 2) on CC-348-1E, CC-348-3, and CC-349-2 (noted only on CC-348-1D and CC-349-1).
- Unmarked case-law gaps on 'lawful excuse' in CC-349-2 (noted on CC-349-1) and 'lawful justification or excuse' in CC-350-B.
- External cross-referenced provisions outside this slice: predicate offence sections listed in s. 346(1.2)(b)-(c) (ss. 85(1)/(2), 220, 236, 239, 244, 244.2, 272, 273, 279(1), 279.1) and s. 351 referenced in s. 348(3).
