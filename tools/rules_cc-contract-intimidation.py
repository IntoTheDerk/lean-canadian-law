#!/usr/bin/env python3
"""Criminal Code Part X ss. 422, 423, 423.1–423.3. Claim #1800.
Approved split on #1800, retained #1671 / #976, parent stmt-464bad8c.
Drafting family: OpenAI Codex. Reading family: Google Gemini.
"""
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
EN_XML = ROOT / "src-data/laws-lois-xml/eng/acts/C-46.xml"
FR_XML = ROOT / "src-data/laws-lois-xml/fra/lois/C-46.xml"
SECTION_LABELS = ["422", "423", "423.1", "423.2", "423.3"]
sections = {}
for sec in ET.parse(EN_XML).iter("Section"):
    label = sec.findtext("Label")
    if label in SECTION_LABELS and label not in sections:
        sections[label] = sec

def unit(provision):
    node = sections[provision.split("(")[0]]
    for label in re.findall(r"\(([^)]+)\)", provision):
        node = next(c for c in node if c.findtext("Label") == f"({label})")
    return node

PERSON = "CC-2-PERSON"
PROP = "CC-2-PROP"
AG = "CC-2-AG"
GROUP = "CC-318-4"
HEALTH = "CC-423.2-5"
RULES = []

def edge(target, words, note, encoded=False):
    return dict(kind="exception", target=target, targetEncoded=encoded, words=words, note=note)

def add(provision, kind, actor, statement, conditions=(), links=(), amounts=(), overrides=(), suffix=""):
    node = unit(provision)
    q = " ".join("".join(node.find("Text").itertext()).split())
    ident = "CC-" + re.sub(r"\(([^)]+)\)",r"-\1",provision).upper() + suffix
    RULES.append(dict(id=ident,provision=provision,section=provision.split("(")[0],
        kind=kind,actor=actor,statement=statement,conditions=list(conditions),defLinks=list(links),
        amounts=list(amounts),overrides=list(overrides),quote=q,formula=None))

consequences = [
    ("a","endangering human life"),
    ("b","causing serious bodily injury"),
    ("c","exposing valuable real or personal property to destruction or serious injury"),
    ("d","depriving inhabitants of a city or place or part of it wholly or to a great extent of light, power, gas or water"),
    ("e","delaying or preventing the running of a locomotive engine, tender, freight or passenger train or car on a railway that is a common carrier")]
for letter, consequence in consequences:
    add(f"422(1)({letter})","prohibition","every person",
        f"A person commits an offence by wilfully breaking a contract, knowing or having reasonable cause to believe that the probable consequence of the breach, whether acting alone or with others, will be {consequence}.",
        ["The person wilfully breaks a contract.",f"The person knows or has reasonable cause to believe that the breach, whether committed alone or with others, will probably result in {consequence}."],
        [PERSON]+([PROP] if letter=="c" else []))
for letter, statement, amounts in [
    ("f","The indictable offence under 422(1) carries imprisonment for up to five years.",[["maximum imprisonment on indictment, years",5,1]]),
    ("g","The offence under 422(1) is also punishable on summary conviction.",[])]:
    add(f"422(1)({letter})","penalty","the Act",statement,["An offence under 422(1) is committed."],amounts=amounts)
settlement = "Before stoppage, all legal industrial-dispute settlement steps are taken and any express or legally implied collective-agreement provision for final settlement without stoppage is complied with and given effect."
for letter, route in [
    ("a","an employee stops work because the employee and employer fail to agree on a matter relating to the employee's employment"),
    ("b","a member of an employee organization formed to regulate employer-employee relations stops work because the employer and a bargaining agent acting on behalf of the organization fail to agree on a matter relating to members' employment")]:
    add(f"422(2)({letter})","saving","the Act",
        f"Under 422(2), a person does not wilfully break a contract under 422(1) by reason only that {route}, if the required settlement conditions are satisfied.",
        [route.capitalize()+".",settlement],[PERSON],
        overrides=[edge(f"422(1)({limb})","No person wilfully breaks a contract within the meaning of subsection (1) by reason only","Work stoppage saving is conditional on the settlement requirements.",True) for limb,_ in consequences])
add("422(3)","applicationGate","the Act",
    "Proceedings under section 422 may not be instituted without the consent of the Attorney General.",
    ["The Attorney General consents to institution of proceedings."],[AG])

