#!/usr/bin/env python3
# Drafter: OpenAI GPT-6
"""Encode Criminal Code ss. 732.11 through 733.1.

Steward-approved child claim #1301, statement hash stmt-8d3e744c.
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "ProbationAdministration.lean")
CHAPTER = "C-46"
BLOCK = "cc-sentencing-dispositions-probation-administration"
JSON_OUT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")
NAMESPACE = "CaLaw.Rules.ProbationAdministration"
KINDS = {"duty", "power", "permission", "prohibition", "definition", "applicationGate", "saving", "penalty"}
OKINDS = {"subjectTo", "exception", "deeming", "forGreaterCertainty"}
APPROVED_SECTIONS = ("732.11", "732.2", "733", "733.1")
EXTERNAL_DEFINITIONS = {
    "cc-foundations-general": {
        "CC-2-AG": "CaLaw.Rules.FoundationsGeneral.rule_CC_2_AG",
    },
    "cc-sentencing-procedure-commencement": {
        "CC-716-ACCUSED": "CaLaw.Rules.SentencingProcedureCommencement.rule_CC_716_ACCUSED",
        "CC-716-COURT": "CaLaw.Rules.SentencingProcedureCommencement.rule_CC_716_COURT",
        "CC-716-FINE": "CaLaw.Rules.SentencingProcedureCommencement.rule_CC_716_FINE",
    },
    "cc-sentencing-dispositions-probation-conditions": {
        "CC-732.1-1-CHANGE": "CaLaw.Rules.ProbationConditions.r_CC_732_1_1_CHANGE",
        "CC-732.1-1-OPTIONAL": "CaLaw.Rules.ProbationConditions.r_CC_732_1_1_OPTIONAL",
    },
}


def norm_text(s):
    return re.sub(
        r"\s+", " ",
        html.unescape(s)
        .replace("\u2019", "'").replace("\u2018", "'")
        .replace("\u201c", '"').replace("\u201d", '"')
        .replace("\u00a0", " "),
    ).strip()


def load_section_labels(root):
    if os.path.exists(CACHE):
        cache = json.load(open(CACHE, encoding="utf-8"))
        for a in cache.get("en-acts", []):
            if a.get("chapter") == CHAPTER:
                return [s["label"] for s in a["sections"] if s.get("ctx") == "body"]
    return [node.findtext("Label") for node in root.findall("Body/Section")]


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



PERSON = "any person"
OFFENDER = "an offender bound by a probation order"
ISSUING_COURT = "the court that made the probation order"
COURT = "CC-716-COURT"
FINE = "CC-716-FINE"
AG = "CC-2-AG"
ACCUSED = "CC-716-ACCUSED"
CHANGE = "CC-732.1-1-CHANGE"
OPTIONAL = "CC-732.1-1-OPTIONAL"
SAMPLE = "A bodily substance was provided under a probation order."
RESULTS = "The results are from analysis of a bodily substance provided under a probation order."
APPEARANCE_INCORPORATION = (
    "The provisions of Parts XVI and XVIII with respect to compelling the appearance of an accused "
    "before a justice apply, with such modifications as the circumstances require"
)
ORDINARY_HEARING = (
    "The offender, probation officer or prosecutor applies to the court that made the probation order.",
    "The court hears the offender and one or both of the probation officer and the prosecutor.",
)
POST_CONVICTION = (
    "An offender bound by a probation order is convicted of an offence, including a possible s. 733.1 offence.",
    "One of 732.2(5)(a), (b) or (c) is satisfied, subject to the bilingual reservations in (a) and the abandonment limb of (c).",
    "The prosecutor applies to the court that made the probation order.",
)
POST_HEARING = (*POST_CONVICTION, "The court hears the prosecutor and the offender.")
BREACH = (
    "The offender is bound by a probation order.",
    "The offender fails or refuses to comply with that order without reasonable excuse.",
)


def rule(sec, path, suffix, kind, actor, statement, quote, *,
         conditions=(), overrides=(), amounts=(), links=()):
    rid = f"CC-{sec}-{suffix}"
    return R(rid, sec + path, sec, kind, actor, statement, quote,
             list(conditions), list(overrides), list(amounts), list(links))


def after_conviction(suffix, kind, statement, quote, *, extra=(), overrides=(), amounts=(), links=()):
    paragraph = "(d)" if suffix == "5-D" else "(e)"
    return rule("732.2", "(5)" + paragraph, suffix, kind, ISSUING_COURT, statement, quote,
                conditions=[*POST_HEARING, *extra], overrides=overrides, amounts=amounts,
                links=[COURT, *links])


DATA = [
    rule("732.11", "(1)", "1", "prohibition", PERSON,
         "A person may use the bodily substance only to determine whether the offender complies with the probation condition to abstain from consuming drugs, alcohol or another intoxicating substance.",
         "No person shall use a bodily substance provided under a probation order except for the purpose of determining whether an offender is complying",
         conditions=[SAMPLE, "The only permitted purpose is checking compliance with the order's drug, alcohol or other intoxicating substance abstinence condition."],
         overrides=[O("exception", "checking compliance with the order's abstinence condition", "except for the purpose of determining whether an offender is complying")]),
    rule("732.11", "(2)", "2", "prohibition", PERSON,
         "A person must not use, disclose or allow disclosure of the analysis results, subject to subsection (3).",
         "Subject to subsection (3), no person shall use, disclose or allow the disclosure",
         conditions=[RESULTS, "Subsection (3) sets out permitted result use or disclosure."],
         overrides=[O("subjectTo", "732.11(3)", "Subject to subsection (3)")]),
    rule("732.11", "(3)", "3-OFFENDER", "permission", "a person disclosing probation sample results",
         "The analysis results may be disclosed to the offender they concern.",
         "may be disclosed to the offender to whom they relate",
         conditions=[RESULTS, "The recipient is the offender to whom the results relate."],
         overrides=[O("exception", "732.11(2)", "may be disclosed to the offender to whom they relate")]),
    rule("732.11", "(3)", "3-PROCEEDING", "permission", "a person using or disclosing probation sample results",
         "The analysis results may be used or disclosed in a s. 733.1 investigation or proceeding concerning a s. 733.1 offence.",
         "may also be used or disclosed in the course of an investigation of, or in a proceeding for, an offence under section 733.1",
         conditions=[RESULTS, "The use or disclosure occurs in the course of investigating or proceeding for a s. 733.1 offence."],
         overrides=[O("exception", "732.11(2)", "may also be used or disclosed in the course of an investigation of, or in a proceeding for, an offence under section 733.1")]),
    rule("732.11", "(3)", "3-RESEARCH", "permission", "a person using or disclosing probation sample results",
         "Anonymous analysis results may be used or disclosed for statistical or other research purposes.",
         "if the results are made anonymous, for statistical or other research purposes",
         conditions=[RESULTS, "The results are made anonymous and the purpose is statistical or other research."],
         overrides=[O("exception", "732.11(2)", "if the results are made anonymous, for statistical or other research purposes")]),
    rule("732.11", "(4)", "4", "penalty", "a person who contravenes subsection (1) or (2)",
         "Contravention of either subsection (1) or subsection (2) is an offence punishable on summary conviction, with the general summary penalty rule in s. 787(1) as an external dependency.",
         "Every person who contravenes subsection (1) or (2) is guilty of an offence punishable on summary conviction",
         conditions=["The person contravenes s. 732.11(1) or (2)."]),
    rule("732.2", "(1)", "1", "applicationGate", "a probation order",
         "A probation order comes into force at the applicable event under paragraph (a), (b) or (c).",
         "A probation order comes into force",
         conditions=["A probation order has been made.", "Use the applicable commencement branch. The interaction of overlapping delayed branches is outside this slice."]),
    rule("732.2", "(1)(a)", "1-A", "applicationGate", "a probation order",
         "The ordinary commencement date is the date the probation order is made, with the separate delayed commencement rules in paragraphs (b) and (c).",
         "on the date on which the order is made",
         conditions=["A probation order is made and neither delayed commencement case applies."]),
    rule("732.2", "(1)(b)", "1-B-RELEASE", "applicationGate", "a probation order linked to qualifying imprisonment",
         "The probation order comes into force as soon as the offender is released from prison, with a separate expiry rule for conditional release.",
         "as soon as the offender is released from prison",
         conditions=["The offender is sentenced to imprisonment under s. 731(1)(b) or was previously sentenced to imprisonment for another offence.",
                     "The release from prison is unconditional."],
         overrides=[O("exception", "immediate commencement on prison release under 732.2(1)(b)", "if released from prison on conditional release")]),
    rule("732.2", "(1)(b)", "1-B-EXPIRY", "applicationGate", "a probation order linked to qualifying imprisonment",
         "If released from prison on conditional release, the probation order comes into force at expiry of the imprisonment sentence.",
         "if released from prison on conditional release, at the expiration of the sentence of imprisonment",
         conditions=["The offender is sentenced to imprisonment under s. 731(1)(b) or was previously sentenced to imprisonment for another offence.",
                     "The offender is released from prison on conditional release."]),
    rule("732.2", "(1)(c)", "1-C", "applicationGate", "a probation order linked to a conditional sentence order",
         "The probation order comes into force when the conditional sentence order expires.",
         "where the offender is under a conditional sentence order, at the expiration of the conditional sentence order",
         conditions=["The offender is under a conditional sentence order."]),
    rule("732.2", "(2)", "2", "applicationGate", "a probation order",
         "Paragraphs (a) and (b) govern continuing force and the ordinary duration limit subject to the court's post-conviction powers in subsection (5).",
         "Subject to subsection (5)",
         conditions=["The issue is continued force or the order's duration under subsection (2)."],
         overrides=[O("subjectTo", "732.2(5)", "Subject to subsection (5)")]),
    rule("732.2", "(2)(a)", "2-A", "saving", "the existing probation order",
         "Subject to subsection (5), the existing order continues in force except to the extent the sentence temporarily makes compliance impossible.",
         "the order continues in force except in so far as the sentence renders it impossible for the offender for the time being to comply with the order",
         conditions=["An offender bound by the order is convicted of an offence, including one under s. 733.1, or is imprisoned under s. 731(1)(b) in default of paying a fine.",
                     "The exception is limited to the scope and duration of the sentence-caused impossibility.",
                     "Subsection (5) qualifies continued force."],
         overrides=[O("subjectTo", "732.2(5)", "Subject to subsection (5)", "Shared chapeau to paragraphs (a) and (b)."),
                    O("exception", "continued force of the existing probation order", "except in so far as the sentence renders it impossible for the offender for the time being to comply with the order", "The order retains effect except to the degree and for the time that the sentence renders compliance impossible.")],
         links=[FINE]),
    rule("732.2", "(2)(b)", "2-B", "prohibition", "a probation order",
         "Subject to subsection (5), a probation order cannot remain in force for more than three years from commencement.",
         "no probation order shall continue in force for more than three years after the date on which the order came into force",
         conditions=["The period runs from the date the order comes into force.", "Subsection (5) qualifies the ordinary limit."],
         overrides=[O("subjectTo", "732.2(5)", "Subject to subsection (5)", "Shared chapeau to paragraphs (a) and (b).")],
         amounts=[["ordinary duration maximum (years from commencement)", 3, 1]]),
    rule("732.2", "(3)", "3-APPEAR", "power", ISSUING_COURT,
         "The issuing court may at any time require the offender to appear before it on application by the offender, probation officer or prosecutor.",
         "may at any time, on application by the offender, the probation officer or the prosecutor, require the offender to appear before it",
         conditions=[ORDINARY_HEARING[0]], links=[COURT]),
    rule("732.2", "(3)(a)", "3-A", "power", ISSUING_COURT,
         "The court may change optional conditions it considers desirable to change because circumstances changed. The English text measures the change since the conditions were prescribed and the French text since the order was made. Cases that turn on different dates require further review.",
         "make any changes to the optional conditions that in the opinion of the court are rendered desirable by a change in the circumstances since those conditions were prescribed",
         conditions=[*ORDINARY_HEARING, "A change in circumstances renders alteration of optional conditions desirable in the court's opinion.",
                     "The common-text gate requires the relevant change to occur after both prescription of those conditions and making of the order. A change on only one side of either reference point, including a simultaneous change, is reserved if the temporal predicates diverge."],
         links=[COURT, CHANGE, OPTIONAL]),
    rule("732.2", "(3)(b)", "3-B", "power", ISSUING_COURT,
         "The court may relieve the offender from complying with any optional condition either absolutely or on terms or for a period it considers desirable.",
         "relieve the offender, either absolutely or on such terms or for such period as the court deems desirable, of compliance with any optional condition",
         conditions=ORDINARY_HEARING, links=[COURT, OPTIONAL]),
    rule("732.2", "(3)(c)", "3-C", "power", ISSUING_COURT,
         "The court may decrease the period for which the probation order remains in force.",
         "decrease the period for which the probation order is to remain in force",
         conditions=ORDINARY_HEARING, links=[COURT]),
    rule("732.2", "(3)", "3-ENDORSE", "duty", ISSUING_COURT,
         "After acting under paragraph (a), (b) or (c), the court must endorse the probation order accordingly.",
         "the court shall thereupon endorse the probation order accordingly",
         conditions=["The court acts under s. 732.2(3)(a), (b) or (c)."], links=[COURT]),
    rule("732.2", "(3)", "3-INFORM", "duty", ISSUING_COURT,
         "If it changes optional conditions under subsection (3), the court must inform the offender of its action and give them a copy of the endorsed order.",
         "if it changes the optional conditions, inform the offender of its action and give the offender a copy of the order so endorsed",
         conditions=["The court changes the optional conditions under s. 732.2(3)."],
         links=[COURT, CHANGE, OPTIONAL]),
    rule("732.2", "(4)", "4", "power", "the judge sitting in chambers",
         "All of the court's subsection (3) functions may be exercised in chambers.",
         "All the functions of the court under subsection (3) may be exercised in chambers",
         conditions=["The function is conferred on the court by s. 732.2(3)."], links=[COURT]),
    rule("732.2", "(5)", "5-APPEAR", "power", ISSUING_COURT,
         "On the prosecutor's application, the court that made the probation order may require the offender to appear after a qualifying conviction. The post-hearing powers may be exercised in addition to any punishment for the new offence.",
         "in addition to any punishment that may be imposed for that offence, the court that made the probation order may, on application by the prosecutor, require the offender to appear before it",
         conditions=POST_CONVICTION, links=[COURT]),
    rule("732.2", "(5)(a)", "5-A", "applicationGate", OFFENDER,
         "English requires both expiry of the conviction appeal period and no offender appeal to satisfy this route to subsection (5). French requires expiry or no appeal. The route is satisfied under both texts when both predicates hold. Cases with exactly one predicate are reserved, including a pending appeal after expiry of the ordinary period.",
         "the time within which an appeal may be taken against that conviction has expired and the offender has not taken an appeal",
         conditions=[POST_CONVICTION[0], "To satisfy paragraph (a) under both texts, the appeal period must have expired and the offender must have taken no appeal.",
                     "English route: the appeal period has expired and the offender has taken no appeal.",
                     "French route: the appeal period has expired or the offender has taken no appeal. If the two text-based outcomes differ, reserve the result pending shared-meaning adjudication."]),
    rule("732.2", "(5)(b)", "5-B", "applicationGate", OFFENDER,
         "One route to subsection (5) is where the offender appealed the conviction and that appeal was dismissed.",
         "the offender has taken an appeal against that conviction and the appeal has been dismissed",
         conditions=[POST_CONVICTION[0], "The offender appealed that conviction and the appeal was dismissed."]),
    rule("732.2", "(5)(c)", "5-C", "applicationGate", OFFENDER,
         "The offender gives the convicting court written notice electing not to appeal or addressing abandonment of the appeal. The English abandonment limb says the offender has abandoned the appeal and the French says the offender chose to abandon it. A case turning on notice of choice before an effective abandonment is reserved.",
         "the offender has given written notice to the court that convicted the offender that the offender elects not to appeal the conviction or has abandoned the appeal",
         conditions=[POST_CONVICTION[0], "The offender gives the convicting court written notice of the election not to appeal, or of abandonment as applicable.",
                     "The English abandonment limb calls for notice that the appeal was abandoned and the French limb calls for notice of the choice to abandon it. The legal effect if those acts do not coincide is reserved.",
                     "Writing is subject to the Interpretation Act s. 35(1) definition, which extends to expressions of like import."],
         links=[COURT]),
    after_conviction("5-D", "power",
         "For an order made under s. 731(1)(a), the court may revoke the probation order and impose any sentence that could have been imposed if passing of sentence had not been suspended, in addition to any punishment for the new offence.",
         "revoke the order and impose any sentence that could have been imposed if the passing of sentence had not been suspended",
         extra=["The original probation order was made under s. 731(1)(a)."]),
    after_conviction("5-E-CHANGE", "power",
         "The court may make the changes to optional probation conditions it considers desirable, in addition to any punishment for the new offence.",
         "make such changes to the optional conditions as the court deems desirable",
         extra=["The court considers the optional changes desirable."],
         links=[CHANGE, OPTIONAL]),
    after_conviction("5-E-EXTEND", "power",
         "The court may extend the period of the order by a period it considers desirable up to one year, in addition to any punishment for the new offence.",
         "extend the period for which the order is to remain in force for such period, not exceeding one year, as the court deems desirable",
         extra=["The court considers the length of the proposed extension desirable.", "The extension period is at most one year."],
         amounts=[["maximum extension (years)", 1, 1]]),
    rule("732.2", "(5)", "5-ENDORSE", "duty", ISSUING_COURT,
         "The court must then endorse the probation order to reflect its action under paragraph (d) or (e).",
         "the court shall thereupon endorse the probation order accordingly",
         conditions=["The court acts under s. 732.2(5)(d) or (e)."], links=[COURT]),
    rule("732.2", "(5)", "5-INFORM", "duty", ISSUING_COURT,
         "On changing optional conditions or extending the order under subsection (5), the court must inform the offender of its action and give them a copy of the endorsed order.",
         "if it changes the optional conditions or extends the period for which the order is to remain in force, inform the offender of its action and give the offender a copy of the order so endorsed",
         conditions=["The court changes the optional conditions or extends the order under s. 732.2(5)."],
         links=[COURT, CHANGE, OPTIONAL]),
    rule("732.2", "(6)", "6", "applicationGate", "proceedings under subsection (3) or (5)",
         "Apply the Parts XVI and XVIII provisions on compelling an accused to appear before a justice, with the modifications the circumstances require, to proceedings under subsection (3) or (5).",
         "apply, with such modifications as the circumstances require, to proceedings under subsections (3) and (5)",
         conditions=["There is a proceeding under s. 732.2(3) or (5).",
                     "Only the Parts XVI and XVIII rules on compelling an accused to appear before a justice are incorporated here."],
         overrides=[O("subjectTo", "Part XVI provisions on compelling appearance before a justice", APPEARANCE_INCORPORATION,
                      "The incorporation is limited to appearance compulsion for proceedings under subsections (3) and (5)."),
                    O("subjectTo", "Part XVIII provisions on compelling appearance before a justice", APPEARANCE_INCORPORATION)],
         links=[ACCUSED]),
    rule("733", "(1)", "1-TRANSFER", "power", ISSUING_COURT,
         "On a probation officer's application, the issuing court may transfer the order to a qualifying court in the other territorial division, subject to subsection (1.1).",
         "the court that made the order may, subject to subsection (1.1), transfer the order",
         conditions=["The offender is bound by a probation order.",
                     "The offender becomes resident in another territorial division, is convicted there of an offence, or is discharged there under s. 730 for an offence. A qualifying offence can include s. 733.1.",
                     "A probation officer applies.",
                     "Given the offender's mode of trial, the recipient court would have had jurisdiction to make the order if the offender had been tried and convicted in that division for the offence underlying the order.",
                     "Subsection (1.1) supplies the applicable consent requirement."],
         overrides=[O("subjectTo", "733(1.1)", "subject to subsection (1.1)")], links=[COURT]),
    rule("733", "(1)", "1-ENFORCE", "power", "the court to which the probation order is transferred",
         "After transfer, the receiving court may deal with and enforce the probation order in all respects as if it made the order.",
         "the order may thereafter be dealt with and enforced by the court to which it is so transferred in all respects as if that court had made the order",
         conditions=["The probation order was transferred to the recipient court under subsection (1)."],
         overrides=[O("deeming", "the recipient court made the probation order for dealing with and enforcement", "as if that court had made the order")], links=[COURT]),
    rule("733", "(1.1)", "11", "applicationGate", ISSUING_COURT,
         "For a transfer under subsection (1), paragraph (a) addresses transfers between provinces and paragraph (b) proceedings instituted by or on behalf of the Attorney General of Canada. If neither trigger applies, subsection (1.1) imposes no consent requirement. When both triggers apply, the effect of the English “or” and the separately framed French conditions remains reserved.",
         "The transfer may be granted only with",
         conditions=["The court proposes a transfer under s. 733(1).",
                     "If only the interprovincial trigger applies, require the consent under paragraph (a). If only the federal-origin trigger applies, require the consent under paragraph (b). If neither applies, this subsection imposes no consent requirement. If both apply, reserve the result.",
                     "Province includes Yukon, the Northwest Territories and Nunavut under Interpretation Act s. 35(1), subject to contrary intention."],
         links=[COURT, AG]),
    rule("733", "(1.1)(a)", "11-A", "applicationGate", ISSUING_COURT,
         "The interprovincial transfer route requires consent of the Attorney General of the province where the order was made.",
         "the consent of the Attorney General of the province in which the probation order was made, if the two territorial divisions are not in the same province",
         conditions=["A probation transfer is proposed between territorial divisions in different provinces.",
                     "Province includes Yukon, the Northwest Territories and Nunavut under Interpretation Act s. 35(1), subject to contrary intention. The Code s. 2 Attorney General definition includes a specific territorial branch.",
                     "If the proceedings were instituted by or for the Attorney General of Canada as well, see the joint-trigger reservation in subsection (1.1)."],
         links=[COURT, AG]),
    rule("733", "(1.1)(b)", "11-B", "applicationGate", ISSUING_COURT,
         "The federal-prosecution transfer route requires consent of the Attorney General of Canada when the proceedings leading to the order were instituted by or on behalf of that Attorney General.",
         "the consent of the Attorney General of Canada, if the proceedings that led to the issuance of the probation order were instituted by or on behalf of the Attorney General of Canada",
         conditions=["A probation transfer is proposed.",
                     "Proceedings leading to the order were instituted by or on behalf of the Attorney General of Canada.",
                     "If the transfer is also between provinces, see the joint-trigger reservation in subsection (1.1)."],
         links=[COURT, AG]),
    rule("733", "(2)", "2", "power", "any other court of equivalent jurisdiction in the same province",
         "A court of equivalent jurisdiction in the same province may exercise the powers of the court that made or received the probation order if that court is unable to act for any reason.",
         "the powers of that court in relation to the probation order may be exercised by any other court that has equivalent jurisdiction in the same province",
         conditions=["For any reason the issuing court or the transferee under subsection (1) cannot act.",
                     "The replacement court has equivalent jurisdiction in the same province, applying the Interpretation Act s. 35(1) inclusive definition subject to contrary intention."], links=[COURT]),
    rule("733.1", "(1)", "1", "penalty", OFFENDER,
         "An offender bound by a probation order commits the hybrid breach offence if, without reasonable excuse, they fail or refuse to comply with the order.",
         "without reasonable excuse, fails or refuses to comply with that order is guilty of",
         conditions=BREACH),
    rule("733.1", "(1)(a)", "1-A", "penalty", OFFENDER,
         "On the indictable branch, the offender is guilty of an indictable offence and liable to imprisonment for up to four years.",
         "an indictable offence and is liable to imprisonment for a term of not more than four years",
         conditions=[*BREACH, "The matter proceeds by indictment."],
         amounts=[["maximum imprisonment on indictment (years)", 4, 1]]),
    rule("733.1", "(1)(b)", "1-B", "penalty", OFFENDER,
         "On the summary branch, the offender is guilty of an offence punishable on summary conviction. The general Part XXVII punishment rules are an external dependency.",
         "an offence punishable on summary conviction",
         conditions=[*BREACH, "The prosecution proceeds in summary mode."]),
    rule("733.1", "(2)", "2-VENUE", "power", "a court with jurisdiction to try the offence in a specified place",
         "A competent court may try and punish the accused at the place of alleged commission or the place where the accused is found, arrested or in custody. The restriction in the second clause governs institution of proceedings at the specified alternative place outside the province of alleged commission.",
         "may be tried and punished by any court having jurisdiction to try that offence in the place where the offence is alleged to have been committed or in the place where the accused is found, is arrested or is in custody",
         conditions=["The accused is charged under s. 733.1(1).",
                     "The court has jurisdiction to try that offence in a place listed in subsection (2).",
                     "The s. 733.1(2) consent rule limits institution at the alternative location outside the province of alleged commission.",
                     "Province includes Yukon, the Northwest Territories and Nunavut under Interpretation Act s. 35(1), subject to contrary intention."],
         links=[COURT, ACCUSED, AG]),
    rule("733.1", "(2)", "2-CONSENT", "prohibition", "the authority instituting proceedings under subsection (1)",
         "Proceedings at the place where the accused is found, arrested or in custody, outside the province of alleged commission, must not be instituted there without consent of the Attorney General of the province of alleged commission.",
         "no proceedings in respect of that offence shall be instituted in that place without the consent of the Attorney General of that province",
         conditions=["An authority proposes to institute proceedings for an alleged s. 733.1(1) offence.",
                     "The proposed place of institution is where the person subject to the proposed proceedings is found, arrested or in custody.",
                     "That place is outside the province of alleged commission.",
                     "Province includes Yukon, the Northwest Territories and Nunavut under Interpretation Act s. 35(1), subject to contrary intention."],
         overrides=[O("exception", "the alternative-location venue route in the first clause of 733.1(2)",
                      "but where the place where the accused is found, is arrested or is in custody is outside the province in which the offence is alleged to have been committed, no proceedings in respect of that offence shall be instituted in that place without the consent of the Attorney General of that province",
                      "This intra-subsection qualification governs institution at the alternative place. The consent is from the province of alleged commission, applying the Code s. 2 Attorney General definition including its territorial assignment.")],
         links=[AG, ACCUSED]),
]

def provision_texts(root):
    sections = {
        node.findtext("Label"): node for node in root.findall("Body/Section")
        if node.findtext("Label") in APPROVED_SECTIONS
    }
    if set(sections) != set(APPROVED_SECTIONS):
        raise ValueError("Expected four approved sections in pinned Criminal Code XML")

    texts = {}

    def visit(node, provision):
        if node.find("Text/Repealed") is not None:
            return
        if node.find("Text") is not None:
            passages = [child for child in node if child.tag == "Text"]
            passages.extend(node.findall("ContinuedSectionSubsection/Text"))
            texts[provision] = [norm_text("".join(passage.itertext())) for passage in passages]
        for child in node:
            if child.tag not in {"Subsection", "Paragraph", "Subparagraph"}:
                continue
            label = child.findtext("Label").strip().strip("()")
            visit(child, f"{provision}({label})")

    for section, node in sections.items():
        visit(node, section)
    return texts


COMBOS = [
    ("CC-732.11-2", "732.11(3)", "subjectTo"),
    ("CC-732.11-3-RESEARCH", "732.11(2)", "exception"),
    ("CC-732.2-2", "732.2(5)", "subjectTo"),
    ("CC-733-1-TRANSFER", "733(1.1)", "subjectTo"),
]

# Structural checks against the separately recorded pre-draft goldens.
GOLDEN = [
    ("golden_specimen_and_anonymous_results",
     'r_CC_732_11_1.kind = .prohibition ∧ r_CC_732_11_3_RESEARCH.kind = .permission ∧ '
     'edgeExists rules "CC-732.11-3-RESEARCH" "732.11(2)" .exception = true'),
    ("golden_start_dates",
     'r_CC_732_2_1_A.kind = .applicationGate ∧ r_CC_732_2_1_B_RELEASE.quote ≠ '
     'r_CC_732_2_1_B_EXPIRY.quote ∧ r_CC_732_2_1_C.kind = .applicationGate'),
    ("golden_ordinary_duration_and_extension",
     'r_CC_732_2_2_B.amounts.map (·.2) = [⟨3, 1⟩] ∧ '
     'r_CC_732_2_5_E_EXTEND.amounts.map (·.2) = [⟨1, 1⟩] ∧ '
     'edgeExists rules "CC-732.2-2" "732.2(5)" .subjectTo = true'),
    ("golden_ordinary_modification",
     'r_CC_732_2_3_A.defLinks.contains "CC-732.1-1-CHANGE" = true ∧ '
     'r_CC_732_2_3_INFORM.kind = .duty ∧ r_CC_732_2_3_ENDORSE.kind = .duty ∧ r_CC_732_2_4.kind = .power'),
    ("golden_post_conviction_and_follow_up",
     'r_CC_732_2_5_C.quote ≠ r_CC_732_2_5_B.quote ∧ '
     'r_CC_732_2_5_D.kind = .power ∧ r_CC_732_2_5_INFORM.kind = .duty ∧ '
     'r_CC_732_2_6.kind = .applicationGate'),
    ("golden_transfer_and_inability",
     'edgeExists rules "CC-733-1-TRANSFER" "733(1.1)" .subjectTo = true ∧ '
     'r_CC_733_11_A.quote ≠ r_CC_733_11_B.quote ∧ r_CC_733_2.kind = .power'),
    ("golden_breach_and_cross_province_venue",
     'r_CC_733_1_1_A.amounts.map (·.2) = [⟨4, 1⟩] ∧ r_CC_733_1_1_B.amounts = [] ∧ '
     'r_CC_733_1_2_CONSENT.kind = .prohibition'),
]


def render(rules, labels, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Criminal Code (C-46), ss. 732.11 through 733.1: probation administration.",
        "import CaLaw.Rules.FoundationsGeneral",
        "import CaLaw.Rules.SentencingProcedureCommencement",
        "import CaLaw.Rules.ProbationConditions",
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
    definitions = [f"{binding}.id" for block in EXTERNAL_DEFINITIONS.values() for binding in block.values()]
    lines.extend(["def definitionIds : List String := [",
                  "  " + ",\n  ".join(definitions) + "]", ""])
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
    english_root = ET.parse(xml_path)
    structural_labels = set(load_section_labels(english_root))
    labels = list(APPROVED_SECTIONS)
    if not set(labels) <= structural_labels:
        sys.exit("A section in the approved scope is missing from the structural cache.")
    texts = provision_texts(english_root)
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
    for block, bindings in EXTERNAL_DEFINITIONS.items():
        required_ids = set(bindings)
        path = os.path.join(ROOT, "results", f"{block}-rules.json")
        with open(path, encoding="utf-8") as source:
            landed = json.load(source)
        present = {rule["id"] for rule in landed if rule["kind"] == "definition"}
        if not required_ids <= present:
            failures.append(f"{block}: missing definitions {sorted(required_ids - present)}")
        linked_definitions.update(required_ids & present)
    provisions = {r["provision"] for r in rules}
    expected = set(texts)
    french_xml = os.path.join(XML_DIR, "fra", "lois", f"{CHAPTER}.xml")
    if set(provision_texts(ET.parse(french_xml))) != expected:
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
        passages = texts.get(r["provision"])
        if passages is None:
            failures.append(f"{r['id']}: no XML text for provision {r['provision']}")
            continue
        if not r["quote"] or not any(norm_text(r["quote"]) in text for text in passages):
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['provision']} text")
        governing_text = list(passages)
        parent = r["provision"]
        while "(" in parent:
            parent = parent.rsplit("(", 1)[0]
            governing_text.extend(texts.get(parent, ()))
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if not o["words"] or not any(norm_text(o["words"]) in text for text in governing_text):
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['provision']} text")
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
