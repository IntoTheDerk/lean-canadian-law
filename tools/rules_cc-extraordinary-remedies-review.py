#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 777–784 (claim #1415)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-extraordinary-remedies-review"
MODULE = "ExtraordinaryRemediesReview"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = tuple(str(number) for number in range(777, 785))
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
COURT_OF_APPEAL = "CC-2-COURT-OF-APPEAL"
PROVINCIAL_COURT_JUDGE = "CC-2-PROVINCIAL-COURT-JUDGE"
EXTERNAL_DEFINITIONS = {"cc-appeals-supreme-court": {COURT_OF_APPEAL, PROVINCIAL_COURT_JUDGE}}


def rule(provision, kind, actor, statement, quote, *, suffix="", conditions=(), overrides=(), definitions=()):
    return {
        "id": "CC-" + provision.replace("(", "-").replace(")", "") + suffix,
        "provision": provision,
        "section": provision.split("(")[0],
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "defLinks": list(definitions),
        "amounts": [],
        "formula": None,
    }


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


REVIEWER = "the court or judge reviewing the matter"
OFFENDER = "The court or judge is satisfied that the person was properly convicted of an offence."
EXCESS = "The court or judge is satisfied that the punishment imposed exceeds the punishment that might lawfully have been imposed."
CORRECTION = ("The proceedings are ones to which subsection 777(1) applies.", OFFENDER, EXCESS)
CORRECTS = "The court or judge selects the correction route under paragraph 777(2)(a)."
LESS_SERVED = "The term already served under the sentence is strictly shorter than the term of imprisonment that might lawfully have been imposed."
DEEM_777 = "that section shall be deemed to apply"
REFUSAL = "A judge of a court having jurisdiction refused the application for a writ of habeas corpus ad subjiciendum."
RETURN = "A judgment was issued on the return of a writ of habeas corpus ad subjiciendum."
ELIGIBLE = "The appeal is at the instance of the applicant, the Attorney General of the province concerned or the Attorney General of Canada."
LEAVE = "The Supreme Court of Canada has granted leave for the further appeal."

