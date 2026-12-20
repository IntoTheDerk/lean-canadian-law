#!/usr/bin/env python3
# Drafter: OpenAI GPT-6
"""Encode Criminal Code s. 732.1.

Steward-approved child claim #1292, statement hash stmt-96d45491.
Source links and pre-draft expectations are in the verification packet.
"""

import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml")
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "ProbationConditions.lean")
CHAPTER = "C-46"
BLOCK = "cc-sentencing-dispositions-probation-conditions"
JSON_OUT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")
NAMESPACE = "CaLaw.Rules.ProbationConditions"
KINDS = {"duty", "power", "permission", "prohibition", "definition", "applicationGate", "saving"}
OKINDS = {"subjectTo", "exception", "deeming", "forGreaterCertainty"}
EXTERNAL_DEFINITIONS = {
    "cc-foundations-general": {"CC-2-AG", "CC-2-VICTIM"},
    "cc-parties-defences": {"CC-2-ORG", "CC-2-REP", "CC-2-SO", "CC-2-WPN"},
    "cc-assaults": {"CC-2-PO"},
    "cc-sentencing-procedure-commencement": {"CC-716-COURT"},
}


def norm_text(s):
    return re.sub(
        r"\s+", " ",
        html.unescape(s)
        .replace("\u2019", "'").replace("\u2018", "'")
        .replace("\u201c", '"').replace("\u201d", '"')
        .replace("\u00a0", " "),
    ).strip()


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    return norm_text(s)


def section_texts(xml_path):
    text = open(xml_path, encoding="utf-8", errors="replace").read()
    body = text.split("<Body", 1)[1].split("</Body>", 1)[0]
    out = {}
    for m in re.finditer(r"<Section\b[^>]*>(.*?)</Section>", body, re.S):
        inner = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", inner)
        if not lm:
            continue
        label = lm.group(1).strip()
        if label not in out:
            out[label] = strip_tags(inner)
    return out


def load_section_labels(xml_path):
    if os.path.exists(CACHE):
        cache = json.load(open(CACHE, encoding="utf-8"))
        for a in cache.get("en-acts", []):
            if a.get("chapter") == CHAPTER:
                return [s["label"] for s in a["sections"] if s.get("ctx") == "body"]
    return list(section_texts(xml_path).keys())


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def lean_name(rid):
    return "r_" + re.sub(r"[^A-Za-z0-9_]", "_", rid)


def R(rid, prov, sec, kind, actor, stmt, quote, conds=None, overrides=None, amounts=None, def_links=None):
    return {
        "id": rid,
        "provision": prov,
        "section": sec,
        "kind": kind,
        "actor": actor,
        "statement": stmt,
        "conditions": conds or [],
        "overrides": overrides or [],
        "quote": quote,
        "formula": None,
        "amounts": amounts or [],
        "defLinks": def_links or [],
    }


def O(kind, target, words, note=""):
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }



COURT = "the court making the probation order"
PROVINCIAL_AUTHORITY = "the Attorney General of the province or the minister of justice of the territory"
COURT_LINK = "CC-716-COURT"
ORG_LINK = "CC-2-ORG"
AG_LINK = "CC-2-AG"
OPTIONAL_LINK = "CC-732.1-1-OPTIONAL"


def probation(suffix, path, kind, actor, statement, quote, *, conds=None,
              overrides=None, amounts=None, def_links=None):
    return R(f"CC-732.1-{suffix}", f"732.1{path}", "732.1", kind, actor,
             statement, quote, conds, overrides, amounts, def_links)


def individual_option(suffix, path, requirement, quote, *, conditions=(),
                      overrides=None, amounts=None, links=()):
    return probation(
        suffix, "(3)" + path, "power", COURT,
        "The court may require the offender to " + requirement,
        quote, conds=["The court is prescribing additional conditions of a probation order.", *conditions],
        overrides=overrides, amounts=amounts, def_links=[COURT_LINK, *links],
    )


