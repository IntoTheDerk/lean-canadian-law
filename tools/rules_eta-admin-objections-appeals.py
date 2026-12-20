#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual second-reading subagent)
"""Rules layer: Excise Tax Act (E-15), block eta-admin-objections-appeals:
Part IX, Division VIII, Subdivision D (ss. 301-312) — objections to
assessments (s. 301), appeals to the Tax Court on reassessment after
objection (s. 302), extensions of time by the Minister (s. 303) and by
the Tax Court for objections (s. 304) and appeals (s. 305), appeals to
the Tax Court (s. 306) and limitations on appeals (s. 306.1), institution
of appeals and notice to the Commissioner (ss. 307-308), disposition of
appeals (s. 309), references to the Tax Court (s. 310), references of
common questions to the Tax Court (s. 311), and statutory recovery rights
only (s. 312).

Block id: eta-admin-objections-appeals. Claim issue #1190 (Ref #883).
Statement hash: stmt-fba45961.
Source: E-15.xml (EN and FR), lims:pit-date 2026-10-29.

Inventory: 13 live sections in ss. 301-312, containing 48 subsections/sections
total, of which 2 are repealed (s. 308(2), s. 309(2)), yielding 46 live
operative rules. No closed-form arithmetic amount formulas appear in
Subdivision D (the $6,000,000 figure in s. 301(1)(b) is a threshold condition
for specified-person status, encoded in `amounts`).

Run: python3 tools/rules_eta-admin-objections-appeals.py
Then: lake build CaLaw.Rules.EtaAdminObjectionsAppeals
"""

import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_PATH = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "E-15.xml")
CHAPTER = "E-15"
BLOCK = "eta-admin-objections-appeals"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaAdminObjectionsAppeals.lean")
NAMESPACE = "CaLaw.Rules.EtaAdminObjectionsAppeals"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def norm_text(s: str) -> str:
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([.,;:])", r"\1", s)
    return s


def load_section_texts():
    tree = ET.parse(XML_PATH)
    root = tree.getroot()
    body = root.find("Body")
    texts = {}
    for sec in body.findall(".//Section"):
        lbl_el = sec.find("Label")
        if lbl_el is None or not lbl_el.text:
            continue
        lbl = lbl_el.text.strip()
        if lbl not in texts:
            texts[lbl] = norm_text(" ".join(sec.itertext()))
    return texts


def load_structural_labels():
    with open(CACHE, encoding="utf-8") as f:
        cache = json.load(f)
    for act in cache["en-acts"]:
        if act["chapter"] == CHAPTER:
            return {s["label"] for s in act["sections"]}
    raise RuntimeError(f"Chapter {CHAPTER} not found in cache.json")


def rule(
    rid, section, provision, kind, subject, statement,
    conditions=(), exceptions=(), amounts=(), overrides=(),
    quote="", def_links=(),
):
    return {
        "id": rid,
        "section": section,
        "provision": provision,
        "kind": kind,
        "subject": subject,
        "statement": statement,
        "conditions": list(conditions),
        "exceptions": list(exceptions),
        "amounts": [list(a) for a in amounts],
        "overrides": [
            {"kind": k, "target": t, "words": w, "targetEncoded": False}
            for (k, t, w) in overrides
        ],
        "quote": quote,
        "defLinks": list(def_links),
    }


