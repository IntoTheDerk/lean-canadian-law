#!/usr/bin/env python3
"""Rules slice for cc-appeals-indictable-rights, ss. 673-678.1.

Definition closure: five local Part XXI terms in s. 673 (court of appeal,
indictment, registrar, sentence, trial court); Attorney General is reused
from cc-foundations-general. Named gaps: the s. 2 definition of court of
appeal referenced by Part XXI; court, judge, appellant, party,
prosecutor/counsel and the meaning of indictable offence;
the procedural meanings of conviction, acquittal, unfit to stand trial,
not criminally responsible on account of mental disorder, summary conviction,
reasonable efforts, leave, sentence fixed by law and sufficient ground of
appeal; and all case-law standards for appellate intervention. External
sections cited in s. 673's definition of sentence are named references, not
re-encoded rules. The source's LIMS point-in-time date is 2026-07-18 and
current-date is 2026-07-21 (cover-page consolidation date 2026-07-22);
later versions have not been checked. The relevant amendments in 2026,
c. 12 and c. 19 were in force by 2026-07-18.

Golden cases were written from the provisions before rule data: (1) an
indicted conviction appeal on law alone is available without leave, while a
fact/mixed ground needs leave or a trial-judge certificate; (2) a convicted
person's sentence appeal requires leave unless fixed by law; (3) if an appeal
judge refuses leave under s. 675 outside paragraph (1)(b), written notice
within seven days lets the court of appeal determine the application. These
provisions compute no amounts, so no worked amount patterns apply.
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "C-46"
BLOCK = "cc-appeals-indictable-rights"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CcAppealsIndictableRights.lean")
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")
NAMESPACE = "CaLaw.Rules.CcAppealsIndictableRights"
EXTERNAL = ("CaLaw.Rules.FoundationsGeneral", ["CC-2-AG"])

KINDS = {"duty", "prohibition", "permission", "power", "definition", "penalty", "exemption", "applicationGate", "saving"}

def edge(kind, target, words, note):
    return {"kind": kind, "target": target, "targetEncoded": False,
            "words": words, "note": note}

def rule(rid, provision, section, kind, actor, statement, quote, conditions=(), def_links=(), overrides=()):
    if conditions:
        statement += " Prose conditions are marked debt under Design Plan v2."
    return {"id": rid, "provision": provision, "section": section, "kind": kind,
            "actor": actor, "statement": statement, "quote": quote,
            "conditions": list(conditions), "overrides": list(overrides), "formula": None,
            "amounts": [], "defLinks": list(def_links)}

DATA = [
    rule("CC-673-1A", "673", "673", "definition", "the Act",
         "In this Part, court of appeal means, for the province or territory where the person was tried by indictment, the court of appeal defined in section 2. The referenced section 2 definition is a named gap.",
         "court of appeal means the court of appeal, as defined by the definition court of appeal in section 2, for the province or territory in which the trial of a person by indictment is held",
         def_links=("CC-673-1B",)),
    rule("CC-673-1B", "673", "673", "definition", "the Act",
         "In this Part, indictment includes an information or charge in respect of which a person was tried for an indictable offence under Part XIX.",
         "indictment includes an information or charge in respect of which a person has been tried for an indictable offence under Part XIX"),
    rule("CC-673-1C", "673", "673", "definition", "the Act",
         "In this Part, registrar means the registrar or clerk of the court of appeal.",
         "registrar means the registrar or clerk of the court of appeal"),
    rule("CC-673-1D", "673", "673", "definition", "the Act",
         "In this Part, sentence includes the specified declaration, orders and dispositions, including listed Criminal Code orders and designated orders under section 16(1) of the Controlled Drugs and Substances Act and section 94(1) of the Cannabis Act. The complete statutory list is in the quotation.",
         "sentence includes (a) a declaration made under subsection 199(3), (b) an order made under subsection 109(1) or 110(1), section 161, subsection 164.2(1) or 194(1), section 320.24 or 462.37, subsection 491.1(2), 730(1) or 737(2.1) or (3) or section 738, 739, 742.1, 742.3, 743.6, 745.4, 745.5 or 745.52, (c) a disposition made under section 731 or 732 or subsection 732.2(3) or (5), 742.4(3) or 742.6(9), (d) an order made under subsection 16(1) of the Controlled Drugs and Substances Act , and (e) an order made under subsection 94(1) of the Cannabis Act"),
    rule("CC-673-1E", "673", "673", "definition", "the Act",
         "In this Part, trial court means the court by which an accused was tried and includes a judge or provincial court judge acting under Part XIX.",
         "trial court means the court by which an accused was tried and includes a judge or a provincial court judge acting under Part XIX"),
    rule("CC-674", "674", "674", "prohibition", "a person appealing in proceedings respecting an indictable offence",
         "No appeal proceedings respecting an indictable offence may be taken except those authorized by Part XXI or Part XXVI.",
         "No proceedings other than those authorized by this Part and Part XXVI shall be taken by way of appeal in proceedings in respect of indictable offences"),
    rule("CC-675-1A-I", "675(1)(a)(i)", "675", "permission", "a person convicted by a trial court in proceedings by indictment",
         "The person may appeal the conviction on any ground involving a question of law alone.",
         "on any ground of appeal that involves a question of law alone"),
    rule("CC-675-1A-II", "675(1)(a)(ii)", "675", "permission", "a person convicted by a trial court in proceedings by indictment",
         "The person may appeal the conviction on a ground involving fact or mixed law and fact with leave of the court of appeal or a judge, or on the trial judge's certificate that the case is a proper case for appeal.",
         "on any ground of appeal that involves a question of fact or a question of mixed law and fact, with leave of the court of appeal or a judge thereof or on the certificate of the trial judge that the case is a proper case for appeal",
         conditions=("The appeal ground involves a question of fact or mixed law and fact; it proceeds with leave of the court of appeal or a judge, or on the trial judge's certificate that it is a proper case for appeal.",),
         def_links=("CC-673-1A", "CC-673-1E", "CC-673-1B")),
    rule("CC-675-1A-III", "675(1)(a)(iii)", "675", "permission", "a person convicted by a trial court in proceedings by indictment",
         "The person may appeal the conviction on another ground that appears to the court of appeal to be sufficient, with leave of the court of appeal.",
         "on any ground of appeal not mentioned in subparagraph (i) or (ii) that appears to the court of appeal to be a sufficient ground of appeal, with leave of the court of appeal",
         conditions=("The ground is not mentioned in subparagraph (i) or (ii), appears to the court of appeal to be a sufficient ground, and has leave of that court.",),
         def_links=("CC-673-1A",)),
    rule("CC-675-1B", "675(1)(b)", "675", "permission", "a person convicted by a trial court in proceedings by indictment",
         "The person may appeal the sentence with leave of the court of appeal or a judge, unless the sentence is fixed by law.",
         "against the sentence passed by the trial court, with leave of the court of appeal or a judge thereof unless that sentence is one fixed by law",
         conditions=("Leave of the court of appeal or a judge is required unless the sentence is fixed by law.",),
         def_links=("CC-673-1D", "CC-673-1E", "CC-673-1A")),
    rule("CC-675-1.1", "675(1.1)", "675", "permission", "a person",
         "With leave, a person may appeal a summary conviction or sentence as if it were a conviction in proceedings by indictment where there has been no appeal with respect to the summary conviction, the summary conviction offence was tried with an indictable offence, and there is an appeal in respect of the indictable offence.",
         "A person may appeal, pursuant to subsection (1), with leave of the court of appeal or a judge of that court, to that court in respect of a summary conviction or a sentence passed with respect to a summary conviction as if the summary conviction had been a conviction in proceedings by indictment if (a) there has not been an appeal with respect to the summary conviction; (b) the summary conviction offence was tried with an indictable offence; and (c) there is an appeal in respect of the indictable offence",
         conditions=("Leave of the court of appeal or a judge is required; there has been no appeal with respect to the summary conviction; the summary conviction offence was tried with an indictable offence; and there is an appeal in respect of the indictable offence.",),
         def_links=("CC-673-1A", "CC-673-1D", "CC-673-1B"),
         overrides=(edge("deeming", "summary conviction treated as a conviction in proceedings by indictment", "as if the summary conviction had been a conviction in proceedings by indictment", "Section 675(1.1) directs this treatment; the target is a legal status rather than another encoded provision."),)),
    rule("CC-675-2", "675(2)", "675", "permission", "a person convicted of second degree murder or specified manslaughter",
         "A person convicted of second degree murder or manslaughter in the circumstances set out in subsection 236(2), and sentenced to life imprisonment without parole eligibility for a specified number of years exceeding 10, may appeal the number of years exceeding 10.",
         "A person who has been convicted of second degree murder, or of manslaughter in the circumstances set out in any of paragraphs 236(2)(a) to (d), and sentenced to imprisonment for life without eligibility for parole for a specified number of years in excess of 10 may appeal to the court of appeal against the number of years in excess of 10 of their imprisonment without eligibility for parole",
         conditions=("The conviction is for second degree murder or manslaughter in the circumstances set out in any of paragraphs 236(2)(a) to (d); the person is sentenced to life imprisonment without parole eligibility for a specified period exceeding 10 years.",),
         def_links=("CC-673-1A", "CC-673-1D")),
    rule("CC-675-2.1", "675(2.1)", "675", "permission", "a person subject to an order under section 743.6",
         "The person may appeal that order to the court of appeal.",
         "A person against whom an order under section 743.6 has been made may appeal to the court of appeal against the order",
         conditions=("An order under section 743.6 has been made against the person.",), def_links=("CC-673-1A",)),
    rule("CC-675-2.2", "675(2.2)", "675", "permission", "a person under 18 at the time of the specified offence",
         "A person who was under 18 when committing the specified offence, was convicted of first or second degree murder or manslaughter in the circumstances set out in any of paragraphs 236(2)(a) to (d), and was sentenced to life imprisonment without parole eligibility until serving the period specified by the trial judge may appeal the number of years above the minimum period required in that person's case.",
         "A person who was under the age of 18 at the time of the commission of the offence for which the person was convicted of first degree murder, second degree murder or manslaughter in the circumstances set out in any of paragraphs 236(2)(a) to (d) and was sentenced to imprisonment for life without eligibility for parole until the person has served the period specified by the judge presiding at the trial may appeal to the court of appeal against the number of years in excess of the minimum number of years of imprisonment without eligibility for parole that are required to be served in respect of that person’s case",
         conditions=("The person was under 18 at the time of the offence; the conviction is for first or second degree murder or manslaughter in the circumstances set out in any of paragraphs 236(2)(a) to (d); and the life sentence makes parole ineligibility last until the trial judge's specified period has been served.",),
         def_links=("CC-673-1A", "CC-673-1D", "CC-673-1E")),
    rule("CC-675-2.3", "675(2.3)", "675", "permission", "a person subject to an order under subsection 745.51(1)",
         "The person may appeal that order to the court of appeal.",
         "A person against whom an order under subsection 745.51(1) has been made may appeal to the court of appeal against the order",
         conditions=("An order under subsection 745.51(1) has been made against the person.",), def_links=("CC-673-1A",)),
    rule("CC-675-3", "675(3)", "675", "permission", "a person found not criminally responsible on account of mental disorder or unfit to stand trial",
         "The person may appeal that verdict on a ground in subparagraph 675(1)(a)(i), (ii) or (iii), subject to the conditions that apply to that ground.",
         "that person may appeal to the court of appeal against that verdict on any ground of appeal mentioned in subparagraph (1)(a)(i), (ii) or (iii) and subject to the conditions described therein",
         conditions=("The verdict is not criminally responsible on account of mental disorder or unfit to stand trial; the ground and conditions are those in subparagraph 675(1)(a)(i), (ii) or (iii).",), def_links=("CC-673-1A",),
         overrides=(edge("subjectTo", "675(1)(a)(i)", "subject to the conditions described therein", "Section 675(3) incorporates the ground and its conditions from subparagraph (1)(a)(i)."),
                   edge("subjectTo", "675(1)(a)(ii)", "subject to the conditions described therein", "Section 675(3) incorporates the ground and its conditions from subparagraph (1)(a)(ii)."),
                   edge("subjectTo", "675(1)(a)(iii)", "subject to the conditions described therein", "Section 675(3) incorporates the ground and its conditions from subparagraph (1)(a)(iii)."))),
    rule("CC-675-4", "675(4)", "675", "permission", "an appellant whose leave application is refused by a judge",
         "Where a judge refuses leave under section 675 other than under paragraph (1)(b), the appellant may file written notice with the court of appeal within seven days after refusal, after which the court of appeal determines the leave application.",
         "the appellant may, by filing notice in writing with the court of appeal within seven days after the refusal, have the application for leave to appeal determined by the court of appeal",
         conditions=("A judge refused leave under section 675 other than under paragraph (1)(b); the appellant files written notice within seven days after refusal.",), def_links=("CC-673-1A",)),
    rule("CC-676-1A", "676(1)(a)", "676", "permission", "the Attorney General or counsel instructed for that purpose",
         "The Attorney General or instructed counsel may appeal an acquittal or a verdict of not criminally responsible on account of mental disorder by an indictable-proceeding trial court, on a question of law alone.",
         "against a judgment or verdict of acquittal or a verdict of not criminally responsible on account of mental disorder of a trial court in proceedings by indictment on any ground of appeal that involves a question of law alone",
         conditions=("The challenged judgment or verdict is an acquittal or verdict of not criminally responsible on account of mental disorder by a trial court in proceedings by indictment; the ground involves a question of law alone.",),
         def_links=("CC-2-AG", "CC-673-1A", "CC-673-1B", "CC-673-1E", "CC-676-2")),
    rule("CC-676-1B", "676(1)(b)", "676", "permission", "the Attorney General or counsel instructed for that purpose",
         "The Attorney General or instructed counsel may appeal an order of a superior court of criminal jurisdiction quashing an indictment or refusing or failing to exercise jurisdiction on an indictment.",
         "against an order of a superior court of criminal jurisdiction that quashes an indictment or in any manner refuses or fails to exercise jurisdiction on an indictment",
         conditions=("The order is by a superior court of criminal jurisdiction and quashes an indictment or refuses or fails to exercise jurisdiction on an indictment.",), def_links=("CC-2-AG", "CC-673-1B")),
    rule("CC-676-1C", "676(1)(c)", "676", "permission", "the Attorney General or counsel instructed for that purpose",
         "The Attorney General or instructed counsel may appeal a trial-court order staying proceedings on or quashing an indictment.",
         "against an order of a trial court that stays proceedings on an indictment or quashes an indictment",
         conditions=("The order is made by a trial court and stays proceedings on an indictment or quashes an indictment.",), def_links=("CC-2-AG", "CC-673-1B", "CC-673-1E")),
    rule("CC-676-1D", "676(1)(d)", "676", "permission", "the Attorney General or counsel instructed for that purpose",
         "With leave, the Attorney General or instructed counsel may appeal the sentence in an indictable proceeding unless it is fixed by law.",
         "with leave of the court of appeal or a judge thereof, against the sentence passed by a trial court in proceedings by indictment, unless that sentence is one fixed by law",
         conditions=("Leave of the court of appeal or a judge is required; the sentence is not fixed by law.",),
         def_links=("CC-2-AG", "CC-673-1A", "CC-673-1D", "CC-673-1E", "CC-673-1B")),
    rule("CC-676-1.1", "676(1.1)", "676", "permission", "the Attorney General or counsel instructed by the Attorney General",
         "With leave, the Attorney General or instructed counsel may appeal a summary-offence acquittal or a sentence imposed for a summary conviction as if the summary-offence proceeding were by indictment, where there has been no appeal with respect to the summary conviction, the summary conviction offence was tried with an indictable offence, and there is an appeal in respect of the indictable offence.",
         "The Attorney General or counsel instructed by the Attorney General may appeal, pursuant to subsection (1), with leave of the court of appeal or a judge of that court, to that court in respect of a verdict of acquittal in a summary offence proceeding or a sentence passed with respect to a summary conviction as if the summary offence proceeding was a proceeding by indictment if (a) there has not been an appeal with respect to the summary conviction; (b) the summary conviction offence was tried with an indictable offence; and (c) there is an appeal in respect of the indictable offence",
         conditions=("Leave of the court of appeal or a judge is required; there has been no appeal with respect to the summary conviction; the summary conviction offence was tried with an indictable offence; and there is an appeal in respect of the indictable offence.",),
         def_links=("CC-2-AG", "CC-673-1A", "CC-673-1D", "CC-673-1B"),
         overrides=(edge("deeming", "summary-offence proceeding treated as a proceeding by indictment", "as if the summary offence proceeding was a proceeding by indictment", "Section 676(1.1) directs this treatment; the target is a procedural status rather than another encoded provision."),)),
    rule("CC-676-2", "676(2)", "676", "definition", "the Act",
         "For section 676, a judgment or verdict of acquittal includes acquittal of a specifically charged offence where the accused was convicted or discharged under section 730 of another offence.",
         "a judgment or verdict of acquittal includes an acquittal in respect of an offence specifically charged where the accused has, on the trial thereof, been convicted or discharged under section 730 of any other offence"),
    rule("CC-676-3", "676(3)", "676", "permission", "the Attorney General or counsel instructed for that purpose",
         "The Attorney General or instructed counsel may appeal a verdict that an accused is unfit to stand trial on a question of law alone.",
         "may appeal to the court of appeal against a verdict that an accused is unfit to stand trial, on any ground of appeal that involves a question of law alone",
         conditions=("The verdict is that an accused is unfit to stand trial; the ground involves a question of law alone.",), def_links=("CC-2-AG", "CC-673-1A")),
    rule("CC-676-4", "676(4)", "676", "permission", "the Attorney General or counsel instructed for that purpose",
         "For a second-degree murder or specified manslaughter conviction, the Attorney General or instructed counsel may appeal the parole-ineligibility period imposed if it is less than 25 years.",
         "may appeal to the court of appeal in respect of a conviction for second degree murder or manslaughter in the circumstances set out in any of paragraphs 236(2)(a) to (d), against the number of years of imprisonment without eligibility for parole, being less than 25, that has been imposed as a result of that conviction",
         conditions=("The conviction is for second degree murder or manslaughter in the circumstances set out in any of paragraphs 236(2)(a) to (d); the imposed parole-ineligibility period is less than 25 years.",), def_links=("CC-2-AG", "CC-673-1A")),
    rule("CC-676-5", "676(5)", "676", "permission", "the Attorney General or counsel instructed for that purpose",
         "The Attorney General or instructed counsel may appeal a court decision not to make an order under section 743.6.",
         "may appeal to the court of appeal against the decision of the court not to make an order under section 743.6",
         conditions=("The court decided not to make an order under section 743.6.",), def_links=("CC-2-AG", "CC-673-1A")),
    rule("CC-676-6", "676(6)", "676", "permission", "the Attorney General or counsel instructed for that purpose",
         "The Attorney General or instructed counsel may appeal a court decision not to make an order under subsection 745.51(1).",
         "may appeal to the court of appeal against the decision of the court not to make an order under subsection 745.51(1)",
         conditions=("The court decided not to make an order under subsection 745.51(1).",), def_links=("CC-2-AG", "CC-673-1A")),
    rule("CC-676.1", "676.1", "676.1", "permission", "a party ordered to pay costs",
         "With leave of the court of appeal or a judge of that court, the party may appeal the costs order or amount ordered.",
         "A party who is ordered to pay costs may, with leave of the court of appeal or a judge of a court of appeal, appeal the order or the amount of costs ordered",
         conditions=("The party is ordered to pay costs and obtains leave of the court of appeal or a judge of that court.",), def_links=("CC-673-1A",)),
    rule("CC-677", "677", "677", "duty", "the court issuing a judgment in which a judge dissents",
         "If a judge of the court of appeal dissents from the court's judgment, the judgment must specify any legal grounds on which the dissent is based, in whole or part.",
         "the judgment of the court shall specify any grounds in law on which the dissent, in whole or in part, is based",
         conditions=("A judge of the court of appeal expresses an opinion dissenting from the court's judgment, in whole or in part.",),),
    rule("CC-678-1", "678(1)", "678", "duty", "an appellant proposing an appeal or leave application",
         "The appellant must give notice of appeal or notice of the leave application in the manner and within the period directed by court rules.",
         "An appellant who proposes to appeal to the court of appeal or to obtain the leave of that court to appeal shall give notice of appeal or notice of his application for leave to appeal in such manner and within such period as may be directed by rules of court",
         conditions=("The person proposes to appeal to the court of appeal or obtain that court's leave to appeal; the notice is given in the manner and within the period directed by court rules.",), def_links=("CC-673-1A",)),
    rule("CC-678-2", "678(2)", "678", "power", "the court of appeal or a judge thereof",
         "The court of appeal or a judge thereof may at any time extend the time for giving notice of appeal or notice of an application for leave to appeal.",
         "The court of appeal or a judge thereof may at any time extend the time within which notice of appeal or notice of an application for leave to appeal may be given",
         conditions=("The time is for giving notice of appeal or notice of an application for leave to appeal; extension may be granted at any time.",), def_links=("CC-673-1A",)),
    rule("CC-678-1A", "678.1", "678.1", "permission", "a person effecting service under a judge's direction",
         "If a respondent cannot be found after reasonable efforts to serve them, the notice may be effected by substituted service in the manner and within the period directed by a judge of the court of appeal.",
         "Where a respondent cannot be found after reasonable efforts have been made to serve the respondent with a notice of appeal or notice of an application for leave to appeal, service of the notice of appeal or the notice of the application for leave to appeal may be effected substitutionally in the manner and within the period directed by a judge of the court of appeal",
         conditions=("The respondent cannot be found after reasonable efforts to serve the respondent; substituted service follows the manner and period directed by a judge of the court of appeal.",), def_links=("CC-673-1A",)),
]

COMBOS = [
    ("combo_refusal_ground_i", "CC-675-3", "675(1)(a)(i)", "subjectTo"),
    ("combo_refusal_ground_ii", "CC-675-3", "675(1)(a)(ii)", "subjectTo"),
    ("combo_refusal_ground_iii", "CC-675-3", "675(1)(a)(iii)", "subjectTo"),
]

GOLDEN = [
    ("golden_conviction_appeal_thresholds",
     '(rule_CC_675_1A_I.kind == .permission && rule_CC_675_1A_I.statement == "The person may appeal the conviction on any ground involving a question of law alone." && rule_CC_675_1A_II.conditions == ["The appeal ground involves a question of fact or mixed law and fact; it proceeds with leave of the court of appeal or a judge, or on the trial judge\'s certificate that it is a proper case for appeal."]) = true'),
    ("golden_sentence_appeal_leave_exception",
     '(rule_CC_675_1B.kind == .permission && rule_CC_675_1B.conditions == ["Leave of the court of appeal or a judge is required unless the sentence is fixed by law."]) = true'),
    ("golden_refused_leave_seven_day_route",
     '(rule_CC_675_4.kind == .permission && rule_CC_675_4.conditions == ["A judge refused leave under section 675 other than under paragraph (1)(b); the appellant files written notice within seven days after refusal."]) = true'),
]

def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def section_texts(path):
    xml = open(path, encoding="utf-8-sig").read()
    out = {}
    for m in re.finditer(r"<Section [^>]*>(.*?)</Section>", xml, re.S):
        body = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", body)
        if lm:
            out.setdefault(lm.group(1).strip(), strip_tags(body))
    return out

def lean_str(s): return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
def lean_name(rid): return "rule_" + rid.replace("-", "_").replace(".", "_")

def render(rules, labels, defs):
    L = ["-- Generated by tools/rules_cc-appeals-indictable-rights.py. Do not edit by hand.",
         "-- Criminal Code (C-46), Part XXI ss. 673-678.1.", "import CaLaw.Rules",
         "import CaLaw.Rules.FoundationsGeneral", "", "set_option maxRecDepth 16384",
         "set_option maxHeartbeats 0", "", f"namespace {NAMESPACE}", "", "open CaLaw.Rules", "",
         f"def sectionLabels : List String := [{', '.join(map(lean_str, labels))}]", "",
         "def definitionIds : List String := [" + ", ".join(map(lean_str, defs)) +
         "] ++ [CaLaw.Rules.FoundationsGeneral.rule_CC_2_AG.id]", ""]
    names=[]
    for r in rules:
        n=lean_name(r["id"]); names.append(n)
        L += [f"def {n} : Rule :=", f"  {{ id := {lean_str(r['id'])},",
              f"    provision := {lean_str(r['provision'])},", f"    sectionLabel := {lean_str(r['section'])},",
              f"    kind := .{r['kind']},", f"    actor := {lean_str(r['actor'])},",
              f"    statement := {lean_str(r['statement'])},",
              "    conditions := [" + ", ".join(map(lean_str, r["conditions"])) + "],",
              "    overrides := [" + ", ".join(
                  "{ kind := ." + e["kind"] + ", target := " + lean_str(e["target"]) +
                  ", targetEncoded := " + str(e["targetEncoded"]).lower() + ", words := " + lean_str(e["words"]) +
                  ", note := " + lean_str(e["note"]) + " }" for e in r["overrides"]) + "],",
              f"    quote := {lean_str(r['quote'])},", "    formula := none,",
              "    amounts := [],", "    defLinks := [" + ", ".join(map(lean_str, r["defLinks"])) + "] }", ""]
    L += [f"def rules : List Rule := [{', '.join(names)}]", "",
          "theorem ids_unique : idsUnique rules = true := by decide",
          "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
          "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
          "theorem quotes_present : quotesPresent rules = true := by decide",
          "theorem overrides_resolve : overridesResolve rules = true := by decide",
          "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide", ""]
    for name, rid, target, kind in COMBOS:
        L += [f"theorem {name} : edgeExists rules {lean_str(rid)} {lean_str(target)} .{kind} = true := by decide", ""]
    for name, stmt in GOLDEN: L += [f"theorem {name} : {stmt} := by decide", ""]
    L += [f"end {NAMESPACE}", ""]
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    open(SLICE, "w", encoding="utf-8").write("\n".join(L))

def main():
    cache=json.load(open(CACHE, encoding="utf-8")); inst={x["chapter"]:x for x in cache["en-acts"]}[CHAPTER]
    labels=[s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts=section_texts(os.path.join(XML_DIR, inst["file"]))
    failures=[]; ids=[r["id"] for r in DATA]
    if len(ids)!=len(set(ids)): failures.append("duplicate rule ids")
    local_defs=[r["id"] for r in DATA if r["kind"]=="definition"]
    provisions={r["provision"] for r in DATA}
    linked={"CC-2-AG"}
    for r in DATA:
        if r["kind"] not in KINDS: failures.append(f"{r['id']}: bad kind")
        if r["section"] not in labels: failures.append(f"{r['id']}: missing structural section {r['section']}")
        if r["provision"] != r["section"] and not r["provision"].startswith(r["section"]+"("):
            failures.append(f"{r['id']}: provision/section mismatch")
        if r["quote"] not in texts.get(r["section"], ""):
            failures.append(f"{r['id']}: quote not found in section {r['section']}")
        for e in r["overrides"]:
            if e["kind"] not in {"subjectTo", "notwithstanding", "forGreaterCertainty", "exception", "deeming"}:
                failures.append(f"{r['id']}: invalid override kind {e['kind']}")
            if e["words"] not in texts.get(r["section"], ""):
                failures.append(f"{r['id']}: override words missing from section {r['section']}")
            e["targetEncoded"] = e["kind"] != "deeming" and e["target"] in provisions
        if any(x not in linked | set(local_defs) for x in r["defLinks"]): failures.append(f"{r['id']}: unresolved defLink")
    ext=json.load(open(os.path.join(ROOT,"results","cc-foundations-general-rules.json"),encoding="utf-8"))
    if not any(r["id"]=="CC-2-AG" and r["kind"]=="definition" for r in ext): failures.append("missing external CC-2-AG")
    if len(DATA)>60: failures.append("sizing estimate exceeded rule trigger")
    if failures:
        print("CHECK FAILURES:"); print("\n".join(" - "+x for x in failures)); sys.exit(1)
    render(DATA, labels, local_defs)
    with open(EXPORT,"w",encoding="utf-8") as f: json.dump(DATA,f,indent=1,ensure_ascii=False); f.write("\n")
    edges=[e for r in DATA for e in r["overrides"]]
    bad=[e for r in DATA for e in r["overrides"] if e["words"] not in texts[r["section"]]]
    if bad:
        print("override phrase missing from source"); sys.exit(1)
    print(f"{BLOCK}: {len(DATA)} rules ({len(local_defs)} definitions), {len(edges)} override edges ({sum(1 for e in edges if e['targetEncoded'])} resolved inside the block, {sum(1 for e in edges if not e['targetEncoded'])} marked unencoded), {sum(map(lambda r:len(r['defLinks']),DATA))} defLinks, {len(COMBOS)} combination theorems, {len(GOLDEN)} golden cases")
    print("all quote, override-words and section checks pass")

if __name__=="__main__": main()
