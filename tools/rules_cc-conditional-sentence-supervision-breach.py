#!/usr/bin/env python3
"""Check and render Criminal Code ss. 742.6 and 742.7 for claim #1466."""

import json
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree

from accounting import find_labelled


ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-conditional-sentence-supervision-breach"
MODULE = "CcConditionalSentenceSupervisionBreach"
SCOPE = ("742.6", "742.7")
LIMS = "{http://justice.gc.ca/lims}"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
EXPORT = ROOT / "results" / f"{BLOCK}-rules.json"
COURT = "CC-716-COURT"
AG = "CC-2-AG"
ACCUSED = "CC-716-ACCUSED"
PEACE = "CC-2-PO"
CHANGE = "CC-742-CHANGE"
OPTIONAL = "CC-742-OPTIONAL-CONDITIONS"
SUPERVISOR = "CC-742-SUPERVISOR"
EXTERNAL = {
    "cc-foundations-general": {AG: "FoundationsGeneral.rule_CC_2_AG.id"},
    "cc-assaults": {PEACE: "CcAssaults.rule_CC_2_PO.id"},
    "cc-sentencing-procedure-commencement": {
        COURT: "SentencingProcedureCommencement.rule_CC_716_COURT.id",
        ACCUSED: "SentencingProcedureCommencement.rule_CC_716_ACCUSED.id",
    },
    "cc-conditional-sentence-eligibility": {
        CHANGE: "CcConditionalSentenceEligibility.rule_CC_742_CHANGE.id",
        OPTIONAL: "CcConditionalSentenceEligibility.rule_CC_742_OPTIONAL_CONDITIONS.id",
        SUPERVISOR: "CcConditionalSentenceEligibility.rule_CC_742_SUPERVISOR.id",
    },
}
PROVIDERS = ("FoundationsGeneral", "CcAssaults", "SentencingProcedureCommencement",
             "CcConditionalSentenceEligibility")
COURT_ACTOR = "the court determining the alleged breach"
PROCEDURE = "the authority applying the conditional sentence breach procedure"
SENTENCE_ACCOUNT = "the authority calculating time served under the conditional sentence order"
ALLEGATION = "A breach of a condition of a conditional sentence order is alleged."
PROVEN = ("On a balance of probabilities, the court is satisfied that the offender breached a condition "
          "without reasonable excuse, which the offender has the burden to prove.")
FAVOURABLE = ("The allegation was withdrawn or dismissed, or the offender was found to have had a "
              "reasonable excuse for the breach.")
CHOSE_PARTIAL = "The court chooses the suspension-and-custody disposition in paragraph 742.6(9)(c)."
CREDIT_CALCULATION = {
    "add": [
        {"var": "suspendedDurationDays"},
        {"rate": ["1/2", {"var": "runningDetentionDaysUnder5156"}]},
    ],
}


def rule(provision, kind, actor, statement, quote, *, limb=None, conditions=(), overrides=(),
         definitions=(), amounts=(), formula=None):
    designation = provision.replace("(", "-").replace(")", "")
    identifier = f"CC-{designation}-{limb}" if limb else f"CC-{designation}"
    return {
        "id": identifier, "provision": provision, "section": provision.partition("(")[0],
        "kind": kind, "actor": actor, "statement": statement, "conditions": list(conditions),
        "overrides": list(overrides), "quote": quote, "defLinks": list(definitions),
        "amounts": list(amounts), "formula": formula,
    }


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


