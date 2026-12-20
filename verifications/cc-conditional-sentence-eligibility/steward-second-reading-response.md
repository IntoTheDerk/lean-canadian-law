# Conditional sentence eligibility response and mechanical evidence

Claim #1451, governing published statement hash `stmt-eaea42af`, under retained #975. The child brief returned HTTP 404 before its registry row existed. The canonical hash computed from this child's final registry ID and scope is `stmt-117d7d35`. [Public sizing decision](https://github.com/richardsondx/lean-canadian-law/issues/1451#issuecomment-7795813240)

## Corrections

- C1 / statement. Paragraph 742.1(c.2) independently requires indictment and a victim under 18, with either sexual nature or sexual purpose. The statement now uses the same grouping as its conditions.
- C2 / statement. Section 742.1 now names November 17, 2022 through July 14, 2026 as the earlier verified comparison. The export leaves any earlier, undated or interval-spanning commission case open for additional source and applicability evidence.

The published bilingual source packet deletes one trailing space on line 7. The initial and source-only receipts preserve the exact original packet digest. The final receipt pins the publication copy.

The initial blind review passed 117/119 fields and 15/17 whole records. The final separate same-family Steward review passed 119/119 fields and 17/17 records, six independently presealed groups and eight author-sealed cases.

## Closure

Three local definitions cover change/modification, optional conditions/conditions facultatives and supervisor/agent de surveillance, limited to §§742.1–742.7. Six direct earlier definitions cover §2 person, Attorney General, victim and indictment, §716 court and §718.4(5)'s Part XXIII minimum-term classification. The pilot indictment definition is validated against the C-46 pilot export. Three unencoded direct definition terms remain as exact section 2 dependencies: offender, terrorism offence and criminal organization offence. Distinguish the s.467.1 criminal organization definition from the section 2 offence category. Referenced offence provisions, the purpose and principles, the conditional order conditions and the firearm prohibitions remain external. Section 718.4 has its own source supplement.

At the pin, the affected §742.1 nodes from the Bail and Sentencing Reform Act, S.C. 2026 c.11 s.43, are in force only from July 15 by §§58(1) and 84(1), by commission date. The Justice archives supply both earlier-language snapshots. The nested provisions §742.1(e) and (f) are covered as repeal markers; they supply no operative record.

## Checks

- `python3 tools/rules_cc-conditional-sentence-eligibility.py` reported 17 rules, 3 externally targeted edges, 12 definition links, 27 prose conditions, no typed formulas, four Lean golden checks. Bilingual designations, commencement, repeal, quotes, override words and section checks passed. Re-rendering reproduced exact export and Lean bytes.
- `lean CaLaw/Rules/CcConditionalSentenceEligibility.lean` passed with Lean 4.23.0 and a process-local, symlink-only core overlay. The shared pinned `CaLaw/Rules.lean` was byte-equal to the known compiled host source. The overlay compiled the actual branch sources for FoundationsGeneral, CcAppealsSupremeCourt and SentencingProcedureCommencement, then checked the exact reviewed slice. Exact drafting-base main tree `74a8544091a2f0749e95117357e288f7ff1dde26` passed the full [Lean build](https://github.com/richardsondx/lean-canadian-law/actions/runs/49979954107) and [semantic suite](https://github.com/richardsondx/lean-canadian-law/actions/runs/49979954103). This change's full integration run remains a PR CI gate.
- English Layer 1 accounting reported 17 rules and zero unaccounted items. Direct French accounting reported 17 rules and four T0 packet-selection hits from English quotes at the three §742 definitions and the §742.1 chapeau. A comparison input retained every substantive field and replaced only the selection quotes and edge words with the exact French statutory counterparts. The resulting French report also showed 17 rules and zero unaccounted items. The independent bilingual review adjudicated the four raw T0 hits. The published quote fields remain exact English.
- Both official XML pin digests matched. The committed-only golden check and count check passed, and the forbidden-token scan over CaLaw and Rules returned no hits. The design linter reported zero errors and no warning in this slice. The repository retains preexisting warnings.
