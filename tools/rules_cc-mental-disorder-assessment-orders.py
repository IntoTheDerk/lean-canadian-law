#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 672.11–672.191 (claim #1442)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]

BLOCK = "cc-mental-disorder-assessment-orders"
MODULE = "CcMentalDisorderAssessmentOrders"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = (
    "672.11", "672.12", "672.121", "672.13", "672.14", "672.15",
    "672.16", "672.17", "672.18", "672.19", "672.191",
)
SOURCE_DATES = (
    "2014-07-11", "2003-01-01", "2014-07-11", "2005-06-30", "2005-06-30",
    "2005-06-30", "2005-06-30", "2006-01-02", "2006-01-02", "2003-01-01",
    "2005-06-30",
)
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"

ACCUSED = "CC-672.1-ACCUSED"
ASSESSMENT = "CC-672.1-ASSESSMENT"
COURT = "CC-672.1-COURT"
DISPOSITION = "CC-672.1-DISPOSITION"
HIGH_RISK = "CC-672.1-HIGH-RISK"
HOSPITAL = "CC-672.1-HOSPITAL"
MEDICAL = "CC-672.1-MEDICAL-PRACTITIONER"
NCR = "CC-672.1-NCR-VERDICT"
BOARD = "CC-672.1-REVIEW-BOARD"
MENTAL_DISORDER = "CC-2-MENTAL-DISORDER"
PERSON = "CC-2-PERSON"
PROSECUTOR = "CC-2-PROSECUTOR"
UNFIT = "CC-2-UNFIT-TO-STAND-TRIAL"
EXTERNAL_DEFINITIONS = {
    "cc-mental-disorder-definitions": {
        ACCUSED, ASSESSMENT, COURT, DISPOSITION, HIGH_RISK, HOSPITAL, MEDICAL, NCR, BOARD,
    },
    "cc-appeals-supreme-court": {MENTAL_DISORDER, PERSON, PROSECUTOR, UNFIT},
}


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


COURT_ACTOR = "the court with jurisdiction over the accused in respect of the offence in section 672.11"
BOARD_ACTOR = "the Review Board with jurisdiction over the accused in section 672.121"
ISSUER = "the court or Review Board"
COURT_THRESHOLD = "The court has reasonable grounds to believe that evidence about the accused’s mental condition is necessary for this purpose."
BOARD_THRESHOLD = "The Review Board has reasonable grounds to believe that evidence about the accused’s mental condition is necessary for this purpose."
BOARD_JURISDICTION = "The Review Board has jurisdiction over the accused, who was found not criminally responsible on account of mental disorder or unfit to stand trial."
BOARD_INITIATION = "The Review Board acts on its own motion or the prosecutor or accused applies."
COURT_ORDER = "A court makes an assessment order in respect of the accused."
BOARD_ORDER = "The Review Board makes an assessment order under section 672.121 in respect of the accused."
CURRENT_ORDER = "The court’s assessment order remains in force."
DETENTION_OTHER = "Another matter or another provision of the Criminal Code requires the accused’s custody."
CUSTODY_CONSENT = "Both the prosecutor and the accused agree to the written form."
ASSESSMENT_CUSTODY = (
    "The decision-maker is satisfied on the evidence that custody is necessary for assessment, "
    "or is satisfied on a medical practitioner’s evidence that custody is desirable for assessment "
    "and the accused consents to custody."
)
UNFIT_VERDICT = "A verdict of unfit to stand trial has been rendered against the accused."
REPORT_MISSING = "No assessment report on the accused’s mental condition is available."
ASSESSMENT_STALE = "No assessment of the accused’s mental condition was conducted in the last twelve months."
INTERPROVINCIAL = "The accused was transferred from another province under section 672.86."
SIXTY_THRESHOLD = "The issuing court or Review Board is satisfied that compelling circumstances warrant a sixty-day order."
EXTENSION_NEEDED = "In the court’s or Review Board’s opinion, the further period is required to complete the assessment."
SAME_OFFENCE = "The proposed order concerns the offence charged or an included offence."
ASSESSMENT_FINISHED = "The assessment of the accused is completed."