DATA = [
    rule(
        "777(1)", "prohibition", REVIEWER,
        "A conviction, order or enforcing warrant removed by certiorari cannot be held invalid by reason of its irregularity, informality or insufficiency if the three statutory findings are made after reviewing the evidence.",
        "be held to be invalid by reason of any irregularity, informality or insufficiency therein",
        suffix="-PROTECT",
        conditions=(
            "The conviction, order or warrant for enforcing a conviction or order has been removed by certiorari.",
            "On perusal of the evidence, the reviewing court or judge is satisfied that an offence of the nature described was committed.",
            "The reviewing court or judge is satisfied that there was jurisdiction to make the conviction or order or issue the warrant, as applicable.",
            "The reviewing court or judge is satisfied that any punishment imposed did not exceed the punishment that might lawfully have been imposed.",
        ),
    ),
    rule(
        "777(1)", "power", REVIEWER,
        "In the proceedings the reviewing court or judge has the powers conferred on a court to which an appeal might have been taken, to deal with the proceedings in the manner the reviewing court or judge considers proper.",
        "the court or judge has the same powers to deal with the proceedings",
        suffix="-APPEAL-POWERS",
        conditions=("The court or judge is dealing with the certiorari proceedings described in subsection 777(1).",),
    ),
    rule(
        "777(2)", "duty", REVIEWER,
        "Correct the sentence under paragraph (a) or remit the matter with the statutory direction under paragraph (b).",
        "the court or judge is satisfied that a person was properly convicted of an offence but the punishment that was imposed is greater than the punishment that might lawfully have been imposed",
        conditions=CORRECTION,
    ),
    rule(
        "777(2)(a)(i)", "duty", REVIEWER,
        "On the fine branch of correction, impose a fine that does not exceed the maximum fine that might lawfully have been imposed.",
        "imposing a fine that does not exceed the maximum fine",
        conditions=(*CORRECTION, CORRECTS, "The punishment is a fine."),
    ),
    rule(
        "777(2)(a)(ii)", "duty", REVIEWER,
        "On the imprisonment branch of correction, impose a term that does not exceed the maximum term of imprisonment that might lawfully have been imposed.",
        "imposing a term of imprisonment that does not exceed the maximum term",
        conditions=(*CORRECTION, CORRECTS, "The punishment is imprisonment.", LESS_SERVED),
    ),
    rule(
        "777(2)(a)(iii)", "duty", REVIEWER,
        "On the combined fine-and-imprisonment branch, impose a punishment in accordance with subparagraph (i) or (ii), as the case requires.",
        "in accordance with subparagraph (i) or (ii), as the case requires",
        conditions=(*CORRECTION, CORRECTS, "The punishment consists of a fine and imprisonment.",
                    "The corresponding requirements of subparagraph (i) or (ii) apply as the case requires."),
    ),
    rule(
        "777(2)(b)", "duty", REVIEWER,
        "On the remittal route, remit the matter to the convicting judge, justice or provincial court judge and direct that officer to impose punishment no greater than what may lawfully be imposed.",
        "shall remit the matter to the convicting judge, justice or provincial court judge",
        conditions=(*CORRECTION, "The court or judge selects the remittal route under paragraph 777(2)(b)."),
        definitions=(PROVINCIAL_COURT_JUDGE,),
    ),
    rule(
        "777(3)", "duty", "the person responsible for amending the conviction and warrant",
        "Amend the conviction and the warrant of committal, if there is one, to conform to the adjudication as varied.",
        "shall be amended to conform to the adjudication as varied",
        conditions=("The adjudication was varied under subsection 777(1) or (2).",),
    ),
    rule(
        "777(4)", "definition", "the Act",
        "A statement sufficient for the conviction is sufficient for the purposes of an information, summons, order or warrant in which it also appears in the proceedings.",
        "is sufficient for the purposes of an information, summons, order or warrant",
        conditions=("The statement appears in the conviction and is sufficient for its purposes.",
                    "The same statement appears in the information, summons, order or warrant in the proceedings."),
    ),
    rule(
        "778", "definition", "the Act",
        "Without restricting the generality of section 777, deem that section to apply to a past-tense statement in place of present tense, a punishment less than that lawfully available for the offence disclosed by the evidence, or an omission to negative circumstances that would make the complained-of act lawful.",
        "Without restricting the generality of section 777, that section shall be deemed to apply",
        conditions=(
            "At least one branch applies: the statement of the adjudication or another matter or thing is in past tense instead of present tense; the punishment is strictly less than what could lawfully have been imposed for the offence appearing from the evidence; or circumstances that would make the act complained of lawful were not negatived, whether written as an exception or otherwise in the charging provision or stated in another provision.",
        ),
        overrides=(edge("deeming", "application of section 777 to the three listed cases", DEEM_777),),
    ),
    rule(
        "779(1)", "power", "the court authorized to quash on certiorari",
        "The court may prescribe by general order that motions to quash a conviction, order or other proceeding removed to it by certiorari require the security specified in this subsection.",
        "may prescribe by general order",
        suffix="-GENERAL-ORDER",
        conditions=("The court has authority to quash the conviction, order or proceeding on certiorari.",),
    ),
    rule(
        "779(1)", "applicationGate", "the court hearing the motion to quash",
        "Under the general order, hear the motion only after a qualifying recognizance or prescribed deposit. The security requires the defendant to prosecute the writ at their own expense and without wilful delay and, if ordered, to pay the person in whose favour the conviction, order or proceeding is affirmed the full costs and charges, taxed according to the practice of the court where it is affirmed.",
        "no motion to quash any such conviction, order or other proceeding removed to the court by certiorari shall be heard unless",
        suffix="-SECURITY",
        conditions=(
            "A qualifying general order under subsection 779(1) applies to this motion to quash an item removed to the court by certiorari.",
            "The defendant has entered into a recognizance with one or more sufficient sureties before one or more justices of the division where the conviction or order was made, or before a judge or other officer, or has made the prescribed deposit.",
            "The security carries the subsection's prosecution, delay and, if ordered, costs conditions.",
        ),
    ),
    rule(
        "779(2)", "applicationGate", "the Act",
        "The Part XXV provisions governing forfeiture of an amount set out in a recognizance apply to a recognizance entered into under section 779.",
        "relating to forfeiture of an amount set out in a recognizance",
        conditions=("The recognizance was entered into under section 779.",),
    ),
    rule(
        "780", "power", "the clerk of the court refusing the motion",
        "The order refusing the motion gives the clerk sufficient authority to return the conviction, order or proceeding forthwith to the court or person from which it was removed.",
        "forthwith to return the conviction, order or proceeding",
        suffix="-RETURN",
        conditions=("The court refused a motion to quash the conviction, order or proceeding.",),
    ),
    rule(
        "780", "power", "the person authorized to take enforcement proceedings",
        "The order refusing the motion gives sufficient authority to take proceedings to enforce the conviction, order or other proceeding.",
        "for proceedings to be taken with respect thereto for the enforcement thereof",
        suffix="-ENFORCE",
        conditions=("The court refused a motion to quash the conviction, order or proceeding.",),
    ),
    rule(
        "781(1)", "prohibition", REVIEWER,
        "Do not quash or set aside an order, conviction or other proceeding, or discharge a defendant, solely for lack of proof of a listed instrument or publication.",
        "by reason only that evidence has not been given",
        conditions=(
            "The sole ground is lack of proof of a Governor in Council or lieutenant governor in council proclamation or order; of a rule, regulation or by-law made by one of those bodies under the applicable federal or provincial Act; or of publication of such an instrument in the Canada Gazette or official provincial gazette.",
        ),
    ),
    rule(
        "781(2)", "duty", REVIEWER,
        "Take judicial notice of the proclamations, orders, rules, regulations and by-laws mentioned in subsection (1), and of their publication.",
        "shall be judicially noticed",
        conditions=("The instrument or its publication is one mentioned in subsection 781(1).",),
    ),
    rule(
        "782", "prohibition", REVIEWER,
        "On certiorari or habeas corpus a warrant of committal may not be held void solely for a defect in the warrant if it alleges the defendant's conviction and a valid conviction sustains it.",
        "by reason only of any defect therein",
        conditions=("The proceeding is certiorari or habeas corpus and the proposed sole ground of invalidity is a warrant defect.",
                    "The warrant alleges that the defendant was convicted.",
                    "A valid conviction sustains the warrant."),
    ),
    rule(
        "783", "power", "the court or judge hearing the application",
        "On quashing the item, the court or judge may order that no civil proceedings be taken against the justice or provincial court judge, or an officer who acted under the item or under a warrant issued to enforce it.",
        "order that no civil proceedings shall be taken",
        conditions=(
            "The application seeks to quash a conviction, order or other proceeding of a provincial court judge acting under Part XIX or a justice, on the ground that the judicial officer exceeded jurisdiction.",
            "The court or judge quashes that conviction, order or proceeding.",
        ),
        definitions=(PROVINCIAL_COURT_JUDGE,),
    ),
    rule(
        "784(1)", "permission", "a party entitled to appeal under the applicable procedure",
        "An appeal lies to the court of appeal from a decision granting or refusing relief sought through mandamus, certiorari or prohibition.",
        "An appeal lies to the court of appeal from a decision granting or refusing the relief sought",
        conditions=("A decision granted or refused relief sought in mandamus, certiorari or prohibition proceedings.",),
        definitions=(COURT_OF_APPEAL,),
    ),
    rule(
        "784(2)", "applicationGate", "the Act",
        "Apply Part XXI to an appeal under section 784 with the modifications that the circumstances require, except where section 784 provides otherwise.",
        "Part XXI applies, with such modifications as the circumstances require",
        conditions=("The appeal is brought under section 784.",),
        overrides=(edge("exception", "Part XXI", "Except as provided in this section",
                        "The specific provisions of section 784 take priority in their scope."),),
    ),
    rule(
        "784(3)", "prohibition", "a person applying again on the same grounds",
        "A habeas corpus ad subjiciendum application refused by a judge of a court with jurisdiction cannot be made again on the same grounds to the same or another court or judge unless fresh evidence is adduced.",
        "no application may again be made on the same grounds",
        suffix="-REPEAT",
        conditions=(REFUSAL, "The proposed application rests on the same grounds.", "No fresh evidence is adduced."),
        overrides=(edge("exception", "bar on a repeat application on the same grounds", "unless fresh evidence is adduced"),),
    ),
    rule(
        "784(3)", "permission", "the person seeking review of the refusal",
        "An appeal lies from the refusal of the habeas corpus ad subjiciendum application to the court of appeal.",
        "an appeal from that refusal shall lie to the court of appeal",
        suffix="-COURT-OF-APPEAL",
        conditions=(REFUSAL,),
        definitions=(COURT_OF_APPEAL,),
    ),
    rule(
        "784(3)", "permission", "the person seeking a further appeal of the refusal",
        "If the application is refused on appeal, a further appeal lies to the Supreme Court of Canada with that Court's leave.",
        "a further appeal shall lie to the Supreme Court of Canada",
        suffix="-SUPREME-COURT",
        conditions=(REFUSAL, "The application was refused on appeal in the court of appeal.", LEAVE),
        definitions=(COURT_OF_APPEAL,),
    ),
    rule(
        "784(4)", "prohibition", "any party, including the Attorney General of the province concerned and the Attorney General of Canada",
        "No party may appeal a judge's grant of the writ of habeas corpus ad subjiciendum.",
        "no appeal therefrom shall lie at the instance of any party",
        conditions=("A judge has granted the writ of habeas corpus ad subjiciendum.",),
    ),
    rule(
        "784(5)", "permission", "the applicant, the Attorney General of the province concerned or the Attorney General of Canada",
        "On judgment issued on return of the writ, an appeal lies to the court of appeal only at the instance of the applicant, the Attorney General of the province concerned or the Attorney General of Canada.",
        "an appeal therefrom lies to the court of appeal",
        suffix="-COURT-OF-APPEAL",
        conditions=(RETURN, ELIGIBLE),
        definitions=(COURT_OF_APPEAL,),
    ),
    rule(
        "784(5)", "permission", "the applicant, the Attorney General of the province concerned or the Attorney General of Canada",
        "From that judgment of the court of appeal, a further appeal lies to the Supreme Court of Canada with that Court’s leave, at the instance of the applicant, the Attorney General of the province concerned or the Attorney General of Canada.",
        "from a judgment of the court of appeal to the Supreme Court of Canada",
        suffix="-SUPREME-COURT",
        conditions=(RETURN, "The court of appeal made a judgment on the appeal from the judgment on return.", ELIGIBLE, LEAVE),
        definitions=(COURT_OF_APPEAL,),
    ),
    rule(
        "784(6)", "duty", "the court to which the habeas corpus appeal is directed",
        "Hear the appeal in habeas corpus at an early date, within or outside the prescribed sessions.",
        "shall be heard by the court to which the appeal is directed at an early date",
        conditions=("An appeal in a habeas corpus matter is directed to the court.",),
    ),
]