purpose = "The person acts wrongfully and without lawful authority to compel another to abstain from something they have a lawful right to do or do something they have a lawful right to abstain from doing."
routes = [
    ("a","uses violence or threats of violence towards the other person, that person's intimate partner or children, or injures the other person's property"),
    ("b","intimidates or attempts to intimidate the other person or a relative of that person by threats of violence, other injury or punishment to either, or damage to either's property, in Canada or elsewhere"),
    ("c","persistently follows the other person"),
    ("d","hides tools, clothes or other property owned or used by the other person, deprives that person of them or hinders their use"),
    ("e","with one or more others follows the other person in a disorderly manner on a highway"),
    ("f","besets or watches where the other person resides, works, carries on business or happens to be"),
    ("g","blocks or obstructs a highway")]
for letter, route in routes:
    add(f"423(1)({letter})","prohibition","every person",
        f"A person commits an offence under 423(1) if, wrongfully and without lawful authority, the person {route} for the purpose of compelling the other person concerning a lawful right.",
        [purpose, "The person "+route+"."],[PERSON]+([PROP] if letter in ("a","b","d") else []))
for suffix, text, amounts in [
    ("-A","The indictable offence under 423(1) carries imprisonment for up to five years.",[["maximum imprisonment on indictment, years",5,1]]),
    ("-B","The offence under 423(1) is also punishable on summary conviction.",[])]:
    add("423(1)","penalty","the Act",text,["An offence under 423(1) is committed."],amounts=amounts,suffix="-PENALTY"+suffix)
add("423(2)","saving","the Act",
    "Attendance at or near, or approach to, a dwelling-house or place solely to obtain or communicate information does not constitute watching or besetting under section 423.",
    ["The person attends at or near, or approaches, the place.","Their only purpose is obtaining or communicating information."],[PERSON],
    overrides=[edge("423(1)(f)","does not watch or beset within the meaning of this section","Information-only attendance is excluded from watching or besetting.",True)])

for letter, target, purpose, links in [
    ("a","a group of persons or the general public","impeding the administration of criminal justice",[PERSON]),
    ("b","a justice system participant or military justice system participant","impeding that participant in performing their duties",[PERSON,"CC-423.1-4"]),
    ("c","a journalist","impeding the journalist in transmitting to the public information relating to a criminal organization",[PERSON,"CC-467.1-CO"])]:
    add(f"423.1(1)({letter})","prohibition","every person",
        f"A person must not, without lawful authority, engage in conduct intending to provoke a state of fear in {target} for the purpose of {purpose}.",
        ["The person engages in conduct without lawful authority.",f"The person intends to provoke a state of fear in {target} for the purpose of {purpose}."],links)
add("423.1(3)","penalty","the Act","A contravention of section 423.1 is indictable and punishable by imprisonment for up to fourteen years.",
    ["Section 423.1 is contravened."],amounts=[["maximum imprisonment, years",14,1]])
add("423.1(4)","definition","the Act","In section 423.1, military justice system participant has the meaning in subsection 2(1) of the National Defence Act.",
    ["The term is used in section 423.1."])

for letter, target, purpose in [
    ("a","a person","impeding them from obtaining health services from a health professional"),
    ("b","a health professional","impeding them in performing their duties"),
    ("c","a person whose functions are to assist a health professional in performing the professional’s duties","impeding that person in performing those functions")]:
    add(f"423.2(1)({letter})","prohibition","every person",
        f"A person commits an offence by engaging in conduct intending to provoke fear in {target} for the purpose of {purpose}.",
        ["The person engages in conduct.",f"The person intends to provoke a state of fear in {target} for the purpose of {purpose}."],[PERSON,HEALTH])
add("423.2(2)","prohibition","every person",
    "A person commits an offence by intentionally obstructing or interfering, without lawful authority, with another person's lawful access to a place where a health professional provides health services.",
    ["The person intentionally obstructs or interferes with another person's lawful access.","A health professional provides health services at the place.","The person lacks lawful authority."],[PERSON,HEALTH])
for letter, text, amounts in [
    ("a","An indictable offence under 423.2(1) or (2) carries imprisonment for up to ten years.",[["maximum imprisonment on indictment, years",10,1]]),
    ("b","An offence under 423.2(1) or (2) is also punishable on summary conviction.",[])]:
    add(f"423.2(3)({letter})","penalty","the Act",text,["An offence under 423.2(1) or (2) is committed."],amounts=amounts)
add("423.2(4)","saving","the Act",
    "A person is not guilty under 423.2(2) by reason only of attending at or near, or approaching, the place solely to obtain or communicate information.",
    ["The person attends at or near, or approaches, the place.","Their sole purpose is obtaining or communicating information."],[PERSON],
    overrides=[edge("423.2(2)","No person is guilty of an offence under subsection (2)","Limited information-purpose defence to subsection (2).",True)])
add("423.2(5)","definition","the Act",
    "In section 423.2, a health professional is a person entitled under the laws of a province to provide health services.",
    ["The person is entitled under provincial law to provide health services."],[PERSON])