DATA = [
    probation("1-CHANGE", "(1)", "definition", "the Act",
              "For ss. 732.1 and 732.2, a change to optional probation conditions includes deletions and additions.",
              "in relation to optional conditions, includes deletions and additions",
              def_links=[OPTIONAL_LINK]),
    probation("1-OPTIONAL", "(1)", "definition", "the Act",
              "For ss. 732.1 and 732.2, optional conditions are the conditions referred to in subsection (3) or (3.1).",
              "means the conditions referred to in subsection (3) or (3.1)"),
    probation("2", "(2)", "duty", COURT,
              "The court must prescribe every live compulsory condition in subsection (2) when making a probation order.",
              "The court shall prescribe, as conditions of a probation order, that the offender do all of the following",
              conds=["The court makes a probation order."], def_links=[COURT_LINK]),
    probation("2-A", "(2)(a)", "duty", COURT,
              "The court must prescribe that the offender keep the peace and be of good behaviour.",
              "keep the peace and be of good behaviour",
              conds=["The court makes a probation order."], def_links=[COURT_LINK]),
    probation("2-B", "(2)(b)", "duty", COURT,
              "The court must prescribe that the offender appear before it whenever it requires an appearance.",
              "appear before the court when required to do so by the court",
              conds=["The court makes a probation order."], def_links=[COURT_LINK]),
    probation("2-C", "(2)(c)", "duty", COURT,
              "The court must prescribe that the offender notify the court or probation officer in advance of name or address changes and promptly notify either of employment or occupation changes. The French text does not expressly say in advance for name or address changes. Cases turning on that timing difference remain unsettled here.",
              "notify the court or the probation officer in advance of any change of name or address",
              conds=["The court makes a probation order.",
                     "The English text calls for advance notice for name or address; both texts call for prompt notice of employment or occupation changes."],
              def_links=[COURT_LINK]),
    probation("3", "(3)", "power", COURT,
              "The court may prescribe one or more conditions within subsection (3) as additional conditions of a probation order.",
              "The court may prescribe, as additional conditions of a probation order, that the offender do one or more of the following",
              conds=["The court makes a probation order."], def_links=[COURT_LINK]),
    individual_option("3-A", "(a)", "report to a probation officer in accordance with both reporting rules in subparagraphs (i) and (ii).",
                      "report to a probation officer"),
    individual_option("3-A-I", "(a)(i)", "report to a probation officer within two working days after the probation order is made or within the longer period the court directs.",
                      "within two working days, or such longer period as the court directs, after the making of the probation order",
                      conditions=["The ordinary period starts when the order is made and is two working days, unless the court directs a longer period."],
                      overrides=[O("exception", "longer reporting period directed by the court", "or such longer period as the court directs")],
                      amounts=[["ordinary initial reporting period (working days)", 2, 1]]),
    individual_option("3-A-II", "(a)(ii)", "report thereafter to a probation officer when required and in the manner the officer directs.",
                      "thereafter, when required by the probation officer and in the manner directed by the probation officer",
                      conditions=["The subsequent report occurs when the probation officer requires and in the manner the officer directs."]),
    individual_option("3-A1", "(a.1)", "abstain from direct or indirect communication with any victim, witness or other person identified in the order, or from going to a place or geographic area specified in the order, except as allowed by specified conditions the court considers necessary.",
                      "except in accordance with any specified conditions that the court considers necessary",
                      conditions=["The person is identified or the place or geographic area is specified in the order.",
                                  "Specified conditions the court considers necessary can authorize contact or attendance."],
                      overrides=[O("exception", "authorized contact or attendance under the order", "except in accordance with any specified conditions that the court considers necessary")],
                      links=["CC-2-VICTIM"]),
    individual_option("3-B", "(b)", "remain within its jurisdiction unless either the court or the probation officer gives written permission to leave it.",
                      "unless written permission to go outside that jurisdiction is obtained from the court or the probation officer",
                      conditions=["The restriction is confined to the jurisdiction of the court and does not apply when written permission is obtained from the court or probation officer."],
                      overrides=[O("exception", "written permission to leave the jurisdiction", "unless written permission to go outside that jurisdiction is obtained from the court or the probation officer")]),
    individual_option("3-C", "(c)", "abstain from consuming drugs, alcohol or any other intoxicating substance. The medical-prescription exception applies to drugs.",
                      "abstain from the consumption of drugs except in accordance with a medical prescription, of alcohol or of any other intoxicating substance",
                      conditions=["The exception requires a medical prescription for the drugs and does not extend to alcohol or other intoxicating substances."],
                      overrides=[O("exception", "drugs consumed in accordance with a medical prescription", "except in accordance with a medical prescription")]),
    individual_option("3-C1", "(c.1)", "provide a prescribed bodily substance for analysis on demand from a peace officer, probation officer or person designated under subsection (9), at the place and on the day and time the demander specifies.",
                      "on the demand of a peace officer, a probation officer or someone designated under subsection (9) to make a demand",
                      conditions=["The order has a condition requiring abstention from drugs, alcohol or any other intoxicating substance.",
                                  "The demander has reasonable grounds to believe the offender breached that condition.",
                                  "The demanded bodily substance is prescribed by regulation and is provided at the place, time and day the demander specifies."], links=["CC-2-PO"]),
    individual_option("3-C2", "(c.2)", "provide a prescribed bodily substance for analysis at the regular intervals set by a probation officer in a Form 51 notice served on the offender. The form identifies the applicable order and sampling details, including the designated place, time windows, dates or intervals, and prescribed sample type. The statutory timing limits are in subsection (7).",
                      "at regular intervals that are specified by a probation officer in a notice in Form 51 served on the offender",
                      conditions=["The order requires abstention from drugs, alcohol or any other intoxicating substance.",
                                  "A probation officer specifies the regular intervals in a Form 51 notice served on the offender.",
                                  "The bodily substance is prescribed by regulation."]),
    individual_option("3-D", "(d)", "abstain from owning, possessing or carrying a weapon.",
                      "abstain from owning, possessing or carrying a weapon", links=["CC-2-WPN"]),
    individual_option("3-E", "(e)", "provide for the support or care of dependants. The French connects caring for dependants and meeting their needs with et. The shared modeled case satisfies both aspects; cases turning on a single aspect are left open.",
                      "provide for the support or care of dependants",
                      conditions=["The modeled condition directs both support and care for the offender’s dependants. Single-aspect conditions remain open."]),
    individual_option("3-F", "(f)", "perform community service of at most 240 hours over a period no longer than eighteen months.",
                      "perform up to 240 hours of community service over a period not exceeding eighteen months",
                      conditions=["The hours do not exceed 240 and the period does not exceed eighteen months."],
                      amounts=[["maximum community service (hours)", 240, 1], ["maximum period (months)", 18, 1]]),
    individual_option("3-G", "(g)", "participate actively in a treatment program approved by the province.",
                      "if the offender agrees, and subject to the program director’s acceptance of the offender",
                      conditions=["The offender agrees and the program director accepts the offender."],
                      overrides=[O("subjectTo", "acceptance by the program director", "subject to the program director’s acceptance of the offender")]),
    individual_option("3-G1", "(g.1)", "attend a facility designated by the provincial lieutenant governor in council for assessment and for the program-recommended curative treatment relating to the offender's consumption of alcohol or drugs. The French uses abus and cure de désintoxication and attaches the program recommendation to both assessment and treatment. The modeled shared case includes a recommendation of both. Cases turning on the wording or on an assessment without a recommendation remain open.",
                      "attend at a treatment facility, designated by the lieutenant governor in council of the province",
                      conditions=["The lieutenant governor in council of the province where the order is made has established the relevant curative-treatment program.",
                                  "In the modeled shared case, the assessment and curative treatment are both recommended under the program."]),
    individual_option("3-G2", "(g.2)", "comply with the provincial alcohol ignition-interlock program.",
                      "if the offender agrees to participate in the program, comply with the program",
                      conditions=["The lieutenant governor in council of the province making the order has established the program.",
                                  "The offender agrees to participate."]),
    individual_option("3-H", "(h)", "comply with other reasonable conditions the court considers desirable for protecting society and facilitating successful reintegration, subject to regulations made under s. 738(2).",
                      "subject to any regulations made under subsection 738(2)",
                      conditions=["The court considers the conditions desirable for protecting society and facilitating successful reintegration.",
                                  "The conditions are reasonable and subject to regulations made under s. 738(2)."],
                      overrides=[O("subjectTo", "regulations under 738(2)", "subject to any regulations made under subsection 738(2)")]),
    probation("3.1", "(3.1)", "power", COURT,
              "For a probation order respecting an organization, the court may prescribe one or more of the additional organizational conditions listed in subsection (3.1).",
              "The court may prescribe, as additional conditions of a probation order made in respect of an organization",
              conds=["The probation order is made in respect of an organization."], def_links=[COURT_LINK, ORG_LINK]),
]


