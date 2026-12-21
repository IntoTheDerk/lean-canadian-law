#!/usr/bin/env python3
"""Generate the paired-source hearing procedure block for claim #1755."""
import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled

ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-hearing-procedure"
MODULE = "CcMentalDisorderHearingProcedure"
SCOPE = ("672.5",)
VERSION_START = {"672.5": "2015-07-23"}
SOURCE = ROOT / "src-data/laws-lois-xml"
LEAN = ROOT / "CaLaw/Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
LIMS = "{http://justice.gc.ca/lims}"
SUBSECTIONS = tuple(f"({name})" for name in (
    "1", "2", "3", "4", "5", "5.1", "5.2", "6", "7", "8", "8.1", "8.2", "9", "10", "11", "12",
    "13", "13.01", "13.02", "13.03", "13.04", "13.1", "13.2", "13.3",
    "14", "15", "15.1", "15.2", "15.3"))
REMOTE = {"(13)", "(13.01)", "(13.02)", "(13.03)", "(13.04)"}
PART = "CC-672.1-"
ACCUSED, ASSESSMENT, CHAIR, COURT, DISPOSITION, HIGH_RISK, PARTY, PRESCRIBED, BOARD, NCR, AG_REFERENCE = (
    PART + name for name in ("ACCUSED", "ASSESSMENT", "CHAIRPERSON", "COURT", "DISPOSITION",
                                    "HIGH-RISK", "PARTY", "PRESCRIBED", "REVIEW-BOARD", "NCR-VERDICT", "AG-REFERENCE"))
AG, VICTIM, PROSECUTOR, UNFIT = ("CC-2-AG", "CC-2-VICTIM", "CC-2-PROSECUTOR", "CC-2-UNFIT-TO-STAND-TRIAL")
COUNSEL = "CC-2-COUNSEL"
EXTERNAL = {
    "cc-mental-disorder-definitions": {
        term: "CcMentalDisorderDefinitions.rule_CC_672_1_" + term.removeprefix(PART).replace("-", "_")
        for term in (ACCUSED, ASSESSMENT, CHAIR, COURT, DISPOSITION, HIGH_RISK, PARTY, PRESCRIBED, BOARD, NCR, AG_REFERENCE)
    },
    "cc-foundations-general": {AG: "FoundationsGeneral.rule_CC_2_AG", VICTIM: "FoundationsGeneral.rule_CC_2_VICTIM"},
    "cc-appeals-supreme-court": {
        PROSECUTOR: "CcAppealsSupremeCourt.rule_CC_2_PROSECUTOR",
        UNFIT: "CcAppealsSupremeCourt.rule_CC_2_UNFIT_TO_STAND_TRIAL",
    },
    "cc-jury-qualifications-empanelling": {
        COUNSEL: "CcJuryQualificationsEmpanelling.rule_CC_2_COUNSEL",
    },
}
PROVIDERS = ("CcMentalDisorderDefinitions", "FoundationsGeneral", "CcAppealsSupremeCourt",
             "CcJuryQualificationsEmpanelling")
FORUM = "the court or Review Board"
PRESIDING = "the court or chairperson of the Review Board"
DATA = []


def rule(designation, kind, actor, statement, *conditions, suffix="", definitions=(), overrides=()):
    provision = SCOPE[0] + designation
    DATA.append({
        "id": "CC-" + provision.replace("(", "-").replace(")", "") + suffix,
        "provision": provision, "section": SCOPE[0], "kind": kind, "actor": actor,
        "statement": statement, "quote": "", "conditions": list(conditions),
        "overrides": list(overrides), "defLinks": list(definitions), "amounts": [], "formula": None,
    })


def edge(kind, target, words, note):
    return {"kind": kind, "target": target, "words": words, "note": note}


rule("(1)", "applicationGate", FORUM,
     "Apply this section to any hearing held by the court or Review Board to make or review a disposition in respect of an accused, including hearings under either subsection 672.84(1) or (3).",
     "The court or Review Board holds a hearing to make or review a disposition in respect of an accused.",
     definitions=(COURT, BOARD, DISPOSITION, ACCUSED))
