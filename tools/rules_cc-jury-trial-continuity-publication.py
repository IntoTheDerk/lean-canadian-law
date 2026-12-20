#!/usr/bin/env python3
"""Check and render Criminal Code Part XX ss. 645–649 for claim #1734."""

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-jury-trial-continuity-publication"
MODULE = "CcJuryTrialContinuityPublication"
SCOPE = ("645", "646", "647", "648", "649")
LIMS = "{http://justice.gc.ca/lims}"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
EXTERNAL = {
    "cc-jury-qualifications-empanelling-rules.json": {
        "CC-2-COUNSEL": "CcJuryQualificationsEmpanelling.rule_CC_2_COUNSEL.id",
    },
    "cc-appeals-supreme-court-rules.json": {
        "CC-2-PROSECUTOR": "CcAppealsSupremeCourt.rule_CC_2_PROSECUTOR.id",
        "CC-2-PERSON": "CcAppealsSupremeCourt.rule_CC_2_PERSON.id",
    },
    "cc-foundations-general-rules.json": {
        "CC-2-VICTIM": "FoundationsGeneral.rule_CC_2_VICTIM.id",
    },
}
PROVIDERS = ("CcJuryQualificationsEmpanelling", "CcAppealsSupremeCourt", "FoundationsGeneral")


def rule(provision, kind, actor, statement, quote, *, limb=None, conditions=(),
         overrides=(), definitions=(), amounts=()):
    designation = provision.replace("(", "-").replace(")", "")
    identifier = f"CC-{designation}-{limb}" if limb else f"CC-{designation}"
    return {
        "id": identifier,
        "provision": provision,
        "section": provision.partition("(")[0],
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "defLinks": list(definitions),
        "amounts": list(amounts),
        "formula": None,
    }


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


COUNSEL = ("CC-2-COUNSEL",)
PROSECUTOR = ("CC-2-PROSECUTOR",)
PERSON = ("CC-2-PERSON",)
VICTIM = ("CC-2-VICTIM",)
DISCLOSURE_EXCEPTION = "Subsection (1) does not apply in respect of the disclosure of information for the purposes of"

