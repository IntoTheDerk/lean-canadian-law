#!/usr/bin/env python3
"""Check and render the enforcement and regulations child of Part XX.1."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled

ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-enforcement"
MODULE = "CcMentalDisorderEnforcement"
SCOPE = ("672.9", "672.91", "672.92", "672.93", "672.94", "672.95")
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
PART = "CC-672.1-"
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        term: "CcMentalDisorderDefinitions.rule_CC_672_1_" + term.removeprefix("CC-672.1-").replace("-", "_")
        for term in (PART + "ACCUSED", PART + "ASSESSMENT", PART + "COURT", PART + "DISPOSITION",
                     PART + "PRESCRIBED", PART + "REVIEW-BOARD")
    },
}
PROVIDERS = ("CcMentalDisorderDefinitions",)


def rule(provision, kind, actor, statement, quote, *, suffix="", conditions=(), definitions=(), overrides=()):
    return {"id": f"CC-{provision.replace('(', '-').replace(')', '')}{suffix}", "provision": provision,
            "section": provision.partition("(")[0], "kind": kind, "actor": actor,
            "statement": statement, "conditions": list(conditions), "overrides": list(overrides), "quote": quote,
            "defLinks": [definitions] if isinstance(definitions, str) else list(definitions), "amounts": [], "formula": None}


def edge(kind, target, words, note):
    return {"kind": kind, "target": target, "targetEncoded": False,
            "words": words, "note": note}


AG = "a justice of the peace having jurisdiction in the territorial division of arrest"
DATA = [
    rule("672.9", "permission", "a person executing or serving a warrant or process", "A warrant or process issued in relation to an assessment order or disposition made in respect of an accused may be executed or served in any place in Canada outside the province where the order or disposition was made, as if issued in that province. The French text describes a warrant issued in respect of an accused subject to a disposition or assessment order and uses décision for disposition; cases turning on those wording differences are reserved.", "Any warrant or process issued in relation to an assessment order or disposition", definitions=(PART+"ACCUSED", PART+"ASSESSMENT", PART+"DISPOSITION"), overrides=(edge("deeming", "the warrant or process as issued in the province where it is executed or served", "as if it had been issued in that province", "The deeming applies to execution or service in another Canadian province; it does not deem the underlying assessment order or disposition to have been made there."),)),
    rule("672.91", "power", "a peace officer", "A peace officer may arrest an accused without a warrant anywhere in Canada on reasonable grounds to believe that the accused has contravened or wilfully failed to comply with an assessment order or disposition or a condition of it, or is about to do so. The French text separately describes contravening the decision or assessment order and wilfully failing to comply with the conditions provided in it, and uses décision for disposition; cases turning on those wording differences are reserved.", "A peace officer may arrest an accused without a warrant", conditions=("The peace officer has reasonable grounds to believe that the accused has contravened or wilfully failed to comply with the order, disposition or a condition of it, or is about to do so.",), definitions=(PART+"ACCUSED", PART+"ASSESSMENT", PART+"DISPOSITION")),
    rule("672.92(1)", "permission", "a peace officer", "A peace officer may, as soon as practicable, release from custody an accused arrested under section 672.91 who is subject to a disposition under paragraph 672.54(b) or an assessment order, and issue a summons or appearance notice requiring the accused to appear before a justice, and deliver the accused to the place specified in the disposition or assessment order. The French text says a decision or assessment order has been rendered in respect of the accused, and describes appearance required by summons or citation before a justice of the peace; cases turning on those wording differences are reserved.", "may release the accused from custody", conditions=("The accused was arrested under section 672.91.", "The accused is subject to a disposition made under paragraph 672.54(b) or an assessment order."), definitions=(PART+"ACCUSED", PART+"ASSESSMENT", PART+"DISPOSITION")),
    rule("672.92(2)", "prohibition", "a peace officer", "A peace officer shall not release the accused under subsection (1) if the officer believes on reasonable grounds any of these grounds: detention is necessary in the public interest having regard to all the circumstances, including the need to establish identity, establish the terms and conditions of a disposition made under section 672.54 or of an assessment order, prevent an offence, or prevent non-compliance; the accused is subject to a disposition or assessment order of a court or Review Board of another province; or, if released, the accused will fail to attend before a justice as required. The French text uses décision for disposition and specifies a justice of the peace; cases turning on those differences are reserved.", "shall not release an accused under subsection (1)", conditions=("The accused is arrested under section 672.91 and is within subsection 672.92(1).", "The officer believes on reasonable grounds that (a) detention is necessary in the public interest having regard to all circumstances, including the need to establish identity, establish the terms and conditions of a disposition made under section 672.54 or of an assessment order, prevent an offence, or prevent contravention or non-compliance; or (b) the accused is subject to a disposition or assessment order of a court or Review Board of another province; or (c) if released, the accused will fail to attend before a justice as required."), definitions=(PART+"ACCUSED", PART+"ASSESSMENT", PART+"DISPOSITION", PART+"REVIEW-BOARD")),
    rule("672.92(3)", "duty", "the person responsible for taking the accused, not specified by this provision", "If the peace officer does not release the accused, the accused must be taken before a justice with jurisdiction in the territorial division of arrest without unreasonable delay and within 24 hours after arrest. The French text specifies a justice of the peace and uses décision for disposition; cases turning on those differences are reserved.", "the accused shall be taken before a justice", conditions=("The peace officer does not release the accused.",), definitions=(PART+"ACCUSED",)),
    rule("672.92(4)", "duty", "the person responsible for taking the accused under the English text, not specified there; the French text names the peace officer, and cases turning on that difference are reserved", "If a peace officer arrests an accused under section 672.91 who is subject to a paragraph 672.54(c) disposition, the accused must be taken before a justice with jurisdiction in the territorial division of arrest without unreasonable delay and within 24 hours. The French text names the peace officer as responsible and specifies a justice of the peace; it also uses décision for disposition. Cases turning on those differences are reserved.", "the accused shall be taken before a justice", conditions=("The accused was arrested under section 672.91 and is subject to a disposition under paragraph 672.54(c).",), definitions=(PART+"ACCUSED", PART+"DISPOSITION")),
    rule("672.92(5)", "duty", "the person responsible for taking the accused, not specified by this provision", "If a justice described in subsection (3) or (4) is unavailable within 24 hours after arrest, the applicable duty to take the accused before that justice within 24 hours is subject to the fallback duty to take the accused before a justice as soon as practicable. The English text says “a justice”; the French text says “un tel juge de paix” (such a justice). The jurisdictional implication of this wording difference is reserved.", "the accused shall be taken before a justice as soon as practicable", conditions=("The accused is required to be taken before a justice under subsection 672.92(3) because the peace officer did not release the accused, or under subsection 672.92(4) because a peace officer arrested the accused under section 672.91 and the accused is subject to a disposition under paragraph 672.54(c).", "The justice described in the applicable subsection (3) or (4) is unavailable within 24 hours after arrest."), definitions=(PART+"ACCUSED",), overrides=(edge("exception", "672.92(3)", "If a justice described in subsection (3) or (4) is not available within twenty-four hours after the arrest", "Where subsection (3) applies, the fallback changes both the required destination to a justice and the timing to as soon as practicable."), edge("exception", "672.92(4)", "If a justice described in subsection (3) or (4) is not available within twenty-four hours after the arrest", "Where subsection (4) applies, the fallback changes both the required destination to a justice and the timing to as soon as practicable."))),
    rule("672.93(1)", "duty", "a justice; the French text specifies a justice of the peace, and cases turning on that difference are reserved", "A justice must release an accused brought before the justice under section 672.92 unless the justice is satisfied that reasonable grounds exist to believe the accused contravened or failed to comply with a disposition or assessment order. The French text uses décision for disposition; cases turning on that terminology are reserved.", "shall release an accused", conditions=("The accused was brought before the justice under section 672.92.", "The justice is not satisfied that reasonable grounds exist to believe the accused contravened or failed to comply with a disposition or assessment order."), definitions=(PART+"ACCUSED", PART+"ASSESSMENT", PART+"DISPOSITION"), overrides=(edge("exception", "duty to release an accused brought under section 672.92", "unless the justice is satisfied that there are reasonable grounds to believe that the accused has contravened or failed to comply with a disposition or an assessment order", "This express exception limits the release duty when the justice is satisfied of the specified reasonable grounds; the target is descriptive because no separate release-duty rule is encoded."),)),
    rule("672.93(1.1)", "duty", "the person responsible for giving notice; the English text does not specify the person", "If the justice releases the accused, notice shall be given to the court or Review Board that made the disposition or assessment order. The French text expressly assigns notice to the justice of the peace and uses décision for disposition; cases turning on those differences are reserved.", "notice shall be given to the court or Review Board", conditions=("The justice releases the accused under subsection 672.93(1).",), definitions=(PART+"ACCUSED", PART+"ASSESSMENT", PART+"DISPOSITION", PART+"REVIEW-BOARD")),
    rule("672.93(2)", "power", "a justice; the French text specifies a justice of the peace, and cases turning on that difference are reserved", "If satisfied that reasonable grounds exist to believe the accused contravened or failed to comply with a disposition or assessment order, the justice may make an order appropriate in the circumstances in relation to the accused pending the specified Review Board or court hearing, including an order delivering the accused to the place specified in the disposition or assessment order. The French text uses décision for disposition; cases turning on that terminology are reserved. The subsection's separate notice duty is encoded as CC-672.93-2-NOTICE.", "may make an order that is appropriate in the circumstances", conditions=("The justice is satisfied there are reasonable grounds to believe the accused contravened or failed to comply with a disposition or assessment order.", "The order is pending a hearing of the Review Board on the disposition or a hearing of a court or Review Board on the assessment order."), definitions=(PART+"ACCUSED", PART+"ASSESSMENT", PART+"DISPOSITION", PART+"REVIEW-BOARD")),
    rule("672.93(2)", "duty", "the person responsible for giving notice; the English text does not specify the person", "If the justice makes an order under subsection (2), notice of the order must be given to the court or Review Board that made the disposition or assessment order. The French text expressly assigns notice to the justice of the peace and uses décision for disposition; cases turning on those differences are reserved.", "notice shall be given to the court or Review Board", suffix="-NOTICE", conditions=("The justice makes an order under subsection 672.93(2).",), definitions=(PART+"ASSESSMENT", PART+"DISPOSITION", PART+"REVIEW-BOARD")),
    rule("672.94", "power", "a Review Board that receives the specified notice", "On receiving notice under subsection 672.93(1.1) or (2), a Review Board may exercise the powers mentioned in sections 672.5 and 672.81 to 672.83 as if exercising them in a review of a disposition. The French text expressly says the Board exercises these attributions in respect of the accused; cases turning on this added scope phrase are reserved because the English text does not state it expressly. The same sentence's duty to perform the listed duties is encoded as CC-672.94-DUTY.", "may exercise the powers", conditions=("The Review Board receives notice given under subsection 672.93(1.1) or (2).",), definitions=(PART+"REVIEW-BOARD", PART+"DISPOSITION", PART+"ACCUSED"), overrides=(edge("deeming", "the Review Board exercising the listed powers in a review of a disposition", "as if the Review Board were reviewing a disposition", "The deeming treats the Review Board as reviewing a disposition for the exercise of the listed powers."),)),
    rule("672.94", "duty", "a Review Board that receives the specified notice", "On receiving notice under subsection 672.93(1.1) or (2), a Review Board must perform the duties mentioned in sections 672.5 and 672.81 to 672.83 as if performing them in a review of a disposition. The French text expressly says the Board exercises these attributions in respect of the accused, while the English does not state this scope phrase; cases turning on this bilingual difference are reserved.", "shall perform the duties", suffix="-DUTY", conditions=("The Review Board receives notice given under subsection 672.93(1.1) or (2).",), definitions=(PART+"REVIEW-BOARD", PART+"DISPOSITION", PART+"ACCUSED"), overrides=(edge("deeming", "the Review Board performing the listed duties in a review of a disposition", "as if the Review Board were reviewing a disposition", "The deeming treats the Review Board as reviewing a disposition for performance of the listed duties."),)),
    rule("672.95(a)", "power", "the Governor in Council", "The Governor in Council may make regulations prescribing anything that may be prescribed under Part XX.1. The French text authorizes taking any regulatory measure provided for by the Part; cases turning on that formulation's scope are reserved.", "prescribing anything that may be prescribed under this Part", definitions=(PART+"PRESCRIBED",)),
    rule("672.95(b)", "power", "the Governor in Council", "The Governor in Council may make regulations generally to carry out the purposes and provisions of Part XX.1. The French text authorizes generally taking any measure to implement the Part; cases turning on that formulation's scope are reserved.", "generally to carry out the purposes and provisions of this Part"),
]

GOLDEN = {"CC-672.91": "power", "CC-672.92-2": "prohibition", "CC-672.93-2": "power", "CC-672.95-a": "power"}

def lean_str(value): return json.dumps(value, ensure_ascii=False)
def lean_id(value): return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", value)
def lean_strings(values): return "[" + ", ".join(map(lean_str, values)) + "]"
def text_of(element): return " ".join("".join(element.itertext()).split())

def load_body(path):
    root = ElementTree.parse(path).getroot()
    body = {s.findtext("Label"): s for s in root.findall("Body/Section") if s.findtext("Label") in SCOPE}
    if set(body) != set(SCOPE): raise ValueError(f"Incomplete scope in {path}: {set(body)}")
    return body

def check():
    sources = [load_body(SOURCE / p) for p in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {x["section"] for x in DATA} != set(SCOPE): raise ValueError("Incomplete scope")
    provisions = {x["provision"] for x in DATA}
    local = {x["id"] for x in DATA if x["kind"] == "definition"}
    external = set()
    for block, links in EXTERNAL.items():
        records = json.loads((ROOT / "results" / f"{block}-rules.json").read_text())
        if not set(links) <= {x["id"] for x in records if x["kind"] == "definition"}: raise ValueError(f"Missing links in {block}")
        external.update(links)
    for item in DATA:
        nodes=[]
        for source in sources:
            node=source[item["section"]]
            for designation in re.findall(r"\(([^()]+)\)", item["provision"][len(item["section"]):]):
                node=find_labelled(node, designation)
                if node is None: raise ValueError(f"Missing bilingual provision {item['provision']}")
            nodes.append(node)
        if item["quote"] not in text_of(nodes[0]): raise ValueError(f"English quote absent {item['id']}")
        if set(item["defLinks"]) - (local | external): raise ValueError(f"Unresolved defLink {item['id']}")
        for edge in item["overrides"]:
            if edge["words"] not in text_of(nodes[0]): raise ValueError(f"Override quote absent {item['id']}")
            edge["targetEncoded"] = edge["target"] in provisions
    return local

def render(local):
    lines=[f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.", "-- Criminal Code Part XX.1, ss. 672.9–672.95. Claim #1419, statement hash stmt-1ef89170.", "import CaLaw.Rules", *(f"import CaLaw.Rules.{p}" for p in PROVIDERS), "", "set_option maxRecDepth 16384", "", f"namespace CaLaw.Rules.{MODULE}", "open CaLaw.Rules", ""]
    for x in DATA:
        edges = [f"{{ kind := .{e['kind']}, target := {lean_str(e['target'])}, targetEncoded := {str(e['targetEncoded']).lower()}, words := {lean_str(e['words'])}, note := {lean_str(e['note'])} }}" for e in x["overrides"]]
        lines += [f"def {lean_id(x['id'])} : Rule :=", f"  {{ id := {lean_str(x['id'])},", f"    provision := {lean_str(x['provision'])},", f"    sectionLabel := {lean_str(x['section'])},", f"    kind := .{x['kind']},", f"    actor := {lean_str(x['actor'])},", f"    statement := {lean_str(x['statement'])},", f"    conditions := {lean_strings(x['conditions'])},", f"    overrides := [{', '.join(edges)}],", f"    quote := {lean_str(x['quote'])},", f"    defLinks := {lean_strings(x['defLinks'])} }}", ""]
    refs=", ".join(f"{v}.id" for m in EXTERNAL.values() for v in m.values())
    lines += [f"def sectionLabels : List String := {lean_strings(SCOPE)}", f"def definitionIds : List String := {lean_strings(sorted(local))} ++ [{refs}]", f"def rules : List Rule := [{', '.join(lean_id(x['id']) for x in DATA)}]", "", "theorem ids_unique : idsUnique rules = true := by decide", "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide", "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide", "theorem quotes_present : quotesPresent rules = true := by decide", "theorem overrides_resolve : overridesResolve rules = true := by decide", "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide", ""]
    for rid,kind in GOLDEN.items(): lines.append(f"theorem golden_{lean_id(rid)} : {lean_id(rid)}.kind = .{kind} := by decide")
    lines += ["", f"end CaLaw.Rules.{MODULE}", ""]
    LEAN.write_text("\n".join(lines))

def main():
    local=check(); render(local); EXPORT.write_text(json.dumps(DATA,indent=2,ensure_ascii=False)+"\n")
    edges=[e for x in DATA for e in x["overrides"]]
    print(f"C-46 {BLOCK}: {len(DATA)} rules {dict(sorted(Counter(x['kind'] for x in DATA).items()))}; {len(edges)} edges ({sum(e['targetEncoded'] for e in edges)} internal); {sum(len(x['defLinks']) for x in DATA)} definition links; {sum(len(x['conditions']) for x in DATA)} prose conditions; 0 combination theorems, {len(GOLDEN)} Lean golden checks")
    print("all bilingual quote and section checks pass")

if __name__ == "__main__": main()