DATA = [
    rule(
        "742.6(1)(a)", "applicationGate", PROCEDURE,
        "For proceedings under section 742.6, apply the Parts XVI and XVIII provisions about compelling "
        "an accused to appear before a justice with the necessary modifications. For these proceedings, "
        "read a reference in those Parts to committing an offence as a reference to breaching a condition of a "
        "conditional sentence order. Paragraph (c) supplies an express special commencement rule.",
        "committing an offence shall be read as a reference to breaching a condition of a conditional sentence order",
        conditions=("Proceedings are under section 742.6.",),
        overrides=(
            edge("deeming", "references in Parts XVI and XVIII to committing an offence",
                 "shall be read as a reference to breaching a condition of a conditional sentence order"),
        ),
        definitions=(ACCUSED,),
    ),
    rule(
        "742.6(1)(b)", "applicationGate", "the authority exercising breach arrest powers",
        "For arrest for breach of a conditional sentence condition, apply the powers of arrest for "
        "an indictable offence with the necessary modifications. Subsection 495(2) does not apply.",
        "the powers of arrest for breach of a condition are those that apply to an indictable offence",
        conditions=(ALLEGATION,),
        overrides=(edge("exception", "495(2)", "subsection 495(2) does not apply"),),
    ),
    rule(
        "742.6(1)(c)", "applicationGate", PROCEDURE,
        "Despite paragraph (a), an alleged-breach proceeding is commenced on issuance of the arrest "
        "warrant for the allegation, arrest without warrant for the allegation, or compelling the "
        "offender's appearance under paragraph (d).",
        "despite paragraph (a), if an allegation of breach of condition is made, the proceeding is commenced by",
        conditions=(ALLEGATION, "One of the three alternative events in subparagraphs (i) to (iii) has occurred."),
        overrides=(edge("notwithstanding", "742.6(1)(a)", "despite paragraph (a)"),),
    ),
    rule(
        "742.6(1)(c)(i)", "applicationGate", PROCEDURE,
        "Issuing a warrant for the offender's arrest for the alleged breach is one way to commence the proceeding.",
        "the issuance of a warrant for the arrest of the offender for the alleged breach",
        conditions=(ALLEGATION, "An arrest warrant for the offender has been issued for this allegation."),
    ),
    rule(
        "742.6(1)(c)(ii)", "applicationGate", PROCEDURE,
        "Arresting the offender without a warrant for the alleged breach is one way to commence the proceeding.",
        "the arrest without warrant of the offender for the alleged breach",
        conditions=(ALLEGATION, "The offender has been arrested without warrant for this allegation."),
    ),
    rule(
        "742.6(1)(c)(iii)", "applicationGate", PROCEDURE,
        "Compelling the offender's appearance under paragraph (d) is one way to commence the proceeding.",
        "the compelling of the offender’s appearance in accordance with paragraph (d)",
        conditions=(ALLEGATION, "The offender's appearance is compelled under paragraph (d)."),
    ),
    rule(
        "742.6(1)(d)", "power", "the authority who can compel appearance under the adapted provisions",
        "If the offender is already detained or before a court, that offender's appearance may be "
        "compelled under the provisions identified by paragraph (a).",
        "the offender’s appearance may be compelled under the provisions referred to in paragraph (a)",
        conditions=("The offender is already detained or before a court.",),
        definitions=(COURT,),
    ),
    rule(
        "742.6(1)(e)", "power", "the arresting peace officer, a judge or a justice",
        "After an arrest for the alleged breach, the peace officer who made that arrest, a judge "
        "or a justice may release the offender. Subsection (2) addresses section 515 release where "
        "the offender is detained on the allegation. The current wording applies from December 18, 2019.",
        "the peace officer who makes the arrest or a judge or justice may release the offender",
        limb="RELEASE", conditions=("The offender has been arrested for the alleged breach.",),
        definitions=(PEACE,),
    ),
    rule(
        "742.6(1)(e)", "power", "the authority who can compel appearance under the adapted provisions",
        "After an arrest for the alleged breach, the offender's appearance may be compelled under "
        "the provisions identified by paragraph (a). The current wording applies from December 18, 2019.",
        "the offender’s appearance may be compelled under the provisions referred to in paragraph (a)",
        limb="APPEARANCE", conditions=("The offender has been arrested for the alleged breach.",),
    ),
    rule(
        "742.6(1)(f)", "power",
        "a judge of a superior court of criminal jurisdiction, a judge of a court of criminal jurisdiction, or a justice of the peace",
        "Any judge of a superior court of criminal jurisdiction, judge of a court of criminal "
        "jurisdiction or justice of the peace may issue the breach arrest warrant, regardless of "
        "which court, judge or justice sentenced the offender. This paragraph is the January 14, 2023 "
        "replacement under S.C. 2022, c. 17, subsection 49(1). Earlier paragraph (f) named the same issuer "
        "classes and separately applied the earlier telewarrant rules with necessary modifications, treating "
        "breach as an indictable offence for issuance. Consult the prior version where it is applicable.",
        "may issue a warrant to arrest no matter which court, judge or justice sentenced the offender",
        conditions=(ALLEGATION,),
        definitions=(COURT,),
    ),
    rule(
        "742.6(1.1)", "power",
        "an issuer authorized under paragraph 742.6(1)(f)",
        "An authorized issuer may issue the paragraph (1)(f) warrant by telecommunication. The "
        "warrant-issuance provisions in section 487.1 apply with necessary modifications. This "
        "authority was added by S.C. 2022, c. 17, subsection 49(2) on January 14, 2023. Section 76 applies the "
        "amendment to proceedings ongoing on that date, subject to sections 77 and 78. Section 77(1) preserves "
        "prior law for specified earlier warrants and authorizations and qualifying unresolved applications, "
        "including qualifying instruments issued on or after commencement on those applications. "
        "Whether any older breach warrant or application is saved depends on that statutory class.",
        "A warrant may be issued under paragraph (1)(f) by a means of telecommunication",
        conditions=("The warrant is within paragraph (1)(f).",
                    "The current authority applies from January 14, 2023, including ongoing proceedings subject to "
                    "sections 77 and 78 of S.C. 2022, c. 17."),
    ),
    rule(
        "742.6(2)", "applicationGate", "the authority determining interim release under section 515",
        "For section 515, subsection 515(6) governs release from custody of an offender detained "
        "on the basis of the alleged breach of a conditional sentence condition.",
        "the release from custody of an offender who is detained on the basis of an alleged breach",
        conditions=("The offender is detained on the basis of the alleged breach of a condition of "
                    "a conditional sentence order.",),
    ),
    rule(
        "742.6(3)", "duty", "the court hearing the alleged breach",
        "Begin the hearing within 30 days after the offender's arrest or being compelled to appear "
        "under paragraph (1)(d), as applicable, or as soon as practicable after that period. "
        "Warrant issuance alone is not one of these hearing triggers. French includes both trigger "
        "alternatives in the subsection text without separate paragraph labels.",
        "shall be commenced within thirty days, or as soon thereafter as is practicable",
        conditions=(ALLEGATION, "The offender was arrested or their appearance was compelled under paragraph (1)(d)."),
        definitions=(COURT,), amounts=(("ordinary hearing commencement deadline in days", 30, 1),),
    ),
    rule(
        "742.6(3.1)", "applicationGate", "a court having jurisdiction to hear the allegation",
        "The allegation may be heard by a court having jurisdiction in the place of alleged breach "
        "or the place where the offender is found, arrested or held in custody. Subsection (3.2) "
        "separately limits use of the latter venue when it is outside the province of alleged breach.",
        "the place where the breach is alleged to have been committed or the offender is found, arrested or in custody",
        conditions=(ALLEGATION, "The court has jurisdiction to hear the allegation in one of the specified places."),
        definitions=(COURT,),
    ),
    rule(
        "742.6(3.2)", "prohibition", "the authority instituting the breach proceeding in the other province",
        "If the offender is found, arrested or in custody outside the province of alleged breach, "
        "no proceeding for that breach may be instituted at that place without consent of the "
        "Attorney General of the province of alleged breach, or consent of the Attorney General "
        "of Canada if the underlying proceedings were instituted by or on behalf of that Attorney "
        "General. English expressly joins the branches by 'or' and refers to institution there. "
        "French states the consent routes without that connective and refers to proceeding before "
        "the local court. Reserve outcomes turning on cumulative consent or the procedural step.",
        "no proceedings in respect of that breach shall be instituted in that place without",
        conditions=("The offender is found, arrested or held in custody outside the province of alleged breach.",
                    "The proceedings would be instituted in that other place.",
                    "No consent meeting the applicable provincial or qualified federal route has been obtained."),
        overrides=(
            edge("exception", "institution of the alleged-breach proceeding in the out-of-province venue",
                 "no proceedings in respect of that breach shall be instituted in that place without",
                 "The following branches specify the required consent, with the federal branch tied to "
                 "who instituted the original proceeding."),
        ),
        definitions=(AG,),
    ),
    rule(
        "742.6(3.3)", "power", "the judge hearing the allegation",
        "A judge may adjourn the hearing for a reasonable period at any time during the hearing of "
        "the alleged breach.",
        "A judge may, at any time during a hearing of an allegation of breach of condition, adjourn the hearing for a reasonable period",
        conditions=("The hearing of the allegation is underway.",),
    ),
    rule(
        "742.6(4)", "duty", "the party advancing an allegation of breach",
        "The allegation requires a written report from the supervisor, with signed witness "
        "statements included where appropriate. French describes the allegation as established "
        "on the basis of the report. The court's separate merits determination and proof standard "
        "under subsection (9) remain in place.",
        "must be supported by a written report of the supervisor",
        conditions=(ALLEGATION,),
        definitions=(SUPERVISOR,),
    ),
    rule(
        "742.6(5)", "applicationGate", "the party intending to produce the supervisor's report",
        "The statutory notice-and-copy prerequisite to admitting the report is reasonable notice "
        "and a copy given before the hearing. English names the offender and states that the report "
        "is admissible if the prerequisite is met. French names the opposing party and expresses "
        "notice of intention to produce as a necessary condition. Reserve outcome-sensitive "
        "differences and other applicable rules of admissibility.",
        "has, before the hearing, given the offender reasonable notice and a copy of the report",
        conditions=("The party intending to produce the report gave the offender reasonable notice and a "
                    "copy before the hearing, read with the French recipient and notice wording.",),
    ),
    rule(
        "742.6(8)", "permission", "the offender",
        "With leave of the court, the offender may require the supervisor or a witness whose signed "
        "statement is included in the report to attend for cross-examination.",
        "with leave of the court, require the attendance, for cross-examination",
        conditions=("The court grants leave.",
                    "Attendance is sought for the supervisor or a witness whose signed statement is included in the report."),
        definitions=(COURT, SUPERVISOR),
    ),
    rule(
        "742.6(9)", "applicationGate", COURT_ACTOR,
        "The court's disposition powers under paragraphs (a) to (d) require satisfaction on a "
        "balance of probabilities that the offender breached a condition without reasonable excuse. "
        "The offender bears proof of reasonable excuse. A qualifying finding makes the alternatives "
        "available to the court as discretionary dispositions.",
        "on a balance of probabilities, that the offender has without reasonable excuse, the proof of which lies on the offender, breached a condition",
        conditions=(PROVEN,),
        definitions=(COURT,),
    ),
    rule(
        "742.6(9)(a)", "power", COURT_ACTOR,
        "On the qualifying subsection (9) finding, the court may take no action.",
        "take no action",
        conditions=(PROVEN,), definitions=(COURT,),
    ),
    rule(
        "742.6(9)(b)", "power", COURT_ACTOR,
        "On the qualifying subsection (9) finding, the court may change the optional conditions.",
        "change the optional conditions",
        conditions=(PROVEN,), definitions=(COURT, CHANGE, OPTIONAL),
    ),
    rule(
        "742.6(9)(c)", "power", COURT_ACTOR,
        "On the qualifying subsection (9) finding, the court may suspend the conditional sentence "
        "order and give both the custody and resumption directions in subparagraphs (i) and (ii).",
        "suspend the conditional sentence order and direct",
        conditions=(PROVEN,), definitions=(COURT,),
    ),
    rule(
        "742.6(9)(c)(i)", "duty", COURT_ACTOR,
        "If the court chooses the subsection (9)(c) disposition, it directs that the offender "
        "serve a portion of the unexpired sentence in custody.",
        "that the offender serve in custody a portion of the unexpired sentence",
        conditions=(CHOSE_PARTIAL,), definitions=(COURT,),
    ),
    rule(
        "742.6(9)(c)(ii)", "duty", COURT_ACTOR,
        "In the paragraph (c) disposition the court also directs that the conditional sentence "
        "order resume on release from that custody, with or without changes to optional conditions.",
        "that the conditional sentence order resume on the offender’s release from custody",
        conditions=(CHOSE_PARTIAL,), definitions=(COURT, CHANGE, OPTIONAL),
    ),
    rule(
        "742.6(9)(d)", "power", COURT_ACTOR,
        "On the qualifying subsection (9) finding, the court may terminate the conditional sentence "
        "order and order the offender committed to custody until the sentence expires.",
        "terminate the conditional sentence order and direct that the offender be committed to custody until the expiration of the sentence",
        conditions=(PROVEN,), definitions=(COURT,),
    ),
    rule(
        "742.6(10)", "definition", "the Act",
        "The running of the conditional sentence order is suspended from the earliest of warrant "
        "issuance for the alleged breach, warrantless arrest for that alleged breach, or compelling appearance under "
        "paragraph (1)(d) until the determination whether the breach occurred. Subsection (12) "
        "provides for earlier resumption on the specified detention order.",
        "is suspended during the period that ends with the determination of whether a breach of condition had occurred and begins with the earliest of",
        conditions=(ALLEGATION, "At least one of the statutory warrant issue, warrantless arrest or "
                    "paragraph (1)(d) compulsion events has occurred."),
    ),
    rule(
        "742.6(11)", "definition", "the Act",
        "While the order's running is suspended under subsection (10) and the offender is not "
        "detained, the conditions remain applicable, including changes under section 742.4's optional-condition power. "
        "A subsequent breach may be dealt with under section 742.6. French expressly refers to a "
        "subsequent alleged breach. The continuation does not itself establish breach.",
        "the conditions of the order continue to apply, with any changes made to them under section 742.4",
        conditions=("The offender is not detained in custody during the subsection (10) period in question.",),
        definitions=(CHANGE,),
    ),
    rule(
        "742.6(12)", "definition", "the Act",
        "A conditional sentence order referred to in subsection (10) starts running again when an "
        "order is made to detain the offender under subsection 515(6). It continues to run during "
        "detention under that order unless section 742.7 applies.",
        "starts running again on the making of an order to detain the offender in custody under subsection 515(6)",
        conditions=("The running of the conditional sentence order was suspended under subsection (10).",
                    "A subsection 515(6) detention order was made."),
        overrides=(edge("exception", "742.7", "unless section 742.7 applies",
                        "The local suspension described by subsection 742.7(1) operates during actual imprisonment "
                        "on a sentence for another offence. The cited whole section has no single rule target."),),
    ),
    rule(
        "742.6(13)", "applicationGate", "the authority determining earned remission eligibility",
        "Section 6 of the Prisons and Reformatories Act does not apply to detention under subsection 515(6).",
        "Section 6 of the Prisons and Reformatories Act does not apply to the period of detention",
        conditions=("The offender is detained in custody under subsection 515(6).",),
        overrides=(edge("exception", "section 6 of the Prisons and Reformatories Act", "does not apply"),),
    ),
    rule(
        "742.6(14)", "power", COURT_ACTOR,
        "Despite subsection (10), if execution of the warrant was unreasonably delayed, the court may "
        "at any time order that an appropriate part or all of the issuance-to-execution period count as "
        "time served under the conditional sentence order in the interests of justice, except a period "
        "already so deemed under subsection (15).",
        "any period between the issuance and execution of the warrant that it considers appropriate in the interests of justice is deemed to be time served",
        conditions=("There was unreasonable delay in executing the warrant.",
                    "The court considers the claimed period appropriate in the interests of justice.",
                    "Subsection (15) has not already deemed that period served."),
        overrides=(
            edge("notwithstanding", "742.6(10)", "Despite subsection (10)"),
            edge("deeming", "time served under the conditional sentence order",
                 "is deemed to be time served under the conditional sentence order"),
            edge("exception", "742.6(15)", "unless the period has been so deemed under subsection (15)"),
        ),
        definitions=(COURT,),
    ),
    rule(
        "742.6(15)", "definition", SENTENCE_ACCOUNT,
        "On withdrawal or dismissal of the allegation, or a finding of reasonable excuse, deem as "
        "time served the total of the suspended duration and, if subsection (12) applies, half of "
        "the period in which the conditional sentence order was actually running while the offender "
        "was detained under that subsection's order. The half is additional to the running period "
        "already served. The formula gives the additional deemed time in days using the established "
        "statutory periods. Use zero for the running-detention component when subsection (12) does not "
        "apply. It does not determine calendar boundaries or rounding.",
        "the sum of the following periods is deemed to be time served under the conditional sentence order",
        conditions=(FAVOURABLE,),
        overrides=(
            edge("deeming", "time served under the conditional sentence order",
                 "is deemed to be time served under the conditional sentence order"),
        ),
        amounts=(("share of running detention additionally deemed served", 1, 2),),
        formula=CREDIT_CALCULATION,
    ),
    rule(
        "742.6(16)", "power", COURT_ACTOR,
        "On a balance-of-probabilities finding of breach without reasonable excuse, for which the "
        "offender bears proof of excuse, the court may in exceptional cases and in the interests of "
        "justice deem all or part of the subsection (10) suspended period served under the order. "
        "Subsection (17) supplies mandatory considerations for exercising this discretion.",
        "in exceptional cases and in the interests of justice, order that some or all of the period of suspension",
        conditions=(PROVEN, "The case is exceptional and the order would serve the interests of justice."),
        overrides=(
            edge("deeming", "time served under the conditional sentence order",
                 "is deemed to be time served under the conditional sentence order"),
        ),
        definitions=(COURT,),
    ),
    rule(
        "742.6(17)", "duty", COURT_ACTOR,
        "In exercising discretion under subsection (16), the court must consider the factors in "
        "paragraphs (a) to (c). The provision specifies considerations rather than requiring any "
        "particular finding on those factors.",
        "In exercising its discretion under subsection (16), a court shall consider",
        conditions=("The court exercises discretion under subsection (16).",), definitions=(COURT,),
    ),
    rule(
        "742.6(17)(a)", "duty", COURT_ACTOR,
        "In exercising subsection (16) discretion the court must consider the circumstances and "
        "seriousness of the breach.",
        "the circumstances and seriousness of the breach",
        conditions=("The court exercises discretion under subsection (16).",), definitions=(COURT,),
    ),
    rule(
        "742.6(17)(b)", "duty", COURT_ACTOR,
        "In exercising subsection (16) discretion the court must consider whether refusing the "
        "order would cause undue hardship to the offender based on the person's circumstances.",
        "whether not making the order would cause the offender undue hardship",
        conditions=("The court exercises discretion under subsection (16).",), definitions=(COURT,),
    ),
    rule(
        "742.6(17)(c)", "duty", COURT_ACTOR,
        "In exercising subsection (16) discretion the court must consider how long the offender "
        "remained subject to conditions while the order's running was suspended and whether they "
        "complied with those conditions during that time.",
        "whether the offender complied with those conditions during that period",
        conditions=("The court exercises discretion under subsection (16).",), definitions=(COURT,),
    ),
    rule(
        "742.7(1)", "definition", "the Act",
        "A conditional sentence order stops running during the period of actual imprisonment on "
        "a sentence for another offence, regardless of when that other offence was committed.",
        "the running of the conditional sentence order is suspended during the period of imprisonment for that other offence",
        conditions=("The offender is subject to a conditional sentence order.",
                    "The offender is imprisoned as a result of a sentence for another offence."),
    ),
    rule(
        "742.7(2)", "duty", "the authority determining how the custody is to be served",
        "If the court orders custody under paragraph 742.6(9)(c) or (d), that custody must be "
        "served consecutively to any prison period the offender was serving when the order was "
        "made, unless the court considers consecutive service contrary to the interests of justice.",
        "be served consecutively to any other period of imprisonment that the offender is serving when that order is made",
        conditions=("A paragraph 742.6(9)(c) or (d) order commits the offender to custody.",
                    "The offender is serving another period of imprisonment when the order is made."),
        overrides=(
            edge("exception", "consecutive service of the breach custody",
                 "unless the court considers that it would not be in the interests of justice"),
        ),
        definitions=(COURT,),
    ),
    rule(
        "742.7(3)", "definition", "the Act",
        "When the offender is serving both the subsection (2) custodial period and another prison "
        "period, deem them one imprisonment sentence for Code section 743.1 and Corrections and "
        "Conditional Release Act section 139 only. French directly joins the identified periods "
        "in the deeming clause. Reserve outcomes turning on disputed cross-sentence timing.",
        "be deemed to constitute one sentence of imprisonment",
        conditions=("The offender is serving both the subsection (2) custodial period and another period of imprisonment.",),
        overrides=(
            edge("deeming", "one sentence of imprisonment for section 743.1 and Corrections and Conditional Release Act section 139",
                 "be deemed to constitute one sentence of imprisonment"),
        ),
    ),
    rule(
        "742.7(4)", "definition", "the Act",
        "Any portion of the conditional sentence order to be served in the community starts "
        "running again upon release from prison on parole, statutory release, earned remission "
        "or sentence expiry. The subsection does not supply the permission for those release routes.",
        "resumes upon the release of the offender from prison on parole, on statutory release, on earned remission, or at the expiration of the sentence",
        conditions=("A period of the conditional sentence order is to be served in the community.",
                    "The offender is released from prison on parole, statutory release, earned remission or sentence expiry."),
    ),
]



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