DATA = [
    rule("645(1)", "duty", "court", "The accused’s trial proceeds continuously subject to adjournment by the court.", "shall proceed continuously", overrides=[edge("subjectTo", "court adjournment", "subject to adjournment by the court")]),
    rule("645(2)", "power", "judge", "A judge may adjourn a trial from time to time within the same sittings.", "in the same sittings"),
    rule("645(3)", "exemption", "court", "For subsection 645(2), neither formal adjournment nor entry of that adjournment is required.", "no formal adjournment of trial or entry thereof is required", overrides=[edge("exception", "645(2)", "no formal adjournment of trial or entry thereof is required", "Only formal adjournment and its entry are dispensed with for subsection 645(2).")]),
    rule("645(3.1)", "duty", "judge", "In deciding whether to adjourn, the judge must consider the interests of justice. This includes the interests of any victim of the offence where related information is readily available. The provision also applies to matters or proceedings ongoing on its July 18, 2026 commencement day under S.C. 2026, c. 19, s. 108.", "the judge shall consider the interests of justice", conditions=["The judge is deciding whether to adjourn the trial.", "Consider victim interests if information about them is readily available to the judge (French: à sa disposition)."], definitions=VICTIM),
    rule("645(4)", "power", "judge", "In a case tried without a jury, the judge may reserve final decision on a question raised at trial or a matter raised further to a pre-hearing conference. French refers to matters raised at the preparatory conference. Application beyond the common scope is reserved.", "may reserve final decision", conditions=["The case is tried without a jury."]),
    rule("645(4)", "definition", "the Act", "A reserved decision under subsection 645(4) is deemed, when given, to have been given at trial.", "shall be deemed to have been given at the trial", limb="DEEM", conditions=["The reserved decision is given."], overrides=[edge("deeming", "decision given at trial", "the decision, when given, shall be deemed to have been given at the trial")]),
    rule("645(5)", "power", "trial judge", "In a jury case, the judge before whom the accused is or is to be tried can deal with matters that would ordinarily or necessarily be dealt with absent the jury after it is sworn.", "to deal with any matter that would ordinarily or necessarily be dealt with in the absence of the jury", conditions=["The case is to be tried with a jury.", "No juror from the panel has been called under subsection 631(3) or (3.1).", "The matter is dealt with in the absence of those jurors."]),
    rule("646", "duty", "trial court", "At an indictable trial, take the evidence of witnesses for both sides and the summing-up addresses of the prosecutor and the accused or the accused’s counsel under the Part XVIII preliminary-inquiry evidence-taking provisions, excluding subsections 540(7) to (9).", "shall be taken in accordance with the provisions of Part XVIII", conditions=["The accused is being tried for an indictable offence."], definitions=PROSECUTOR + COUNSEL + PERSON, overrides=[edge("exception", "540(7)–(9)", "other than subsections 540(7) to (9)")]),
    rule("647(1)", "power", "judge", "The judge can permit jurors to separate any time before they retire to consider their verdict.", "permit the members of the jury to separate", conditions=["The jury has not retired to consider its verdict."]),
    rule("647(2)", "duty", "court", "Keep the jury in the charge of a court officer as the judge directs when permission to separate cannot be given or is not given.", "the jury shall be kept under the charge of an officer of the court", conditions=["Permission under subsection 647(1) cannot be given or is not given."]),
    rule("647(2)", "duty", "officer of the court", "Prevent jurors communicating with anyone other than the officer or another juror without leave of the judge.", "that officer shall prevent the jurors from communicating", limb="COMMUNICATION", conditions=["The jurors are in the officer’s charge under subsection 647(2).", "The contact is with someone other than the officer or another juror and the judge has not given leave."]),
    rule("647(3)", "saving", "court", "Failure to comply with subsection 647(2) does not affect the validity of the proceedings.", "does not affect the validity of the proceedings", overrides=[edge("exception", "647(2)", "Failure to comply with subsection (2) does not affect the validity of the proceedings", "Validity is preserved despite non-compliance with subsection 647(2).")]),
    rule("647(4)(a)", "power", "judge", "The judge may discharge the jury and direct a trial with a new jury in the same session or sittings.", "direct that the accused be tried with a new jury during the same session or sittings of the court", conditions=["A failure to comply with section 647 or 648 is discovered before the jury returns its verdict.", "The judge considers the failure might lead to a miscarriage of justice."]),
    rule("647(4)(b)", "power", "judge", "The judge may discharge the jury and postpone the trial on terms justice may require.", "postpone the trial on such terms as justice may require", conditions=["A failure to comply with section 647 or 648 is discovered before the jury returns its verdict.", "The judge considers the failure might lead to a miscarriage of justice."]),
    rule("647(5)", "duty", "judge", "Direct the sheriff to provide sworn jurors suitable and sufficient refreshment, food and lodging while they are together until they give their verdict.", "The judge shall direct the sheriff", conditions=["The jurors are sworn and together and have not given their verdict."]),
    rule("648(1)", "prohibition", "publisher, broadcaster or transmitter", "After the judge permits jurors to separate under subsection 647(1), information on a part of the trial in the jury’s absence cannot be published, broadcast or otherwise transmitted before the jury retires to consider its verdict. The statutory text does not describe pre-empanelment proceedings. La Presse, 2023 SCC 22, interprets it to reach matters dealt with under subsection 645(5) before empanelment. This case-law scope is recorded as external meaning. The effect of dismissal without deliberations is reserved.", "no information regarding any portion of the trial at which the jury is not present shall be published", conditions=["The information concerns a trial portion in the jury’s absence and the jury has not retired to consider its verdict. The effect of dismissal without deliberations is reserved.", "Permission to separate has been given under subsection 647(1)."]),
    rule("648(2)", "penalty", "person", "Failure to comply with subsection 648(1) is an offence punishable on summary conviction. The subsection does not specify a mental element. La Presse, 2023 SCC 22, para. 66, identifies a true-crime presumption of intentional or reckless action with knowledge of the facts constituting the offence. This external meaning is marked as unencoded.", "is guilty of an offence punishable on summary conviction", conditions=["The person fails to comply with subsection 648(1)."], definitions=PERSON),
    rule("649(1)", "penalty", "juror or person providing support to a juror with a physical disability", "Disclosure of information relating to jury proceedings while the jury was absent from the courtroom, if not subsequently disclosed in open court, is an offence punishable on summary conviction for a juror or a person providing technical, personal, interpretative or other support to a juror with a physical disability. The French expression refers to deliberations. Application beyond the shared scope is reserved, and subsection 649(2) provides exceptions.", "is guilty of an offence punishable on summary conviction", conditions=["The discloser is a juror or a person providing the specified support to a juror with a physical disability.", "The disclosed information concerns jury proceedings while the jury was absent from the courtroom and was not subsequently disclosed in open court. The French text refers to jury deliberations.", "No subsection 649(2) exception applies."], definitions=PERSON),
    rule("649(2)(a)", "exemption", "juror or support provider", "Subsection 649(1) does not apply to disclosure for investigation of an alleged subsection 139(2) offence in relation to a juror.", "an investigation of an alleged offence under subsection 139(2) in relation to a juror", conditions=["The disclosure is for that investigation."], overrides=[edge("exception", "649(1)", DISCLOSURE_EXCEPTION)]),
    rule("649(2)(b)", "exemption", "juror or support provider", "Subsection 649(1) does not apply to disclosure for giving evidence in criminal proceedings concerning such a subsection 139(2) offence.", "giving evidence in criminal proceedings in relation to such an offence", conditions=["The disclosure is for giving evidence in those criminal proceedings."], overrides=[edge("exception", "649(1)", DISCLOSURE_EXCEPTION)]),
    rule("649(2)(c)", "exemption", "juror or support provider", "Subsection 649(1) does not apply to disclosure for medical or psychiatric treatment, therapy or counselling a person within subsection 649(1) receives from a health care professional after completion of trial for health issues arising out of or related to the person’s jury service or provision of juror support at trial.", "after the completion of the trial", conditions=["The qualifying care is received after completion of the trial.", "The disclosure is for the purposes of the specified treatment, therapy or counselling from a health care professional for the specified service-related health issues.", "The provider is entitled under provincial law to provide the service as required by subsection 649(3)."], definitions=PERSON, overrides=[edge("exception", "649(1)", DISCLOSURE_EXCEPTION)]),
    rule("649(3)", "applicationGate", "health care professional", "The health care professional must be entitled under provincial law to provide the particular medical or psychiatric treatment, therapy or counselling for the paragraph 649(2)(c) exception.", "must be entitled to do so under the laws of a province", conditions=["Paragraph 649(2)(c) is invoked."], overrides=[edge("exception", "649(2)(c)", "For the purpose of paragraph (2)‍(c)", "The provincial entitlement requirement limits the health-care exception.")]),
]