DATA = [
    # --- s. 301: Objections to Assessment ---
    rule(
        "AOA-301-1", "301", "301(1)", "definition",
        "person assessed for net tax, a payable or remittable amount, or a rebate for a reporting period",
        'Defines "specified person" for the purposes of s. 301 in respect of an assessment or a notice of objection to the assessment: a person is a specified person if (a) the person was a listed financial institution described in any of subparagraphs 149(1)(a)(i) to (x) during that reporting period; or (b) the person was not a charity during that reporting period and the person’s threshold amounts under s. 249(1) exceed $6,000,000 for both the fiscal year including the reporting period and the previous fiscal year.',
        conditions=[
            "An assessment is issued to the person in respect of net tax for a reporting period, an amount (other than net tax) that became payable or remittable during a reporting period, or a rebate of an amount paid or remitted during a reporting period",
            "(a) The person was a listed financial institution described in any of subparagraphs 149(1)(a)(i) to (x) during that reporting period; OR (b) the person was not a charity during that reporting period and the person's threshold amounts under subsection 249(1) exceed $6 million for both the fiscal year that includes the reporting period and the previous fiscal year",
        ],
        amounts=[("specifiedPersonThreshold", 6000000, 1)],
        quote="Where an assessment is issued to a person in respect of net tax for a reporting period of the person, an amount (other than net tax) that became payable or remittable by the person during a reporting period of the person or a rebate of an amount paid or remitted by the person during a reporting period of the person, for the purposes of this section, the person is a specified person in respect of the assessment or a notice of objection to the assessment if (a) the person was a listed financial institution described in any of subparagraphs 149(1)(a)(i) to (x) during that reporting period; or (b) the person was not a charity during that reporting period and the person’s threshold amounts, determined in accordance with subsection 249(1), exceed $6 million for both the person’s fiscal year that includes the reporting period and the person’s previous fiscal year.",
    ),
    rule(
        "AOA-301-1.1", "301", "301(1.1)", "permission",
        "any person who has been assessed and objects to the assessment",
        "May, within 90 days after the day notice of the assessment is sent to the person, file with the Minister a notice of objection in the prescribed form and manner setting out the reasons for the objection and all relevant facts.",
        conditions=[
            "The person has been assessed and objects to the assessment",
            "Filed within ninety days after the day notice of the assessment is sent to the person",
            "Filed with the Minister in the prescribed form and manner, setting out the reasons for the objection and all relevant facts",
        ],
        quote="Any person who has been assessed and who objects to the assessment may, within ninety days after the day notice of the assessment is sent to the person, file with the Minister a notice of objection in the prescribed form and manner setting out the reasons for the objection and all relevant facts.",
    ),
    rule(
        "AOA-301-1.2", "301", "301(1.2)", "duty",
        "specified person objecting to an assessment",
        "Where a person objects to an assessment in respect of which the person is a specified person, the notice of objection shall (a) reasonably describe each issue to be decided; (b) specify in respect of each issue the relief sought, expressed as the change in any amount relevant for the purposes of the assessment; and (c) provide the facts and reasons relied on by the person in respect of each issue.",
        conditions=[
            "The person objects to an assessment in respect of which the person is a specified person",
        ],
        quote="Where a person objects to an assessment in respect of which the person is a specified person, the notice of objection shall (a) reasonably describe each issue to be decided; (b) specify in respect of each issue the relief sought, expressed as the change in any amount that is relevant for the purposes of the assessment; and (c) provide the facts and reasons relied on by the person in respect of each issue.",
        def_links=["AOA-301-1"],
    ),
    rule(
        "AOA-301-1.21", "301", "301(1.21)", "duty",
        "financial institution to which subsection 301(1.2) does not apply",
        "If a financial institution to which s. 301(1.2) does not apply objects to an assessment and the objection relates in any manner to the application of s. 141.02 (input tax allocation), the notice of objection shall (a) reasonably describe each issue to be decided in respect of s. 141.02; (b) specify in respect of each of those issues the relief sought, expressed as the change in any amount relevant for the purposes of the assessment; and (c) provide the facts and reasons relied on by the financial institution in respect of each of those issues.",
        conditions=[
            "The person is a financial institution to which subsection 301(1.2) does not apply",
            "The financial institution objects to an assessment",
            "The objection relates in any manner to the application of section 141.02",
        ],
        quote="If a financial institution to which subsection (1.2) does not apply objects to an assessment and the objection relates in any manner to the application of section 141.02, the notice of objection shall (a) reasonably describe each issue to be decided in respect of that section; (b) specify in respect of each of those issues the relief sought, expressed as the change in any amount that is relevant for the purposes of the assessment; and (c) provide the facts and reasons relied on by the financial institution in respect of each of those issues.",
    ),
    rule(
        "AOA-301-1.3", "301", "301(1.3)", "power",
        "Minister",
        "Despite s. 301(1.2) or (1.21), if a notice of objection filed by a person to which one of those subsections applies omits information required by para. (1.2)(b) or (c) or (1.21)(b) or (c) for a described issue, the Minister may in writing request the person to provide the information, and those paragraphs are deemed complied with in respect of the issue if the person submits the information in writing to the Minister within 60 days after the request is made.",
        conditions=[
            "A notice of objection is filed by a person to which subsection 301(1.2) or (1.21) applies",
            "The notice describes an issue to be decided but omits information required by paragraph 301(1.2)(b) or (c), or 301(1.21)(b) or (c)",
            "For deemed compliance: the person submits the requested information in writing to the Minister within 60 days after the written request is made",
        ],
        overrides=[
            ("notwithstanding", "301(1.2)", "Despite subsection (1.2) or (1.21)"),
            ("notwithstanding", "301(1.21)", "Despite subsection (1.2) or (1.21)"),
            ("deeming", "301(1.2)", "those paragraphs shall be deemed to be complied with in respect of the issue if, within 60 days after the request is made, the person submits the information in writing to the Minister"),
            ("deeming", "301(1.21)", "those paragraphs shall be deemed to be complied with in respect of the issue if, within 60 days after the request is made, the person submits the information in writing to the Minister"),
        ],
        quote="Despite subsection (1.2) or (1.21), if a notice of objection filed by a person to which one of those subsections applies does not include the information required by paragraph (1.2)(b) or (c), or (1.21)(b) or (c), as the case may be, in respect of an issue to be decided that is described in the notice, the Minister may in writing request the person to provide the information, and those paragraphs shall be deemed to be complied with in respect of the issue if, within 60 days after the request is made, the person submits the information in writing to the Minister.",
    ),
    rule(
        "AOA-301-1.4", "301", "301(1.4)", "permission",
        "person to which subsection 301(1.2) or (1.21) applies",
        "Despite s. 301(1.1), where such a person filed a notice of objection to an earlier assessment and the Minister makes a particular assessment under s. 301(3) pursuant to the notice, except where the earlier assessment was made under s. 274(8) or in accordance with an order of a court vacating, varying or restoring an assessment or referring an assessment back to the Minister for reconsideration and reassessment, the person may object to the particular assessment in respect of an issue (a) only if the person complied with s. 301(1.2) or (1.21) in the notice with respect to that issue; and (b) only with respect to the relief sought in respect of that issue as specified by the person in the notice.",
        conditions=[
            "The person is one to which subsection 301(1.2) or (1.21) applies and has filed a notice of objection to an earlier assessment",
            "The Minister makes a particular assessment under subsection 301(3) pursuant to the notice of objection",
            "The person complied with subsection 301(1.2) or (1.21) in the notice with respect to that issue",
            "The objection is limited to the relief sought in respect of that issue as specified by the person in the notice",
        ],
        exceptions=[
            "The earlier assessment was made under subsection 274(8)",
            "The earlier assessment was made in accordance with an order of a court vacating, varying or restoring an assessment or referring an assessment back to the Minister for reconsideration and reassessment",
        ],
        overrides=[
            ("notwithstanding", "301(1.1)", "Despite subsection (1.1)"),
            ("exception", "274(8)", "except where the earlier assessment was made under subsection 274(8) or in accordance with an order of a court"),
        ],
        quote="Despite subsection (1.1), if a person to which subsection (1.2) or (1.21) applies has filed a notice of objection to an assessment (in this subsection referred to as the “earlier assessment”) and the Minister makes a particular assessment under subsection (3) pursuant to the notice of objection, except where the earlier assessment was made under subsection 274(8) or in accordance with an order of a court vacating, varying or restoring an assessment or referring an assessment back to the Minister for reconsideration and reassessment, the person may object to the particular assessment in respect of an issue (a) only if the person complied with subsection (1.2) or (1.21) in the notice with respect to that issue; and (b) only with respect to the relief sought in respect of that issue as specified by the person in the notice.",
    ),
    rule(
        "AOA-301-1.5", "301", "301(1.5)", "saving",
        "person who filed a notice of objection to an earlier assessment",
        "Where a person filed a notice of objection to an earlier assessment and the Minister makes a particular assessment under s. 301(3) pursuant to the notice, s. 301(1.4) does not limit the right of the person to object to the particular assessment in respect of an issue that was part of the particular assessment and not part of the earlier assessment.",
        conditions=[
            "The person has filed a notice of objection to an earlier assessment",
            "The Minister makes a particular assessment under subsection 301(3) pursuant to the notice of objection",
            "The issue was part of the particular assessment and not part of the earlier assessment",
        ],
        overrides=[
            ("exception", "301(1.4)", "subsection (1.4) does not limit the right of the person to object to the particular assessment in respect of an issue that was part of the particular assessment and not part of the earlier assessment"),
        ],
        quote="Where a person has filed a notice of objection to an assessment (in this subsection referred to as the “earlier assessment”) and the Minister makes a particular assessment under subsection (3) pursuant to the notice of objection, subsection (1.4) does not limit the right of the person to object to the particular assessment in respect of an issue that was part of the particular assessment and not part of the earlier assessment.",
    ),
    rule(
        "AOA-301-1.6", "301", "301(1.6)", "prohibition",
        "any person",
        "Notwithstanding s. 301(1.1), no objection may be made by a person in respect of an issue for which the right of objection has been waived in writing by the person.",
        conditions=[
            "The right of objection in respect of the issue has been waived in writing by the person",
        ],
        overrides=[
            ("notwithstanding", "301(1.1)", "Notwithstanding subsection (1.1)"),
        ],
        quote="Notwithstanding subsection (1.1), no objection may be made by a person in respect of an issue for which the right of objection has been waived in writing by the person.",
    ),
    rule(
        "AOA-301-2", "301", "301(2)", "power",
        "Minister",
        "May accept a notice of objection notwithstanding that it was not filed in the prescribed manner.",
        overrides=[
            ("notwithstanding", "301(1.1)", "notwithstanding that it was not filed in the prescribed manner"),
        ],
        quote="The Minister may accept a notice of objection notwithstanding that it was not filed in the prescribed manner.",
    ),
    rule(
        "AOA-301-3", "301", "301(3)", "duty",
        "Minister",
        "On receipt of a notice of objection, shall, with all due dispatch, reconsider the assessment and vacate or confirm the assessment or make a reassessment.",
        conditions=[
            "The Minister receives a notice of objection",
        ],
        quote="On receipt of a notice of objection, the Minister shall, with all due dispatch, reconsider the assessment and vacate or confirm the assessment or make a reassessment.",
    ),
    rule(
        "AOA-301-4", "301", "301(4)", "power",
        "Minister",
        "Where, in a notice of objection, a person who wishes to appeal directly to the Tax Court requests the Minister not to reconsider the assessment objected to, the Minister may confirm the assessment without reconsideration.",
        conditions=[
            "In a notice of objection, a person wishing to appeal directly to the Tax Court requests the Minister not to reconsider the assessment objected to",
        ],
        quote="Where, in a notice of objection, a person who wishes to appeal directly to the Tax Court requests the Minister not to reconsider the assessment objected to, the Minister may confirm the assessment without reconsideration.",
    ),
    rule(
        "AOA-301-5", "301", "301(5)", "duty",
        "Minister",
        "After reconsidering an assessment under s. 301(3) or confirming an assessment under s. 301(4), shall send to the person objecting notice of the Minister's decision by registered or certified mail.",
        conditions=[
            "The Minister has reconsidered an assessment under subsection 301(3) or confirmed an assessment under subsection 301(4)",
        ],
        quote="After reconsidering an assessment under subsection (3) or confirming an assessment under subsection (4), the Minister shall send to the person objecting notice of the Minister’s decision by registered or certified mail.",
    ),

    # --- s. 302: Appeal to Tax Court on Reassessment / Additional Assessment ---
    rule(
        "AOA-302", "302", "302", "permission",
        "person who filed a notice of objection to an assessment",
        "Where the Minister sends a notice of a reassessment or an additional assessment in respect of any matter dealt with in the notice of objection, the person may, within 90 days after the day that notice was sent by the Minister, (a) appeal therefrom to the Tax Court; or (b) where an appeal has already been instituted in respect of the matter, amend the appeal by joining an appeal in respect of the reassessment or additional assessment in such manner and on such terms as the Tax Court directs.",
        conditions=[
            "The person has filed a notice of objection to an assessment",
            "The Minister sends to the person a notice of a reassessment or an additional assessment in respect of any matter dealt with in the notice of objection",
            "Acted within ninety days after the day the notice of reassessment or additional assessment was sent by the Minister",
        ],
        quote="Where a person files a notice of objection to an assessment and the Minister sends to the person a notice of a reassessment or an additional assessment, in respect of any matter dealt with in the notice of objection, the person may, within ninety days after the day the notice of reassessment or additional assessment was sent by the Minister, (a) appeal therefrom to the Tax Court; or (b) where an appeal has already been instituted in respect of the matter, amend the appeal by joining thereto an appeal in respect of the reassessment or additional assessment in such manner and on such terms as the Tax Court directs.",
    ),

    # --- s. 303: Extension of Time by Minister ---
    rule(
        "AOA-303-1", "303", "303(1)", "power",
        "person and Minister",
        "Where no objection to an assessment is filed under s. 301, or no request has been made under s. 274(6), within the time limit otherwise provided, a person may make an application to the Minister to extend the time for filing a notice of objection or a request, and the Minister may grant the application.",
        conditions=[
            "No objection to an assessment is filed under section 301, or no request has been made under subsection 274(6), within the time limit otherwise provided",
        ],
        quote="Where no objection to an assessment is filed under section 301, or no request has been made under subsection 274(6), within the time limit otherwise provided, a person may make an application to the Minister to extend the time for filing a notice of objection or a request and the Minister may grant the application.",
    ),
    rule(
        "AOA-303-2", "303", "303(2)", "duty",
        "applicant under subsection 303(1)",
        "An application made under s. 303(1) shall set out the reasons why the notice of objection or the request was not filed within the time otherwise limited by Part IX for doing so.",
        conditions=[
            "An application is made under subsection 303(1)",
        ],
        quote="An application made under subsection (1) shall set out the reasons why the notice of objection or the request was not filed within the time otherwise limited by this Part for doing so.",
    ),
    rule(
        "AOA-303-3", "303", "303(3)", "duty",
        "applicant under subsection 303(1)",
        "An application under s. 303(1) shall be made by delivering or mailing to the Chief of Appeals in a District Office or Taxation Centre of the Canada Revenue Agency the application accompanied by a copy of the notice of objection or a copy of the request, as the case may be.",
        conditions=[
            "An application is made under subsection 303(1)",
        ],
        quote="An application under subsection (1) shall be made by delivering or mailing to the Chief of Appeals in a District Office or Taxation Centre of the Canada Revenue Agency the application accompanied by a copy of the notice of objection or a copy of the request, as the case may be.",
    ),
    rule(
        "AOA-303-4", "303", "303(4)", "power",
        "Minister",
        "May accept an application under s. 303 notwithstanding that it was not delivered or mailed to the person or place specified in s. 303(3).",
        overrides=[
            ("notwithstanding", "303(3)", "notwithstanding that it was not delivered or mailed to the person or place specified in subsection (3)"),
        ],
        quote="The Minister may accept an application under this section notwithstanding that it was not delivered or mailed to the person or place specified in subsection (3).",
    ),
    rule(
        "AOA-303-5", "303", "303(5)", "duty",
        "Minister",
        "On receipt of an application made under s. 303(1), shall, with all due dispatch, consider the application and grant or refuse it, and shall thereupon notify the person of the decision by registered or certified mail.",
        conditions=[
            "The Minister receives an application made under subsection 303(1)",
        ],
        quote="On receipt of an application made under subsection (1), the Minister shall, with all due dispatch, consider the application and grant or refuse it, and shall thereupon notify the person of the decision by registered or certified mail.",
    ),
    rule(
        "AOA-303-6", "303", "303(6)", "applicationGate",
        "notice of objection or request under subsection 274(6)",
        "Where an application made under s. 303(1) is granted, the notice of objection or the request shall be considered to have been filed on the day the decision of the Minister is mailed to the person.",
        conditions=[
            "An application made under subsection 303(1) is granted",
        ],
        overrides=[
            ("deeming", "301(1.1)", "the notice of objection or the request shall be considered to have been filed on the day the decision of the Minister is mailed to the person"),
            ("deeming", "274(6)", "the notice of objection or the request shall be considered to have been filed on the day the decision of the Minister is mailed to the person"),
        ],
        quote="Where an application made under subsection (1) is granted, the notice of objection or the request shall be considered to have been filed on the day the decision of the Minister is mailed to the person.",
    ),
    rule(
        "AOA-303-7", "303", "303(7)", "prohibition",
        "Minister",
        "No application shall be granted under s. 303 unless (a) made within 1 year after expiration of the time otherwise limited by Part IX for objecting or making a s. 274(6) request; and (b) the person demonstrates that (i) within the time otherwise limited by Part IX for objecting, (A) unable to act or give a mandate to act in the person's name, or (B) had a bona fide intention to object or make the request, (ii) given the reasons and circumstances, it would be just and equitable to grant the application, and (iii) the application was made as soon as circumstances permitted.",
        conditions=[
            "An application is considered under section 303",
        ],
        exceptions=[
            "Application made within one year after expiration of the time otherwise limited by Part IX for objecting or making a subsection 274(6) request AND the person demonstrates (i) inability to act/mandate or bona fide intention within the time limit, (ii) just and equitable to grant, and (iii) made as soon as circumstances permitted",
        ],
        quote="No application shall be granted under this section unless (a) the application is made within one year after the expiration of the time otherwise limited by this Part for objecting or making a request under subsection 274(6), as the case may be; and (b) the person demonstrates that (i) within the time otherwise limited by this Part for objecting, (A) the person was unable to act or to give a mandate to act in the person’s name, or (B) the person had a bona fide intention to object to the assessment or make the request, (ii) given the reasons set out in the application and the circumstances of the case, it would be just and equitable to grant the application, and (iii) the application was made as soon as circumstances permitted it to be made.",
    ),

    # --- s. 304: Extension of Time by Tax Court (Objections / s. 274(6) Requests) ---
    rule(
        "AOA-304-1", "304", "304(1)", "permission",
        "person who has made an application under section 303",
        "May apply to the Tax Court to have the s. 303 application granted after either (a) the Minister has refused the application, or (b) 90 days have elapsed after service of the application under s. 303(1) and the Minister has not notified the person of the Minister's decision; but no application under s. 304 may be made after the expiration of 30 days after the day the decision has been mailed to the person under s. 303(5).",
        conditions=[
            "The person has made an application under section 303",
            "Either (a) the Minister has refused the application, or (b) ninety days have elapsed after service of the application under subsection 303(1) without notification of the Minister's decision",
            "Not made after the expiration of thirty days after the day the decision has been mailed to the person under subsection 303(5)",
        ],
        quote="A person who has made an application under section 303 may apply to the Tax Court to have the application granted after either (a) the Minister has refused the application, or (b) ninety days have elapsed after service of the application under subsection 303(1) and the Minister has not notified the person of the Minister’s decision, but no application under this section may be made after the expiration of thirty days after the day the decision has been mailed to the person under subsection 303(5).",
    ),
    rule(
        "AOA-304-2", "304", "304(2)", "duty",
        "applicant under subsection 304(1)",
        "An application under s. 304(1) shall be made by filing in the Registry of the Tax Court, in accordance with the provisions of the Tax Court of Canada Act, three copies of the documents filed under s. 303(3).",
        conditions=[
            "An application is made under subsection 304(1)",
        ],
        quote="An application under subsection (1) shall be made by filing in the Registry of the Tax Court, in accordance with the provisions of the Tax Court of Canada Act, three copies of the documents filed under subsection 303(3).",
    ),
    rule(
        "AOA-304-3", "304", "304(3)", "duty",
        "Tax Court",
        "After receiving an application made under s. 304, shall send a copy of the application to the office of the Commissioner.",
        conditions=[
            "The Tax Court receives an application made under section 304",
        ],
        quote="After receiving an application made under this section, the Tax Court shall send a copy of the application to the office of the Commissioner.",
    ),
    rule(
        "AOA-304-4", "304", "304(4)", "power",
        "Tax Court",
        "May dispose of an application made under s. 304(1) by (a) dismissing it, or (b) granting it, and in granting an application may impose such terms as it deems just or order that the notice of objection or the request be deemed to be a valid objection or request as of the date of the order.",
        conditions=[
            "An application is made under subsection 304(1)",
        ],
        overrides=[
            ("deeming", "301(1.1)", "order that the notice of objection or the request be deemed to be a valid objection or request as of the date of the order"),
            ("deeming", "274(6)", "order that the notice of objection or the request be deemed to be a valid objection or request as of the date of the order"),
        ],
        quote="The Tax Court may dispose of an application made under subsection (1) by (a) dismissing it, or (b) granting it, and in granting an application, it may impose such terms as it deems just or order that the notice of objection or the request be deemed to be a valid objection or request as of the date of the order.",
    ),
    rule(
        "AOA-304-5", "304", "304(5)", "prohibition",
        "Tax Court",
        "No application shall be granted under s. 304 unless (a) the application was made under s. 303(1) within 1 year after expiration of the time otherwise limited by Part IX for objecting or making a s. 274(6) request; and (b) the person demonstrates that (i) within the time otherwise limited by this Act for objecting, (A) unable to act or give a mandate to act, or (B) had a bona fide intention to object or make the request, (ii) given the reasons and circumstances, it would be just and equitable to grant the application, and (iii) the application was made under s. 303(1) as soon as circumstances permitted.",
        conditions=[
            "An application is considered by the Tax Court under section 304",
        ],
        exceptions=[
            "The application was made under subsection 303(1) within one year after expiration of the time otherwise limited by Part IX for objecting or making a subsection 274(6) request AND the person demonstrates (i) inability to act/mandate or bona fide intention within the time limit, (ii) just and equitable to grant, and (iii) made under subsection 303(1) as soon as circumstances permitted",
        ],
        quote="No application shall be granted under this section unless (a) the application was made under subsection 303(1) within one year after the expiration of the time otherwise limited by this Part for objecting or making a request under subsection 274(6), as the case may be; and (b) the person demonstrates that (i) within the time otherwise limited by this Act for objecting, (A) the person was unable to act or to give a mandate to act in the person’s name, or (B) the person had a bona fide intention to object to the assessment or make the request, (ii) given the reasons set out in the application and the circumstances of the case, it would be just and equitable to grant the application, and (iii) the application was made under subsection 303(1) as soon as circumstances permitted it to be made.",
    ),

    # --- s. 305: Extension of Time to Appeal ---
    rule(
        "AOA-305-1", "305", "305(1)", "power",
        "person and Tax Court",
        "Where no appeal to the Tax Court under s. 306 has been instituted within the time limited by that provision, a person may apply to the Tax Court for an order extending the time within which an appeal may be instituted, and the Court may make an order extending the time for appealing and may impose such terms as it deems just.",
        conditions=[
            "No appeal to the Tax Court under section 306 has been instituted within the time limited by that provision",
        ],
        quote="Where no appeal to the Tax Court under section 306 has been instituted within the time limited by that provision for doing so, a person may make an application to the Tax Court for an order extending the time within which an appeal may be instituted, and the Court may make an order extending the time for appealing and may impose such terms as it deems just.",
    ),
    rule(
        "AOA-305-2", "305", "305(2)", "duty",
        "applicant under subsection 305(1)",
        "An application made under s. 305(1) shall set out the reasons why the appeal to the Tax Court was not instituted within the time otherwise limited by Part IX for doing so.",
        conditions=[
            "An application is made under subsection 305(1)",
        ],
        quote="An application made under subsection (1) shall set out the reasons why the appeal to the Tax Court was not instituted within the time otherwise limited by this Part for doing so.",
    ),
    rule(
        "AOA-305-3", "305", "305(3)", "duty",
        "applicant under subsection 305(1)",
        "An application made under s. 305(1) shall be made by filing in the Registry of the Tax Court, in accordance with the provisions of the Tax Court of Canada Act, three copies of the application accompanied by three copies of the notice of appeal.",
        conditions=[
            "An application is made under subsection 305(1)",
        ],
        quote="An application made under subsection (1) shall be made by filing in the Registry of the Tax Court, in accordance with the provisions of the Tax Court of Canada Act, three copies of the application accompanied by three copies of the notice of appeal.",
    ),
    rule(
        "AOA-305-4", "305", "305(4)", "duty",
        "Tax Court",
        "After receiving an application made under s. 305, shall send a copy of the application to the office of the Deputy Attorney General of Canada.",
        conditions=[
            "The Tax Court receives an application made under section 305",
        ],
        quote="After receiving an application made under this section, the Tax Court shall send a copy of the application to the office of the Deputy Attorney General of Canada.",
    ),
    rule(
        "AOA-305-5", "305", "305(5)", "prohibition",
        "Tax Court",
        "No order shall be made under s. 305 unless (a) the application is made within 1 year after expiration of the time otherwise limited by Part IX for appealing; and (b) the person demonstrates that (i) within the time otherwise limited by Part IX for appealing, (A) unable to act or give a mandate to act, or (B) had a bona fide intention to appeal, (ii) given the reasons and circumstances, it would be just and equitable to grant the application, (iii) the application was made as soon as circumstances permitted, and (iv) there are reasonable grounds for appealing from the assessment.",
        conditions=[
            "An application for an extension order is considered by the Tax Court under section 305",
        ],
        exceptions=[
            "Application made within one year after expiration of the time otherwise limited by Part IX for appealing AND the person demonstrates (i) inability to act/mandate or bona fide intention to appeal within the time limit, (ii) just and equitable to grant, (iii) made as soon as circumstances permitted, and (iv) reasonable grounds for appealing from the assessment",
        ],
        quote="No order shall be made under this section unless (a) the application is made within one year after the expiration of the time otherwise limited by this Part for appealing; and (b) the person demonstrates that (i) within the time otherwise limited by this Part for appealing, (A) the person was unable to act or to give a mandate to act in the person’s name, or (B) the person had a bona fide intention to appeal, (ii) given the reasons set out in the application and the circumstances of the case, it would be just and equitable to grant the application, (iii) the application was made as soon as circumstances permitted it to be made, and (iv) there are reasonable grounds for appealing from the assessment.",
    ),

    # --- s. 306 & s. 306.1: Appeal to Tax Court & Limitations ---
    rule(
        "AOA-306", "306", "306", "permission",
        "person who has filed a notice of objection to an assessment under Subdivision D",
        "May appeal to the Tax Court to have the assessment vacated or a reassessment made after either (a) the Minister has confirmed the assessment or has reassessed, or (b) 180 days have elapsed after the filing of the notice of objection and the Minister has not notified the person that the Minister has vacated or confirmed the assessment or has reassessed; but no appeal under s. 306 may be instituted after the expiration of 90 days after the day notice is sent to the person under s. 301 that the Minister has confirmed the assessment or has reassessed.",
        conditions=[
            "The person has filed a notice of objection to an assessment under Subdivision D",
            "Either (a) the Minister has confirmed the assessment or has reassessed, or (b) one hundred and eighty days have elapsed after filing the notice of objection without notification of vacation, confirmation, or reassessment",
            "Not instituted after the expiration of ninety days after the day notice is sent under section 301 that the Minister has confirmed the assessment or has reassessed",
        ],
        quote="A person who has filed a notice of objection to an assessment under this Subdivision may appeal to the Tax Court to have the assessment vacated or a reassessment made after either (a) the Minister has confirmed the assessment or has reassessed, or (b) one hundred and eighty days have elapsed after the filing of the notice of objection and the Minister has not notified the person that the Minister has vacated or confirmed the assessment or has reassessed, but no appeal under this section may be instituted after the expiration of ninety days after the day notice is sent to the person under section 301 that the Minister has confirmed the assessment or has reassessed.",
    ),
    rule(
        "AOA-306.1-1", "306.1", "306.1(1)", "permission",
        "person to which subsection 301(1.2) or (1.21) applies who has filed a notice of objection",
        "Despite ss. 302 and 306, the person may appeal to the Tax Court to have the assessment vacated or a reassessment made only with respect to (a) an issue in respect of which the person complied with s. 301(1.2) or (1.21) in the notice, or (b) an issue described in s. 301(1.5) where the person was not required to file a notice of objection to the assessment that gave rise to the issue; and for a para. (a) issue, only with respect to the relief sought in respect of the issue as specified by the person in the notice.",
        conditions=[
            "The person is one to which subsection 301(1.2) or (1.21) applies and has filed a notice of objection to an assessment",
            "The appeal is limited to (a) an issue for which the person complied with subsection 301(1.2) or (1.21) in the notice (and only the relief sought as specified in the notice), or (b) an issue described in subsection 301(1.5) where no notice of objection was required",
        ],
        overrides=[
            ("notwithstanding", "302", "Despite sections 302 and 306"),
            ("notwithstanding", "306", "Despite sections 302 and 306"),
        ],
        quote="Despite sections 302 and 306, if a person to which subsection 301(1.2) or (1.21) applies has filed a notice of objection to an assessment, the person may appeal to the Tax Court to have the assessment vacated, or a reassessment made, only with respect to (a) an issue in respect of which the person has complied with subsection 301(1.2) or (1.21) in the notice, or (b) an issue described in subsection 301(1.5) where the person was not required to file a notice of objection to the assessment that gave rise to the issue and, in the case of an issue described in paragraph (a), the person may so appeal only with respect to the relief sought in respect of the issue as specified by the person in the notice.",
    ),
    rule(
        "AOA-306.1-2", "306.1", "306.1(2)", "prohibition",
        "any person",
        "Notwithstanding ss. 302 and 306, a person may not appeal to the Tax Court to have an assessment vacated or varied in respect of an issue for which the right of objection or appeal has been waived in writing by the person.",
        conditions=[
            "The right of objection or appeal in respect of the issue has been waived in writing by the person",
        ],
        overrides=[
            ("notwithstanding", "302", "Notwithstanding sections 302 and 306"),
            ("notwithstanding", "306", "Notwithstanding sections 302 and 306"),
        ],
        quote="Notwithstanding sections 302 and 306, a person may not appeal to the Tax Court to have an assessment vacated or varied in respect of an issue for which the right of objection or appeal has been waived in writing by the person.",
    ),

    # --- ss. 307-309: Institution, Notice to Commissioner, Disposition ---
    rule(
        "AOA-307", "307", "307", "duty",
        "appellant to the Tax Court under the Excise Tax Act",
        "An appeal to the Tax Court under the Excise Tax Act, other than one referred to in s. 18.3001 of the Tax Court of Canada Act, shall be instituted in the manner set out in the Tax Court of Canada Act or in any rules made under that Act.",
        exceptions=[
            "An appeal referred to in section 18.3001 of the Tax Court of Canada Act",
        ],
        overrides=[
            ("exception", "Tax Court of Canada Act s. 18.3001", "other than one referred to in section 18.3001 of the Tax Court of Canada Act"),
        ],
        quote="An appeal to the Tax Court under this Act, other than one referred to in section 18.3001 of the Tax Court of Canada Act, shall be instituted in the manner set out in that Act or in any rules made under that Act.",
    ),
    rule(
        "AOA-308-1", "308", "308(1)", "duty",
        "Tax Court",
        "Where an appeal is made to the Tax Court under s. 18.3001 of the Tax Court of Canada Act, the Court shall forthwith send a copy of the notice of appeal to the office of the Commissioner. (Subsection 308(2) is repealed.)",
        conditions=[
            "An appeal is made to the Tax Court under section 18.3001 of the Tax Court of Canada Act",
        ],
        quote="Where an appeal is made to the Tax Court under section 18.3001 of the Tax Court of Canada Act, the Court shall forthwith send a copy of the notice of appeal to the office of the Commissioner.",
    ),
    rule(
        "AOA-309-1", "309", "309(1)", "power",
        "Tax Court",
        "May dispose of an appeal from an assessment by (a) dismissing it; or (b) allowing it and (i) vacating the assessment, or (ii) referring the assessment back to the Minister for reconsideration and reassessment. (Subsection 309(2) is repealed.)",
        quote="The Tax Court may dispose of an appeal from an assessment by (a) dismissing it; or (b) allowing it and (i) vacating the assessment, or (ii) referring the assessment back to the Minister for reconsideration and reassessment.",
    ),

    # --- s. 310: References to Tax Court ---
    rule(
        "AOA-310-1", "310", "310(1)", "duty",
        "Tax Court",
        "Where the Minister and another person agree in writing that a question arising under Part IX, in respect of any assessment or proposed assessment, should be determined by the Tax Court, that question shall be determined by that Court.",
        conditions=[
            "The Minister and another person agree in writing that a question arising under Part IX in respect of an assessment or proposed assessment should be determined by the Tax Court",
        ],
        quote="Where the Minister and another person agree in writing that a question arising under this Part, in respect of any assessment or proposed assessment, should be determined by the Tax Court, that question shall be determined by that Court.",
    ),
    rule(
        "AOA-310-2", "310", "310(2)", "applicationGate",
        "computation of assessment, objection, and appeal time limits for a party to a s. 310(1) reference",
        "The time between the day proceedings are instituted in the Tax Court to have a question determined under s. 310(1) and the day the question is finally determined shall not be counted in computing (a) the four-year periods referred to in s. 298, (b) the time for service of a notice of objection under s. 301, or (c) the time within which an appeal may be instituted under s. 306, for making an assessment of a person who agreed in writing, serving a notice of objection, or instituting an appeal.",
        conditions=[
            "Proceedings are instituted in the Tax Court to have a question determined under subsection 310(1)",
            "The person agreed in writing to the determination of the question",
        ],
        quote="The time between the day proceedings are instituted in the Tax Court to have a question determined under subsection (1) and the day the question is finally determined shall not be counted in the computation of (a) the four-year periods referred to in section 298, (b) the time for service of a notice of objection to an assessment under section 301, or (c) the time within which an appeal may be instituted under section 306, for the purpose of making an assessment of a person who agreed in writing to the determination of the question, for the purpose of serving a notice of objection thereto or for the purpose of instituting an appeal therefrom, as the case may be.",
    ),

    # --- s. 311: Reference of Common Questions to Tax Court ---
    rule(
        "AOA-311-1", "311", "311(1)", "power",
        "Minister",
        "Where the Minister is of the opinion that a question arising out of one and the same transaction or occurrence or series of transactions or occurrences is common to assessments or proposed assessments in respect of two or more persons, the Minister may apply to the Tax Court for a determination of the question.",
        conditions=[
            "The Minister is of the opinion that a question arising out of one and the same transaction or occurrence or series of transactions or occurrences is common to assessments or proposed assessments in respect of two or more persons",
        ],
        quote="Where the Minister is of the opinion that a question arising out of one and the same transaction or occurrence or series of transactions or occurrences is common to assessments or proposed assessments in respect of two or more persons, the Minister may apply to the Tax Court for a determination of the question.",
    ),
    rule(
        "AOA-311-2", "311", "311(2)", "duty",
        "Minister",
        "An application made under s. 311(1) shall set out (a) the question for determination, (b) the names of the persons sought to be bound, and (c) the facts and reasons relied on and on which the Minister based or intends to base assessments of each named person; and a copy of the application shall be served by the Minister on each named person and on any other person who, in the opinion of the Tax Court, is likely to be affected by the determination.",
        conditions=[
            "An application is made under subsection 311(1)",
        ],
        quote="An application made under subsection (1) shall set out (a) the question in respect of which the Minister requests a determination, (b) the names of the persons that the Minister seeks to have bound by the determination of the question, and (c) the facts and reasons on which the Minister relies and on which the Minister based or intends to base assessments of each person named in the application, and a copy of the application shall be served by the Minister on each of the persons named therein and on any other person who, in the opinion of the Tax Court, is likely to be affected by the determination of the question.",
    ),
    rule(
        "AOA-311-3", "311", "311(3)", "power",
        "Tax Court",
        "Where the Tax Court is satisfied that a determination of a question set out in a s. 311 application will affect assessments or proposed assessments in respect of two or more persons who have been served with a copy of the application and named in an order of the Tax Court under s. 311(3), it may (a) if none of the named persons has appealed from such an assessment, proceed to determine the question as it considers appropriate; or (b) if one or more of the named persons has appealed, make an order joining a party or parties to those appeals as it considers appropriate and proceed to determine the question.",
        conditions=[
            "The Tax Court is satisfied that determination of the question will affect assessments or proposed assessments in respect of two or more persons served with a copy of the application and named in a subsection 311(3) order",
        ],
        quote="Where the Tax Court is satisfied that a determination of a question set out in an application made under this section will affect assessments or proposed assessments in respect of two or more persons who have been served with a copy of the application and who are named in an order of the Tax Court under this subsection, it may (a) if none of the persons so named has appealed from such an assessment, proceed to determine the question in such manner as it considers appropriate; or (b) if one or more of the persons so named has or have appealed, make such order joining a party or parties to that or those appeals as it considers appropriate and proceed to determine the question.",
    ),
    rule(
        "AOA-311-4", "311", "311(4)", "applicationGate",
        "determination of a common question by the Tax Court under section 311",
        "Subject to s. 311(5), where a question set out in an application made under s. 311 is determined by the Tax Court, the determination is final and conclusive for the purposes of any assessments of persons named by the Court under s. 311(3).",
        conditions=[
            "A question set out in an application under section 311 is determined by the Tax Court",
        ],
        overrides=[
            ("subjectTo", "311(5)", "Subject to subsection (5)"),
        ],
        quote="Subject to subsection (5), where a question set out in an application made under this section is determined by the Tax Court, the determination thereof is final and conclusive for the purposes of any assessments of persons named by it under subsection (3).",
    ),
    rule(
        "AOA-311-5", "311", "311(5)", "permission",
        "Minister or any person served with a copy of the application and named in an order under subsection 311(3)",
        "Where a question set out in a s. 311 application is determined by the Tax Court, may, in accordance with the provisions of Part IX, the Tax Court of Canada Act, or the Federal Courts Act as they relate to appeals from or applications for judicial review of decisions of the Tax Court, appeal from the determination.",
        conditions=[
            "A question set out in an application under section 311 is determined by the Tax Court",
            "The appellant is the Minister or a person served with a copy of the application and named in a subsection 311(3) order",
        ],
        quote="Where a question set out in an application made under this section is determined by the Tax Court, the Minister or any of the persons who have been served with a copy of the application and who are named in an order of the Court under subsection (3) may, in accordance with the provisions of this Part, the Tax Court of Canada Act or the Federal Courts Act, as they relate to appeals from or applications for judicial review of decisions of the Tax Court, appeal from the determination.",
    ),
    rule(
        "AOA-311-6", "311", "311(6)", "applicationGate",
        "parties bound by a determination under subsection 311(4)",
        "The parties bound by a determination under s. 311(4) are parties to any appeal therefrom under s. 311(5).",
        quote="The parties bound by a determination under subsection (4) are parties to any appeal therefrom under subsection (5).",
    ),
    rule(
        "AOA-311-7", "311", "311(7)", "applicationGate",
        "computation of assessment, objection, and appeal time limits for a person served under subsection 311(2)",
        "The time between the day a s. 311 application is served on a person under s. 311(2) and (a) for a person named in a s. 311(3) order, the day the determination becomes final and conclusive and not subject to any appeal, or (b) for any other person, the day the person is served with notice that they were not named in a s. 311(3) order, shall not be counted in computing (c) the four-year periods in s. 298, (d) the time for service of a notice of objection under s. 301, or (e) the time within which an appeal may be instituted under s. 306, for making an assessment of the person, serving a notice of objection, or instituting an appeal.",
        conditions=[
            "An application under section 311 is served on the person under subsection 311(2)",
        ],
        quote="The time between the day an application made under this section is served on a person under subsection (2) and (a) in the case of a person named in an order of the Tax Court under subsection (3), the day the determination becomes final and conclusive and not subject to any appeal, or (b) in the case of any other person, the day the person is served with notice that the person has not been named in an order of the Tax Court under subsection (3), shall not be counted in the computation of (c) the four-year periods referred to in section 298, (d) the time for service of a notice of objection to an assessment under section 301, or (e) the time within which an appeal may be instituted under section 306, for the purpose of making an assessment of the person, serving a notice of objection thereto or instituting an appeal therefrom, as the case may be.",
    ),

    # --- s. 312: Statutory Recovery Rights Only ---
    rule(
        "AOA-312", "312", "312", "prohibition",
        "any person",
        "Except as specifically provided in Part IX, the Customs Act, or the Financial Administration Act, no person has a right to recover any money paid to Her Majesty as or on account of, or taken into account by Her Majesty as, tax, net tax, penalty, interest, or any other amount under Part IX.",
        exceptions=[
            "As specifically provided in Part IX of the Excise Tax Act",
            "As specifically provided in the Customs Act",
            "As specifically provided in the Financial Administration Act",
        ],
        overrides=[
            ("exception", "Part IX", "Except as specifically provided in this Part, the Customs Act or the Financial Administration Act"),
            ("exception", "Customs Act", "Except as specifically provided in this Part, the Customs Act or the Financial Administration Act"),
            ("exception", "Financial Administration Act", "Except as specifically provided in this Part, the Customs Act or the Financial Administration Act"),
        ],
        quote="Except as specifically provided in this Part, the Customs Act or the Financial Administration Act, no person has a right to recover any money paid to Her Majesty as or on account of, or that has been taken into account by Her Majesty as, tax, net tax, penalty, interest or any other amount under this Part.",
    ),
]


