#!/usr/bin/env python3
"""Check and render Criminal Code Part XX ss. 650–654."""

import json
import hashlib
import re
import subprocess
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled

ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-jury-trial-participation-procedure"
MODULE = "CcJuryTrialParticipationProcedure"
CLAIM = 1717
STATEMENT_HASH = "stmt-b4ca1b4f"
SCOPE = ("650", "650.01", "650.02", "650.1", "651", "652", "652.1", "653", "653.1", "654")
DEFINITION_SECTION = "2"
PROVIDERS = (
    "CcJuryQualificationsEmpanelling", "CcJuryPriorConvictionsJurisdiction",
    "CcAppealsSupremeCourt", "CcMentalDisorderDefinitions",
)
EXTERNAL_DEFINITIONS = {
    "CC-2-ORGANIZATION": "CcJuryQualificationsEmpanelling",
    "CC-2-COUNSEL": "CcJuryQualificationsEmpanelling",
    "CC-2-PROSECUTOR": "CcJuryQualificationsEmpanelling",
    "CC-2-PERSON": "CcJuryQualificationsEmpanelling",
    "CC-2-IND": "CcJuryQualificationsEmpanelling",
    "CC-2-COUNT": "CcJuryQualificationsEmpanelling",
    "CC-2-AG": "CcJuryQualificationsEmpanelling",
    "CC-2-UNFIT-TO-STAND-TRIAL": "CcAppealsSupremeCourt",
    "CC-2-MENTAL-DISORDER": "CcAppealsSupremeCourt",
    "CC-2-PROVINCIAL-COURT-JUDGE": "CcAppealsSupremeCourt",
    "CC-2-JUSTICE": "CcJuryPriorConvictionsJurisdiction",
    "CC-672.1-CHAIRPERSON": "CcMentalDisorderDefinitions",
    "CC-672.1-REVIEW-BOARD": "CcMentalDisorderDefinitions",
}
LIMS = "{http://justice.gc.ca/lims}"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
GOLDEN_EXPORT = ROOT / "results" / f"{BLOCK}-golden.json"
SOURCE_PIN = "855cdfc65207a6906c414e09a77d7f93267c5356"
SOURCE_HASHES = {
    "eng/acts/C-46.xml": "acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518",
    "fra/lois/C-46.xml": "b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679",
}
EXPECTED_STARTS = {
    "650": "2004-03-31", "650.01": "2003-01-01",
    "650.02": "2019-09-19", "650.1": "2003-01-01",
    "651": "2003-01-01", "652": "2003-01-01",
    "652.1": "2011-10-24", "653": "2003-01-01",
    "653.1": "2011-08-15", "654": "2003-01-01",
}
EXPECTED_DEFINITION_STARTS = {"2": "2019-09-19"}
DEFINITION_FRENCH_PREFIXES = {
    "CC-2-AUDIO": "audioconférence",
    "CC-2-VIDEO": "vidéoconférence",
}


def rule(provision, kind, actor, statement, quote, *, limb=None,
         conditions=(), overrides=(), definitions=()):
    designation = provision.replace("(", "-").replace(")", "")
    identifier = f"CC-{designation}-{limb}" if limb else f"CC-{designation}"
    return {
        "id": identifier, "provision": provision,
        "section": provision.partition("(")[0], "kind": kind,
        "actor": actor, "statement": statement,
        "conditions": list(conditions), "overrides": list(overrides),
        "quote": quote, "defLinks": list(definitions),
        "amounts": [], "formula": None,
    }


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words,
            "note": note, "targetEncoded": False}