for provision, target, links in [
    ("423.3(1)(a)(i)","a building, structure or part primarily used for religious worship",[PERSON]),
    ("423.3(1)(a)(ii)(A)","a building, structure or part primarily used by an identifiable group for administrative, social, cultural or sports activities or events",[PERSON,GROUP]),
    ("423.3(1)(a)(ii)(B)","a building, structure or part primarily used by an identifiable group as an educational institution, including a daycare centre",[PERSON,GROUP]),
    ("423.3(1)(a)(ii)(C)","a building, structure or part primarily used by an identifiable group as a residence for seniors",[PERSON,GROUP]),
    ("423.3(1)(b)","a cemetery",[PERSON])]:
    add(provision,"prohibition","every person",
        f"A person commits an offence by engaging in conduct intending to provoke fear in a person to impede their access to {target}.",
        ["The person engages in conduct.",f"The person intends to provoke fear in a person to impede their access to {target}."],links)
add("423.3(2)","prohibition","every person",
    "A person commits an offence by intentionally obstructing or interfering, without lawful authority, with another person's lawful access to a building, structure or part referred to in 423.3(1)(a), or to a cemetery.",
    ["The person intentionally obstructs or interferes with another person's lawful access to a listed place.","The person lacks lawful authority."],[PERSON,GROUP])
for letter, text, amounts in [
    ("a","An indictable offence under 423.3(1) or (2) carries imprisonment for up to ten years.",[["maximum imprisonment on indictment, years",10,1]]),
    ("b","An offence under 423.3(1) or (2) is also punishable on summary conviction.",[])]:
    add(f"423.3(3)({letter})","penalty","the Act",text,["An offence under 423.3(1) or (2) is committed."],amounts=amounts)
add("423.3(4)","saving","the Act",
    "A person is not guilty under 423.3(2) by reason only of attending at or near, or approaching, a building or structure referred to in 423.3(1)(a) or a cemetery solely to obtain or communicate information.",
    ["The person attends at or near, or approaches, a listed place.","Their sole purpose is obtaining or communicating information."],[PERSON,GROUP],
    overrides=[edge("423.3(2)","No person is guilty of an offence under subsection (2) by reason only","Limited information-purpose defence to subsection (2).",True)])

EXPECTED_EN_SHA256 = "acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518"
EXPECTED_FR_SHA256 = "b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679"
def verify_source_pins():
    for path, expected in [(EN_XML,EXPECTED_EN_SHA256),(FR_XML,EXPECTED_FR_SHA256)]:
        assert hashlib.sha256(path.read_bytes().replace(b"\r\n",b"\n")).hexdigest()==expected, path
    bodies={s:" ".join(" ".join("".join(c.itertext()).split()) for c in node
        if c.tag not in ("HistoricalNote","MarginalNote","Label")) for s,node in sections.items()}
    for r in RULES:
        assert r["quote"] in bodies[r["section"]], (r["id"],r["quote"])
        for ov in r["overrides"]:
            assert ov["words"] in bodies[r["section"]], (r["id"],ov["words"])

DEFINITION_PROVIDER_REFS = [
    "CcAppealsSupremeCourt.rule_CC_2_PERSON.id",
    "FoundationsGeneral.rule_CC_2_PROP.id",
    "FoundationsGeneral.rule_CC_2_AG.id",
    "HateConversionTherapy.rule_CC_318_4.id",
    "SentencingPrinciples.rule_CC_467_1_CO.id",
    "rule_CC_423p2_5.id",
    "rule_CC_423p1_4.id",
]

def lean_name(rule_id: str) -> str:
    return "rule_" + rule_id.replace("-", "_").replace(".", "p")


def lean_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def lean_str_list(items: list[str]) -> str:
    if not items:
        return "[]"
    return "[" + ", ".join(lean_str(x) for x in items) + "]"


def lean_amounts(items: list[list]) -> str:
    if not items:
        return "[]"
    parts = []
    for name, num, den in items:
        if den == 1:
            parts.append(f"({lean_str(name)}, Amount.ofInt {num})")
        else:
            parts.append(f"({lean_str(name)}, ⟨{num}, {den}⟩)")
    return "[" + ", ".join(parts) + "]"


def lean_overrides(items: list[dict]) -> str:
    if not items:
        return "[]"
    parts = []
    for ov in items:
        parts.append(
            "{ "
            f"kind := .{ov['kind']}, "
            f"target := {lean_str(ov['target'])}, "
            f"targetEncoded := {'true' if ov['targetEncoded'] else 'false'}, "
            f"words := {lean_str(ov['words'])}, "
            f"note := {lean_str(ov['note'])} "
            "}"
        )
    return "[" + ", ".join(parts) + "]"