COMBOS = [
    ("AOA-301-1.3", "301(1.2)", "notwithstanding"),
    ("AOA-301-1.3", "301(1.21)", "notwithstanding"),
    ("AOA-301-1.4", "301(1.1)", "notwithstanding"),
    ("AOA-301-1.5", "301(1.4)", "exception"),
    ("AOA-301-1.6", "301(1.1)", "notwithstanding"),
    ("AOA-301-2", "301(1.1)", "notwithstanding"),
    ("AOA-303-4", "303(3)", "notwithstanding"),
    ("AOA-306.1-1", "302", "notwithstanding"),
    ("AOA-306.1-1", "306", "notwithstanding"),
    ("AOA-306.1-2", "302", "notwithstanding"),
    ("AOA-306.1-2", "306", "notwithstanding"),
    ("AOA-311-4", "311(5)", "subjectTo"),
]


def lean_str(s: str) -> str:
    esc = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{esc}"'


def lean_name(rid: str) -> str:
    return "rule_" + re.sub(r"[^A-Za-z0-9]", "_", rid).lower()


def render(rules, labels, definition_ids, combos, out_path):
    sorted_labels = sorted(labels)
    lines = [
        "-- Generated by tools/rules_eta-admin-objections-appeals.py from its encoded rule data. Do not edit by hand.",
        f"-- Excise Tax Act ({CHAPTER}): rules block {BLOCK},",
        "-- Part IX, Division VIII, Subdivision D (ss. 301-312): objections and appeals.",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "set_option maxHeartbeats 0",
        "",
        f"namespace {NAMESPACE}",
        "",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(lean_str(x) for x in sorted_labels)}]",
        "",
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}]",
        "",
    ]

    for r in rules:
        nm = lean_name(r["id"])
        conds = ", ".join(lean_str(c) for c in r["conditions"])
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)"
            for a in r["amounts"]
        )
        ovrs = ", ".join(
            "{ kind := ." + o["kind"]
            + ", target := " + lean_str(o["target"])
            + ", targetEncoded := " + ("true" if o["targetEncoded"] else "false")
            + ", words := " + lean_str(o["words"])
            + ", note := \"\" }"
            for o in r["overrides"]
        )
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        lines.extend([
            f"def {nm} : Rule :=",
            f"  {{ id := {lean_str(r['id'])},",
            f"    provision := {lean_str(r['provision'])},",
            f"    sectionLabel := {lean_str(r['section'])},",
            f"    kind := .{r['kind']},",
            f"    actor := {lean_str(r['subject'])},",
            f"    statement := {lean_str(r['statement'])},",
            f"    conditions := [{conds}],",
            f"    overrides := [{ovrs}],",
            f"    quote := {lean_str(r['quote'])},",
            f"    formula := none,",
            f"    amounts := [{amts}],",
            f"    defLinks := [{links}] }}",
            "",
        ])

    rule_names = ", ".join(lean_name(r["id"]) for r in rules)
    lines.extend([
        f"def rules : List Rule := [{rule_names}]",
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ])

    for i, (rid, target, kind) in enumerate(combos, 1):
        lines.append(
            f"theorem combo_edge_{i} : edgeExists rules {lean_str(rid)} {lean_str(target)} .{kind} = true := by decide"
        )

    lines.extend([
        "",
        f"end {NAMESPACE}",
        "",
    ])
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))


def main():
    labels = load_structural_labels()
    texts = load_section_texts()
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    names = [lean_name(r["id"]) for r in rules]
    if len(names) != len(set(names)):
        failures.append("duplicate Lean definition names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}

    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer for {CHAPTER}")
        if not (r["provision"] == r["section"] or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or r["quote"] not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")

    for rid, target, kind in COMBOS:
        if not any(
            r["id"] == rid and any(o["target"] == target and o["kind"] == kind for o in r["overrides"])
            for r in rules
        ):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")

    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)

    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    os.makedirs(os.path.dirname(EXPORT), exist_ok=True)
    render(rules, labels, definition_ids, COMBOS, SLICE)
    with open(EXPORT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")

    edges = [o for r in rules for o in r["overrides"]]
    resolved = sum(1 for o in edges if o["targetEncoded"])
    total_links = sum(len(r["defLinks"]) for r in rules)
    n_conds = sum(len(r["conditions"]) for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, "
        f"0 typed formulas, {n_conds} prose conditions, {len(COMBOS)} combination theorems"
    )
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
