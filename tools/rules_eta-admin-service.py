#!/usr/bin/env python3
# Drafter: Google Gemini (Antigravity, Gemini 4 Neon)
# Reader: Google Gemini (fresh isolated same-family second reading; same
# family as the drafter, so the reading stands as a second reading and
# earns no cross-family credit)
"""Rules block eta-admin-service: Excise Tax Act (E-15), Part IX,
Division VIII, Subdivision G (ss. 333 to 335): service addressing and
deemed personal service on businesses (s. 333); deemed mail receipt date
and Receiver General payment receipt rule (s. 334); and evidentiary
affidavits, proof exemptions, deemed execution of CRA and CBSA
documents, mailing/electronic-notice date presumptions, deemed
assessment date, and proof of returns and non-remittance (s. 335;
s. 335(9) repealed). Split from eta-imports-admin per Steward's decision
on claim issue #883; claimed whole as issue #1096 (untriggered: 3
sections, 23 rules, 18 closure terms).

Statement hash: stmt-4f0fd5bf (the eta-imports-admin brief hash, from
claim issue #883, carried by its sibling sub-blocks).
Claim issue: #1096.

No provision computes a numeric formula from inputs; no rule carries a
typed formula (comparators, boundary, properties: not-applicable). The
30-day advance mail-request deadline in s. 335(10.2) is recorded in
`amounts`. Prose conditions in `conditions` are recorded as marked debt
under Design Plan v2 until a later lift types them.

Definition closure (18 terms):
- Encoded in-block (0 standalone definition-section rules; inline
  "considered to be made available" rule in s. 335(10.1) and statutory
  deemings/presumptions in ss. 333(2), 334(1)-(2), 335(8), (8.1),
  (10)-(11)).
- Relied on by reference outside this block (13): Minister,
  Commissioner, person, business, assessment, tax, net tax, Receiver
  General, return, business number (s. 123(1)), electronic filing
  (s. 278.1), notice of objection (s. 301), and notice of appeal
  (s. 306).
- Named gaps (5): first class mail or its equivalent, adult person
  (provincial age of majority), in a manner specified by the Minister
  (ss. 335(10.1)-(10.2)), secure electronic account, and careful
  examination and search / common-law and Canada Evidence Act
  evidentiary weight.

Run: python3 tools/rules_eta-admin-service.py
Then: lake env lean CaLaw/Rules/EtaAdminService.lean
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "E-15"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaAdminService.lean")
JSON_OUT = os.path.join(ROOT, "results", "eta-admin-service-rules.json")


def E(kind, target, words, note=""):
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


def R(id, provision, section, kind, actor, statement, conditions, quote,
      overrides=(), amounts=(), defLinks=()):
    return {
        "id": id,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "formula": None,
        "amounts": [list(a) for a in amounts],
        "defLinks": list(defLinks),
    }


KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}
DEBT = " Prose conditions marked debt (Design Plan v2)."

DATA = [
    # ===== Section 333 =====
    R(
        "ETA-333-1",
        "333(1)",
        "333",
        "permission",
        "the Minister",
        "Where the Minister is authorized or required to serve, issue or "
        "send a notice or other document on or to a partnership, a union, a "
        "society, club, association, organization or other body, or a person "
        "carrying on business under another name or style, the notice or "
        "document may be addressed to the name of the partnership, union, "
        "body, or business name or style respectively (Minister and person "
        "defined in s. 123(1), outside this block)." + DEBT,
        [
            "the Minister is authorized or required to serve, issue or send a notice or other document on or to a person",
            "the person is a partnership, a union, a society, club, association, organization or other body, or carries on business under a name or style other than the person's own name",
        ],
        "Where the Minister is authorized or required to serve, issue or "
        "send a notice or other document on or to a person that (a) is a "
        "partnership, the notice or document may be addressed to the name "
        "of the partnership; (b) is a union, the notice or document may be "
        "addressed to the name of the union; (c) is a society, club, "
        "association, organization or other body, the notice or document "
        "may be addressed to the name of the body; and (d) carries on "
        "business under a name or style other than the name of the person, "
        "the notice or document may be addressed to the name or style under "
        "which the person carries on business.",
    ),
    R(
        "ETA-333-2",
        "333(2)",
        "333",
        "definition",
        "the Act",
        "Where the Minister is authorized or required to serve, issue or "
        "send a notice or other document on or to a person carrying on a "
        "business, it is deemed validly served, issued or sent if (a) for a "
        "partnership, it is served personally on a partner or left with an "
        "adult person employed at the partnership's place of business, or "
        "(b) it is left with an adult person employed at the person's place "
        "of business. Adult person is a named gap (provincial age of "
        "majority)." + DEBT,
        [
            "the Minister is authorized or required to serve, issue or send a notice or other document on or to a person that carries on a business",
            "for a partnership, the notice or document is served personally on one of the partners or left with an adult person employed at the partnership's place of business; or otherwise, it is left with an adult person employed at the person's place of business",
        ],
        "Where the Minister is authorized or required to serve, issue or "
        "send a notice or other document on or to a person that carries on "
        "a business, the notice or document is deemed to have been validly "
        "served, issued or sent if it is (a) where the person is a "
        "partnership, served personally on one of the partners or left with "
        "an adult person employed at the place of business of the "
        "partnership; or (b) left with an adult person employed at the "
        "place of business of the person.",
        overrides=[
            E(
                "deeming",
                "notice or other document served on or left at a business",
                "is deemed to have been validly served, issued or sent",
                "Deems valid service, issuance or sending when served personally on a partner or left with an adult employee at the place of business.",
            ),
        ],
    ),

    # ===== Section 334 =====
    R(
        "ETA-334-1",
        "334(1)",
        "334",
        "definition",
        "the Act",
        "For Part IX and subject to subsection 334(2), anything sent by "
        "first class mail or its equivalent is deemed received by the "
        "addressee on the day it was mailed (FR text omits 'subject to "
        "subsection (2)', relying on s. 334(2)'s specific payment rule). "
        "First class mail or its equivalent is a named gap." + DEBT,
        [
            "the matter is sent by first class mail or its equivalent for the purposes of Part IX",
        ],
        "For the purposes of this Part and subject to subsection (2), "
        "anything sent by first class mail or its equivalent shall be "
        "deemed to have been received by the person to whom it was sent on "
        "the day it was mailed.",
        overrides=[
            E(
                "subjectTo",
                "334(2)",
                "subject to subsection (2)",
                "Subordinates the general deemed-receipt-on-mailing rule to s. 334(2) for payments and remittances to the Receiver General.",
            ),
            E(
                "deeming",
                "anything sent by first class mail or its equivalent",
                "shall be deemed to have been received by the person to whom it was sent on the day it was mailed",
                "Deems receipt by the addressee on the day of mailing.",
            ),
        ],
    ),
    R(
        "ETA-334-2",
        "334(2)",
        "334",
        "definition",
        "the Act",
        "A person required under Part IX to pay or remit an amount is not "
        "considered as having paid or remitted it until it is received by "
        "the Receiver General (FR: 'n'est réputé effectué que le jour de sa "
        "réception par le receveur général'; Receiver General defined in "
        "s. 123(1), outside this block)." + DEBT,
        [
            "the person is required under Part IX to pay or remit an amount",
        ],
        "A person who is required under this Part to pay or remit an amount "
        "shall not be considered as having paid or remitted the amount "
        "until it is received by the Receiver General.",
        overrides=[
            E(
                "deeming",
                "time of payment or remittance required under Part IX",
                "shall not be considered as having paid or remitted the amount until it is received by the Receiver General",
                "Fixes the effective time of payment or remittance as actual receipt by the Receiver General, displacing s. 334(1) mail-date receipt.",
            ),
        ],
    ),

    # ===== Section 335 =====
    R(
        "ETA-335-1",
        "335(1)",
        "335",
        "definition",
        "the Act",
        "Where Part IX or its regulations provide for sending a request for "
        "information, notice or demand by mail, a sworn CRA officer's "
        "affidavit setting out knowledge of the facts, sending by registered "
        "or certified mail on a named day to the stated address, and "
        "attaching as exhibits the post office registration certificate (or "
        "true copy of the relevant portion) and a true copy of the request, "
        "notice or demand is evidence of the sending and of the request, "
        "notice or demand. Evidentiary weight under common law and the "
        "Canada Evidence Act is a named gap." + DEBT,
        [
            "Part IX or a Part IX regulation provides for sending by mail a request for information, a notice or a demand",
            "an officer of the Canada Revenue Agency swears an affidavit before a commissioner or other person authorized to take affidavits",
            "the affidavit sets out the officer's knowledge of the facts, that the item was sent by registered or certified mail on a named day to the addressee (indicating the address), and identifies as attached exhibits the post office certificate of registration (or true copy of the relevant portion) and a true copy of the request, notice or demand",
        ],
        "Where, under this Part or a regulation made under this Part, "
        "provision is made for sending by mail a request for information, a "
        "notice or a demand, an affidavit of an officer of the Canada "
        "Revenue Agency, sworn before a commissioner or other person "
        "authorized to take affidavits, setting out that the officer has "
        "knowledge of the facts in the particular case, that such a "
        "request, notice or demand was sent by registered or certified mail "
        "on a named day to the person to whom it was addressed (indicating "
        "the address), and that the officer identifies as exhibits attached "
        "to the affidavit the post office certificate of registration of "
        "the letter or a true copy of the relevant portion thereof and a "
        "true copy of the request, notice or demand, is evidence of the "
        "sending and of the request, notice or demand.",
    ),
    R(
        "ETA-335-2",
        "335(2)",
        "335",
        "definition",
        "the Act",
        "Where Part IX or its regulations provide for personal service of a "
        "request for information, notice or demand, a sworn CRA officer's "
        "affidavit setting out knowledge of the facts, personal service on "
        "a named day on the intended recipient, and attaching a true copy "
        "of the request, notice or demand as an exhibit is evidence of the "
        "personal service and of the request, notice or demand." + DEBT,
        [
            "Part IX or a Part IX regulation provides for personal service of a request for information, a notice or a demand",
            "an officer of the Canada Revenue Agency swears an affidavit before a commissioner or other person authorized to take affidavits",
            "the affidavit sets out the officer's knowledge of the facts, that the item was served personally on a named day on the person to whom it was directed, and identifies as an attached exhibit a true copy of the request, notice or demand",
        ],
        "Where, under this Part or a regulation made under this Part, "
        "provision is made for personal service of a request for "
        "information, a notice or a demand, an affidavit of an officer of "
        "the Canada Revenue Agency, sworn before a commissioner or other "
        "person authorized to take affidavits, setting out that the officer "
        "has knowledge of the facts in the particular case, that such a "
        "request, notice or demand was served personally on a named day on "
        "the person to whom it was directed, and that the officer "
        "identifies as an exhibit attached to the affidavit a true copy of "
        "the request, notice or demand, is evidence of the personal service "
        "and of the request, notice or demand.",
    ),
    R(
        "ETA-335-2.1",
        "335(2.1)",
        "335",
        "definition",
        "the Act",
        "Where Part IX or its regulations provide for sending a notice "
        "electronically, a sworn CRA officer's affidavit setting out "
        "knowledge of the facts, electronic sending on a named day, and "
        "attaching copies of an electronic confirmation message and of the "
        "notice as exhibits is evidence of the sending and of the notice."
        + DEBT,
        [
            "Part IX or a Part IX regulation provides for sending a notice to a person electronically",
            "an officer of the Canada Revenue Agency swears an affidavit before a commissioner or other person authorized to take affidavits",
            "the affidavit sets out (a) knowledge of the facts, (b) electronic sending to the person on a named day, and (c) identification as attached exhibits of copies of an electronic confirmation message and the notice",
        ],
        "If, under this Part or a regulation made under this Part, "
        "provision is made for sending a notice to a person electronically, "
        "an affidavit of an officer of the Canada Revenue Agency, sworn "
        "before a commissioner or other person authorized to take "
        "affidavits, is evidence of the sending and of the notice if the "
        "affidavit sets out that (a) the officer has knowledge of the facts "
        "in the particular case; (b) the notice was sent electronically to "
        "the person on a named day; and (c) the officer identifies as "
        "exhibits attached to the affidavit copies of (i) an electronic "
        "message confirming that the notice has been sent to the person, "
        "and (ii) the notice.",
    ),
    R(
        "ETA-335-3",
        "335(3)",
        "335",
        "definition",
        "the Act",
        "Where Part IX or its regulations require a person to make a "
        "return, application, statement, answer or certificate, a sworn CRA "
        "officer's affidavit setting out charge of the appropriate records "
        "and inability after careful examination and search to find that "
        "the person made the document is evidence that the person did not "
        "make it. Careful examination and search is a named gap." + DEBT,
        [
            "Part IX or a Part IX regulation requires a person to make a return, application, statement, answer or certificate",
            "an officer of the Canada Revenue Agency swears an affidavit before a commissioner or other person authorized to take affidavits",
            "the affidavit sets out that the officer has charge of the appropriate records and after careful examination and search has been unable to find that the document was made by that person",
        ],
        "Where, under this Part or a regulation made under this Part, a "
        "person is required to make a return, an application, a statement, "
        "an answer or a certificate, an affidavit of an officer of the "
        "Canada Revenue Agency, sworn before a commissioner or other person "
        "authorized to take affidavits, setting out that the officer has "
        "charge of the appropriate records and that after a careful "
        "examination and search of the records the officer has been unable "
        "to find in a given case that the return, application, statement, "
        "answer or certificate, as the case may be, has been made by that "
        "person, is evidence that in that case the person did not make the "
        "return, application, statement, answer or certificate, as the case "
        "may be.",
    ),
    R(
        "ETA-335-4",
        "335(4)",
        "335",
        "definition",
        "the Act",
        "Where Part IX or its regulations require a person to make a "
        "return, application, statement, answer or certificate, a sworn CRA "
        "officer's affidavit setting out charge of the appropriate records "
        "and that careful examination found the document was filed or made "
        "on a particular day is evidence that it was filed or made on that "
        "day and not before." + DEBT,
        [
            "Part IX or a Part IX regulation requires a person to make a return, application, statement, answer or certificate",
            "an officer of the Canada Revenue Agency swears an affidavit before a commissioner or other person authorized to take affidavits",
            "the affidavit sets out that the officer has charge of the appropriate records and after careful examination found the document was filed or made on a particular day",
        ],
        "Where, under this Part or a regulation made under this Part, a "
        "person is required to make a return, an application, a statement, "
        "an answer or a certificate, an affidavit of an officer of the "
        "Canada Revenue Agency, sworn before a commissioner or other person "
        "authorized to take affidavits, setting out that the officer has "
        "charge of the appropriate records and that after careful "
        "examination of the records the officer has found that the return, "
        "application, statement, answer or certificate, as the case may be, "
        "was filed or made on a particular day, is evidence that it was "
        "filed or made on that day and not before.",
    ),
    R(
        "ETA-335-5",
        "335(5)",
        "335",
        "definition",
        "the Act",
        "A sworn CRA officer's affidavit setting out charge of the "
        "appropriate records and that an annexed document is a document, "
        "true copy, or print-out of an electronic document made by or on "
        "behalf of the Minister, a person exercising the Minister's powers, "
        "or a person is evidence of the nature and contents of the "
        "document." + DEBT,
        [
            "an officer of the Canada Revenue Agency swears an affidavit before a commissioner or other person authorized to take affidavits",
            "the affidavit sets out that the officer has charge of the appropriate records and that an annexed document is a document, true copy, or print-out of an electronic document made by or on behalf of the Minister, a person exercising the Minister's powers, or a person",
        ],
        "An affidavit of an officer of the Canada Revenue Agency, sworn "
        "before a commissioner or other person authorized to take "
        "affidavits, setting out that the officer has charge of the "
        "appropriate records and that a document annexed to the affidavit "
        "is a document or true copy of a document, or a print-out of an "
        "electronic document, made by or on behalf of the Minister or a "
        "person exercising the powers of the Minister or by or on behalf of "
        "a person, is evidence of the nature and contents of the document.",
    ),
    R(
        "ETA-335-5.1",
        "335(5.1)",
        "335",
        "definition",
        "the Act",
        "A sworn CBSA officer's affidavit setting out charge of the "
        "appropriate records and that an annexed document is a document, "
        "true copy, or printout of an electronic document made by or on "
        "behalf of the Minister of Public Safety and Emergency "
        "Preparedness, a person exercising that Minister's powers, or a "
        "person is evidence of the nature and contents of the document."
        + DEBT,
        [
            "an officer of the Canada Border Services Agency swears an affidavit before a commissioner or other person authorized to take affidavits",
            "the affidavit sets out that the officer has charge of the appropriate records and that an annexed document is a document, true copy, or printout of an electronic document made by or on behalf of the Minister of Public Safety and Emergency Preparedness, a person exercising that Minister's powers, or a person",
        ],
        "An affidavit of an officer of the Canada Border Services Agency, "
        "sworn before a commissioner or other person authorized to take "
        "affidavits, setting out that the officer has charge of the "
        "appropriate records and that a document annexed to the affidavit "
        "is a document or a true copy of a document, or a printout of an "
        "electronic document, made by or on behalf of the Minister of "
        "Public Safety and Emergency Preparedness or a person exercising "
        "the powers of that Minister or by or on behalf of a person, is "
        "evidence of the nature and contents of the document.",
    ),
    R(
        "ETA-335-6",
        "335(6)",
        "335",
        "definition",
        "the Act",
        "A sworn CRA or CBSA officer's affidavit setting out charge of the "
        "appropriate records, knowledge of the agency's practice, that "
        "records show a notice of assessment was mailed or otherwise sent "
        "on a particular day under Part IX, and inability after careful "
        "examination and search to find a notice of objection or appeal "
        "received within the time allowed is evidence of the statements in "
        "the affidavit (assessment, notice of objection and notice of "
        "appeal governed by ss. 123(1), 301 and 306, outside this block)."
        + DEBT,
        [
            "an officer of the Canada Revenue Agency or the Canada Border Services Agency swears an affidavit before a commissioner or other person authorized to take affidavits",
            "the affidavit sets out charge of the appropriate records, knowledge of the relevant agency's practice, that examination of the records shows a notice of assessment was mailed or otherwise sent to a person on a particular day under Part IX, and that after careful examination and search the officer was unable to find that a notice of objection or appeal was received within the time allowed",
        ],
        "An affidavit of an officer of the Canada Revenue Agency or the "
        "Canada Border Services Agency, sworn before a commissioner or "
        "other person authorized to take affidavits, setting out that the "
        "officer has charge of the appropriate records and has knowledge of "
        "the practice of the Canada Revenue Agency or the Canada Border "
        "Services Agency, as the case may be, and that an examination of "
        "the records shows that a notice of assessment was mailed or "
        "otherwise sent to a person on a particular day under this Part and "
        "that, after careful examination and search of the records, the "
        "officer has been unable to find that a notice of objection or of "
        "appeal from the assessment, as the case may be, was received "
        "within the time allowed, is evidence of the statements contained "
        "in the affidavit.",
    ),
    R(
        "ETA-335-7",
        "335(7)",
        "335",
        "exemption",
        "a party offering affidavit evidence under section 335",
        "Where evidence is offered under section 335 by an affidavit from "
        "which it appears that the affiant is a CRA or CBSA officer, it is "
        "not necessary to prove the affiant's signature, that the affiant "
        "is such an officer, or the signature or official character of the "
        "person before whom the affidavit was sworn." + DEBT,
        [
            "evidence is offered under section 335 by an affidavit from which it appears that the affiant is an officer of the Canada Revenue Agency or the Canada Border Services Agency",
        ],
        "If evidence is offered under this section by an affidavit from "
        "which it appears that the person making the affidavit is an "
        "officer of the Canada Revenue Agency or the Canada Border Services "
        "Agency, as the case may be, it is not necessary to prove the "
        "signature of the person or that the person is such an officer, nor "
        "is it necessary to prove the signature or official character of "
        "the person before whom the affidavit was sworn.",
    ),
    R(
        "ETA-335-8",
        "335(8)",
        "335",
        "definition",
        "the Act",
        "Every document purporting to be executed under or in the course of "
        "the administration or enforcement of Part IX over the written name "
        "of the Minister, Deputy Minister of National Revenue, Commissioner "
        "of Customs and Revenue, Commissioner, or an officer authorized to "
        "exercise the Minister's powers or duties under Part IX is deemed "
        "signed, made and issued by that official, unless called in "
        "question by the Minister or a person acting for the Minister or "
        "for Her Majesty in right of Canada." + DEBT,
        [
            "the document purports to have been executed under or in the course of the administration or enforcement of Part IX over the written name of the Minister, Deputy Minister of National Revenue, Commissioner of Customs and Revenue, Commissioner, or an authorized officer",
            "the document has not been called in question by the Minister or a person acting for the Minister or for Her Majesty in right of Canada",
        ],
        "Every document purporting to have been executed under or in the "
        "course of the administration or enforcement of this Part over the "
        "name in writing of the Minister, the Deputy Minister of National "
        "Revenue, the Commissioner of Customs and Revenue, the Commissioner "
        "or an officer authorized to exercise the powers or perform the "
        "duties of the Minister under this Part, shall be deemed to be a "
        "document signed, made and issued by the Minister, the Deputy "
        "Minister, the Commissioner of Customs and Revenue, the "
        "Commissioner or the officer, unless it has been called in question "
        "by the Minister or a person acting for the Minister or for Her "
        "Majesty in right of Canada.",
        overrides=[
            E(
                "deeming",
                "document executed over the written name of a named CRA or Ministerial official",
                "shall be deemed to be a document signed, made and issued by the Minister, the Deputy Minister, the Commissioner of Customs and Revenue, the Commissioner or the officer",
                "Deems authenticity and execution unless challenged by the Minister or someone acting for the Minister or the Crown.",
            ),
        ],
    ),
    R(
        "ETA-335-8.1",
        "335(8.1)",
        "335",
        "definition",
        "the Act",
        "Every document purporting to be executed under or in the course of "
        "the administration or enforcement of Part IX over the written name "
        "of the Minister of Public Safety and Emergency Preparedness, "
        "President of CBSA, or an officer authorized to exercise that "
        "Minister's powers or duties under Part IX is deemed signed, made "
        "and issued by that official, unless called in question by that "
        "Minister or a person acting for that Minister or for Her Majesty "
        "in right of Canada." + DEBT,
        [
            "the document purports to have been executed under or in the course of the administration or enforcement of Part IX over the written name of the Minister of Public Safety and Emergency Preparedness, the President of the Canada Border Services Agency, or an authorized officer",
            "the document has not been called in question by that Minister or a person acting for that Minister or for Her Majesty in right of Canada",
        ],
        "Every document purporting to have been executed under or in the "
        "course of the administration or enforcement of this Part over the "
        "name in writing of the Minister of Public Safety and Emergency "
        "Preparedness or the President of the Canada Border Services "
        "Agency, or an officer authorized to exercise the powers or perform "
        "the duties of that Minister under this Part, shall be deemed to be "
        "a document signed, made and issued by that Minister, the President "
        "or the officer, unless it has been called in question by that "
        "Minister or a person acting for that Minister or for Her Majesty "
        "in right of Canada.",
        overrides=[
            E(
                "deeming",
                "document executed over the written name of a named CBSA or Public Safety official",
                "shall be deemed to be a document signed, made and issued by that Minister, the President or the officer",
                "Deems authenticity and execution unless challenged by the Minister of Public Safety and Emergency Preparedness or someone acting for that Minister or the Crown.",
            ),
        ],
    ),
    # Note: s. 335(9) is repealed (1994, c. 13, s. 9).
    R(
        "ETA-335-10",
        "335(10)",
        "335",
        "definition",
        "the Act",
        "For Part IX, if any notice or demand that the Minister is required "
        "or authorized under Part IX to send to a person is mailed or sent "
        "electronically to the person, the day of mailing or sending is "
        "presumed to be the date of the notice or demand." + DEBT,
        [
            "the Minister is required or authorized under Part IX to send the notice or demand to the person",
            "the notice or demand is mailed or sent electronically to the person",
        ],
        "For the purposes of this Part, if any notice or demand that the "
        "Minister is required or authorized under this Part to send to a "
        "person is mailed, or sent electronically, to the person, the day "
        "of mailing or sending, as the case may be, shall be presumed to be "
        "the date of the notice or demand.",
        overrides=[
            E(
                "deeming",
                "day of mailing or electronic sending of a notice or demand",
                "shall be presumed to be the date of the notice or demand",
                "Presumes the day of mailing or electronic sending to be the date of the notice or demand.",
            ),
        ],
    ),
    R(
        "ETA-335-10.1",
        "335(10.1)",
        "335",
        "definition",
        "the Act",
        "For Part IX, a non-business-number notice or other communication "
        "made available in readable or perceivable electronic format is "
        "presumed sent and received on the date an electronic alert message "
        "is sent to the electronic address most recently provided before "
        "that date by the person to the Minister for subsection 335(10.1). "
        "A notice or communication is considered made available if posted "
        "by the Minister in the person's secure electronic account where "
        "the person authorized electronic availability and has not revoked "
        "that authorization before that date in a manner specified by the "
        "Minister. Secure electronic account and in a manner specified by "
        "the Minister are named gaps." + DEBT,
        [
            "the notice or other communication does not refer to the business number of a person",
            "it is made available in electronic format such that it can be read or perceived by a person or a computer system or other similar device (meaning posted by the Minister in the person's secure electronic account with the person's unrevoked authorization)",
            "an electronic message informing the person that a notice or communication requiring immediate attention is available in the secure electronic account is sent to the electronic address most recently provided before that date by the person to the Minister for subsection 335(10.1)",
        ],
        "For the purposes of this Part, if a notice or other communication "
        "in respect of a person, other than a notice or other communication "
        "that refers to the business number of a person, is made available "
        "in electronic format such that it can be read or perceived by a "
        "person or a computer system or other similar device, the notice or "
        "other communication is presumed to be sent to the person and "
        "received by the person on the date that an electronic message is "
        "sent, to the electronic address most recently provided before that "
        "date by the person to the Minister for the purposes of this "
        "subsection, informing the person that a notice or other "
        "communication requiring the person’s immediate attention is "
        "available in the person’s secure electronic account. A notice or "
        "other communication is considered to be made available if it is "
        "posted by the Minister in the person’s secure electronic account "
        "and the person has authorized that notices or other communications "
        "may be made available in this manner and has not before that date "
        "revoked that authorization in a manner specified by the Minister.",
        overrides=[
            E(
                "exception",
                "a notice or other communication that refers to the business number of a person",
                "other than a notice or other communication that refers to the business number of a person",
                "Carves out business-number notices and communications, which are governed by s. 335(10.2).",
            ),
            E(
                "deeming",
                "non-business-number electronic notice or communication",
                "is presumed to be sent to the person and received by the person on the date that an electronic message is sent",
                "Presumes sending and receipt on the date the electronic alert message is sent to the person's most recently provided electronic address.",
            ),
            E(
                "deeming",
                "electronic notice or communication considered made available",
                "is considered to be made available if it is posted by the Minister in the person’s secure electronic account",
                "Defines when a notice or communication is considered made available for s. 335(10.1), requiring posting plus unrevoked authorization.",
            ),
        ],
    ),
    R(
        "ETA-335-10.2",
        "335(10.2)",
        "335",
        "definition",
        "the Act",
        "For Part IX, a notice or other communication made available in "
        "readable or perceivable electronic format that refers to a "
        "person's business number is presumed sent and received on the date "
        "it is posted by the Minister in the secure electronic account for "
        "that business number, unless the person requested at least 30 days "
        "before that date, in a manner specified by the Minister, that such "
        "notices or communications be sent by mail. Business number is "
        "defined outside this block; secure electronic account and in a "
        "manner specified by the Minister are named gaps." + DEBT,
        [
            "the notice or other communication is made available in electronic format such that it can be read or perceived by a person or computer system or other similar device",
            "the notice or other communication refers to the business number of a person",
            "the person has not requested, at least 30 days before the posting date and in a manner specified by the Minister, that such notices or other communications be sent by mail",
        ],
        "For the purposes of this Part, a notice or other communication in "
        "respect of a person that is made available in electronic format "
        "such that it can be read or perceived by a person or computer "
        "system or other similar device and that refers to the business "
        "number of a person is presumed to be sent to the person and "
        "received by the person on the date that it is posted by the "
        "Minister in the secure electronic account in respect of the "
        "business number of the person, unless the person has requested, at "
        "least 30 days before that date, in a manner specified by the "
        "Minister, that such notices or other communications be sent by "
        "mail.",
        overrides=[
            E(
                "deeming",
                "business-number electronic notice or communication",
                "is presumed to be sent to the person and received by the person on the date that it is posted by the Minister in the secure electronic account in respect of the business number of the person",
                "Presumes sending and receipt on the posting date in the business-number secure electronic account unless opted out to mail at least 30 days earlier.",
            ),
        ],
        amounts=[
            ("minimum advance notice to request mail delivery for business-account notices, days", 30, 1),
        ],
    ),
    R(
        "ETA-335-11",
        "335(11)",
        "335",
        "definition",
        "the Act",
        "If a notice of assessment has been sent by the Minister as "
        "required under Part IX, the assessment is deemed to have been made "
        "on the day of sending of the notice of assessment." + DEBT,
        [
            "a notice of assessment has been sent by the Minister as required under Part IX",
        ],
        "If a notice of assessment has been sent by the Minister as "
        "required under this Part, the assessment is deemed to have been "
        "made on the day of sending of the notice of assessment.",
        overrides=[
            E(
                "deeming",
                "date an assessment is made",
                "the assessment is deemed to have been made on the day of sending of the notice of assessment",
                "Deems the assessment date to be the day the notice of assessment was sent.",
            ),
        ],
    ),
    R(
        "ETA-335-12",
        "335(12)",
        "335",
        "definition",
        "the Act",
        "In any prosecution for a Part IX offence, the production of a "
        "return, application, certificate, statement or answer required "
        "under Part IX or its regulations, purporting to have been filed, "
        "delivered, made or signed by or on behalf of the person charged, "
        "is evidence that it was filed, delivered, made or signed by or on "
        "behalf of that person." + DEBT,
        [
            "the proceeding is a prosecution for an offence under Part IX",
            "a return, application, certificate, statement or answer required under Part IX or its regulations is produced purporting to have been filed, delivered, made or signed by or on behalf of the person charged",
        ],
        "In any prosecution for an offence under this Part, the production "
        "of a return, an application, a certificate, a statement or an "
        "answer required under this Part or a regulation made under this "
        "Part, purporting to have been filed or delivered by or on behalf "
        "of the person charged with the offence or to have been made or "
        "signed by or on behalf of that person, is evidence that the "
        "return, application, certificate, statement or answer, as the case "
        "may be, was filed or delivered by or on behalf of that person or "
        "was made or signed by or on behalf of that person.",
    ),
    R(
        "ETA-335-12.1",
        "335(12.1)",
        "335",
        "definition",
        "the Act",
        "For Part IX, a document presented by the Minister purporting to be "
        "a print-out of information in respect of a person received under "
        "section 278.1 by the Minister shall be received as evidence (FR: "
        "'est admissible en preuve') and, in the absence of evidence to the "
        "contrary, is proof of the return filed by the person under section "
        "278.1 (electronic filing under s. 278.1 is outside this block)."
        + DEBT,
        [
            "the Minister presents a document purporting to be a print-out of information in respect of a person received under section 278.1 by the Minister",
            "for the prima facie proof prong, there is no evidence to the contrary",
        ],
        "For the purposes of this Part, a document presented by the "
        "Minister purporting to be a print-out of the information in "
        "respect of a person received under section 278.1 by the Minister "
        "shall be received as evidence and, in the absence of evidence to "
        "the contrary, is proof of the return filed by the person under "
        "that section.",
    ),
    R(
        "ETA-335-13",
        "335(13)",
        "335",
        "definition",
        "the Act",
        "In any proceedings under Part IX, the production of a return, "
        "application, certificate, statement or answer required under Part "
        "IX or its regulations, purporting to have been filed, delivered, "
        "made or signed by or on behalf of a person, is evidence that it "
        "was filed, delivered, made or signed by or on behalf of that "
        "person." + DEBT,
        [
            "the proceeding is a proceeding under Part IX",
            "a return, application, certificate, statement or answer required under Part IX or its regulations is produced purporting to have been filed, delivered, made or signed by or on behalf of a person",
        ],
        "In any proceedings under this Part, the production of a return, an "
        "application, a certificate, a statement or an answer required "
        "under this Part or a regulation made under this Part, purporting "
        "to have been filed, delivered, made or signed by or on behalf of a "
        "person, is evidence that the return, application, certificate, "
        "statement or answer, as the case may be, was filed, delivered, "
        "made or signed by or on behalf of that person.",
    ),
    R(
        "ETA-335-14",
        "335(14)",
        "335",
        "definition",
        "the Act",
        "In any prosecution for a Part IX offence, a sworn CRA officer's "
        "affidavit setting out charge of the appropriate records and that "
        "an examination shows an amount required under Part IX to be "
        "remitted to the Receiver General on account of tax, net tax, "
        "penalty or interest has not been received by the Receiver General "
        "is evidence of the statements contained in the affidavit (tax, net "
        "tax and Receiver General defined in s. 123(1), outside this "
        "block)." + DEBT,
        [
            "the proceeding is a prosecution for an offence under Part IX",
            "an officer of the Canada Revenue Agency swears an affidavit before a commissioner or other person authorized to take affidavits",
            "the affidavit sets out that the officer has charge of the appropriate records and that an examination of the records shows an amount required under Part IX to be remitted to the Receiver General on account of tax, net tax, penalty or interest has not been received by the Receiver General",
        ],
        "In any prosecution for an offence under this Part, an affidavit of "
        "an officer of the Canada Revenue Agency, sworn before a "
        "commissioner or other person authorized to take affidavits, "
        "setting out that the officer has charge of the appropriate records "
        "and that an examination of the records shows that an amount "
        "required under this Part to be remitted to the Receiver General on "
        "account of tax, net tax, penalty or interest has not been received "
        "by the Receiver General, is evidence of the statements contained "
        "therein.",
    ),
]

COMBOS = [
    ("ETA-333-2", "notice or other document served on or left at a business", "deeming"),
    ("ETA-334-1", "334(2)", "subjectTo"),
    ("ETA-334-1", "anything sent by first class mail or its equivalent", "deeming"),
    ("ETA-335-10.2", "business-number electronic notice or communication", "deeming"),
    ("ETA-335-11", "date an assessment is made", "deeming"),
]

GOLDEN = [
    (
        "golden_333_service_and_deemed_delivery",
        '(rule_ETA_333_1.kind == .permission && '
        'rule_ETA_333_2.kind == .definition && '
        'edgeExists rules "ETA-333-2" "notice or other document served on or left at a business" .deeming) = true',
    ),
    (
        "golden_334_mail_deeming_subject_to_payment_receipt",
        '(rule_ETA_334_1.kind == .definition && '
        'rule_ETA_334_2.kind == .definition && '
        'edgeExists rules "ETA-334-1" "334(2)" .subjectTo && '
        'edgeExists rules "ETA-334-1" "anything sent by first class mail or its equivalent" .deeming) = true',
    ),
    (
        "golden_335_affidavit_exemption_and_electronic_30_day_rule",
        '(rule_ETA_335_7.kind == .exemption && '
        'rule_ETA_335_10_2.kind == .definition && '
        'edgeExists rules "ETA-335-10.2" "business-number electronic notice or communication" .deeming && '
        'rule_ETA_335_10_2.amounts.map (·.2) == [⟨30, 1⟩] && '
        'rule_ETA_335_11.kind == .definition && '
        'edgeExists rules "ETA-335-11" "date an assessment is made" .deeming) = true',
    ),
]

NUMBER_WORDS = {30: "thirty"}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    xml = open(path, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"<Section [^>]*>(.*?)</Section>", xml, re.S):
        body = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", body)
        if lm:
            label = lm.group(1).strip()
            if label not in out:
                out[label] = strip_tags(body)
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(rules, labels, definition_ids, path):
    lines = [
        "-- Generated by tools/rules_eta-admin-service.py from its encoded rule data. Do not edit by hand.",
        "-- Excise Tax Act (E-15): rules block eta-admin-service (ss. 333 to 335).",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "set_option maxHeartbeats 0",
        "",
        "namespace CaLaw.Rules.EtaAdminService",
        "",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(lean_str(x) for x in labels)}]",
        "",
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}]",
        "",
    ]
    names = []
    for r in rules:
        name = "rule_" + r["id"].replace("-", "_").replace(".", "_")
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
                    f"      {{ kind := .{o['kind']}, target := {lean_str(o['target'])}, "
                    f"targetEncoded := {'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, note := {lean_str(o['note'])} }},"
                )
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append("    formula := none,")
        amts = ", ".join(f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"])
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append("theorem sections_exist : sectionsExist sectionLabels rules = true := by decide")
    lines.append("theorem provisions_match_sections : provisionsMatchSections rules = true := by decide")
    lines.append("theorem quotes_present : quotesPresent rules = true := by decide")
    lines.append("theorem overrides_resolve : overridesResolve rules = true := by decide")
    lines.append("theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide")
    for i, (rid, target, kind) in enumerate(COMBOS):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules "
            f"{lean_str(rid)} {lean_str(target)} .{kind} = true := by decide"
        )
    lines.append("")
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.EtaAdminService")
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    cache = json.load(open(CACHE))
    inst = {i["chapter"]: i for i in cache["en-acts"]}[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer")
        text = texts.get(r["section"], "")
        if r["quote"] not in text:
            failures.append(f"{r['id']}: quote not verbatim in s. {r['section']}")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(f"{r['id']}: override words not verbatim in s. {r['section']}")
            o["targetEncoded"] = o["kind"] != "deeming" and o["target"] in provisions
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: bad defLink {link}")
        for a in r["amounts"]:
            unit = a[0].rsplit(", ", 1)[-1]
            forms = [f"{a[1]:,} {unit}"]
            if a[1] in NUMBER_WORDS:
                forms.append(NUMBER_WORDS[a[1]] + " " + unit)
            if a[2] != 1 or not any(f in r["quote"] for f in forms):
                failures.append(f"{r['id']}: amount {a} not in quote")
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, SLICE)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
    total_edges = sum(len(r["overrides"]) for r in rules)
    enc = sum(1 for r in rules for o in r["overrides"] if o["targetEncoded"])
    print(
        f"{CHAPTER} eta-admin-service: {len(rules)} rules, {total_edges} override edges "
        f"({enc} encoded, {total_edges - enc} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, rendered EtaAdminService.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