rule("(2)", "permission", FORUM,
     "The hearing may be conducted as informally as appropriate in the circumstances. French describes informality as far as possible in the circumstances. Reserve outcomes turning on the wording difference.",
     "The English text permits the degree of informality appropriate in the circumstances. The French text permits a hearing as informal as possible having regard to the circumstances. Reserve outcomes turning on this difference.", definitions=(COURT, BOARD))
rule("(3)", "duty", FORUM,
     "On application, designate as parties the Attorney General of the province where the disposition is to be made and, for an accused transferred from another province, that sending province's Attorney General. French specifies the province of the hearing and states that the Attorneys General apply. Preserve both formulations and the section 672.1 substitution.",
     "An application is made; the French specifies application by the relevant Attorneys General.",
     "The recipient is the disposition province's Attorney General in English, the hearing province's in French, or the sending province's Attorney General after an interprovincial transfer. Reserve any difference in place or applicant.",
     definitions=(COURT, BOARD, PARTY, AG, AG_REFERENCE, DISPOSITION, ACCUSED))
rule("(4)", "permission", FORUM,
     "The forum may designate a person with a substantial interest in protecting the accused's interests as a party if it considers that just. French describes a substantial interest in the proceedings in order to protect the accused and uses necessity in the interests of justice. Reserve their differing reach.",
     "The person has the substantial interest and the forum finds the applicable justice threshold is met.",
     definitions=(COURT, BOARD, PARTY, ACCUSED))
rule("(5)", "duty", "the person giving hearing notice",
     "Give hearing notice to the parties, the Attorney General of the province where the disposition is to be made, and in an interprovincial transfer the sending province's Attorney General, using the prescribed or forum-rule time and manner. French names the hearing province. Preserve the section 672.1 substitution and reserve differing province outcomes.",
     "A hearing within the scope of subsection (1) is to take place.",
     "Notice uses the prescribed time and manner or the time and manner fixed in the court or Review Board rules.",
     definitions=(PARTY, AG, AG_REFERENCE, COURT, BOARD, PRESCRIBED, DISPOSITION, ACCUSED))
rule("(5.1)", "duty", "the person giving victim notice",
     "Give the requesting victim notice of the hearing and the relevant provisions of the Act in the time and manner set by the forum's rules. French refers to provisions relevant to victims. Reserve any divergence over which provisions are relevant.",
     "The victim requests notice.", definitions=(VICTIM, COURT, BOARD))
rule("(5.2)", "duty", "the person giving victim notice",
     "Give the requesting victim notice of the accused's absolute or conditional discharge and intended residence, using the time and manner set by the forum's rules.",
     "The accused is discharged under paragraph 672.54(a) or (b).", "The victim requests notice.",
     definitions=(ACCUSED, VICTIM, COURT, BOARD))
rule("(6)", "permission", FORUM,
     "The forum may exclude the public or any members of it from all or part of the hearing. French specifies a hearing in camera in whole or in part and refers to the interests of the accused. Reserve outcomes turning on individual exclusion or the best-interests wording.",
     "The court or Review Board considers exclusion in the accused's best interests in English or in the accused's interests in French, and not contrary to the public interest.", definitions=(COURT, BOARD, ACCUSED))
rule("(7)", "permission", "the accused and each other party",
     "The accused and every other party have the right to counsel at the hearing.", definitions=(ACCUSED, PARTY, COUNSEL))
rule("(8)(a)", "duty", FORUM,
     "Assign counsel to act for an unrepresented accused found unfit, before or at the hearing.",
     "The accused is unrepresented and has been found unfit to stand trial.", definitions=(COURT, BOARD, ACCUSED, UNFIT, COUNSEL))
rule("(8)(b)", "duty", FORUM,
     "Assign counsel to act for an unrepresented accused before or at the hearing where the interests of justice require assignment.",
     "The accused is unrepresented and the interests of justice require assignment.", definitions=(COURT, BOARD, ACCUSED, COUNSEL))