def organization_option(letter, requirement, quote, *, links=(), conditions=()):
    return probation(f"3.1-{letter}", f"(3.1)({letter.lower()})", "power", COURT,
                     "The court may require the organization to " + requirement,
                     quote, conds=["The probation order is made in respect of an organization.", *conditions],
                     def_links=[COURT_LINK, ORG_LINK, *links])


DATA.extend([
    organization_option("A", "make restitution to a person for loss or damage the offence caused them.",
                        "make restitution to a person for any loss or damage that they suffered as a result of the offence",
                        conditions=["The person suffered loss or damage as a result of the offence."]),
    organization_option("B", "establish policies, standards and procedures with the aim of reducing the likelihood of a subsequent offence. The English lists policies, standards and procedures conjunctively. The French describes norms, rules or guidelines in the alternative. Cases turning on the difference remain for shared-meaning review. Cases turning on a choice among those instruments remain open. Subsection (3.2) imposes a prior regulatory-supervision consideration.",
                        "establish policies, standards and procedures to reduce the likelihood of the organization committing a subsequent offence",
                        conditions=["The condition targets a reduction in the likelihood of a subsequent offence; successful prevention is not a prerequisite.",
                                    "The prior supervisory assessment in subsection (3.2) applies."]),
    organization_option("C", "communicate those policies, standards and procedures to its representatives. French refers to its agents and to the corresponding norms, rules and guidelines.",
                        "communicate those policies, standards and procedures to its representatives",
                        links=["CC-2-REP"], conditions=["The material to be communicated is the policies, standards and procedures described in paragraph (b)."]),
    organization_option("D", "report to the court on implementation of those policies, standards and procedures.",
                        "report to the court on the implementation of those policies, standards and procedures",
                        conditions=["The implementation concerns the policies, standards and procedures described in paragraph (b)."]),
    organization_option("E", "identify its own senior officer responsible for compliance with those policies, standards and procedures. English identifies the officer who is responsible; French uses désigner and describes the senior officer who will see to compliance. Any separate prospective designation duty remains unresolved.",
                        "identify the senior officer who is responsible for compliance with those policies, standards and procedures",
                        links=["CC-2-SO"], conditions=["The responsibility concerns compliance with the policies, standards and procedures described in paragraph (b)."]),
    organization_option("F", "publicize, in the manner the court specifies, the offence of conviction, the sentence and the measures it is taking to reduce the likelihood of a subsequent offence, including any paragraph (b) policies, standards and procedures.",
                        "provide, in the manner specified by the court, the following information to the public",
                        conditions=["The ordered disclosure must follow the manner the court specifies.",
                                    "The measures disclosed are ones the organization is taking to reduce the likelihood of a subsequent offence."]),
    organization_option("G", "comply with other reasonable conditions the court considers desirable to prevent subsequent offences or remedy harm caused by the offence.",
                        "comply with any other reasonable conditions that the court considers desirable to prevent the organization from committing subsequent offences or to remedy the harm caused by the offence",
                        conditions=["The condition is reasonable and the court considers it desirable for at least one of the two specified purposes."]),
    probation("3.2", "(3.2)", "duty", COURT,
              "Before ordering organizational policies under paragraph (3.1)(b), the court must consider whether another regulatory body would be more appropriate to supervise their development or implementation. English refers to development or implementation; French connects development and implementation. The shared modeled case considers both. Single-stage cases turning on the difference remain open. The statute does not compel delegation.",
              "a court shall consider whether it would be more appropriate for another regulatory body to supervise the development or implementation",
              conds=["The court proposes to impose the condition in paragraph (3.1)(b).",
                     "Before imposing the condition, the court considers whether another body would more appropriately supervise development and implementation in the modeled shared case. Single-stage cases remain open."],
              def_links=[COURT_LINK, ORG_LINK]),
    probation("4-A", "(4)", "permission", COURT,
              "The probation order may use Form 46.",
              "A probation order may be in Form 46", def_links=[COURT_LINK]),
    probation("4-B", "(4)", "duty", COURT,
              "The court must state in the probation order the period for which it stays in force.",
              "shall specify therein the period for which it is to remain in force",
              conds=["The court makes a probation order."], def_links=[COURT_LINK]),
    probation("5", "(5)", "duty", COURT,
              "The court making the order must perform the delivery, explanation and comprehension duties in paragraphs (a) to (d).",
              "The court that makes a probation order shall",
              conds=["The court makes a probation order."], def_links=[COURT_LINK]),
    probation("5-A", "(5)(a)", "duty", COURT,
              "The court must cause a copy of the order to be given to the offender and, if requested, to the victim. The request condition applies only to the victim copy.",
              "cause a copy of the order to be given to the offender and, on request, to the victim",
              conds=["The court makes a probation order.", "A request is required for the victim copy."],
              def_links=[COURT_LINK, "CC-2-VICTIM"]),
    probation("5-B", "(5)(b)", "duty", COURT,
              "The court must explain to the offender the imposed conditions under subsections (2) to (3.1) and the substance of s. 733.1.",
              "explain the conditions of the order set under subsections (2) to (3.1) and the substance of section 733.1 to the offender",
              conds=["The court makes a probation order."], def_links=[COURT_LINK]),
    probation("5-C", "(5)(c)", "duty", COURT,
              "The court must arrange for the offender to receive an explanation of the application procedure under s. 732.2(3) for changes to optional conditions and of the substance of ss. 732.2(3) and (5).",
              "cause an explanation to be given to the offender of the procedure for applying under subsection 732.2(3) for a change to the optional conditions",
              conds=["The court makes a probation order."], def_links=[COURT_LINK, "CC-732.1-1-CHANGE", OPTIONAL_LINK]),
    probation("5-D", "(5)(d)", "duty", COURT,
              "The court must take reasonable measures to ensure the offender understands the order and the explanations. The French uses the language of appropriate measures.",
              "take reasonable measures to ensure that the offender understands the order and the explanations",
              conds=["The court makes a probation order."], def_links=[COURT_LINK]),
    probation("6", "(6)", "saving", "the Act",
              "Failure to comply with subsection (5) does not affect probation order validity. The subsection (5) obligations still apply.",
              "a failure to comply with subsection (5) does not affect the validity of the probation order",
              conds=["A duty under subsection (5) was not performed."],
              overrides=[O("exception", "validity of the probation order", "For greater certainty, a failure to comply with subsection (5) does not affect the validity of the probation order",
                           "The effect is confined to validity. It does not alter any subsection (5) duty.")]),
    probation("7-A", "(7)", "duty", "the probation officer preparing the Form 51 notice",
              "The notice must specify the places, times and days for provision of bodily samples under paragraph (3)(c.2).",
              "must specify the places and times at which and the days on which the offender must provide samples",
              conds=["The notice is the Form 51 notice under paragraph (3)(c.2) for regular sample collection."]),
    probation("7-B", "(7)", "prohibition", "the person taking the initial sample under paragraph (3)(c.2)",
              "The first sample may be taken only when at least 24 hours have elapsed since service of the Form 51 notice on the offender.",
              "The first sample may not be taken earlier than 24 hours after the offender is served with the notice",
              conds=["This is the first sample taken under the regular-interval condition in paragraph (3)(c.2).",
                     "The prohibited collection is before 24 hours have elapsed following service of the notice on the offender."],
              amounts=[["minimum time since service (hours)", 24, 1]]),
    probation("7-C", "(7)", "duty", "the person taking subsequent samples under paragraph (3)(c.2)",
              "Each subsequent sample must be taken at regular intervals of at least seven days. The Form 51 recurring schedule uses the first reporting event.",
              "subsequent samples must be taken at regular intervals of at least seven days",
              conds=["The sample is subsequent and is taken under paragraph (3)(c.2).",
                     "The schedule uses regular intervals of at least seven days between samples."],
              amounts=[["minimum subsequent interval (days)", 7, 1]]),
    probation("8", "(8)", "duty", PROVINCIAL_AUTHORITY,
              "For paragraphs (3)(c.1) and (c.2), and subject to the regulations, the provincial Attorney General or territorial minister of justice must make the designations and specifications in paragraphs (a) to (h) for that jurisdiction. SOR/2014-304 s. 3 requires a proposing official to notify the Attorney General of Canada in writing of technical and operational capability to take, analyze, store, handle and destroy the samples.",
              "For the purposes of paragraphs (3)(c.1) and (c.2) and subject to the regulations",
              conds=["The designations and specifications are for paragraphs (3)(c.1) and (c.2) in the official's province or territory.",
                     "The regulations govern the designations and specifications. Within SOR/2014-304 Part 1, a proposing official must give the written capability notice under its s. 3."],
              overrides=[O("subjectTo", "Samples of Bodily Substances Regulations, SOR/2014-304", "subject to the regulations")],
              def_links=[AG_LINK]),
])