def load_body(path, *, french):
    root = ElementTree.parse(path).getroot()
    rows = {label: [section for section in root.findall("Body/Section") if section.findtext("Label") == label]
            for label in SCOPE}
    if any(len(nodes) != 1 for nodes in rows.values()):
        raise ValueError(f"Expected exactly one Body provision per scoped section in {path}")
    if any(section.findtext("Label") in SCOPE for section in root.findall(".//Schedule//Section")):
        raise ValueError(f"Unexpected prospective parallel provision in {path}")
    body = {label: nodes[0] for label, nodes in rows.items()}
    dates = {"742.6": "2008-05-29", "742.6(1)(e)": "2019-12-18",
             "742.6(1)(f)": "2023-01-14", "742.6(1.1)": "2023-01-14", "742.7": "2004-04-22"}
    for designation, date in dates.items():
        if provision_node(body, designation).get(LIMS + "inforce-start-date") != date:
            raise ValueError(f"Unexpected source start date for {designation} in {path}")
    combined = [child for child in body["742.6"].findall("Subsection")
                if child.findtext("Label") in ("(6) and (7)", "(6) et (7)")]
    expected = "[Abrogés" if french else "[Repealed"
    if len(combined) != 1 or expected not in text_of(combined[0]):
        raise ValueError(f"Unexpected subsection 742.6(6)/(7) repeal marker in {path}")
    anchors = {"742.6(3)": "trente jours" if french else "thirty days",
               "742.6(15)(b)": "la moitié" if french else "one half"}
    for designation, phrase in anchors.items():
        if phrase not in text_of(provision_node(body, designation)):
            raise ValueError(f"Missing numerical anchor in {path}, {designation}")
    hearing = provision_node(body, "742.6(3)")
    expected = "l’arrestation du délinquant" if french else "the offender’s arrest"
    if expected not in text_of(hearing):
        raise ValueError(f"Missing arrest hearing trigger in {path}")
    if (not hearing.findall("Paragraph")) != french:
        raise ValueError(f"Unexpected hearing-paragraph structure in {path}")
    return body