rule("(8.1)", "duty", "the Attorney General",
     "Pay assigned counsel's fees and disbursements to the extent the accused is unable to pay them.",
     "Counsel was assigned under subsection (8).", "Provincial legal aid was not granted to the accused.", "The accused is unable to pay the fees and disbursements, to the extent of the payment required from the Attorney General.",
     definitions=(AG, ACCUSED, COUNSEL))
rule("(8.2)", "permission", "counsel or the Attorney General",
     "Either can apply to the court registrar when they disagree on fees or disbursements. French states the case is within subsection (8.1); reserve cases that turn on the absence of an express English cross-reference.",
     "Counsel and the Attorney General cannot agree on fees or disbursements.", definitions=(AG, COURT, COUNSEL))
rule("(8.2)", "power", "the court registrar",
     "The registrar may tax the disputed fees or disbursements on application. French expressly confines the taxation to a case governed by subsection (8.1). Reserve questions that depend on that qualification.",
     "Counsel and the Attorney General disagree and one of them applies.", suffix="-TAX", definitions=(AG, COURT, COUNSEL))
rule("(9)", "permission", "the accused",
     "The accused has a right to be present throughout the hearing subject to subsection (10).",
     overrides=(edge("subjectTo", "672.5(10)", "Subject to subsection (10)", "The permitted absence or removal powers qualify full presence."),),
     definitions=(ACCUSED,))
rule("(10)", "power", PRESIDING,
     "The court or Review Board chairperson may permit absence or cause removal on the grounds and terms set out in the following paragraphs.", definitions=(COURT, CHAIR, BOARD, ACCUSED))
rule("(10)(a)", "permission", PRESIDING,
     "The court or Review Board chairperson may permit absence for all or part of the hearing on conditions considered appropriate.",
     definitions=(COURT, CHAIR, BOARD, ACCUSED))
rule("(10)(b)(i)", "power", PRESIDING,
     "The court or chairperson may cause removal and bar re-entry for all or part of the hearing for interruption making continuation in the accused's presence infeasible. French says continuation would be difficult to achieve, and states exclusion without expressly describing re-entry. Reserve questions turning on those differences.",
     "The accused interrupts the hearing and the applicable feasibility threshold is met.",
     definitions=(COURT, CHAIR, BOARD, ACCUSED))
rule("(10)(b)(ii)", "power", PRESIDING,
     "The court or chairperson may cause removal and bar re-entry for all or part of the hearing if satisfied that leaving the accused present would likely endanger another person's life or safety or seriously impair the accused's treatment or recovery. French describes possible danger to a third party or an adverse effect on treatment or recovery. Reserve the differing thresholds.",
     "The court or chairperson reaches the applicable safety or treatment finding.",
     definitions=(COURT, CHAIR, BOARD, ACCUSED))
rule("(10)(b)(iii)", "power", PRESIDING,
     "The court or chairperson may cause removal and bar re-entry for all or part of the hearing to hear evidence, submissions or cross-examination on whether the safety or treatment grounds in subparagraph (ii) exist. Record exclusion and re-entry with the English and French wording distinction.",
     "The absence is for hearing evidence, oral or written submissions, or witness cross-examination concerning the grounds in subparagraph (ii).",
     definitions=(COURT, CHAIR, BOARD, ACCUSED))
rule("(11)", "permission", "any party",
     "A party may adduce evidence, make oral or written submissions, call witnesses and cross-examine any witness called by another party.", definitions=(PARTY,))
rule("(11)", "permission", "any party",
     "On application, a party may cross-examine the person who made an assessment report submitted in writing to the court or Review Board. French explicitly describes an application for permission. Reserve application-only versus authorization outcomes.",
     "The party applies and the relevant assessment report was submitted in writing to the court or Review Board.",
     suffix="-REPORT", definitions=(PARTY, ASSESSMENT, COURT, BOARD))
rule("(12)", "prohibition", "a party",
     "A party may not compel witnesses to attend.", definitions=(PARTY,))