COMBINATIONS = [
    ("CC-778", "application of section 777 to the three listed cases", "deeming"),
    ("CC-784-2", "Part XXI", "exception"),
    ("CC-784-3-REPEAT", "bar on a repeat application on the same grounds", "exception"),
]

GOLDEN_KINDS = [
    ("irregularity_bar", "CC-777-1-PROTECT", "prohibition"),
    ("correction_or_remittal", "CC-777-2", "duty"),
    ("security_authority", "CC-779-1-GENERAL-ORDER", "power"),
    ("security_gate", "CC-779-1-SECURITY", "applicationGate"),
    ("judicial_notice", "CC-781-2", "duty"),
    ("grant_of_writ", "CC-784-4", "prohibition"),
    ("refusal_appeal", "CC-784-3-COURT-OF-APPEAL", "permission"),
    ("appeal_on_return", "CC-784-5-COURT-OF-APPEAL", "permission"),
]

GOLDEN_CONDITIONS = [
    ("strict_less_time_served", "CC-777-2-a-ii",
     "The term already served under the sentence is strictly shorter than the term of imprisonment that might lawfully have been imposed."),
    ("fresh_evidence_limit", "CC-784-3-REPEAT", "No fresh evidence is adduced."),
    ("parties_on_return", "CC-784-5-COURT-OF-APPEAL",
     "The appeal is at the instance of the applicant, the Attorney General of the province concerned or the Attorney General of Canada."),
]