def check():
    sources = [load_body(SOURCE / source, french=french)
               for source, french in (("eng/acts/C-46.xml", False), ("fra/lois/C-46.xml", True))]
    if {item["section"] for item in DATA} != set(SCOPE):
        raise ValueError("Incomplete operative breach procedure scope")
    if len({lean_id(item["id"]) for item in DATA}) != len(DATA):
        raise ValueError("Duplicate rule identifier")
    provisions = {item["provision"] for item in DATA}
    available = set()
    for block, links in EXTERNAL.items():
        records = json.loads((ROOT / "results" / f"{block}-rules.json").read_text(encoding="utf-8"))
        if not links.keys() <= {item["id"] for item in records if item["kind"] == "definition"}:
            raise ValueError(f"Missing linked definition in {block}")
        available.update(links)
    for item in DATA:
        english, french = [provision_node(source, item["provision"]) for source in sources]
        if not text_of(french):
            raise ValueError(f"Missing French text for {item['id']}")
        operative = text_of(english)
        if item["quote"] not in operative:
            raise ValueError(f"Quote missing from its active English provision: {item['id']}")
        for named in item["overrides"]:
            if named["words"] not in operative:
                raise ValueError(f"Override words missing from active English provision: {item['id']}")
            named["targetEncoded"] = named["target"] in provisions
        if set(item["defLinks"]) - available:
            raise ValueError(f"Unresolved definition link for {item['id']}")


