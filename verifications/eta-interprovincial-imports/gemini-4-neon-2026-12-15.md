# eta-interprovincial-imports: cross-family-judge run, 2026-12-15

- **Block:** `eta-interprovincial-imports` (Excise Tax Act (E-15))
- **Judge:** independent cross-family lawyer agent (Google Gemini 4 Neon, judging Anthropic Claude / Muse Spark draft; operated by @muzammilrahimi)
- **Layer:** `cross-family-judge` — Google Gemini 4 Neon judging Anthropic Claude (Muse Spark) draft
- **Date:** 2026-12-15
- **Source version:** Excise Tax Act (E-15), E-15.xml, English and French, lims:pit-date 2026-10-29, lims:current-date 2026-10-29, src-data/laws-lois-xml
- **Scope:** 31 of 31 rules, 248 of 248 fields (all 8 fields per rule), English and French bilingual pass on all 31 rules (checkout `c85757a`).
- **Raw verdicts:** `gemini-4-neon-2026-12-15.json` in this folder.

## Result

| Class | Fields |
|---|---|
| ok | 220 |
| wrong | 9 |
| missing | 17 |
| contestable | 2 |

Rules right on all 8 fields: **14 of 31**. Verbatim XML anchor failures: **0**.

Defects by field: kind: 5 wrong, 2 contestable; actor: 2 wrong; statement: 1 wrong; conditions: 14 missing; overrides: 1 missing; defLinks: 1 wrong, 2 missing.

Bilingual pass (31 rules): **28** agree, **2** diverge-shared-meaning, **1** diverge-escalate. Gap calls: **3**. Escalations: **1**.

## Findings