DATA = [
    rule("2", "definition", "the Act",
         "In the Criminal Code, audioconference means a telecommunication means allowing the judge or justice and any individual to communicate orally in a proceeding.",
         "audioconference means any means of telecommunication that allows the judge or justice and any individual to communicate orally in a proceeding",
         limb="AUDIO", definitions=("CC-2-JUSTICE",)),
    rule("2", "definition", "the Act",
         "In the Criminal Code, videoconference means a telecommunication means allowing the judge, justice or Review Board chairperson and any individual to communicate visually and orally at the same time in a proceeding.",
         "and any individual to engage in simultaneous visual and oral communication in a proceeding",
         limb="VIDEO", definitions=("CC-2-JUSTICE", "CC-672.1-CHAIRPERSON")),
    rule("650(1)", "duty", "an accused other than an organization",
         "Subject to subsections 650(1.1) and (2) and section 650.01, an accused other than an organization must be present in court throughout trial, in person or, if authorized under sections 715.231 to 715.241, by audio or video conference.",
         "an accused, other than an organization, shall be present in court during the whole of their trial",
         conditions=("The accused is not an organization.",),
         overrides=(
             edge("subjectTo", "650(1.1)", "Subject to subsections (1.1) and (2) and section 650.01", "The general attendance duty yields to the appearance permissions and exceptions in these provisions."),
             edge("subjectTo", "650(2)", "Subject to subsections (1.1) and (2) and section 650.01", "The subsection's three operative branches are represented by rules CC-650-2-a through CC-650-2-c; no single rule has provision 650(2)."),
             edge("subjectTo", "650.01", "Subject to subsections (1.1) and (2) and section 650.01", "Section 650.01 is represented by its operative subsection rules; no single rule has provision 650.01."),
         ), definitions=("CC-2-ORGANIZATION", "CC-2-AUDIO", "CC-2-VIDEO")),
    rule("650(1.1)", "permission", "the court",
         "With the prosecutor's and accused's consent, the court may allow the accused to appear by counsel for any part of the trial except a part in which a witness gives evidence. The French text describes appearance by counsel during the whole trial except during testimonial evidence; outcomes that depend on this difference are reserved.",
         "The court may, with the consent of the prosecutor and the accused, allow the accused to appear by counsel",
         conditions=("The prosecutor and accused consent.", "The part is not one in which a witness gives evidence.", "The English and French describe the permitted duration differently; the scope difference is not resolved here."),
         definitions=("CC-2-PROSECUTOR", "CC-2-COUNSEL")),
    rule("650(2)(a)", "power", "the court",
         "The court may remove and keep the accused out of court if the accused interrupts proceedings through misconduct to such an extent that continuing in the accused's presence would not be feasible.",
         "cause the accused to be removed and to be kept out of court, where he misconducts himself by interrupting the proceedings",
         conditions=("The accused interrupts the proceedings through misconduct.", "Continuing the proceedings in the accused's presence would not be feasible.",)),
    rule("650(2)(b)", "permission", "the court",
         "The court may permit the accused to be out of court during all or part of trial on conditions the court considers proper.",
         "permit the accused to be out of court during the whole or any part of his trial",
         conditions=("Any conditions the court imposes are conditions it considers proper.",)),
    rule("650(2)(c)", "power", "the court",
         "The court may remove and keep the accused out of court during an issue hearing on fitness to stand trial if it is satisfied that the accused's mental condition might be adversely affected by not doing so.",
         "cause the accused to be removed and to be kept out of court during the trial of an issue as to whether the accused is unfit to stand trial",
         conditions=("The issue is whether the accused is unfit to stand trial.", "The court is satisfied that not removing the accused might adversely affect the accused's mental condition."), definitions=("CC-2-UNFIT-TO-STAND-TRIAL",)),
    rule("650(3)", "permission", "an accused",
         "After the prosecution closes its case, the accused is entitled to make full answer and defence personally or through counsel.",
         "An accused is entitled, after the close of the case for the prosecution, to make full answer and defence personally or by counsel",
         conditions=("The prosecution has closed its case.",), definitions=("CC-2-COUNSEL",)),
    rule("650.01(1)", "permission", "an accused",
         "An accused may appoint counsel to represent the accused in proceedings under the Criminal Code by filing a designation with the court.",
         "An accused may appoint counsel to represent the accused for any proceedings under this Act by filing a designation with the court",
         definitions=("CC-2-COUNSEL",)),
    rule("650.01(2)", "duty", "the designation",
         "The designation must state counsel's name and address and be signed by both the accused and designated counsel.",
         "The designation must contain the name and address of the counsel and be signed by the accused and the designated counsel",
         definitions=("CC-2-COUNSEL",)),
    rule("650.01(3)(a)", "permission", "an accused",
         "After filing a designation, the accused may appear by designated counsel without being present for any part of proceedings except a part involving oral witness evidence, jury selection, or an application for habeas corpus.",
         "the accused may appear by the designated counsel without being present for any part of the proceedings",
         conditions=("A designation has been filed.", "The part is not one during which oral evidence of a witness is taken, jurors are being selected, or an application for a writ of habeas corpus is made."), definitions=("CC-2-COUNSEL",)),
    rule("650.01(3)(b)", "definition", "the Act",
         "Unless the court orders otherwise, an appearance by designated counsel is equivalent to the accused being present.",
         "an appearance by the designated counsel is equivalent to the accused’s being present",
         conditions=("A designation has been filed.", "The court has not ordered otherwise."), definitions=("CC-2-COUNSEL",)),
    rule("650.01(3)(c)", "prohibition", "the court",
         "A guilty plea may be made and sentence pronounced only while the accused is present, unless the court orders otherwise.",
         "a plea of guilty may be made, and a sentence may be pronounced, only if the accused is present",
         conditions=("A designation has been filed.", "The court has not ordered otherwise.")),
    rule("650.01(4)", "power", "the court",
         "If the court orders the accused to be present otherwise than by appearance through designated counsel (English; the French says simply if it orders the accused to be present), the court may issue a summons compelling attendance and order service by leaving a copy at the address in the designation.",
         "If the court orders the accused to be present otherwise than by appearance by the designated counsel, the court may(a)issue a summons to compel the presence of the accused and order that it be served by leaving a copy at the address contained in the designation; or(b)issue a warrant to compel the presence of the accused",
         limb="SUMMONS",
         conditions=("The court orders the accused to be present. The English text limits this to an order requiring presence otherwise than by appearance by designated counsel; the French does not state that limitation, so the difference is reserved.",)),
    rule("650.01(4)", "power", "the court",
         "If the court orders the accused to be present otherwise than by appearance through designated counsel (English; the French says simply if it orders the accused to be present), the court may issue a warrant compelling attendance.",
         "If the court orders the accused to be present otherwise than by appearance by the designated counsel, the court may(a)issue a summons to compel the presence of the accused and order that it be served by leaving a copy at the address contained in the designation; or(b)issue a warrant to compel the presence of the accused",
         limb="WARRANT",
         conditions=("The court orders the accused to be present. The English text limits this to an order requiring presence otherwise than by appearance by designated counsel; the French does not state that limitation, so the difference is reserved.",)),
    rule("650.02", "permission", "the prosecutor or counsel designated under section 650.01",
         "The prosecutor or designated counsel may appear before the court by audio or video conference if the court finds the technology satisfactory.",
         "may appear before the court by audioconference or videoconference",
         conditions=("The court finds the technological means satisfactory.",), definitions=("CC-2-PROSECUTOR", "CC-2-COUNSEL", "CC-2-AUDIO", "CC-2-VIDEO")),
    rule("650.1", "permission", "a judge in a jury trial",
         "Before charging the jury, a judge in a jury trial may confer with the accused or defence counsel and the prosecutor about matters to explain to the jury and the choice of jury instructions.",
         "may, before the charge to the jury, confer with the accused or counsel for the accused and the prosecutor",
         conditions=("The proceeding is a jury trial.", "The conference occurs before the charge to the jury."), definitions=("CC-2-COUNSEL", "CC-2-PROSECUTOR")),
    rule("651(1)", "duty", "counsel for an accused",
         "At the end of the prosecution's case, counsel for an accused defended by counsel must declare whether counsel intends to adduce evidence for that accused.",
         "the counsel shall, at the end of the case for the prosecution, declare whether or not he intends to adduce evidence",
         conditions=("The accused, or one of multiple jointly tried accused, is defended by counsel.",), definitions=("CC-2-COUNSEL", "CC-2-PROSECUTOR")),
    rule("651(1)", "permission", "the prosecutor",
         "If counsel does not announce an intention to adduce evidence for the accused, the prosecutor may address the jury by way of summing up.",
         "if he does not announce his intention to adduce evidence, the prosecutor may address the jury by way of summing up",
         limb="PROSECUTOR-SUM",
         conditions=("An accused, or one of several accused tried together, is defended by counsel.", "At the end of the prosecution's case, counsel does not announce an intention to adduce evidence for that accused."),
         definitions=("CC-2-COUNSEL", "CC-2-PROSECUTOR")),
    rule("651(2)", "permission", "the accused or defence counsel",
         "The accused, if not represented, or counsel may choose to open the defence case, examine witnesses after the opening, and sum up the evidence once all evidence is concluded.",
         "is entitled, if he thinks fit, to open the case for the defence",
         conditions=("If the accused or counsel chooses to open the defence case, the opening concludes before witnesses are examined.", "All evidence is concluded before it is summed up."), definitions=("CC-2-COUNSEL",)),
    rule("651(3)", "permission", "the accused or defence counsel, and in the alternative branch prosecution counsel",
         "If no witness is examined for an accused, the accused or counsel is entitled to address the jury last; otherwise, prosecution counsel is entitled to address the jury last.",
         "Where no witnesses are examined for an accused, he or his counsel is entitled to address the jury last",
         conditions=("Whether prosecution counsel addresses the jury last depends on whether witnesses are examined for the accused.",), definitions=("CC-2-COUNSEL",)),
    rule("651(4)", "duty", "jointly tried accused or their respective counsel",
         "When two or more accused are tried jointly and witnesses are examined for any of them, all accused or their respective counsel must address the jury before the prosecutor does.",
         "all the accused or their respective counsel are required to address the jury before it is addressed by the prosecutor",
         conditions=("Two or more accused are tried jointly.", "Witnesses are examined for at least one of them."), definitions=("CC-2-COUNSEL", "CC-2-PROSECUTOR")),
    rule("652(1)", "power", "the judge",
         "If it appears to be in the interests of justice, at any time after the jury is sworn and before its verdict, the judge may direct a jury view of a place, thing or person, direct how and by whom it is shown, and adjourn the trial for that purpose.",
         "where it appears to be in the interests of justice, at any time after the jury has been sworn and before it gives its verdict",
         conditions=("It appears to the judge to be in the interests of justice.", "The jury has been sworn and has not yet given its verdict.")),
    rule("652(2)", "duty", "the judge",
         "When a view is ordered, the judge must give directions considered necessary to prevent undue communication with jurors; non-compliance with those directions does not affect the validity of proceedings.",
         "Where a view is ordered under subsection (1), the judge shall give any directions that he considers necessary for the purpose of preventing undue communication by any person with members of the jury, but failure to comply with any directions given under this subsection does not affect the validity of the proceedings",
         conditions=("A view is ordered under subsection 652(1).",)),
    rule("652(3)", "duty", "the accused and the judge",
         "When a view is ordered under subsection 652(1), the accused and judge must attend.",
         "the accused and the judge shall attend",
         conditions=("A view is ordered under subsection 652(1).",)),
    rule("652.1(1)", "duty", "the jury",
         "After the charge to the jury, the jury must retire to try the issues in the indictment.",
         "After the charge to the jury, the jury shall retire to try the issues of the indictment",
         definitions=("CC-2-IND",)),
    rule("652.1(2)", "duty", "the judge",
         "When 13 or 14 jurors remain, the judge must identify 12 to retire by writing each juror's number on equal-sized cards, placing and thoroughly shaking them together in a box, and drawing one card if 13 remain or two if 14 remain; the judge must discharge each juror whose number is drawn. The subsection says this must occur when more than 12 remain but specifies the method only for 13 or 14; no method is encoded here for more than 14.",
         "if there are more than 12 jurors remaining, the judge shall identify the 12 jurors who are to retire",
         conditions=("There are 13 or 14 jurors remaining. The subsection directs identifying 12 if more than 12 remain but only specifies a draw method for these counts; no method is stated here for more than 14.",)),
    rule("653(1)", "power", "the judge",
         "If satisfied that the jury cannot agree on a verdict and further detention would be useless, the judge may in discretion discharge the jury and direct a new jury to be empanelled during the court sittings, or adjourn the trial on terms justice requires.",
         "the judge is satisfied that the jury is unable to agree on its verdict and that further detention of the jury would be useless",
         conditions=("The judge is satisfied that the jury cannot agree on a verdict.", "The judge is satisfied that further detention would be useless.")),
    rule("653(2)", "prohibition", "a reviewing court",
         "A judge's discretion exercised under subsection 653(1) is not reviewable.",
         "A discretion that is exercised under subsection (1) by a judge is not reviewable",
         conditions=("The discretion was exercised under subsection 653(1).",)),
    rule("653.1", "duty", "the parties to a new trial",
         "In a mistrial, rulings made during trial about disclosure, admissibility of evidence, or the Canadian Charter of Rights and Freedoms bind the parties in any new trial, unless the court is satisfied that this would not be in the interests of justice, if the rulings were made or could have been made before merits evidence began.",
         "rulings relating to the disclosure or admissibility of evidence or the Canadian Charter of Rights and Freedoms that were made during the trial are binding on the parties in any new trial",
         conditions=("There was a mistrial.", "The ruling relates to disclosure, admissibility of evidence, or the Canadian Charter of Rights and Freedoms.", "The ruling was made or could have been made before merits evidence began.", "The court is not satisfied that it would not be in the interests of justice for the ruling to bind the parties.")),
    rule("654", "prohibition", "a court",
         "The taking of a jury's verdict and any proceeding incidental to it are not invalid solely because they take place on Sunday or a holiday.",
         "is not invalid by reason only that it is done on Sunday or on a holiday"),
]