DATA = [
    rule(
        "672.11", "power", COURT_ACTOR,
        "Order an assessment of the accused’s mental condition for one of the purposes in paragraphs (a) to (e), including (d.1), on reasonable grounds to believe mental-condition evidence necessary for that purpose. English says the court has jurisdiction over the accused in respect of an offence. French says it has jurisdiction over the accused. Cases turning on the additional English words are reserved.",
        "may order an assessment of the mental condition of the accused",
        conditions=(
            "The court has jurisdiction over the accused in respect of an offence.",
            "The court has reasonable grounds to believe mental-condition evidence is necessary for a purpose listed in section 672.11.",
        ),
        definitions=(COURT, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.11(a)", "applicationGate", COURT_ACTOR,
        "Fitness to stand trial is a permitted court assessment purpose. The prosecutor’s summary-conviction application has the additional conditions in subsection 672.12(2).",
        "whether the accused is unfit to stand trial",
        conditions=(COURT_THRESHOLD, "The assessment is to determine whether the accused is unfit to stand trial."),
        definitions=(COURT, ACCUSED, ASSESSMENT, UNFIT),
    ),
    rule(
        "672.11(b)", "applicationGate", COURT_ACTOR,
        "The court may use the assessment route to determine whether, at the time of the alleged offence, the accused suffered from a mental disorder making them exempt from criminal responsibility under subsection 16(1). Subsection 672.12(3) supplies an additional application gate with an English/French scope reservation.",
        "suffering from a mental disorder so as to be exempt from criminal responsibility",
        conditions=(COURT_THRESHOLD, "The inquiry concerns exemption under subsection 16(1) at the time of the alleged offence."),
        definitions=(COURT, ACCUSED, ASSESSMENT, MENTAL_DISORDER),
    ),
    rule(
        "672.11(c)", "applicationGate", COURT_ACTOR,
        "The court may use the assessment route to determine whether the accused’s balance of mind was disturbed at the time of the alleged offence, where the accused is a female person charged with an offence arising out of the death of her newly born child. Section 2 defines a newly-born child as a person under one year of age.",
        "whether the balance of the mind of the accused was disturbed at the time of commission of the alleged offence",
        conditions=(COURT_THRESHOLD, "The accused is a female person charged with an offence arising from the death of her newly born child."),
        definitions=(COURT, ACCUSED, ASSESSMENT, PERSON),
    ),
    rule(
        "672.11(d)", "applicationGate", COURT_ACTOR,
        "The court may use the assessment route to determine the appropriate disposition after an NCR or unfit-to-stand-trial verdict has been rendered in respect of the accused.",
        "the appropriate disposition to be made, where a verdict of not criminally responsible on account of mental disorder or unfit to stand trial has been rendered",
        conditions=(COURT_THRESHOLD, "An NCR or unfit-to-stand-trial verdict has been rendered in respect of the accused."),
        definitions=(COURT, ACCUSED, ASSESSMENT, DISPOSITION, NCR, UNFIT),
    ),
    rule(
        "672.11(d.1)", "applicationGate", COURT_ACTOR,
        "The court may use the assessment route to determine whether a high-risk accused finding should be revoked under subsection 672.84(3).",
        "whether a finding that the accused is a high-risk accused should be revoked",
        conditions=(COURT_THRESHOLD, "The inquiry concerns possible revocation of the high-risk accused finding under subsection 672.84(3)."),
        definitions=(COURT, ACCUSED, ASSESSMENT, HIGH_RISK),
    ),
    rule(
        "672.11(e)", "applicationGate", COURT_ACTOR,
        "The court may use the assessment route to determine whether proceedings should be stayed by order under section 672.851 after an unfit-to-stand-trial verdict against the accused.",
        "whether an order should be made under section 672.851 for a stay of proceedings",
        conditions=(COURT_THRESHOLD, UNFIT_VERDICT),
        definitions=(COURT, ACCUSED, ASSESSMENT, UNFIT),
    ),
    rule(
        "672.12(1)", "power", "the court",
        "At any stage of proceedings against the accused, make an assessment order on the court’s own motion, on the accused’s application, or on the prosecutor’s application subject to subsections (2) and (3). Subsection (3)’s English and French scope differs as recorded there.",
        "at any stage of proceedings against the accused",
        conditions=("There are proceedings against the accused, and the court initiates the order or the accused or prosecutor applies.",),
        overrides=(
            edge("subjectTo", "672.12(2)", "subject to subsections (2) and (3)", "In subsection (1) the words qualify the prosecutor’s application. See the bilingual scope reservation in subsection (3)."),
            edge("subjectTo", "672.12(3)", "subject to subsections (2) and (3)"),
        ),
        definitions=(COURT, ACCUSED, ASSESSMENT, PROSECUTOR),
    ),
    rule(
        "672.12(2)", "applicationGate", "the court hearing the prosecutor’s application",
        "For a prosecutor’s assessment application to determine fitness in a summary conviction prosecution, order the assessment only if the accused raised fitness or the prosecutor satisfies the court that reasonable grounds exist to doubt fitness.",
        "the court may only order the assessment if",
        conditions=(
            "The prosecutor applies to assess fitness to stand trial and the offence is prosecuted by way of summary conviction.",
            "Either the accused raised fitness or the prosecutor satisfies the court there are reasonable grounds to doubt fitness.",
        ),
        definitions=(COURT, ACCUSED, ASSESSMENT, PROSECUTOR, UNFIT),
    ),
    rule(
        "672.12(3)", "applicationGate", "the court considering a criminal-responsibility assessment",
        "An assessment sought by the prosecutor to determine criminal-responsibility exemption at the time of the alleged offence requires one of the two statutory alternatives. English expressly limits this subsection to a prosecutor’s application. French does not repeat that restriction in subsection (3), although subsection (1) expressly attaches its cross-reference to the prosecutor’s application. Own-motion and accused-application cases turning on that difference are reserved.",
        "Where the prosecutor applies for an assessment in order to determine whether the accused was suffering from a mental disorder",
        conditions=(
            "In the shared covered case the prosecutor seeks assessment of whether a mental disorder at the time of the alleged offence exempted the accused from criminal responsibility.",
            "Either the accused puts their mental capacity to form the criminal intent into issue, or the prosecutor satisfies the court that mental disorder gives reasonable grounds to doubt the accused’s responsibility for the alleged offence.",
        ),
        definitions=(COURT, ACCUSED, ASSESSMENT, PROSECUTOR, MENTAL_DISORDER),
    ),
    rule(
        "672.121", "power", BOARD_ACTOR,
        "Order an assessment of the accused’s mental condition for one of the purposes specified in paragraphs (a) to (c), on reasonable grounds to believe mental-condition evidence necessary for that purpose.",
        "may order an assessment of the mental condition of the accused of its own motion or on application of the prosecutor or the accused",
        conditions=(BOARD_JURISDICTION, BOARD_INITIATION, "The Review Board has reasonable grounds to believe mental-condition evidence necessary for a purpose listed in section 672.121."),
        definitions=(BOARD, ACCUSED, ASSESSMENT, NCR, UNFIT, PROSECUTOR),
    ),
    rule(
        "672.121(a)", "applicationGate", BOARD_ACTOR,
        "The assessment power covers the Board’s consideration of a recommendation to the court under subsection 672.851(1). English says evidence is necessary to make a recommendation. French says evidence is necessary to determine whether to make one. Cases turning on this difference are reserved. This assessment provision imposes no duty to make a recommendation.",
        "make a recommendation to the court under subsection 672.851(1)",
        conditions=(BOARD_THRESHOLD, "The evidence is sought for a recommendation to the court under subsection 672.851(1)."),
        definitions=(BOARD, ACCUSED, ASSESSMENT, COURT),
    ),
    rule(
        "672.121(b)", "applicationGate", BOARD_ACTOR,
        "Making a section 672.54 disposition is a permitted Board assessment purpose when at least one of subparagraphs (i), (ii) or (iii) applies.",
        "make a disposition under section 672.54 in one of the following circumstances",
        conditions=(BOARD_THRESHOLD, "The purpose is to make a disposition under section 672.54.", f"At least one applies: {REPORT_MISSING} {ASSESSMENT_STALE} {INTERPROVINCIAL}"),
        definitions=(BOARD, ACCUSED, ASSESSMENT, DISPOSITION),
    ),
    rule(
        "672.121(b)(i)", "applicationGate", BOARD_ACTOR,
        "An unavailable mental-condition assessment report is one qualifying circumstance for a disposition-purpose Board assessment.",
        "no assessment report on the mental condition of the accused is available",
        conditions=(BOARD_THRESHOLD, "The purpose is to make a disposition under section 672.54.", REPORT_MISSING),
        definitions=(BOARD, ACCUSED, ASSESSMENT, DISPOSITION),
    ),
    rule(
        "672.121(b)(ii)", "applicationGate", BOARD_ACTOR,
        "No mental-condition assessment in the last twelve months is one qualifying circumstance for a disposition-purpose Board assessment.",
        "no assessment of the mental condition of the accused has been conducted in the last twelve months",
        conditions=(BOARD_THRESHOLD, "The purpose is to make a disposition under section 672.54.", ASSESSMENT_STALE),
        definitions=(BOARD, ACCUSED, ASSESSMENT, DISPOSITION),
    ),
    rule(
        "672.121(b)(iii)", "applicationGate", BOARD_ACTOR,
        "A transfer of the accused from another province under section 672.86 is one qualifying circumstance for a disposition-purpose Board assessment.",
        "the accused has been transferred from another province under section 672.86",
        conditions=(BOARD_THRESHOLD, "The purpose is to make a disposition under section 672.54.", INTERPROVINCIAL),
        definitions=(BOARD, ACCUSED, ASSESSMENT, DISPOSITION),
    ),
    rule(
        "672.121(c)", "applicationGate", BOARD_ACTOR,
        "Determining whether to refer a high-risk accused finding to the court for review under subsection 672.84(1) is a permitted Board assessment purpose.",
        "determine whether to refer to the court for review",
        conditions=(BOARD_THRESHOLD, "The Board considers whether to refer the finding for court review under subsection 672.84(1)."),
        definitions=(BOARD, ACCUSED, ASSESSMENT, COURT, HIGH_RISK),
    ),
    rule(
        "672.13(1)(a)", "duty", ISSUER,
        "Specify in the assessment order the service or person who will make the assessment, or the hospital where it will take place.",
        "the service that or the person who is to make the assessment, or the hospital where it is to be made",
        conditions=("The court or Board makes an assessment order.",),
        definitions=(COURT, BOARD, ASSESSMENT, PERSON, HOSPITAL),
    ),
    rule(
        "672.13(1)(b)", "duty", ISSUER,
        "Specify whether the accused is to be detained in custody during the assessment order’s validity. French frames this as whether the accused must remain in custody. Section 672.16 controls the custody authority itself.",
        "whether the accused is to be detained in custody while the order is in force",
        conditions=("The court or Board makes an assessment order.",),
        definitions=(COURT, BOARD, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.13(1)(c)", "duty", ISSUER,
        "Specify the order’s period of force, including time needed for the assessment and the accused’s travel to and from the assessment place.",
        "the period that the order is to be in force, including the time required for the assessment",
        conditions=("The court or Board makes an assessment order.",),
        definitions=(COURT, BOARD, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.13(2)", "permission", ISSUER,
        "Use Criminal Code Form 48 or Form 48.1 for the assessment order.",
        "An assessment order may be in Form 48 or 48.1",
        conditions=("The court or Board makes an assessment order.",),
        definitions=(COURT, BOARD, ASSESSMENT),
    ),
    rule(
        "672.14(1)", "prohibition", ISSUER,
        "An assessment order may remain in force for at most thirty days under the general rule. Subsection (2) supplies the fitness-specific cap, and subsection (3) authorizes a sixty-day order in compelling circumstances.",
        "An assessment order shall not be in force for more than thirty days",
        conditions=("The court or Board makes an assessment order.",),
        definitions=(COURT, BOARD, ASSESSMENT),
    ),
    rule(
        "672.14(2)", "prohibition", ISSUER,
        "For a fitness assessment, the ordinary cap is five days excluding holidays and necessary travel to and from the assessment place. If the accused and prosecutor agree, a longer period may be set up to thirty days. Subsection (3) supplies a separate compelling-circumstances power.",
        "five days, excluding holidays and the time required for the accused to travel",
        conditions=("The order is to determine whether the accused is unfit to stand trial.",),
        overrides=(
            edge(
                "exception", "five-day limit on assessment orders to determine fitness",
                "unless the accused and the prosecutor agree to a longer period not exceeding thirty days",
                "The agreed longer period remains subject to the thirty-day ceiling. Subsection (3) is a separate derogation.",
            ),
        ),
        definitions=(COURT, BOARD, ACCUSED, ASSESSMENT, UNFIT, PROSECUTOR),
    ),
    rule(
        "672.14(3)", "power", ISSUER,
        "Make an assessment order that remains in force for sixty days if satisfied that compelling circumstances warrant it. English uses ‘compelling circumstances’ that warrant the order. French uses exceptional circumstances that require it. Cases turning on that wording are reserved.",
        "a court or Review Board may make an assessment order that remains in force for sixty days",
        conditions=(SIXTY_THRESHOLD,),
        overrides=(
            edge("notwithstanding", "672.14(1)", "Despite subsections (1) and (2)", "One express derogation covers both initial duration caps."),
            edge("notwithstanding", "672.14(2)", "Despite subsections (1) and (2)"),
        ),
        definitions=(COURT, BOARD, ASSESSMENT),
    ),
    rule(
        "672.15(1)", "power", ISSUER,
        "Extend the assessment order for the further period needed to complete the assessment, within subsection (2)’s caps. A court or Board may act on its own motion or on an accused or prosecutor application made during or at the end of the order’s period in force. The express timing words attach to the application. Post-expiry own-motion authority is reserved.",
        "may extend an assessment order, of its own motion or on the application of the accused or the prosecutor",
        conditions=(
            EXTENSION_NEEDED,
            "The court or Board acts of its own motion, or the accused or prosecutor applied during or at the end of the order’s period in force.",
        ),
        overrides=(edge("subjectTo", "672.15(2)", "Subject to subsection (2)"),),
        definitions=(COURT, BOARD, ACCUSED, ASSESSMENT, PROSECUTOR),
    ),
    rule(
        "672.15(2)", "prohibition", ISSUER,
        "Do not extend an assessment order by more than thirty days on any extension or beyond sixty days for the initial order and all extensions together.",
        "No extension of an assessment order shall exceed thirty days",
        conditions=("The court or Board sets an extension under subsection (1).",),
        definitions=(COURT, BOARD, ASSESSMENT),
    ),
    rule(
        "672.16(1)", "prohibition", "the court making an assessment order",
        "Do not detain the accused under the court’s order unless one of paragraphs (a) through (c) applies. Subsection (3) supplies a separate duty to continue specified detention unless the accused makes the statutory showing.",
        "an accused shall not be detained in custody under an assessment order of a court unless",
        conditions=(COURT_ORDER, "None of the custody circumstances in paragraphs (a) through (c) applies."),
        overrides=(
            edge("subjectTo", "672.16(3)", "Subject to subsection (3)"),
            edge(
                "exception", "prohibition on custody under a court assessment order",
                "an accused shall not be detained in custody under an assessment order of a court unless",
                "Any one of paragraphs (a), (b) and (c) lifts this bar. Subsection (3) retains priority.",
            ),
        ),
        definitions=(COURT, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.16(1)(a)", "applicationGate", "the court making an assessment order",
        "The general bar to custody under the court’s assessment order permits custody where the court is satisfied on the evidence that custody is necessary for assessment, or is satisfied on a medical practitioner’s evidence that custody is desirable for assessment and the accused consents.",
        "custody is necessary to assess the accused",
        conditions=(COURT_ORDER, ASSESSMENT_CUSTODY),
        definitions=(COURT, ACCUSED, ASSESSMENT, MEDICAL),
    ),
    rule(
        "672.16(1)(b)", "applicationGate", "the court making an assessment order",
        "Separate custody required for another matter or by another Criminal Code provision satisfies an exception to the general bar to custody under the court’s assessment order.",
        "custody of the accused is required in respect of any other matter or by virtue of any other provision of this Act",
        conditions=(COURT_ORDER, DETENTION_OTHER),
        definitions=(COURT, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.16(1)(c)", "applicationGate", "the court making an assessment order",
        "The prosecutor can satisfy a custody exception after a reasonable chance to show that detention is justified under subsection 515(10). English refers to ‘either of the grounds’ although that subsection now lists three. French refers to its grounds without that qualifier. Cases turning on the mismatch, including reliance solely on paragraph 515(10)(c), are reserved.",
        "the prosecutor, having been given a reasonable opportunity to do so, shows that detention",
        conditions=(COURT_ORDER, "The prosecutor received a reasonable opportunity and showed the justification for detention under subsection 515(10), within the shared scope of the English and French cross-reference."),
        definitions=(COURT, ACCUSED, ASSESSMENT, PROSECUTOR),
    ),
    rule(
        "672.16(1.1)", "prohibition", "the Review Board making an assessment order under section 672.121",
        "Do not detain the accused under the Board’s assessment order unless one of paragraphs (a) through (c) applies.",
        "the accused shall not be detained in custody under the order unless",
        conditions=(BOARD_ORDER, "None of the custody circumstances in paragraphs (a) through (c) applies."),
        overrides=(
            edge(
                "exception", "prohibition on custody under a Review Board assessment order",
                "the accused shall not be detained in custody under the order unless",
                "Any one of the listed paragraphs (a), (b) and (c) lifts this bar.",
            ),
        ),
        definitions=(BOARD, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.16(1.1)(a)", "applicationGate", "the Review Board making an assessment order under section 672.121",
        "A current paragraph 672.54(c) disposition satisfies an exception to the general bar to custody under the Board’s assessment order.",
        "the accused is currently subject to a disposition made under paragraph 672.54(c)",
        conditions=(BOARD_ORDER, "The accused is currently subject to a disposition under paragraph 672.54(c)."),
        definitions=(BOARD, ACCUSED, ASSESSMENT, DISPOSITION),
    ),
    rule(
        "672.16(1.1)(b)", "applicationGate", "the Review Board making an assessment order under section 672.121",
        "The general bar to custody under the Board’s assessment order permits custody where the Board is satisfied on the evidence that custody is necessary for assessment, or is satisfied on a medical practitioner’s evidence that custody is desirable for assessment and the accused consents.",
        "the Review Board is satisfied on the evidence that custody is necessary to assess the accused",
        conditions=(BOARD_ORDER, ASSESSMENT_CUSTODY),
        definitions=(BOARD, ACCUSED, ASSESSMENT, MEDICAL),
    ),
    rule(
        "672.16(1.1)(c)", "applicationGate", "the Review Board making an assessment order under section 672.121",
        "Separate custody required for another matter or by another Criminal Code provision satisfies an exception to the general bar to custody under the Board’s assessment order.",
        "custody of the accused is required in respect of any other matter or by virtue of any other provision of this Act",
        conditions=(BOARD_ORDER, DETENTION_OTHER),
        definitions=(BOARD, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.16(1.2)", "duty", "the Review Board making an assessment order under section 672.121",
        "Require the accused to continue residing at the place specified by a paragraph 672.54(b) disposition, subject to the custody exceptions in paragraphs 672.16(1.1)(b) and (c).",
        "shall require the accused to reside at the same place",
        conditions=(BOARD_ORDER, "A paragraph 672.54(b) disposition requires the accused to reside at a specified place."),
        overrides=(
            edge("subjectTo", "672.16(1.1)(b)", "Subject to paragraphs (1.1)(b) and (c)", "The two listed custody exceptions qualify the specified-residence duty."),
            edge("subjectTo", "672.16(1.1)(c)", "Subject to paragraphs (1.1)(b) and (c)"),
        ),
        definitions=(BOARD, ACCUSED, ASSESSMENT, DISPOSITION),
    ),
    rule(
        "672.16(2)", "permission", ISSUER,
        "Receive medical-practitioner evidence in the form of a written report for the purposes of paragraph (1)(a) or (1.1)(b), if the accused and prosecutor agree.",
        "the evidence of a medical practitioner may be received in the form of a report in writing",
        conditions=("The evidence is for paragraph (1)(a) or (1.1)(b).", CUSTODY_CONSENT),
        definitions=(COURT, BOARD, ACCUSED, MEDICAL, PROSECUTOR),
    ),
    rule(
        "672.16(3)", "duty", ISSUER,
        "For an accused already detained under subsection 515(6) or 522(2), require custody under the same applicable circumstances unless the accused shows that custody is unjustified under that subsection. English expressly identifies the accused as already detained under the cited subsection. French describes detention under the circumstances and conditions of the applicable subsection. Cases in which the French words could apply without existing detention are reserved.",
        "shall order that the accused be detained in custody under the same circumstances",
        conditions=("The accused is already detained under subsection 515(6) or 522(2) in the shared covered case.", "The accused has not shown custody to be unjustified under the applicable subsection."),
        overrides=(
            edge(
                "exception", "duty to continue custody under subsection 515(6) or 522(2) in the assessment order",
                "unless the accused shows that custody is not justified under the terms of that subsection",
                "The showing displaces the continuation duty in this subsection.",
            ),
        ),
        definitions=(COURT, BOARD, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.17", "prohibition", "a decision-maker with authority to make an interim release or detention order under Part XVI or section 679",
        "While a court-issued assessment order is in force, do not make a Part XVI or section 679 interim release or detention order concerning the same charged offence or an included offence.",
        "no order for the interim release or detention of the accused may be made",
        conditions=(CURRENT_ORDER, "The court’s assessment order concerns an accused charged with an offence.", SAME_OFFENCE),
        overrides=(
            edge("exception", "Part XVI", "no order for the interim release or detention of the accused may be made by virtue of Part XVI or section 679", "The bar is on making either kind of order for the same or included offence while the court’s assessment order is in force."),
            edge("exception", "679", "no order for the interim release or detention of the accused may be made by virtue of Part XVI or section 679"),
        ),
        definitions=(COURT, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.18", "power", "the court dealing with a live court-issued assessment order",
        "On cause shown by the prosecutor or accused, vary the operative assessment order’s conditions respecting the accused’s interim release or detention in the way the court considers appropriate. French frames the showing as demonstrating the necessity of the variation. Cases turning on that wording are reserved.",
        "the court may vary the terms of the order respecting the interim release or detention of the accused",
        conditions=(CURRENT_ORDER, "The accused or prosecutor shows cause for varying the interim-release or detention terms."),
        definitions=(COURT, ACCUSED, ASSESSMENT, PROSECUTOR),
    ),
    rule(
        "672.19", "prohibition", ISSUER,
        "English prohibits an assessment order directing any psychiatric or other treatment of the accused or directing the accused to submit to treatment. French expressly adds ‘sans son consentement’. Both prohibit those directions without the accused’s consent. Consent-dependent cases are reserved. Treatment powers in other provisions have their own requirements.",
        "No assessment order may direct that psychiatric or any other treatment of the accused be carried out",
        conditions=("The contemplated direction would be in an assessment order and would direct treatment of the accused or direct the accused to submit to treatment. The shared prohibition covers such directions without the accused’s consent.",),
        definitions=(COURT, BOARD, ACCUSED, ASSESSMENT),
    ),
    rule(
        "672.191", "duty", "the accused",
        "Appear before the court or Review Board that made the assessment order as soon as practicable after completion, and by the last day of the order’s period in force. The French text requires appearance before the period expires. Cases turning on the difference between the last calendar day and expiry are reserved.",
        "as soon as practicable after the assessment is completed and not later than the last day",
        conditions=("A court or Board made the assessment order in respect of the accused.", ASSESSMENT_FINISHED),
        definitions=(ACCUSED, COURT, BOARD, ASSESSMENT),
    ),
]

COMBINATIONS = [
    ("CC-672.12-1", "672.12(2)", "subjectTo"),
    ("CC-672.12-1", "672.12(3)", "subjectTo"),
    ("CC-672.14-2", "five-day limit on assessment orders to determine fitness", "exception"),
    ("CC-672.14-3", "672.14(1)", "notwithstanding"),
    ("CC-672.14-3", "672.14(2)", "notwithstanding"),
    ("CC-672.15-1", "672.15(2)", "subjectTo"),
    ("CC-672.16-1", "672.16(3)", "subjectTo"),
    ("CC-672.16-1", "prohibition on custody under a court assessment order", "exception"),
    ("CC-672.16-1.1", "prohibition on custody under a Review Board assessment order", "exception"),
    ("CC-672.16-1.2", "672.16(1.1)(b)", "subjectTo"),
    ("CC-672.16-1.2", "672.16(1.1)(c)", "subjectTo"),
    ("CC-672.16-3", "duty to continue custody under subsection 515(6) or 522(2) in the assessment order", "exception"),
    ("CC-672.17", "Part XVI", "exception"),
    ("CC-672.17", "679", "exception"),
]

GOLDEN_KINDS = [
    ("court_assessment_power", "CC-672.11", "power"),
    ("board_assessment_power", "CC-672.121", "power"),
    ("content_duty", "CC-672.13-1-b", "duty"),
    ("form_permission", "CC-672.13-2", "permission"),
    ("assessment_custody_duty", "CC-672.16-3", "duty"),
    ("new_release_order_bar", "CC-672.17", "prohibition"),
    ("assessment_variation_power", "CC-672.18", "power"),
    ("assessment_treatment_bar", "CC-672.19", "prohibition"),
    ("completion_appearance_duty", "CC-672.191", "duty"),
]

GOLDEN_CONDITIONS = [
    ("court_stay_verdict", "CC-672.11-e", UNFIT_VERDICT),
    ("board_report_alternative", "CC-672.121-b-i", REPORT_MISSING),
    ("board_year_alternative", "CC-672.121-b-ii", ASSESSMENT_STALE),
    ("board_transfer_alternative", "CC-672.121-b-iii", INTERPROVINCIAL),
    ("sixty_day_exception", "CC-672.14-3", SIXTY_THRESHOLD),
    ("extension_necessity", "CC-672.15-1", EXTENSION_NEEDED),
    ("board_matters_distinct", "CC-672.16-1.1-c", DETENTION_OTHER),
    ("medical_report_agreement", "CC-672.16-2", CUSTODY_CONSENT),
    ("bail_offence_scope", "CC-672.17", SAME_OFFENCE),
    ("completion_event", "CC-672.191", ASSESSMENT_FINISHED),
]

def load_operating_sections(xml_path):
    root = ET.parse(xml_path).getroot()
    body = root.find("Body")
    if body is None or root.get("{http://justice.gc.ca/lims}pit-date") != "2026-07-18":
        raise ValueError(f"Missing operative Criminal Code Body or wrong source pin in {xml_path}")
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
    dates = dict(zip(SCOPE, SOURCE_DATES, strict=True))
    for label, date in dates.items():
        if sections[label].get("{http://justice.gc.ca/lims}inforce-start-date") != date:
            raise ValueError(f"Incorrect source version for section {label} in {xml_path}")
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
        "-- Claim #1442, parent stmt-1ef89170. Criminal Code ss. 672.11–672.191.",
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
