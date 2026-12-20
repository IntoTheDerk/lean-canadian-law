#!/usr/bin/env python3
"""Extract the pinned source spans for the three pilots and write
semantic/interpretations/*.json. Verbatim text only."""
import json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from source_provider import snapshot_root, check_revision, section_text, subsection_text, span

ROOT = Path(__file__).resolve().parents[2]
SNAP = snapshot_root(os.environ.get("SOURCE_SNAPSHOT", str(ROOT / "src-data/laws-lois-xml")))
REV = check_revision(SNAP)
OUT = ROOT / "semantic" / "interpretations"
OUT.mkdir(parents=True, exist_ok=True)

def write(name, data):
    (OUT / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print("wrote", name)

write("ita-122.7-2.json", {
  "interpretation_bundle_id": "interp-ita-122.7-2-single-v1",
  "provision": "Income Tax Act s. 122.7(2), single branch (para. A(a) and B(a))",
  "snapshot_revision": REV,
  "spans": [
    span("laws-lois-xml:I-3.3:122.7(2)", "en", subsection_text(SNAP, "en", "I-3.3", "122.7", "(2)")),
    span("laws-lois-xml:I-3.3:122.7(2)", "fr", subsection_text(SNAP, "fr", "I-3.3", "122.7", "(2)")),
  ],
  "reference_formula_independent": {
    "origin": "Written from the EN and FR subsection (2) text above, before inspecting the Lean formula. A(a): the lesser of $1,395 and 27% of the amount, if any, by which working income exceeds $3,000. B(a): 15% of the amount, if any, by which adjusted net income exceeds $22,944. Deemed paid amount: A - B, floored at zero ('an amount equal to the amount, if any, determined by the formula A - B').",
    "term": "max(0, min(1395, 27/100 * max(0, wi - 3000)) - 15/100 * max(0, ani - 22944))",
    "variables": {"wi": "working income for the taxation year (dollars)", "ani": "adjusted net income for the taxation year, after s. 122.7(1.3) where it applies (dollars)"},
  },
  "assumptions": [
    "Input completeness is declared: wi and ani are both supplied. The Lean evaluator's missing-variable-is-zero convention is NOT part of this interpretation; see the adapter audit in semantic/reports/ita-cwb.md.",
    "Scope is the arithmetic of the single branch only. Eligibility (s. 122.7(1) definitions), the s. 122.7(5) single-claimant restriction, filing, and the disability supplement are outside this bundle."
  ],
  "unresolved": ["s. 122.7(5) effect (override edge exists in the Lean rule, targetEncoded = false)"]
})

write("oas-7.json", {
  "interpretation_bundle_id": "interp-oas-7-v1",
  "provision": "Old Age Security Act s. 7(2) and s. 7(3)",
  "snapshot_revision": REV,
  "spans": [
    span("laws-lois-xml:O-9:7", "en", section_text(SNAP, "en", "O-9", "7")),
    span("laws-lois-xml:O-9:7", "fr", section_text(SNAP, "fr", "O-9", "7")),
  ],
  "readings": {
    "en_7_3": "Notwithstanding subsection (2), the amount payable for a month in a payment quarter shall be not less than the amount payable for a month in the immediately preceding three-month period. Formal term: max(indexed, previous).",
    "fr_7_3": "Le paragraphe (2) ne s'applique pas dans les cas ou le rajustement entrainerait une diminution par rapport au trimestre precedent: where the quarterly adjustment would decrease the pension, the adjustment does not apply and the previous amount stands. Formal term: max(previous, indexed). The mechanism is stated differently (non-application of the adjustment) and the floor effect is the same.",
    "indexed_definition": "s. 7(2): indexed = previous * (CPI first adjustment quarter / CPI second adjustment quarter), adjusted as prescribed by regulation. The CPI ratio and the regulation-prescribed manner are external inputs to this bundle, not formalized here."
  },
  "assumptions": ["indexed is an input amount computed under s. 7(2); this bundle checks the s. 7(3) floor only."],
  "unresolved": [
    "CPI inputs and the prescribed adjustment method are external to the floor proof.",
    "s. 7(4) CPI-decrease carry-forward rule and s. 7(5) age-75 increase are outside this bundle."
  ]
})

write("cc-222.json", {
  "interpretation_bundle_id": "interp-cc-222-v2",
  "provision": "Criminal Code s. 222(1), (4), (5) and (6)",
  "snapshot_revision": REV,
  "spans": [
    span("laws-lois-xml:C-46:222", "en", section_text(SNAP, "en", "C-46", "222")),
    span("laws-lois-xml:C-46:222", "fr", section_text(SNAP, "fr", "C-46", "222")),
  ],
  "readings": {
    "en_222_1": "A person commits homicide when, directly or indirectly, by any means, he causes the death of a human being. Declared predicate shape: homicide iff causesDeathOfHumanBeing, where the causation fact is declared, not analysed.",
    "fr_222_1": "Commet un homicide quiconque, directement ou indirectement, par quelque moyen, cause la mort d'un etre humain. Same declared predicate shape.",
    "classification": "(4) Murder, manslaughter or infanticide. The list does not select an offence.",
    "means": "(5) Death by unlawful act, criminal negligence, threats/fear of violence/deception causing the fatal self-act, or wilfully frightening a child or sick person.",
    "exception": "(6) Procurement of conviction and death by sentence must be the only basis. Both readings include false testimony. Only the broad reading includes other false evidence."
  },
  "assumptions": [
    "The pilot reads the declared fact before overrides. The separate findings model assumes ordinary but-for causation and significant contribution after any interventions.",
    "The pathway facts are complete findings tied to this death. Detailed procurement facts replace the summary flag for (6)."
  ],
  "authorities": [
    "R. v. Nette, 2001 SCC 78, paras. 44–47, 71, 77",
    "R. v. Maybin, 2012 SCC 24, paras. 15–16, 28–30, 57"
  ],
  "unresolved": [
    "Assessment of evidence, including significance and cases outside ordinary but-for analysis.",
    "Selection between false evidence and faux témoignages for non-testimonial evidence.",
    "Pathway predicates and offence-specific elements outside section 222."
  ]
})
print("snapshot revision", REV)