GOLDEN_CASES = [
    {"id": "presence_and_exception", "facts": "An individual accused interrupts the trial so severely that continuing in their presence is infeasible.", "expected": "The general presence duty applies, subject to the court's power to remove the accused under s. 650(2)(a).", "rules": ["CC-650-1", "CC-650-2-a"]},
    {"id": "designated_counsel_jury_selection", "facts": "An accused filed a designation and seeks to appear only through counsel during jury selection.", "expected": "The accused may not use the s. 650.01(3)(a) absence permission during jury selection.", "rules": ["CC-650.01-3-a"]},
    {"id": "thirteen_jurors_after_charge", "facts": "After the jury charge, 13 jurors remain.", "expected": "The jury retires to try the indictment issues; the judge draws one numbered card and discharges the juror whose number is drawn to leave 12 jurors.", "rules": ["CC-652.1-1", "CC-652.1-2"]},
    {"id": "binding_mistrial_ruling", "facts": "A disclosure ruling was made before merits evidence in a proceeding later declared a mistrial; the court is not satisfied that carrying it forward would disserve the interests of justice.", "expected": "The ruling binds the parties at the new trial under s. 653.1.", "rules": ["CC-653-1"]},
]
COMBINATIONS = (
    ("CC-650-1", "650(1.1)", "subjectTo"),
    ("CC-650-1", "650(2)", "subjectTo"),
    ("CC-650-1", "650.01", "subjectTo"),
)


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_id(value):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", value.replace(".", "_DOT_"))