| Rule | Field | Verdict | Reason |
|---|---|---|---|
| `IPI-220.02-1` | `kind` | `contestable` | Section 220.02 is a deeming attribution rule shifting who is treated as having brought property into a province; per rule-shape.md, deeming rules are ordinarily carried as kind 'definition' (as done for IPI-220.08-5) rather than 'applicationGate'. |
| `IPI-220.02-1` | `conditions` | `missing` | Omits the operative statutory condition that a particular person brings property into a province on behalf of another person. |
| `IPI-220.02-1` | `defLinks` | `wrong` | Error Pattern #19 (surplus definition link): links IPI-220.01-TPP ('tangible personal property'), whereas s. 220.02 uses the broader term 'property' ('le bien') and never uses 'tangible personal property'. |
| `IPI-220.03-1` | `kind` | `contestable` | Section 220.03 is drafted as a deeming rule ('is deemed ... not to have brought'), which rule-shape.md ordinarily classifies as kind 'definition' with a deeming edge, though functionally it gates Division IV.1's application to in-transit property. |
| `IPI-220.04-1` | `conditions` | `missing` | Omits the SLFI timing condition (tax would become payable when the person is a selected listed financial institution) and the explicit statutory carve-out 'unless it is a prescribed amount of tax'. |
| `IPI-220.05-3` | `conditions` | `missing` | Omits the qualifying exemption conditions (Part I of Schedule X or prescribed circumstances) and the carve-out 'and is not prescribed property'. |
| `IPI-220.05-4` | `kind` | `wrong` | Error Pattern #13 (gate encoded as exemption): s. 220.05(4) ('Application in offshore areas') fixes when s. 220.05(1) applies in the Nova Scotia and Newfoundland offshore areas ('Subsection (1) does not apply ... unless ...' / 'ne s’applique ... que si ...') and must be kind 'applicationGate', not 'exemption'. |
| `IPI-220.05-4` | `conditions` | `missing` | Omits the offshore-area bringing condition and the explicit carve-out 'unless the property is brought into the area for consumption, use or supply in the course of an offshore activity'. |
| `IPI-220.06-1` | `statement` | `wrong` | Error Pattern #24 (silent single-language encoding of a disjoint bilingual divergence): for B(b), statement encodes only the English text ('the value determined in the prescribed manner', meaning by regulation under s. 123(1)), completely omitting the irreconcilable French text ('la valeur déterminée selon les modalités déterminées par le ministre', meaning determined by the Minister). |
| `IPI-220.06-3` | `conditions` | `missing` | Omits the qualifying exemption conditions (registrable specified motor vehicle, Part I of Schedule X, or prescribed circumstances) and the carve-out 'and is not prescribed property'. |
| `IPI-220.06-4` | `kind` | `wrong` | Error Pattern #13 (gate encoded as exemption): s. 220.06(4) ('Application in offshore areas') fixes when s. 220.06(1) applies in the Nova Scotia and Newfoundland offshore areas ('Subsection (1) does not apply ... unless ...' / 'ne s’applique ... que si ...') and must be kind 'applicationGate', not 'exemption'. |
| `IPI-220.06-4` | `conditions` | `missing` | Omits the offshore-area delivery/mailing condition and the explicit carve-out 'unless the property is acquired by the recipient for consumption, use or supply in the course of an offshore activity'. |
| `IPI-220.07-1` | `conditions` | `missing` | Omits the para. (a)/(b) scope condition that the imported items must be either a specified motor vehicle or goods accounted for as commercial goods (within the meaning of s. 212.1(1)) under s. 32 of the Customs Act. |
| `IPI-220.07-1` | `defLinks` | `missing` | Error Pattern #17 (dropped definition link): s. 220.07(1) and its typed formula ('goodsValue') consume 'the value of the vehicle or goods', which is defined for the purposes of s. 220.07 by IPI-220.07-3 (s. 220.07(3)), yet defLinks is empty. |
| `IPI-220.07-2` | `conditions` | `missing` | Omits the qualifying exemption conditions and nested carve-outs in para. (a) ('other than a specified motor vehicle', exclusion of s. 225.1 / Streamlined Accounting Parts IV-V registrants, exclusive commercial activities) and para. (b) (prior residential use/occupation in Canada). |
| `IPI-220.07-5` | `kind` | `wrong` | Error Pattern #13 (gate encoded as exemption): s. 220.07(5) fixes when s. 220.07(1) applies to goods brought into the Nova Scotia or Newfoundland offshore areas ('Subsection (1) does not apply ... unless ...' / 'ne s’applique ... que si ...') and must be kind 'applicationGate', not 'exemption'. |
| `IPI-220.07-5` | `conditions` | `missing` | Omits the offshore-area bringing condition and the explicit carve-out 'unless the goods are brought into the area for consumption, use or supply in the course of an offshore activity'. |
| `IPI-220.08-1` | `actor` | `wrong` | Narrows the statutory actor (cf. Error Pattern #23): states 'acquired for consumption, use or supply in another participating province' after 'resident in a participating province', implying a participating province other than the resident's own, whereas the statute covers a supply made in any 'particular province' (including a non-participating province) acquired for use in 'any participating province that is not the particular province' (including the resident's own participating province). |
| `IPI-220.08-1` | `defLinks` | `missing` | Error Pattern #17 (dropped definition link): omits IPI-220.08-5 (s. 220.08(5)), which explicitly deems 'For the purposes of subsection (1)' the extent of acquisition for consumption, use or supply in the Nova Scotia or Newfoundland offshore areas. |
| `IPI-220.08-3` | `conditions` | `missing` | Omits the qualifying exemption conditions (Part II of Schedule X or prescribed circumstances) and the carve-out 'and is not a prescribed supply'. |
| `IPI-220.08-4` | `kind` | `wrong` | Error Pattern #13 (gate encoded as exemption): s. 220.08(4) ('Application in offshore areas') fixes when s. 220.08(1) applies to supplies to offshore-area residents ('Subsection (1) does not apply ... unless ...' / 'ne s’applique ... que si ...') and must be kind 'applicationGate', not 'exemption'. |
| `IPI-220.08-4` | `conditions` | `missing` | Omits the offshore-area residence condition and the two disjunctive carve-outs ('unless ... in the course of an offshore activity or the person is also resident in a participating province that is not an offshore area'). |
| `IPI-220.08-5` | `conditions` | `missing` | Omits the explicit statutory extent limit ('only to the extent that...'), which rule-shape.md specifically requires to be recorded in conditions. |
| `IPI-220.09-2` | `kind` | `wrong` | Section 220.09(2) imposes an affirmative payment duty ('the person shall pay the tax to the provincial authority...') paired with return/reporting exemptions in paras. (a) and (b); it is a 'duty' (with accompanying return exemption), not an 'applicationGate'. |
| `IPI-220.09-2` | `actor` | `wrong` | Carries 'the Act', which per rule-shape.md is reserved for definition rules; the provision imposes a payment duty on the person required to register the specified motor vehicle. |
| `IPI-220.09-2` | `conditions` | `missing` | Omits the triggering conditions that tax under s. 220.05, 220.06, or 220.07 is payable in respect of a specified motor vehicle that the person is required to register under the participating province's motor vehicle registration laws. |
| `IPI-220.09-4` | `conditions` | `missing` | Omits the statutory trigger condition that the amount required to be paid to the Receiver General under s. 220.09(1) is nil. |
| `IPI-220.09-4` | `overrides` | `missing` | Error Pattern #18 (missing override edge): s. 220.09(4) displaces the return-filing duty in s. 220.09(1) when the amount payable is nil, but overrides is empty instead of carrying an 'exception' edge targeting 220.09(1). |

## Bilingual notes (divergences)

| Rule | Status | Note |
|---|---|---|
| `IPI-220.06-1` | `diverge-escalate` | Irreconcilable divergence under R. v. Daoust in B(b): English designates 'the value determined in the prescribed manner' (Governor in Council regulation under ETA s. 123(1)(c), as in s. 220.07(3)(b)), whereas French designates 'la valeur déterminée selon les modalités déterminées par le ministre' (administrative determination by the Minister). The two versions confer valuation authority on disjoint legal actors with no shared meaning. |
| `IPI-220.07-1` | `diverge-shared-meaning` | French adds an explicit temporal qualifier 'à ce moment' ('de payer des droits à ce moment') absent from English ('to pay duties on the vehicle or goods'). Under R. v. Daoust, the shared meaning aligns with the narrower French wording and the contemporaneous English present tense ('brings ... and who is liable'): Customs Act duty liability at the time the goods are brought in. |
| `IPI-220.09-2` | `diverge-shared-meaning` | English specifies payment 'at the earlier of the time at which the person registers the vehicle and the time at or before which the person is required to register it', whereas French specifies 'à la date où la personne fait immatriculer le véhicule ou, si elle est antérieure, à la date limite où elle doit le faire immatriculer' ('time' vs 'date'/'date limite', and reversed clause order). Under R. v. Daoust, the shared meaning is the earlier of the registration date and the statutory registration deadline, aligning with ss. 220.05(2)(a) and 220.07(4)(a). |

## Escalations

- **`IPI-220.06-1` (`statement`):** Reading A: English s. 220.06(1) B(b) specifies 'the value determined in the prescribed manner', which under ETA s. 123(1)(c) means prescribed by Governor in Council regulation (matching s. 220.07(3)(b) in both languages). | Reading B: French s. 220.06(1) B b) specifies 'la valeur déterminée selon les modalités déterminées par le ministre', conferring valuation authority administratively on the Minister of National Revenue rather than by regulation.

## Gaps

- External definition closure: Division IV.1 relies on core ETA s. 123(1) definitions not encoded in this slice, including 'participating province', 'specified motor vehicle', 'selected listed financial institution', 'tax rate', 'registrant', 'recipient', 'taxable supply', 'zero-rated supply', 'prescribed', 'non-resident', 'Nova Scotia offshore area', 'Newfoundland offshore area', 'offshore activity', 'pension entity', 'pension plan', 'participating employer', and 'commercial activity', as well as 'commercial goods' in s. 212.1(1).
- Prose formula and delegated-regulation debt: s. 220.05(1) and s. 220.08(1) delegate tax computation to regulations ('determined in prescribed manner'); s. 220.06(1) B(b) and B(c) branches remain in prose; ss. 220.05(3.1) and 220.08(3.1) leave the underlying s. 172.1(5)/(5.1)/(6)/(6.1) formula conditions in prose.
- Compound norm in s. 220.09(2): IPI-220.09-2 combines both an affirmative payment duty (pay tax to the provincial authority as Crown agent) and a reporting/filing exemption (paras. (a)-(b)) into a single rule misclassified as 'applicationGate'.