rule("(12)", "permission", "a party",
     "A party may request that the court or Review Board chairperson compel a witness to attend.", suffix="-REQUEST",
     definitions=(PARTY, COURT, CHAIR, BOARD))
rule("(13)", "permission", PRESIDING,
     "With the accused's agreement, the court or Review Board chairperson may permit the accused to appear by videoconference for any part of the hearing.",
     "The accused agrees to the videoconference appearance.", definitions=(COURT, CHAIR, BOARD, ACCUSED))
rule("(13.01)", "power", FORUM,
     "Despite subsection (13), the court or Review Board may order the accused to appear by audio or videoconference if it finds compelling circumstances. French describes exceptional circumstances requiring the order. Reserve outcomes that turn on that wording.",
     "English requires a determination that compelling circumstances exist. French requires satisfaction that exceptional circumstances require the order. Outcomes turning on the wording difference remain reserved.",
     overrides=(edge("notwithstanding", "672.5(13)", "Despite subsection (13)", "Authorizes a distinct remote order on a compelling-circumstances finding."),),
     definitions=(COURT, BOARD, ACCUSED))
rule("(13.02)", "applicationGate", FORUM,
     "Audio-only appearance is allowed only if video is not readily available and the hearing can be conducted effectively despite the forum not seeing the accused. French addresses ordering the appearance. Reserve any permissive-versus-compulsory scope difference.",
     "The forum is satisfied that videoconferencing is not readily available.",
     "The forum is satisfied that audio allows effective proceedings even though it cannot see the accused.",
     definitions=(COURT, BOARD, ACCUSED))
rule("(13.03)", "duty", FORUM,
     "When deciding whether to order remote appearance under subsection (13.01), consider the accused's right to disposition review; location and personal circumstances including potentially adverse mental effects; the suitability of the available technology and of the parties' participation locations; private communication with counsel if represented or access to legal advice during the hearing; subject matter and expected complexity; and any other factor the forum considers relevant.",
     "The court or Review Board is deciding whether to make a subsection (13.01) order.", definitions=(COURT, BOARD, ACCUSED, DISPOSITION, COUNSEL, PARTY))
rule("(13.04)", "duty", FORUM,
     "Give written reasons when deciding to make the subsection (13.01) order.",
     "The court or Review Board decides to make the order.", definitions=(COURT, BOARD))
rule("(13.1)", "permission", "the Review Board",
     "The Review Board may adjourn for up to 30 days to ensure relevant information is available to make or review a disposition or for another sufficient reason. French describes information necessary to render a disposition; reserve questions that depend on the wording.",
     "The adjournment is needed to obtain relevant information for making or reviewing a disposition, or there is another sufficient reason.",
     definitions=(BOARD, DISPOSITION))
rule("(13.2)", "duty", FORUM,
     "On receiving an assessment report, determine whether there has been a change in the accused's mental condition since the previous disposition was made or reviewed that may support a discharge under paragraph 672.54(a) or (b).",
     "The court or Review Board receives an assessment report.", definitions=(COURT, BOARD, ASSESSMENT, ACCUSED, DISPOSITION))
rule("(13.2)", "duty", FORUM,
     "If the assessment determination finds such a change, notify every victim of entitlement to file a statement under subsection (14).",
     "A change since the prior disposition or review may provide grounds for absolute or conditional discharge.",
     suffix="-NOTICE", definitions=(COURT, BOARD, ACCUSED, DISPOSITION, VICTIM))
rule("(13.3)", "duty", "the Review Board",
     "When referring a high-risk accused finding to the court under subsection 672.84(1), notify every victim of the right to file a statement with the court under subsection (14).",
     "The Review Board refers the high-risk accused finding to the court for review under subsection 672.84(1).",
     definitions=(BOARD, COURT, ACCUSED, HIGH_RISK, VICTIM))
rule("(14)", "permission", "a victim",
     "A victim may prepare and file with the court or Review Board a written statement of physical or emotional harm, property damage or economic loss caused by the offence and its impact on that victim.",
     definitions=(VICTIM, COURT, BOARD))