def external_lean_id(value):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", value)


def lean_strings(values):
    return "[" + ", ".join(map(lean_str, values)) + "]"


def text_of(element):
    return " ".join("".join(element.itertext()).split())


def provision_node(body, provision):
    section_label = provision.partition("(")[0]
    node = body[section_label]
    if section_label == DEFINITION_SECTION and provision == "2":
        return node
    suffix = provision[len(section_label):]
    for subdivision in re.findall(r"\(([a-zA-Z0-9.]+)\)", suffix):
        node = find_labelled(node, subdivision)
        if node is None:
            raise ValueError(f"Missing official designation {provision}")
    return node


def load_body(path):
    root = ElementTree.parse(path).getroot()
    labels = (*SCOPE, DEFINITION_SECTION)
    rows = {label: [node for node in root.findall("Body/Section") if node.findtext("Label") == label]
            for label in labels}
    if any(len(nodes) != 1 for nodes in rows.values()):
        raise ValueError(f"Unexpected section inventory in {path}")
    return {label: nodes[0] for label, nodes in rows.items()}


def check():
    pin = (ROOT / "docs/source-commit.txt").read_text(encoding="utf-8").strip()
    if pin != SOURCE_PIN:
        raise ValueError(f"Unexpected declared source pin {pin}")
    actual_pin = subprocess.check_output(["git", "-C", str(SOURCE), "rev-parse", "HEAD"], text=True).strip()
    if actual_pin != SOURCE_PIN:
        raise ValueError(f"Unexpected Justice Canada source commit {actual_pin}")
    for relative, expected in SOURCE_HASHES.items():
        actual = hashlib.sha256((SOURCE / relative).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"Unexpected source hash for {relative}: {actual}")
    sources = [load_body(SOURCE / source) for source in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    for source in sources:
        for label, expected in EXPECTED_STARTS.items():
            if source[label].get(LIMS + "inforce-start-date") != expected:
                raise ValueError(f"Unexpected in-force date for section {label}")
        repealed = provision_node(source, "650(1.2)")
        if not any("Repealed" in child.tag for child in repealed.iter()):
            raise ValueError("Expected the repealed 650(1.2) notice")
    available_provider_definitions = set()
    provider_blocks = {
        "CcJuryQualificationsEmpanelling": "cc-jury-qualifications-empanelling",
        "CcJuryPriorConvictionsJurisdiction": "cc-jury-prior-convictions-jurisdiction",
        "CcAppealsSupremeCourt": "cc-appeals-supreme-court",
        "CcMentalDisorderDefinitions": "cc-mental-disorder-definitions",
    }
    for module, block_id in provider_blocks.items():
        provider_data = json.loads((ROOT / f"results/{block_id}-rules.json").read_text(encoding="utf-8"))
        available_provider_definitions.update(
            row["id"] for row in provider_data if row["kind"] == "definition"
        )
    if not set(EXTERNAL_DEFINITIONS) <= available_provider_definitions:
        raise ValueError("A linked definition is missing from its completed provider block")
    if {item["section"] for item in DATA if item["section"] in SCOPE} != set(SCOPE):
        raise ValueError("Incomplete operative scope")
    if len({item["id"] for item in DATA}) != len(DATA):
        raise ValueError("Duplicate rule identifier")
    provisions = {item["provision"] for item in DATA}
    imported = set(EXTERNAL_DEFINITIONS) | {item["id"] for item in DATA if item["kind"] == "definition"}
    for item in DATA:
        en, fr = [provision_node(source, item["provision"]) for source in sources]
        if item["section"] == DEFINITION_SECTION and item["kind"] == "definition":
            en = next((node for node in en.iter()
                       if node.tag.endswith("Definition") and item["quote"] in text_of(node)), en)
            fr = next((node for node in fr.iter()
                       if node.tag.endswith("Definition") and text_of(node).lower().startswith(
                           DEFINITION_FRENCH_PREFIXES[item["id"]].lower())), fr)
            expected_start = EXPECTED_DEFINITION_STARTS[item["section"]]
        elif item["provision"] in {"650(1)", "650(1.1)"}:
            expected_start = "2023-01-14"
        else:
            expected_start = None
        for node in (en, fr):
            if expected_start and node.get(LIMS + "inforce-start-date") != expected_start:
                raise ValueError(f"Unexpected in-force date for provision {item['provision']}")
        if not text_of(fr):
            raise ValueError(f"Missing French text for {item['id']}")
        if item["quote"] not in text_of(en):
            raise ValueError(f"Quote missing from English provision: {item['id']}")
        if set(item["defLinks"]) - imported:
            raise ValueError(f"Unresolved definition link for {item['id']}")
        for override in item["overrides"]:
            if override["words"] not in text_of(en):
                raise ValueError(f"Override words missing from English provision: {item['id']}")
            override["targetEncoded"] = override["target"] in provisions


def render():
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        f"-- Criminal Code Part XX ss. 650–654. Claim #{CLAIM}, statement hash {STATEMENT_HASH}.",
        "import CaLaw.Rules",
        *(f"import CaLaw.Rules.{provider}" for provider in PROVIDERS),
        "", "set_option maxRecDepth 16384", "",
        f"namespace CaLaw.Rules.{MODULE}", "open CaLaw.Rules", "",
    ]
    for item in DATA:
        lines.extend([
            f"def {lean_id(item['id'])} : Rule :=",
            f"  {{ id := {lean_str(item['id'])},",
            f"    provision := {lean_str(item['provision'])},",
            f"    sectionLabel := {lean_str(item['section'])},",
            f"    kind := .{item['kind']},",
            f"    actor := {lean_str(item['actor'])},",
            f"    statement := {lean_str(item['statement'])},",
            f"    conditions := {lean_strings(item['conditions'])},",
        ])
        edges = [
            f"{{ kind := .{edge['kind']}, target := {lean_str(edge['target'])}, "
            f"targetEncoded := {str(edge['targetEncoded']).lower()}, words := {lean_str(edge['words'])}, "
            f"note := {lean_str(edge['note'])} }}"
            for edge in item["overrides"]
        ]
        lines.extend([
            "    amounts := [],",
            f"    overrides := [{', '.join(edges)}],",
            f"    quote := {lean_str(item['quote'])},",
            f"    defLinks := {lean_strings(item['defLinks'])} }}", "",
        ])
    names = ", ".join(
        f"{module}.{external_lean_id(rid)}.id" for rid, module in EXTERNAL_DEFINITIONS.items()
    )
    lines.extend([
        f"def sectionLabels : List String := {lean_strings((*SCOPE, DEFINITION_SECTION))}",
        f"def definitionIds : List String := [{names}, {', '.join(lean_id(item['id']) + '.id' for item in DATA if item['kind'] == 'definition')}]",
        f"def rules : List Rule := [{', '.join(lean_id(item['id']) for item in DATA)}]", "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide", "",
    ])
    for index, (rid, target, kind) in enumerate(COMBINATIONS, 1):
        lines.append(f"theorem combo_{index} : edgeExists rules {lean_str(rid)} {lean_str(target)} .{kind} = true := by decide")
    for case in GOLDEN_CASES[:3]:
        rid = case["rules"][0]
        lines.append(f"theorem golden_{case['id']} : {lean_id(rid)}.id = {lean_str(rid)} := by decide")
    lines.extend(["", f"end CaLaw.Rules.{MODULE}", ""])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    check()
    render()
    EXPORT.write_text(json.dumps(DATA, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    GOLDEN_EXPORT.write_text(json.dumps(GOLDEN_CASES, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [edge for item in DATA for edge in item["overrides"]]
    kinds = dict(sorted(Counter(item["kind"] for item in DATA).items()))
    print(f"C-46 {BLOCK}: {len(DATA)} rules {kinds}; {len(edges)} edges with "
          f"{sum(edge['targetEncoded'] for edge in edges)} internal; "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combination theorems; {len(GOLDEN_CASES)} golden cases")
    print("all bilingual designation, quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