def load_operating_sections(xml_path):
    body = ET.parse(xml_path).getroot().find("Body")
    if body is None:
        raise ValueError(f"Missing operative Criminal Code Body in {xml_path}")
    sections = {}
    for section in body.iter("Section"):
        label = section.findtext("Label")
        if label not in SCOPE:
            continue
        if label in sections or section.get("in-force") == "no":
            raise ValueError(f"Duplicate or inactive Body section {label} in {xml_path}")
        sections[label] = section
    if set(sections) != set(SCOPE):
        raise ValueError(f"Incomplete operative scope in {xml_path}: {list(sections)}")
    parents = {child: parent for parent in body.iter() for child in parent}
    return sections, parents


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_name(rule_id):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", rule_id.replace(".", "_dot_"))


def words(value):
    return " ".join(value.split())


def render(rules, definitions):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Claim #1415, parent stmt-18be3d27. Criminal Code ss. 777–784.",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "",
        f"namespace CaLaw.Rules.{MODULE}",
        "open CaLaw.Rules",
        "",
        f"def definitionIds : List String := [{', '.join(map(lean_str, sorted(definitions)))}]",
        "",
    ]
    for item in rules:
        lines.append(f"def {lean_name(item['id'])} : Rule :=")
        lines.append(f"  {{ id := {lean_str(item['id'])},")
        lines.append(f"    provision := {lean_str(item['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(item['section'])},")
        lines.append(f"    kind := .{item['kind']},")
        for field in ("actor", "statement"):
            lines.append(f"    {field} := {lean_str(item[field])},")
        conditions = ", ".join(map(lean_str, item["conditions"]))
        lines.append(f"    conditions := [{conditions}],")
        edges = []
        for override in item["overrides"]:
            encoded = str(override["targetEncoded"]).lower()
            edges.append(
                f"{{ kind := .{override['kind']}, target := {lean_str(override['target'])}, "
                f"targetEncoded := {encoded}, words := {lean_str(override['words'])}, "
                f"note := {lean_str(override['note'])} }}"
            )
        lines.append(f"    overrides := [{', '.join(edges)}],")
        lines.append(f"    quote := {lean_str(item['quote'])},")
        links = ", ".join(map(lean_str, item["defLinks"]))
        lines.extend([f"    defLinks := [{links}] }}", ""])
    names = ", ".join(lean_name(item["id"]) for item in rules)
    lines.extend([
        f"def sectionLabels : List String := [{', '.join(map(lean_str, SCOPE))}]",
        f"def rules : List Rule := [{names}]",
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ])
    for i, (rule_id, target, kind) in enumerate(COMBINATIONS, 1):
        lines.append(
            f"theorem combo_{i} : edgeExists rules {lean_str(rule_id)} "
            f"{lean_str(target)} .{kind} = true := by decide"
        )
    for label, rule_id, kind in GOLDEN_KINDS:
        lines.append(f"theorem golden_{label} : {lean_name(rule_id)}.kind = .{kind} := by decide")
    for label, rule_id, condition in GOLDEN_CONDITIONS:
        lines.append(
            f"theorem golden_{label} : {lean_str(condition)} ∈ {lean_name(rule_id)}.conditions := by decide"
        )
    lines.extend(["", f"end CaLaw.Rules.{MODULE}", ""])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    sources = {
        lang: load_operating_sections(SOURCE / folder / "C-46.xml")
        for lang, folder in (("en", "eng/acts"), ("fr", "fra/lois"))
    }
    rules = {item["id"]: item for item in DATA}
    if len(rules) != len(DATA) or len({lean_name(rid) for rid in rules}) != len(DATA):
        raise ValueError("Duplicate rule or Lean name")
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Rules do not cover the approved section labels")
    definitions = {item["id"] for item in DATA if item["kind"] == "definition"}
    for block, links in EXTERNAL_DEFINITIONS.items():
        export = json.loads((ROOT / "results" / f"{block}-rules.json").read_text(encoding="utf-8"))
        existing = {entry["id"] for entry in export if entry["kind"] == "definition"}
        if not links <= existing:
            raise ValueError(f"Missing external definitions in {block}: {sorted(links - existing)}")
        definitions.update(links)
    for item in DATA:
        section = item["section"]
        subsections = re.findall(r"\(([\w.]+)\)", item["provision"][len(section):])
        for sections, _ in sources.values():
            element = sections[section]
            for component in subsections:
                element = find_labelled(element, component)
                if element is None:
                    raise ValueError(f"Missing bilingual provision: {item['provision']}")
        sections, parents = sources["en"]
        packet = packet_element(sections[section], parents, item)
        if packet is None:
            raise ValueError(f"No provision text for {item['id']}")
        text = words(" ".join(packet.itertext()))
        if words(item["quote"]) not in text:
            raise ValueError(f"Quote missing from {item['id']}: {item['quote']}")
        for override in item["overrides"]:
            if words(override["words"]) not in text:
                raise ValueError(f"Override words missing from {item['id']}: {override['words']}")
            override["targetEncoded"] = (
                override["kind"] != "deeming"
                and any(other is not item and other["provision"] == override["target"] for other in DATA)
            )
        if set(item["defLinks"]) - definitions:
            raise ValueError(f"Unresolved definition link: {item['id']}")
    for rid, target, kind in COMBINATIONS:
        if not any(o["target"] == target and o["kind"] == kind for o in rules[rid]["overrides"]):
            raise ValueError(f"Missing golden edge: {rid} -> {target}")
    for name, rid, kind in GOLDEN_KINDS:
        if rules[rid]["kind"] != kind:
            raise ValueError(f"Wrong golden kind: {name}")
    for name, rid, condition in GOLDEN_CONDITIONS:
        if condition not in rules[rid]["conditions"]:
            raise ValueError(f"Missing golden condition: {name}")
    render(DATA, definitions)
    RULE_JSON.write_text(json.dumps(DATA, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [o for item in DATA for o in item["overrides"]]
    resolved = sum(o["targetEncoded"] for o in edges)
    kinds = Counter(item["kind"] for item in DATA)
    print(f"C-46 {BLOCK}: {len(DATA)} rules {dict(sorted(kinds.items()))}; "
          f"{len(edges)} edges ({resolved} resolved, {len(edges)-resolved} marked unencoded); "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combinations; {len(GOLDEN_KINDS) + len(GOLDEN_CONDITIONS)} golden theorems")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