DESIGNATIONS = [
    ("A", "designate the persons or classes of persons that may take samples of bodily substances"),
    ("B", "designate the places or classes of places at which the samples are to be taken"),
    ("C", "specify the manner in which the samples are to be taken"),
    ("D", "specify the manner in which the samples are to be analyzed"),
    ("E", "specify the manner in which the samples are to be stored, handled and destroyed"),
    ("F", "specify the manner in which the records of the results of the analysis of the samples are to be protected and destroyed"),
    ("G", "designate the persons or classes of persons that may destroy the samples"),
    ("H", "designate the persons or classes of persons that may destroy the records of the results of the analysis of the samples"),
]
DATA.extend(
    probation(f"8-{letter}", f"(8)({letter.lower()})", "duty", PROVINCIAL_AUTHORITY,
              "The provincial Attorney General or territorial minister of justice must " + duty + ".",
              duty, conds=["The duty is for paragraphs (3)(c.1) and (c.2) in the official's jurisdiction, subject to the regulations."],
              overrides=[O("subjectTo", "Samples of Bodily Substances Regulations, SOR/2014-304",
                           "subject to the regulations", "Inherited from the chapeau of subsection (8).")],
              def_links=[AG_LINK])
    for letter, duty in DESIGNATIONS
)

DATA.extend([
    probation("9", "(9)", "power", PROVINCIAL_AUTHORITY,
              "For paragraph (3)(c.1), the provincial Attorney General or territorial minister of justice may designate people or classes of people to make a sample demand within the relevant province or territory, subject to the regulations.",
              "designate persons or classes of persons to make a demand for a sample of a bodily substance",
              conds=["The designation is for paragraph (3)(c.1) in the official's province or territory, subject to the regulations."],
              overrides=[O("subjectTo", "Samples of Bodily Substances Regulations, SOR/2014-304", "subject to the regulations")],
              def_links=[AG_LINK]),
    probation("10-A", "(10)", "prohibition", "anyone taking, analyzing, storing, handling or destroying a sample under paragraph (3)(c.1) or (c.2)",
              "A bodily sample covered by either paragraph may not be taken, analyzed, stored, handled or destroyed except in accordance with the designations and specifications under subsection (8).",
              "may not be taken, analyzed, stored, handled or destroyed",
              conds=["The sample falls under paragraph (3)(c.1) or (c.2).",
                     "The activity would not accord with the designations and specifications made under subsection (8)."],
              overrides=[O("exception", "732.1(8)", "except in accordance with the designations and specifications made under subsection (8)")]),
    probation("10-B", "(10)", "prohibition", "anyone protecting or destroying records of the results of analysis",
              "Records of the results of analysis of paragraph (3)(c.1) or (c.2) samples may not be protected or destroyed except in accordance with the subsection (8) designations and specifications.",
              "the records of the results of the analysis of the samples may not be protected or destroyed",
              conds=["These are records of results for samples falling under paragraph (3)(c.1) or (c.2).",
                     "The protection or destruction would not accord with the designations and specifications under subsection (8)."],
              overrides=[O("exception", "732.1(8)", "except in accordance with the designations and specifications made under subsection (8)")]),
    probation("11", "(11)", "duty", "the provincial Attorney General, territorial minister of justice, or a person either authorizes",
              "The authorized official or person must cause all bodily samples provided under a probation order to be destroyed by the regulatory deadline, unless they are reasonably expected to be used as evidence in a proceeding for a s. 733.1 offence. For samples provided in compliance with conditions prescribed under paragraph (3)(c.1) or (c.2), SOR/2014-304 ss. 2 and 8 require destruction within one year after the day the sample was provided, subject to the statutory evidence exception.",
              "shall cause all samples of bodily substances provided under a probation order to be destroyed within the periods prescribed by regulation",
              conds=["The samples were provided under a probation order.",
                     "The samples are not reasonably expected to be used as evidence in a proceeding for a s. 733.1 offence.",
                     "For paragraph (3)(c.1) or (c.2) samples covered by the regulation, the deadline is one year after the day the sample was provided."],
              overrides=[O("exception", "samples reasonably expected to be evidence in a section 733.1 proceeding",
                           "unless the samples are reasonably expected to be used as evidence in a proceeding for an offence under section 733.1")],
              def_links=[AG_LINK]),
    probation("12", "(12)", "power", "the Governor in Council",
              "The Governor in Council may regulate the subjects listed in paragraphs (a) to (d).",
              "The Governor in Council may make regulations"),
    probation("12-A", "(12)(a)", "power", "the Governor in Council",
              "The Governor in Council may prescribe bodily substances for the purposes of paragraphs (3)(c.1) and (c.2).",
              "prescribing bodily substances for the purposes of paragraphs (3)(c.1) and (c.2)"),
    probation("12-B", "(12)(b)", "power", "the Governor in Council",
              "The Governor in Council may regulate the designations and specifications under subsections (8) and (9).",
              "respecting the designations and specifications referred to in subsections (8) and (9)"),
    probation("12-C", "(12)(c)", "power", "the Governor in Council",
              "The Governor in Council may prescribe periods for destruction of samples under subsection (11).",
              "prescribing the periods within which samples of bodily substances are to be destroyed under subsection (11)"),
    probation("12-D", "(12)(d)", "power", "the Governor in Council",
              "The Governor in Council may regulate other matters concerning the samples of bodily substances.",
              "respecting any other matters relating to the samples of bodily substances"),
])