COMBINATIONS = [
    ("CC-647-3", "647(2)", "exception"),
    ("CC-645-4-DEEM", "decision given at trial", "deeming"),
]
GOLDEN = {
    "CC-645-3.1": "duty",
    "CC-646": "duty",
    "CC-647-4-a": "power",
    "CC-647-4-b": "power",
    "CC-648-1": "prohibition",
    "CC-649-1": "penalty",
    "CC-649-3": "applicationGate",
}


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_id(value):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", value)


def lean_strings(values):
    return "[" + ", ".join(map(lean_str, values)) + "]"


def text_of(element):
    return " ".join("".join(element.itertext()).split())


def provision_node(source, provision):
    section = provision.partition("(")[0]
    node = source[section]
    for subdivision in re.findall(r"\(([a-zA-Z0-9.]+)\)", provision[len(section):]):
        child = find_labelled(node, subdivision)
        if child is None:
            raise ValueError(f"Missing official designation {provision}")
        node = child
    return node


def load_body(path):
    statute = ElementTree.parse(path).getroot()
    rows = {label: [section for section in statute.findall("Body/Section") if section.findtext("Label") == label]
            for label in SCOPE}
    if any(len(nodes) != 1 for nodes in rows.values()):
        raise ValueError(f"Expected exactly one Body entry per scoped label in {path}")
    if any(section.findtext("Label") in SCOPE for section in statute.findall("Schedule//Section")):
        raise ValueError(f"Unexpected prospective parallel entry in {path}")
    body = {label: nodes[0] for label, nodes in rows.items()}
    if {label for label, node in body.items() if node.find("Text/Repealed") is not None}:
        raise ValueError(f"Unexpected repeal inventory in {path}")
    if provision_node(body, "648(3)").find("Text/Repealed") is None:
        raise ValueError(f"Missing repeal marker in {path}")
    for provision, date in (("645(3.1)", "2026-07-18"), ("646", "2004-06-01"),
                            ("648(1)", "2006-01-02"), ("649(1)", "2023-01-16")):
        if provision_node(body, provision).get(LIMS + "inforce-start-date") != date:
            raise ValueError(f"Unexpected commencement for {provision} in {path}")
    return body


