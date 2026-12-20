# Blind second reading, final pass

- Reviewer role: independent blind second reader.
- Reviewer model family and version: OpenAI Codex.
- Date: 2026-12-16.
- Source version: Justice Canada `laws-lois-xml` commit `855cdfc65207a6906c414e09a77d7f93267c5356`, Criminal Code C-46, point-in-time 2026-07-18, XML current-date 2026-07-21.
- Packet restriction: corrected draft data, full English and French ss. 672.22–672.33, and `docs/rule-shape.md` only; no prior verdicts or other blocks inspected.

Verdict: pass. Direct count of the corrected JSON: 27 rules, 12 fields present on each rule (id, provision, section, kind, actor, statement, conditions, overrides, quote, defLinks, amounts, formula), 324 field slots checked. The slice contains one override edge and one combination theorem; the other 26 rules have empty overrides, and no other edge is required by the supplied provision text. Final count: 324/324 fields accepted; 0 remaining substantive issues.

| Rule | Result | Rule | Result | Rule | Result |
|---|---|---|---|---|---|
| CC-672.22 | Pass | CC-672.23-1 | Pass | CC-672.23-2 | Pass with kind convention disclosed |
| CC-672.24-1 | Pass | CC-672.24-2 | Pass | CC-672.24-3-APPLICATION | Pass with bilingual scope reserved |
| CC-672.24-3-TAXATION | Pass with bilingual scope reserved | CC-672.25-1 | Pass | CC-672.25-2-a | Pass |
| CC-672.25-2-b | Pass | CC-672.26-a | Pass; expanded quote verified | CC-672.26-b | Pass |
| CC-672.27 | Pass | CC-672.28 | Pass | CC-672.29 | Pass |
| CC-672.3 | Pass with EN/FR distinction recorded | CC-672.31 | Pass | CC-672.32-1 | Pass |
| CC-672.32-2 | Pass with kind convention disclosed | CC-672.33-1 | Pass | CC-672.33-1.1 | Pass |
| CC-672.33-2 | Pass | CC-672.33-3 | Pass with kind convention disclosed | CC-672.33-4-a | Pass with EN/FR scope recorded |
| CC-672.33-4-b | Pass with EN/FR scope recorded | CC-672.33-5 | Pass | CC-672.33-6 | Pass with EN/FR test recorded |

The s. 672.26(a) quote now includes the operative continuation that, with the accused’s consent, the jury is sworn to try the issues on the indictment. It supports the statement and the condition distinguishing that consent-dependent task from the jury’s fitness task.

The final reread confirmed the recorded textual differences at ss. 672.24(3), 672.3 and 672.33(4)(a), (4)(b), and (6). It confirmed that the corrected actors at ss. 672.24(3) and 672.26 distinguish the applicant/decision-maker and the jury. It also confirmed the s. 672.33(1.1) `notwithstanding` edge: target `672.33(1)`, verbatim English words “Despite subsection (1),” with the encoded target flag true; the French wording “Par dérogation au paragraphe (1)” supports the same interaction. Burden allocations at ss. 672.23(2), 672.32(2) and 672.33(3) remain carried as `definition` only under the disclosed project convention; no new kind was introduced. The limited packet did not contain definition texts, so the reader found the supplied defLinks plausible but did not independently verify their targets against those omitted texts.

The independent reader made incremental final passes after the accounting and definition-link fixes. It directly recounted the same 27 rules and 324 fields, verified the edge's target, English quote, encoded-target flag, note scope, and corresponding French wording, and confirmed that the Attorney General links cover the three s. 672.24 uses; no other Attorney General use in the slice was unlinked. It found no new defect. The supplied packet did not include s. 2 or s. 672.1 definition text, so the link targets are structurally checked by the generator and the reader confirmed the term usages against the in-scope provision wording.
