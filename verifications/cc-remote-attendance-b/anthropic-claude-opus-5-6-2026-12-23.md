# Cross-family verification: cc-remote-attendance-b

- **Block:** `cc-remote-attendance-b`, Criminal Code Part XXII.01, ss. 715.234 to 715.27 (claim #1533)
- **Statement hash:** `stmt-44141a53`, the hash in the block's registry entry (the parent claim carries `stmt-bb984339`)
- **Layer:** cross-family-judge
- **Judge of record:** Anthropic Claude Opus 5.6 (`claude-opus-5-6`), Claude Code, local, for FileBay. One blind reader (all 18 rules), a fresh agent working from the packet, then adjudicated by the run agent. The operator's project notes, which load automatically, describe how earlier runs by this judge graded some recurring points; they say nothing about this block's verdicts.
- **Drafter's family:** Google Gemini 4 Neon, recorded in the block's registry note on main ("djennings016's Google Gemini 4 Neon fork"). The corrections were by OpenAI Codex GPT-6, recorded in the block's `verifications` entries. This run is of neither family. Different family.
- **Date:** 23 December 2026
- **Source version:** Justice Canada laws-lois-xml `855cdfc65207a6906c414e09a77d7f93267c5356`, C-46 English and French.
- **Raw verdicts:** `anthropic-claude-opus-5-6-2026-12-23.json` (18 rules x 8 fields, with bilingual pass, gap calls and patterns per rule).

## Result

144 fields judged: **114 ok, 0 wrong, 20 missing, 10 contestable**. 2 escalations.

### Defects that change what a reader would take from the record

- **RAB-715.234-2, 715.235-2 and 715.27-3, overrides (missing x3; pattern 124):** each restricts a power encoded in this block, and none has an edge to it. The words are "may allow the accused to appear by audioconference only if", "may allow the offender to appear by audioconference only if" and "may require prospective jurors to participate by videoconference only if"; in French, "ne peut permettre à l’accusé", "ne peut permettre au contrevenant" and "ne peut exiger", each with "que s’il" or "que si". The targets are 715.234(1), 715.235(1) and 715.27(2). The limits themselves are not lost: the rules for the powers repeat them as conditions.
- **RAB-715.27-4, conditions (contestable):** the duty to offer in-person participation arises if "no location approved by the court is provided for their participation by those means". The typed condition asks only whether an approved location will be provided. If the court provides an approved room that has no video equipment, the typed condition says there is no duty; the text can be read the other way. The prose condition follows the text.
- **RAB-715.243, actor and statement (contestable x2):** the text says the person "must be given the opportunity to communicate privately with counsel" / "doit avoir la possibilité de communiquer en privé avec lui". Neither version says who must give it. The record names "court / proceeding authority" without marking that as an inference.

### Other defects

- **Definition links (missing x17; pattern 18):** every rule except RAB-715.27-1 leaves out at least one encoded s. 2 term it uses: CC-2-VIDEO (15 rules), CC-2-AUDIO (11), CC-2-OFFENDER (6), CC-2-JUSTICE (4) and CC-2-COUNSEL (1). The existing links are right, apart from the open question on RAB-715.27-1 below.
- **RAB-715.234-2, 715.235-2 and 715.27-3, kind (contestable x3; pattern 82):** an application gate, because each fixes when a power reaches the case; or a prohibition, because "ne peut" directly bars the court. The effect is the same.
- **RAB-715.25-2 and 715.26-1, overrides (contestable x2; pattern 75):** the edge for "Except as otherwise provided in this Act" names the rule's own power. That fits an exception that cuts the power back, but the quoted words name the Act.
- **RAB-715.27-1, conditions and definition links (contestable x2; patterns 36, 20):** the conditions are empty although the definition has a scope and two elements, and RAB-715.25-1 records its own; and CC-2-PERSON is linked although only a human being can be "summoned as a juror".

### Escalations (questions about what the law means)

- **RAB-715.241:** may video be required while earlier testimony is read in and no witness is being heard? English: "other than a part in which the evidence of a witness is taken". French: "sauf durant la présentation de la preuve testimoniale".
- **RAB-715.242:** what triggers the safeguard, and what must the person be able to understand? English: "does not have access to legal advice during the proceedings" and "able to understand the proceedings". French: "qui n’a pas accès à des conseils juridiques de comparaître par audioconférence ou vidéoconférence au cours de l’instance" and "pourra comprendre la nature de la procédure".

The rules already record and reserve both.

### Bilingual pass

18 of 18 rules read in both languages: 10 rules agree, 6 differ in wording with a shared meaning, 2 are escalated (RAB-715.241, RAB-715.242).

### Gap calls

The plea inquiry in s. 606(1.1); ss. 715.21 to 715.233, encoded in the sibling block; who bears the s. 715.243 duty; and other provisions of the Act that may provide otherwise under ss. 715.25(2) and 715.26(1). No 2026 amendment touches these sections, and the 2022 amendments apply to proceedings already under way (2022, c. 17, s. 76), so no transitional limit is missing.

## Against prior runs

Compared after adjudication. No verdict here was changed after the comparison.

- **Google Gemini Helium Medium, 21 December (same family as the original drafter):** all 144 fields ok, so the 30 verdicts here that are not ok all differ from it. It listed five s. 2 terms (audioconference, videoconference, offender, counsel, justice) as definitions not encoded; all five are encoded in other blocks, which is why this run marks the links missing. It escalated s. 715.241 as this run does, and noted the s. 715.242 wording without escalating it.
- **OpenAI Codex GPT-6 (Steward), 17 December (same family as the corrective author):** all 126 fields passed. It shares six fields with this run (kind, actor, statement, conditions, overrides, defLinks), and the 30 verdicts here that are not ok are all in those fields.

No reader verdict was changed in adjudication.

## Mechanical layers (run on main `6f1345e2`)

- Block tool: 18 rules, 8 override edges (none resolved inside the block), 13 definition links, 46 prose conditions, 0 typed formulas; all source, repeal, quote, override-words and section checks pass.
- `lake build CaLaw.Rules.CcRemoteAttendanceB` succeeded; `lake env lean` on the slice exited 0. No `sorry` or `native_decide`.
- `tools/check_golden.py --committed-only`: passed. `tools/check_counts.py`: passed. `tools/comparators.py`: 0 formula rules, 0 unaccounted items.
- `tools/accounting.py`: 1 item, adjudicated: "despite the fact that the court would not be able to see the accused" concedes a fact; it displaces no provision.

## Not checked

- Case law
- Guidance divergence
- Provisions outside the closure
- Versions after the pinned date

No rule was edited by this run.