def check():
    sources = [load_body(SOURCE / source) for source in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete operative scope")
    if len({lean_id(item["id"]) for item in DATA}) != len(DATA):
        raise ValueError("Duplicate rule identifier")
    provisions = {item["provision"] for item in DATA}
    available = {item["id"] for item in DATA if item["kind"] == "definition"}
    for export, links in EXTERNAL.items():
        records = json.loads((ROOT / "results" / export).read_text(encoding="utf-8"))
        if export == "f6-rules.json":
            records = records["C-46"]
        if not links.keys() <= {item["id"] for item in records if item["kind"] == "definition"}:
            raise ValueError(f"Missing linked definition in {export}")
        available.update(links)
    for item in DATA:
        english, french = [provision_node(source, item["provision"]) for source in sources]
        if not text_of(french):
            raise ValueError(f"Missing French text for {item['id']}")
        operative = text_of(english)
        if item["quote"] not in operative:
            raise ValueError(f"Quote missing from its active English provision: {item['id']}")
        for override in item["overrides"]:
            parent_text = ""
            if item["provision"].startswith("649(2)("):
                parent_text = text_of(provision_node(sources[0], "649(2)").find("Text"))
            if override["words"] not in operative and override["words"] not in parent_text:
                raise ValueError(f"Override words missing from active English provision: {item['id']}")
            override["targetEncoded"] = override["target"] in provisions
        if set(item["defLinks"]) - available:
            raise ValueError(f"Unresolved definition link for {item['id']}")


def render():
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code Part XX ss. 645–649. Claim #1734, statement hash stmt-a0d93bbf.",
        "import CaLaw.Rules",
        *(f"import CaLaw.Rules.{provider}" for provider in PROVIDERS),
        "",
        "set_option maxRecDepth 16384",
        "",
        f"namespace CaLaw.Rules.{MODULE}",
        "open CaLaw.Rules",
        "",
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
        amounts = ", ".join(
            f"({lean_str(label)}, ⟨{numerator}, {denominator}⟩)"
            for label, numerator, denominator in item["amounts"]
        )
        lines.extend([
            f"    amounts := [{amounts}],",
            f"    overrides := [{', '.join(edges)}],",
            f"    quote := {lean_str(item['quote'])},",
            f"    defLinks := {lean_strings(item['defLinks'])} }}",
            "",
        ])
    local_names = [lean_id(item["id"]) for item in DATA if item["kind"] == "definition"]
    imported_names = [name for refs in EXTERNAL.values() for name in refs.values()]
    names = ", ".join([*(f"{name}.id" for name in local_names), *imported_names])
    lines.extend([
        f"def sectionLabels : List String := {lean_strings(SCOPE)}",
        f"def definitionIds : List String := [{names}]",
        f"def rules : List Rule := [{', '.join(lean_id(item['id']) for item in DATA)}]",
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ])

    for index, (rid, target, kind) in enumerate(COMBINATIONS, 1):
        lines.append(f"theorem combo_{index} : edgeExists rules {lean_str(rid)} {lean_str(target)} .{kind} = true := by decide")
    for rid, kind in GOLDEN.items():
        name = lean_id(rid)
        lines.append(f"theorem golden_{name} : {name}.kind = .{kind} := by decide")



    lines.extend(["", f"end CaLaw.Rules.{MODULE}", ""])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    check()
    render()
    EXPORT.write_text(json.dumps(DATA, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [override for item in DATA for override in item["overrides"]]
    kinds = dict(sorted(Counter(item["kind"] for item in DATA).items()))
    print(f"C-46 {BLOCK}: {len(DATA)} rules {kinds}; {len(edges)} edges with "
          f"{sum(override['targetEncoded'] for override in edges)} internal; "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combination and {len(GOLDEN)} Lean golden checks")
    print("all bilingual designation, commencement, repeal, quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