def build_lean() -> str:
    lines = [
        "-- Generated by tools/rules_cc-contract-intimidation.py. Do not edit by hand.",
        "-- Criminal Code Part X, ss. 422-423.3 (pinned XML 2026-07-18 / current-date 2026-07-21;",
        "-- EN LF sha256:acfbc183b0281f0e; FR LF sha256:b55a7f16c667b5fb).",
        "-- Claim #1800 (Ref #1671, Ref #976), statement hash stmt-464bad8c.",
        "import CaLaw.Rules",
        "import CaLaw.Rules.CcAppealsSupremeCourt",
        "import CaLaw.Rules.FoundationsGeneral",
        "import CaLaw.Rules.HateConversionTherapy",
        "import CaLaw.Rules.SentencingPrinciples",
        "",
        "set_option maxRecDepth 16384",
        "",
        "namespace CaLaw.Rules.CcContractIntimidation",
        "open CaLaw.Rules",
        "",
    ]

    rule_names = []
    for r in RULES:
        name = lean_name(r["id"])
        rule_names.append(name)
        lines.append(f"def {name} : Rule :=")
        lines.append(f"  {{ id := {lean_str(r['id'])},")
        lines.append(f"    provision := {lean_str(r['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(r['section'])},")
        lines.append(f"    kind := .{r['kind']},")
        lines.append(f"    actor := {lean_str(r['actor'])},")
        lines.append(f"    statement := {lean_str(r['statement'])},")
        lines.append(f"    conditions := {lean_str_list(r['conditions'])},")
        lines.append(f"    amounts := {lean_amounts(r['amounts'])},")
        lines.append(f"    overrides := {lean_overrides(r['overrides'])},")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append(f"    defLinks := {lean_str_list(r['defLinks'])} }}")
        lines.append("")

    lines.append(f"def sectionLabels : List String := {lean_str_list(SECTION_LABELS)}")
    lines.append(f"def definitionIds : List String := [{', '.join(DEFINITION_PROVIDER_REFS)}]")
    lines.append(f"def rules : List Rule := [{', '.join(rule_names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append("theorem sections_exist : sectionsExist sectionLabels rules = true := by decide")
    lines.append("theorem provisions_match_sections : provisionsMatchSections rules = true := by decide")
    lines.append("theorem quotes_present : quotesPresent rules = true := by decide")
    lines.append("theorem overrides_resolve : overridesResolve rules = true := by decide")
    lines.append("theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide")
    lines.append("")


    lines.append("theorem information_defences_resolve :")
    lines.append('  edgeExists rules "CC-423-2" "423(1)(f)" .exception = true ∧')
    lines.append('  edgeExists rules "CC-423.2-4" "423.2(2)" .exception = true ∧')
    lines.append('  edgeExists rules "CC-423.3-4" "423.3(2)" .exception = true := by decide')
    lines.append("theorem health_definition_linked :")
    lines.append('  rule_CC_423p2_2.defLinks.contains rule_CC_423p2_5.id = true := by decide')
    lines.append("theorem golden_work_stoppage_routes :")
    lines.append('  edgeExists rules "CC-422-2-A" "422(1)(a)" .exception = true ∧')
    lines.append('  edgeExists rules "CC-422-2-B" "422(1)(e)" .exception = true := by decide')
    lines.append("theorem golden_consent_and_criminal_organization :")
    lines.append('  rule_CC_422_3.defLinks.contains "CC-2-AG" = true ∧')
    lines.append('  rule_CC_423p1_1_C.defLinks.contains "CC-467.1-CO" = true := by decide')
    lines.append("theorem golden_identifiable_group_uses :")
    lines.append('  rule_CC_423p3_1_A_II_A.defLinks.contains "CC-318-4" = true ∧')
    lines.append('  rule_CC_423p3_1_A_II_B.defLinks.contains "CC-318-4" = true ∧')
    lines.append('  rule_CC_423p3_1_A_II_C.defLinks.contains "CC-318-4" = true := by decide')
    lines.append("end CaLaw.Rules.CcContractIntimidation")
    lines.append("")
    return "\n".join(lines)

def main():
    verify_source_pins()
    out=ROOT/"CaLaw/Rules/CcContractIntimidation.lean"
    out.write_text(build_lean(),encoding="utf-8",newline="\n")
    keys=["id","provision","section","kind","actor","statement","conditions","overrides","quote","defLinks","amounts","formula"]
    dest=ROOT/"results/cc-contract-intimidation-rules.json"
    dest.write_text(json.dumps([{k:r[k] for k in keys} for r in RULES],indent=2,ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")
    print(f"cc-contract-intimidation: {len(RULES)} rules; pinned sources and quotes verified")

if __name__ == "__main__":
    main()