def live_provisions(xml_path):
    root = ET.parse(xml_path)
    section = next(node for node in root.findall("Body/Section") if node.findtext("Label") == "732.1")

    def visit(node, provision):
        if node.find("Text/Repealed") is not None:
            return set()
        live = {provision}
        for child in node:
            if child.tag not in {"Subsection", "Paragraph", "Subparagraph"}:
                continue
            label = child.findtext("Label").strip().strip("()")
            live.update(visit(child, f"{provision}({label})"))
        return live

    # The three disclosure subparagraphs describe components of one obligation.
    return visit(section, "732.1") - {
        "732.1", *(f"732.1(3.1)(f)({part})" for part in ("i", "ii", "iii")),
    }


COMBOS = [
    ("CC-732.1-6", "validity of the probation order", "exception"),
    ("CC-732.1-10-A", "732.1(8)", "exception"),
    ("CC-732.1-10-B", "732.1(8)", "exception"),
]

# Structural checks against the separately recorded pre-draft goldens.
GOLDEN = [
    ("golden_compulsory_or_optional",
     'r_CC_732_1_2.kind = .duty ∧ r_CC_732_1_3_A1.kind = .power ∧ '
     '(rules.any fun rule => rule.provision == "732.1(2)(a.1)") = false'),
    ("golden_initial_and_later_reporting",
     'r_CC_732_1_3_A_I.amounts.map (·.2) = [⟨2, 1⟩] ∧ r_CC_732_1_3_A_II.amounts = []'),
    ("golden_notice_boundaries",
     'r_CC_732_1_3_C1.quote ≠ r_CC_732_1_3_C2.quote ∧ '
     'r_CC_732_1_7_B.amounts.map (·.2) = [⟨24, 1⟩] ∧ r_CC_732_1_7_C.amounts.map (·.2) = [⟨7, 1⟩]'),
    ("golden_considering_regulatory_supervision",
     'r_CC_732_1_3_2.kind = .duty ∧ r_CC_732_1_3_1_B.kind = .power'),
    ("golden_order_validity_saving",
     'r_CC_732_1_6.kind = .saving ∧ r_CC_732_1_5.kind = .duty ∧ '
     'edgeExists rules "CC-732.1-6" "validity of the probation order" .exception = true'),
    ("golden_official_duties_and_discretion",
     'r_CC_732_1_8.kind = .duty ∧ r_CC_732_1_9.kind = .power ∧ r_CC_732_1_11.kind = .duty'),
    ("golden_community_service_caps",
     'r_CC_732_1_3_F.kind = .power ∧ r_CC_732_1_3_F.amounts.map (·.2) = [⟨240, 1⟩, ⟨18, 1⟩]'),
]