def render():
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py. Do not edit by hand.",
        "-- Criminal Code ss. 742.6 and 742.7. Claim #1466, statement hash stmt-eaea42af.",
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
        amounts = ", ".join(f"({lean_str(label)}, ⟨{num}, {den}⟩)" for label, num, den in item["amounts"])
        if item["formula"] is not None:
            suspended, detention = item["formula"]["add"]
            ratio, days = detention["rate"]
            factor = Fraction(ratio)
            lines.append(
                f'    formula := some (.add (.var {lean_str(suspended["var"])}) '
                f'(.rate ⟨{factor.numerator}, {factor.denominator}⟩ (.var {lean_str(days["var"])}))),'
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
        "def additionalCredit (suspended runningDetention : Amount) : Amount :=",
        '  evalExpr [("suspendedDurationDays", suspended), ("runningDetentionDaysUnder5156", runningDetention)]',
        "    (rule_CC_742_6_15.formula.getD (.lit (Amount.ofInt 0)))",
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ])
    lines.extend([
        "theorem separate_credit_and_restart_edges :",
        '  edgeExists rules "CC-742.6-12" "742.7" .exception = true ∧',
        '  edgeExists rules "CC-742.6-14" "742.6(15)" .exception = true := by decide',
        "",
        "theorem hearing_anchor_is_thirty_days :",
        '  rule_CC_742_6_3.amounts = [("ordinary hearing commencement deadline in days", ⟨30, 1⟩)] := by decide',
        "",
        "theorem credit_of_four_suspended_and_ten_running :",
        "  amountEq (additionalCredit ⟨4, 1⟩ ⟨10, 1⟩) ⟨9, 1⟩ = true := by decide",
        "",
        "theorem credit_of_seven_suspended_without_running :",
        "  amountEq (additionalCredit ⟨7, 1⟩ ⟨0, 1⟩) ⟨7, 1⟩ = true := by decide",
        "",
        "theorem credit_of_fractional_running_period :",
        "  amountEq (additionalCredit ⟨7, 1⟩ ⟨1, 1⟩) ⟨15, 2⟩ = true := by decide",
        "",
        f"end CaLaw.Rules.{MODULE}",
        "",
    ])
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    check()
    render()
    EXPORT.write_text(json.dumps(DATA, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [edge for item in DATA for edge in item["overrides"]]
    kinds = dict(sorted(Counter(item["kind"] for item in DATA).items()))
    print(f"C-46 {BLOCK}: {len(DATA)} rules {kinds}; {len(edges)} edges with "
          f"{sum(edge['targetEncoded'] for edge in edges)} internal; "
          f"{sum(len(item['defLinks']) for item in DATA)} definition links; "
          f"{sum(len(item['conditions']) for item in DATA)} prose conditions; "
          "one typed arithmetic expression; five Lean golden checks")
    print("all bilingual designation, threshold, commencement, repeal, quote, override-words and scope checks pass")


if __name__ == "__main__":
    main()