rule("(14)", "duty", "a victim preparing a statement",
     "Use Part XXVIII Form 48.2 or a form approved by the lieutenant governor in council of the province where the court or Review Board is exercising jurisdiction.",
     "A statement is prepared under subsection (14).", suffix="-FORM", definitions=(VICTIM, COURT, BOARD))
rule("(15)", "duty", FORUM,
     "Ensure a copy of a filed subsection (14) statement reaches the accused or their counsel, and the prosecutor, as soon as practicable after an NCR verdict for that offence.",
     "A subsection (14) victim statement has been filed and a verdict of not criminally responsible on account of mental disorder is rendered for the offence.",
     definitions=(COURT, BOARD, ACCUSED, NCR, PROSECUTOR, COUNSEL))
rule("(15.1)", "duty", FORUM,
     "At the victim's request, allow reading of the prepared and filed statement or presentation in another manner the forum deems appropriate, unless the court or Review Board is of the opinion that reading or presentation would interfere with the proper administration of justice.",
     "The victim requests presentation of a statement prepared and filed under subsection (14).",
     overrides=(edge("exception", "duty to permit presentation", "unless the court or Review Board is of the opinion that the reading or presentation of the statement would interfere with the proper administration of justice", "The duty does not apply if the forum makes the stated interference finding."),),
     definitions=(COURT, BOARD, VICTIM))
rule("(15.2)", "duty", FORUM,
     "Ask the prosecutor, a victim or their representative whether the victim was told of the opportunity to prepare a subsection (14) statement. Ask as soon as practicable after the NCR verdict and before a disposition under section 672.45, 672.47 or 672.64.",
     "The accused is found not criminally responsible on account of mental disorder for the offence.",
     "The court or Review Board has not yet made a disposition under section 672.45, 672.47 or 672.64.", definitions=(COURT, BOARD, VICTIM, PROSECUTOR, NCR, ACCUSED, DISPOSITION))
rule("(15.3)", "permission", FORUM,
     "The forum may adjourn a hearing under section 672.45, 672.47 or 672.64 to permit the victim to prepare a subsection (14) statement.",
     "The prosecutor or a victim applies, or the forum acts on its own motion.",
     "The forum is satisfied an adjournment will not interfere with the proper administration of justice.",
     definitions=(COURT, BOARD, VICTIM, PROSECUTOR))

GOLDEN = {
    "CC-672.5-3": "duty", "CC-672.5-8-a": "duty", "CC-672.5-10-b-i": "power",
    "CC-672.5-13.01": "power", "CC-672.5-13.02": "applicationGate",
    "CC-672.5-13.1": "permission", "CC-672.5-13.2-NOTICE": "duty",
    "CC-672.5-15.1": "duty", "CC-672.5-15.2": "duty",
}
COMBINATIONS = (
    ("CC-672.5-9", "672.5(10)", "subjectTo"),
    ("CC-672.5-13.01", "672.5(13)", "notwithstanding"),
    ("CC-672.5-15.1", "duty to permit presentation", "exception"),
)
def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_id(value):
    return "rule_" + re.sub(r"[^a-zA-Z0-9_]", "_", value)


def lean_strings(values):
    return "[" + ", ".join(map(lean_str, values)) + "]"


def text_of(element):
    return " ".join("".join(element.itertext()).split())