def render(rules, labels, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Criminal Code (C-46), s. 732.1: probation conditions.",
        "import CaLaw.Rules.CcAssaults",
        "import CaLaw.Rules.FoundationsGeneral",
        "import CaLaw.Rules.SentencingProcedureCommencement",
        "import CaLaw.Rules.PartiesDefences",
        "",
        "set_option maxRecDepth 16384",
        "set_option maxHeartbeats 0",
        "",
        f"namespace {NAMESPACE}",
        "",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(lean_str(x) for x in labels)}]",
        "",
    ]
    names = []
    for r in rules:
        name = lean_name(r["id"])
        names.append(name)
        lines.append(f"def {name} : Rule :=")
        lines.append(f"  {{ id := {lean_str(r['id'])},")
        lines.append(f"    provision := {lean_str(r['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(r['section'])},")
        lines.append(f"    kind := .{r['kind']},")
        lines.append(f"    actor := {lean_str(r['actor'])},")
        lines.append(f"    statement := {lean_str(r['statement'])},")
        conds = ", ".join(lean_str(c) for c in r["conditions"])
        lines.append(f"    conditions := [{conds}],")
        if r["overrides"]:
            lines.append("    overrides := [")
            for o in r["overrides"]:
                lines.append(
                    f"      {{ kind := .{o['kind']}, "
                    f"target := {lean_str(o['target'])}, "
                    f"targetEncoded := {'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, "
                    f"note := {lean_str(o['note'])} }},")
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"])
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.extend([
        "def definitionIds : List String := [",
        "  r_CC_732_1_1_CHANGE.id, r_CC_732_1_1_OPTIONAL.id,",
        "  CaLaw.Rules.FoundationsGeneral.rule_CC_2_AG.id,",
        "  CaLaw.Rules.FoundationsGeneral.rule_CC_2_VICTIM.id,",
        "  CaLaw.Rules.PartiesDefences.rule_CC_2_ORG.id,",
        "  CaLaw.Rules.PartiesDefences.rule_CC_2_REP.id,",
        "  CaLaw.Rules.PartiesDefences.rule_CC_2_SO.id,",
        "  CaLaw.Rules.PartiesDefences.rule_CC_2_WPN.id,",
        "  CaLaw.Rules.CcAssaults.rule_CC_2_PO.id,",
        "  CaLaw.Rules.SentencingProcedureCommencement.rule_CC_716_COURT.id]",
        "",
    ])
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines += [
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ]
    for i, (rid, target, kind) in enumerate(combos):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(target)} .{kind} = true := by decide")
    for name, statement in GOLDEN:
        lines.append(f"theorem {name} : {statement} := by decide")
    lines += ["", f"end {NAMESPACE}", ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    xml_path = os.path.join(XML_DIR, "eng", "acts", f"{CHAPTER}.xml")
    structural_labels = set(load_section_labels(xml_path))
    labels = ["732.1"]
    if not set(labels) <= structural_labels:
        sys.exit("A section in the approved scope is missing from the structural cache.")
    texts = section_texts(xml_path)
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    names = [lean_name(r["id"]) for r in rules]
    if len(names) != len(set(names)):
        failures.append("duplicate Lean definition names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    linked_definitions = set(definition_ids)
    for block, required_ids in EXTERNAL_DEFINITIONS.items():
        path = os.path.join(ROOT, "results", f"{block}-rules.json")
        with open(path, encoding="utf-8") as source:
            landed = json.load(source)
        present = {rule["id"] for rule in landed if rule["kind"] == "definition"}
        if not required_ids <= present:
            failures.append(f"{block}: missing definitions {sorted(required_ids - present)}")
        linked_definitions.update(required_ids & present)
    provisions = {r["provision"] for r in rules}
    expected = live_provisions(xml_path)
    french_xml = os.path.join(XML_DIR, "fra", "lois", f"{CHAPTER}.xml")
    if live_provisions(french_xml) != expected:
        failures.append("the English and French operative provision labels differ")
    if provisions != expected:
        failures.append(f"approved scope mismatch: missing {sorted(expected - provisions)}, "
                        f"unexpected {sorted(provisions - expected)}")
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer for {CHAPTER}")
        if not (r["provision"] == r["section"]
                or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or norm_text(r["quote"]) not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if norm_text(o["words"]) not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["kind"] != "deeming"
                                  and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in linked_definitions:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(
                o["target"] == target and o["kind"] == kind
                for o in r["overrides"]) for r in rules):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")
    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, COMBOS, SLICE)
    os.makedirs(os.path.dirname(JSON_OUT), exist_ok=True)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")
    edges = [o for r in rules for o in r["overrides"]]
    resolved = sum(1 for o in edges if o["targetEncoded"])
    total_links = sum(len(r["defLinks"]) for r in rules)
    n_conds = sum(len(r["conditions"]) for r in rules)
    kinds = Counter(r["kind"] for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules "
        f"({len(definition_ids)} definitions; kinds: "
        f"{dict(sorted(kinds.items()))}), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, "
        f"{n_conds} prose conditions, {len(COMBOS)} combination theorems, {len(GOLDEN)} golden theorems"
    )
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