def load_body(path):
    root = ElementTree.parse(path).getroot()
    all_sections = root.findall("Body/Section")
    rows = {label: [section for section in all_sections if section.findtext("Label") == label] for label in SCOPE}
    if any(len(matches) != 1 for matches in rows.values()):
        raise ValueError(f"Expected exactly one Body provision per scoped section in {path}")
    body = {label: matches[0] for label, matches in rows.items()}
    for label, section in body.items():
        if section.get("{http://justice.gc.ca/lims}inforce-start-date") != VERSION_START[label]:
            raise ValueError(f"Unexpected in-force start for Body section {label}")
    if any(section.findtext("Label") in SCOPE for section in root.findall(".//Schedule[@id='NifProvs']//Section")):
        raise ValueError(f"Unexpected prospective parallel provision in {path}")
    section = body["672.5"]
    expected = set(SUBSECTIONS) | {"(16)"}
    if {item.findtext("Label") for item in section.findall("Subsection")} != expected:
        raise ValueError(f"Unexpected subsection inventory in {path}")
    for subsection in section.findall("Subsection"):
        if subsection.findtext("Label") in REMOTE and subsection.get(LIMS + "inforce-start-date") != "2026-07-15":
            raise ValueError(f"Incorrect remote-appearance commencement in {path}")
    repeal = section.findall("Subsection")[-1]
    if repeal.get(LIMS + "inforce-start-date") != "2015-07-23":
        raise ValueError(f"Unexpected s. 672.5(16) repeal date in {path}")
    return body


def check():
    sources = [load_body(SOURCE / path) for path in ("eng/acts/C-46.xml", "fra/lois/C-46.xml")]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete hearing-procedure scope")
    if len({lean_id(item["id"]) for item in DATA}) != len(DATA):
        raise ValueError("Duplicate rule identifier")
    provisions = {item["provision"] for item in DATA}
    local_ids = {item["id"] for item in DATA if item["kind"] == "definition"}
    external = set()
    for block, links in EXTERNAL.items():
        records = json.loads((ROOT / "results" / f"{block}-rules.json").read_text(encoding="utf-8"))
        if not links.keys() <= {item["id"] for item in records if item["kind"] == "definition"}:
            raise ValueError(f"Missing linked definition in {block}")
        external.update(links)
    for item in DATA:
        label = item["section"]
        designations = re.findall(r"\(([a-z0-9.]+)\)", item["provision"][len(label):])
        elements = []
        for edition, source in enumerate(sources):
            node = source[label]
            for designation in designations:
                selected = find_labelled(node, designation)
                if selected is None and edition == 1 and item["provision"] in {"672.5(8)(a)", "672.5(8)(b)"} and designation in {"a", "b"}:
                    # French puts both assignments in the subsection chapeau.
                    break
                node = selected
                if node is None:
                    raise ValueError(f"Missing bilingual designation {item['provision']}")
            elements.append(node)
        operative = text_of(elements[0])
        anchor = elements[0].find("Text")
        if item["quote"] == "":
            item["quote"] = " ".join(text_of(anchor).split()[:14]) if anchor is not None else ""
        if not item["quote"]:
            raise ValueError(f"Missing English anchor for {item['id']}")
        if item["quote"] not in operative:
            raise ValueError(f"Quote missing from its active English provision: {item['id']}")
        for named in item["overrides"]:
            if named["words"] not in operative:
                raise ValueError(f"Override words missing from active English provision: {item['id']}")
            named["targetEncoded"] = named["target"] in provisions
        if set(item["defLinks"]) - (local_ids | external):
            raise ValueError(f"Unresolved definition link for {item['id']}")
    return local_ids


def render(local_ids):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code s. 672.5. Claim #1755, statement hash stmt-a312f53e.",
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
        lines.extend([
            f"    overrides := [{', '.join(edges)}],",
            f"    quote := {lean_str(item['quote'])},",
            f"    defLinks := {lean_strings(item['defLinks'])} }}",
            "",
        ])
    names = ", ".join(f"{name}.id" for references in EXTERNAL.values() for name in references.values())
    lines.extend([
        f"def sectionLabels : List String := {lean_strings(SCOPE)}",
        f"def definitionIds : List String := {lean_strings(sorted(local_ids))} ++ [{names}]",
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
    render(check())
    EXPORT.write_text(json.dumps(DATA, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [edge for item in DATA for edge in item["overrides"]]
    kinds = dict(sorted(Counter(item["kind"] for item in DATA).items()))
    print(f"C-46 {BLOCK}: {len(DATA)} rules {kinds}; {len(edges)} edges with "
          f"{sum(edge['targetEncoded'] for edge in edges)} internal; "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          f"{len(COMBINATIONS)} combination theorems, {len(GOLDEN)} Lean golden checks")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
