#!/usr/bin/env python3
"""Rules layer: Employment Insurance Act (E-5.6), block ei-admin-enforcement:
Part VI, ss. 126 to 143: certificates and Federal Court registration,
garnishment, inspections, dwelling-house warrants, document/information
requirements and unnamed-persons judicial authorization (s. 126);
qualified privilege (s. 129); payment despite third-party default (s. 130);
referrals to CRA / Commission and judicial deferrals (ss. 131-132);
documentary, postal, and electronic evidence (s. 134); offences and
penalties (ss. 135-137); Social Insurance Number obligation, change of
name, and regulations (ss. 138-140); and reports through the Minister
(s. 142). Repealed sections ss. 127, 128, 133, 141, and 143 carry no rule.

Block id: ei-admin-enforcement. Claim issue #1186.
Statement hash: stmt-2f4f6cf4.
Depends on: ei-regular-benefits (done; Part I definitions and benefit
machinery reused by reference).

Counting unit: one rule per operative subsection; s. 126(22) multi-term
definitions split into one rule per defined term (authorized person,
judge). Total: 44 rules across 13 live sections.

Source: E-5.6.xml (EN and FR), pinned laws-lois-xml snapshot in src-data
(lims:pit-date 2026-06-18, lims:current-date 2026-06-21).

No provision in ss. 126 to 143 computes a closed-form numeric benefit or
tax from inputs (s. 135(3)(a) states statutory fine ranges and discretionary
up-to-double ceilings, recorded in `amounts`); no rule carries a typed
Expr formula. Prose conditions remain marked debt under Design Plan v2.

Run: python3 tools/rules_ei-admin-enforcement.py
Then: lake build CaLaw.Rules.EiAdminEnforcement

Drafter: Google Gemini (google/gemini-4-neon)
Reader: Google Gemini (google/gemini-4-neon, blind bilingual second-reading subagent)
"""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_PATH = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "E-5.6.xml")
CHAPTER = "E-5.6"
BLOCK = "ei-admin-enforcement"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EiAdminEnforcement.lean")
NAMESPACE = "CaLaw.Rules.EiAdminEnforcement"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def norm_text(s):
    s = re.sub(
        r"\s+", " ",
        s.replace("\u2019", "'").replace("\u2018", "'")
        .replace("\u201c", '"').replace("\u201d", '"')
        .replace("\u00a0", " "),
    ).strip()
    return re.sub(r"\s+([.,;:])", r"\1", s)


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def lean_name(rid):
    return "r_" + re.sub(r"[^A-Za-z0-9_]", "_", rid)


def load_xml_sections():
    tree = ET.parse(XML_PATH)
    body = tree.getroot().find("Body")
    out = {}
    for sec in body.iter("Section"):
        lbl = sec.findtext("Label")
        if lbl and lbl.strip() not in out:
            out[lbl.strip()] = norm_text(" ".join(sec.itertext()))
    return out


def load_section_labels():
    if os.path.exists(CACHE):
        cache = json.load(open(CACHE, encoding="utf-8"))
        entry = next((a for a in cache.get("en-acts", [])
                      if a.get("chapter") == CHAPTER), None)
        if entry is not None:
            return [s["label"] for s in entry["sections"]
                    if s.get("ctx") == "body"]
    return list(load_xml_sections().keys())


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


DATA = [
    # --- s. 126: Certificates, garnishment, inspections, warrants, requirements ---
    R(
        "EI-126-1", "126(1)", "126", "power", "the Commission",
        "An unpaid amount payable under Part I, II, or VII.1 may be certified by the Commission (a) without delay if the Commission believes the liable person is attempting to avoid payment, or (b) on the expiration of 30 days after default in any other case.",
        "An amount or part of an amount payable under Part I, II or VII.1 that has not been paid may be certified by the Commission",
        amounts=[("default waiting period before certification, days", 30, 1)],
    ),
    R(
        "EI-126-2", "126(2)", "126", "duty", "the Federal Court",
        "On production to the Federal Court, a s. 126(1) certificate shall be registered in the Court and has the same force and effect as a Court judgment for a debt of the certified amount plus statutory interest to the day of payment.",
        "On production to the Federal Court, the resulting certificate shall be registered in the Court and when registered has the same force and effect, and all proceedings may be taken, as if the certificate were a judgment obtained in the Court",
    ),
    R(
        "EI-126-3", "126(3)", "126", "power", "the Commission",
        "All reasonable costs and charges attendant on registering a s. 126 certificate are recoverable as if they had been certified and registered under s. 126.",
        "All reasonable costs and charges attendant on the registration of the certificate are recoverable in like manner as if they had been certified and the certificate had been registered under this section.",
    ),
    R(
        "EI-126-4", "126(4)", "126", "power", "the Commission",
        "If the Commission knows or suspects a person is or is about to become indebted or liable to pay a person liable under Part I, II, VII.1, or s. 126(7), it may by notice (served personally or by confirmed delivery service) require payment in whole or in part to the Receiver General.",
        "If the Commission has knowledge or suspects that a person is or is about to become indebted or liable to make a payment to a person liable to make a payment under Part I, II or VII.1 or under subsection (7), it may, by a notice served personally or sent by a confirmed delivery service, require the first person to pay the money otherwise payable to the second person in whole or in part to the Receiver General on account of the second person's liability.",
        conds=["The Commission has knowledge or suspects that a person is or is about to become indebted or liable to make a payment to a person liable under Part I, II, VII.1 or subsection 126(7)"],
    ),
    R(
        "EI-126-5", "126(5)", "126", "duty", "an employer",
        "Where the Commission under s. 126(4) requires an employer to garnish an insured person's or individual's remuneration, (a) the requirement applies to all future remuneration payments until the liability is satisfied, and (b) the employer shall pay the stipulated amount out of each remuneration payment to the Receiver General.",
        "If the Commission has, under subsection (4), required an employer to pay to the Receiver General on account of an insured person's liability under Part I or II or an individual's liability under Part VII.I, money otherwise payable by the employer to the insured person or the individual, as the case may be, as remuneration,",
        conds=["The Commission has under subsection 126(4) required an employer to pay remuneration otherwise payable to an insured person or individual to the Receiver General"],
    ),
    R(
        "EI-126-6", "126(6)", "126", "saving", "the Act",
        "The Commission's receipt for money paid as required under s. 126(4) or (5) is a good and sufficient discharge of the original liability to the extent of the payment.",
        "The receipt of the Commission for money paid as required under subsection (4) or (5) is a good and sufficient discharge of the original liability to the extent of the payment.",
    ),
    R(
        "EI-126-7", "126(7)", "126", "definition", "the Act",
        "An amount not paid as required by a garnishment notice under s. 126(4) or (5) is a debt due to Her Majesty.",
        "An amount not paid as required by a notice under subsection (4) or (5) is a debt due to Her Majesty.",
    ),
    R(
        "EI-126-8", "126(8)", "126", "permission", "the Commission",
        "A s. 126(4) notice may be addressed to a person's business name or style, and personal service is valid if left with an adult employee at the addressee's place of business.",
        "A notice mentioned in subsection (4) may be addressed to the name or style under which a person carries on business if the person carries on business under a name or style other than their own name",
    ),
    R(
        "EI-126-9", "126(9)", "126", "permission", "the Commission",
        "A s. 126(4) notice may be addressed to a partnership name, and personal service is valid if served on one partner or left with an adult employee at the partnership's place of business.",
        "A notice mentioned in subsection (4) may be addressed to a partnership name if the person who is to receive it carries on business in partnership under that name",
    ),
    R(
        "EI-126-10", "126(10)", "126", "power", "an authorized person",
        "At any reasonable time for administering or enforcing the Act (other than Part IV), an authorized person may inspect or examine relevant documents, and (a) subject to s. 126(11), enter premises where the authorized person believes on reasonable grounds that persons are/were employed or records are/should be kept, and (b) require the owner, occupant, or person in charge to provide reasonable assistance, answer proper questions, and attend at the premises.",
        "An authorized person may, at any reasonable time, for any purpose relating to the administration or enforcement of this Act, other than Part IV, inspect or examine any document that relates or may relate to the information that is or should be contained in the records or books of account or to the amount of any benefits payable under this Act",
        overrides=[O("subjectTo", "126(11)", "subject to subsection (11)")],
        def_links=["EI-126-22-AUTH"],
    ),
    R(
        "EI-126-11", "126(11)", "126", "prohibition", "an authorized person",
        "If the premises or place is a dwelling-house, an authorized person may enter only with the occupant's consent or under a warrant issued under s. 126(12).",
        "If the premises or place is a dwelling-house, an authorized person may only enter with the consent of the occupant or under the authority of a warrant issued under subsection (12).",
        conds=["The premises or place is a dwelling-house"],
        def_links=["EI-126-22-AUTH"],
    ),
    R(
        "EI-126-12", "126(12)", "126", "power", "a judge",
        "On ex parte application by the Commission, a judge may issue a warrant (subject to conditions) authorizing an authorized person to enter a dwelling-house if satisfied on oath that (a) it is a s. 126(10) premises, (b) entry is necessary for administering/enforcing the Act (other than Part IV), and (c) entry has been or will reasonably be refused.",
        "If, on ex parte application by the Commission, a judge is satisfied by information on oath that",
        conds=[
            "Reasonable grounds exist to believe the dwelling-house is a s. 126(10) premises or place",
            "Entry into the dwelling-house is necessary for administering or enforcing the Act (other than Part IV)",
            "Entry has been refused or reasonable grounds exist to believe entry will be refused",
        ],
        def_links=["EI-126-22-AUTH", "EI-126-22-JUDGE"],
    ),
    R(
        "EI-126-13", "126(13)", "126", "power", "a judge",
        "If not satisfied that dwelling-house entry is necessary, the judge may (a) order the occupant to provide reasonable access to kept documents and (b) make any other appropriate order to carry out the Act (other than Part IV) where access has been or may be expected to be refused.",
        "If the judge is not satisfied that entry into the dwelling-house is necessary for any purpose relating to the administration or enforcement of this Act, other than Part IV, the judge may",
        conds=["The judge is not satisfied that entry into the dwelling-house is necessary"],
        def_links=["EI-126-22-AUTH", "EI-126-22-JUDGE"],
    ),
    R(
        "EI-126-14", "126(14)", "126", "power", "the Commission",
        "Notwithstanding any other provision of the Act, but subject to s. 126(15), the Commission may for administering/enforcing the Act (other than Part IV), by notice served personally or by confirmed delivery service, require any person to provide within a stated reasonable time (a) information or returns, or (b) any document.",
        "Notwithstanding any other provision of this Act, but subject to subsection (15), the Commission may for any purpose relating to the administration or enforcement of this Act, other than Part IV, by notice served personally or by confirmed delivery service, require that any person provide, within such reasonable time as is stated in the notice,",
        overrides=[
            O("notwithstanding", "any other provision of this Act", "Notwithstanding any other provision of this Act"),
            O("subjectTo", "126(15)", "subject to subsection (15)"),
        ],
    ),
    R(
        "EI-126-15", "126(15)", "126", "prohibition", "the Commission",
        "The Commission shall not impose on a third party a s. 126(14) requirement relating to one or more unnamed persons without first obtaining judicial authorization under s. 126(16).",
        "The Commission shall not impose on any person, in this section referred to as a \"third party\", a requirement under subsection (14) to provide information or any document relating to one or more unnamed persons unless it first obtains the authorization of a judge under subsection (16).",
        def_links=["EI-126-22-JUDGE"],
    ),
    R(
        "EI-126-16", "126(16)", "126", "power", "a judge",
        "On ex parte application by the Commission, a judge may (subject to conditions) authorize a s. 126(14) requirement on a third party relating to an unnamed person or group if satisfied on oath that (a) the person or group is ascertainable and (b) the requirement is made to verify compliance with the Act (other than Part IV). Paragraphs (c) and (d) are repealed.",
        "On ex parte application by the Commission, a judge may, subject to such conditions as the judge considers appropriate, authorize the Commission to impose on a third party a requirement under subsection (14) relating to an unnamed person or more than one unnamed person, in this section referred to as the \"group\", if the judge is satisfied by information on oath that",
        conds=[
            "The unnamed person or group is ascertainable",
            "The requirement is made to verify compliance with a duty or obligation under the Act (other than Part IV)",
        ],
        def_links=["EI-126-22-JUDGE"],
    ),
    R(
        "EI-126-17", "126(17)", "126", "duty", "the Commission",
        "If judicial authorization under s. 126(16) is granted, it shall be served together with the s. 126(14) notice.",
        "If the authorization is granted, it shall be served together with the notice mentioned in subsection (14).",
        conds=["Judicial authorization under subsection 126(16) is granted"],
    ),
    R(
        "EI-126-18", "126(18)", "126", "permission", "a third party",
        "A third party served with a s. 126(16) authorization may, within 15 days after service, apply for review to the granting judge (or another judge of the same court if unable to act).",
        "If the authorization is granted, a third party on whom it is served may, within 15 days after it is served, apply for a review of the authorization to the judge who granted it or, if the judge is unable to act, to another judge of the same court.",
        amounts=[("review application deadline after service, days", 15, 1)],
        def_links=["EI-126-22-JUDGE"],
    ),
    R(
        "EI-126-19", "126(19)", "126", "power", "a judge",
        "On hearing a s. 126(18) review application, the judge may cancel the authorization if not then satisfied that ss. 126(16)(a) and (b) are met, or confirm or vary it if satisfied they are met.",
        "On hearing the application, the judge may cancel the authorization previously granted if the judge is not then satisfied that the conditions in paragraphs (16)(a) and (b) have been met and the judge may confirm or vary the authorization if satisfied that those conditions have been met.",
        def_links=["EI-126-22-JUDGE"],
    ),
    R(
        "EI-126-20", "126(20)", "126", "permission", "the inspector, recipient, Commission, or any person acting for the Commission",
        "For a document inspected, examined, or provided under s. 126(10) or (14), (a) the inspector or recipient (or person acting for the Commission) may make copies, and (b) a copy certified by the Commission or an authorized person is evidence of the original's nature and content with the same probative force as the proven original.",
        "If a document is inspected, examined or provided in accordance with subsection (10) or (14),",
        def_links=["EI-126-22-AUTH"],
    ),
    R(
        "EI-126-21", "126(21)", "126", "prohibition", "every person",
        "No person shall hinder, molest, or interfere with any person doing anything authorized under s. 126 (or prevent/attempt to prevent it), and notwithstanding any other Act or law, every person shall, unless unable to do so, do everything required under s. 126.",
        "No person shall hinder, molest or interfere with any person doing anything that the person is authorized to do by or under this section or prevent or attempt to prevent any person from doing any such thing and, notwithstanding any other Act or law, every person shall, unless unable to do so, do everything required by or under this section.",
        overrides=[O("notwithstanding", "any other Act or law", "notwithstanding any other Act or law")],
    ),
    R(
        "EI-126-22-AUTH", "126(22)", "126", "definition", "the Act",
        "Defines 'authorized person' in s. 126 as a person authorized in writing by the Commission for the purposes of s. 126.",
        "authorized person means a person authorized in writing by the Commission for the purposes of this section;",
    ),
    R(
        "EI-126-22-JUDGE", "126(22)", "126", "definition", "the Act",
        "Defines 'judge' in s. 126 as a judge of a superior court having jurisdiction in the province where the matter arises or a judge of the Federal Court.",
        "judge means a judge of a superior court having jurisdiction in the province where the matter arises or a judge of the Federal Court.",
    ),

    # --- ss. 127-128: Repealed [2005, c. 34, s. 64] ---

    # --- s. 129: Qualified privilege ---
    R(
        "EI-129", "129", "129", "saving", "the Act",
        "When an employer, claimant, or other person gives the Commission written, oral, or documentary evidence required for properly determining a claimant's benefit entitlement, giving that evidence is an occasion of qualified privilege.",
        "When an employer, claimant or other person gives the Commission written, oral or documentary evidence required for the proper determination of the entitlement of a claimant to benefits, the giving of the evidence is an occasion of qualified privilege.",
    ),

    # --- s. 130: Payment despite third-party default ---
    R(
        "EI-130", "130", "130", "power", "the Commission",
        "If, because of any person's failure or neglect to comply with the Act or regulations, another person loses the right to claim benefits in whole or in part, the Commission may nevertheless pay the benefits.",
        "If, because of the failure or neglect of any person to comply with this Act or the regulations, another person loses the right to claim, in whole or in part, any benefits to which the person would otherwise be entitled, the Commission may nevertheless pay the benefits.",
        conds=["Another person loses the right to claim benefits in whole or in part due to someone's failure or neglect to comply with the Act or regulations"],
    ),

    # --- s. 131: Referral of s. 90 questions to CRA ---
    R(
        "EI-131-1", "131(1)", "131", "duty", "the justice, judge or court",
        "If a s. 90 insurability/earnings question arises in legal proceedings, the justice, judge, or court shall (a) refer it to an authorized CRA officer and defer further proceedings until the ruling is received (if not already decided), and (b) on receipt of the ruling, proceed with hearing and judgment.",
        "If a question specified in section 90 arises in any legal proceedings, the justice, judge or court before whom it arises shall",
        conds=["A question specified in section 90 arises in legal proceedings"],
    ),
    R(
        "EI-131-2", "131(2)", "131", "duty", "the justice, judge or court",
        "If an appeal has been made under s. 91 or s. 103, the justice, judge, or court shall defer judgment until (a) the Minister of National Revenue's decision (s. 91) or (b) the Tax Court of Canada's decision (s. 103) is received.",
        "If an appeal has been made under section 91 or 103, the justice, judge or court shall defer judgment until",
        conds=["An appeal has been made under section 91 or section 103"],
    ),

    # --- s. 132: Referral of Commission questions ---
    R(
        "EI-132-1", "132(1)", "132", "duty", "the justice, judge or court",
        "If a question that could be decided by the Commission arises in legal proceedings, the justice, judge, or court shall refer it to the Commission and defer further proceedings until the Commission's decision is received.",
        "If a question that could be decided by the Commission arises in any legal proceedings, the justice, judge or court before whom the question arises shall refer the question to the Commission and defer further proceedings until the Commission's decision is received.",
        conds=["A question that could be decided by the Commission arises in legal proceedings"],
    ),
    R(
        "EI-132-2", "132(2)", "132", "duty", "the justice, judge or court",
        "If an appeal from a decision of the Commission (or authorized person) is pending on a question arising in legal proceedings, the justice, judge, or court shall defer further proceedings until the appeal decision is received.",
        "If an appeal from a decision of the Commission, or a person authorized by the Commission, is pending on the question arising in any legal proceedings, the justice, judge or court before whom the question arises shall defer further proceedings until the appeal decision is received.",
        conds=["An appeal from a decision of the Commission or an authorized person is pending on the question"],
    ),
    R(
        "EI-132-3", "132(3)", "132", "duty", "the justice, judge or court",
        "On receipt of the decision under s. 132(1) or (2), the justice, judge, or court shall proceed with hearing and judgment, and in proceedings under the Act the decision is conclusive except in accordance with the Federal Courts Act.",
        "On receipt of the decision, the justice, judge or court shall proceed with the hearing and judgment and, in any proceedings under this Act, the decision is conclusive except in accordance with the Federal Courts Act.",
        overrides=[O("exception", "Federal Courts Act", "except in accordance with the Federal Courts Act")],
    ),

    # --- s. 133: Repealed [2015, c. 13, s. 54] ---

    # --- s. 134: Documentary, postal, and electronic evidence ---
    R(
        "EI-134-1", "134(1)", "134", "applicationGate", "the Act",
        "In proceedings under the Act, certified Commission resolutions/records, documents/entries in Commission custody, statements of contributions/benefits owing, and certified copies/extracts of employer wage/accounting records produced to an inspector are evidence of the facts appearing in them without proof of signature or official character.",
        "In any proceedings under this Act, (a) a document appearing to be a resolution, record or other proceeding of the Commission or other proceeding under this Act or a copy of it, and appearing to be certified by a Commissioner or the Secretary of the Commission,",
    ),
    R(
        "EI-134-2", "134(2)", "134", "applicationGate", "the Act",
        "A certificate of the Commission or an authorized person stating that a notice, request, demand, or other document was sent by mail is evidence that it was received by the addressee in the ordinary course of the mails.",
        "For the purposes of this Act and the regulations and any proceedings under them, a document appearing to be a certificate of the Commission or a person authorized by the Commission to the effect that a notice, request, demand or other document was sent by mail is evidence that the notice, request, demand or other document was received by the addressee in the ordinary course of the mails.",
    ),
    R(
        "EI-134-3", "134(3)", "134", "applicationGate", "the Act",
        "In proceedings under the Act or regulations, a certified print made from a photographic film or electronic permanent record kept by the Commission is admissible in evidence for all purposes for which the recorded document would be admitted, without proof of signature or official character.",
        "In any proceedings under this Act or the regulations, a print that is (a) made from a photographic film or from a document in electronic form made by the Commission for the purpose of keeping a permanent record of a document,",
    ),
    R(
        "EI-134-4", "134(4)", "134", "definition", "the Act",
        "For greater certainty, a reference to a document in s. 134 includes a document in electronic form.",
        "For greater certainty, a reference to a document in this section includes a document in electronic form.",
        overrides=[
            O("forGreaterCertainty", "134(1)", "For greater certainty, a reference to a document in this section includes a document in electronic form."),
            O("forGreaterCertainty", "134(2)", "For greater certainty, a reference to a document in this section includes a document in electronic form."),
            O("forGreaterCertainty", "134(3)", "For greater certainty, a reference to a document in this section includes a document in electronic form."),
        ],
    ),

    # --- ss. 135-137: Offences and penalties ---
    R(
        "EI-135-1", "135(1)", "135", "penalty", "every person",
        "Every person is guilty of a summary conviction offence who: (a) knowingly makes a false or misleading representation in a benefit claim; (b) knowingly provides false/misleading required information; (b.1) knowingly fails to declare earnings for a claimed period; (c) makes a claim or declaration known to be false or misleading by non-disclosure of facts; (d) knowingly negotiates a special warrant for unentitled benefits; (e) knowingly fails to return a special warrant or excess under s. 44; (f) imports/exports a Commission document to defraud; or (g) participates in, assents to, or acquiesces in any of (a)-(f).",
        "Every person is guilty of an offence punishable on summary conviction who (a) in relation to a claim for benefits, makes a representation that the person knows to be false or misleading;",
    ),
    R(
        "EI-135-2", "135(2)", "135", "saving", "the Act",
        "No prosecution for an offence under s. 135 shall be instituted if an administrative penalty for that offence has been imposed under s. 38, s. 39, or s. 65.1.",
        "No prosecution for an offence under this section shall be instituted if a penalty for that offence has been imposed under section 38, 39 or 65.1.",
        conds=["A penalty for that offence has been imposed under section 38, 39 or 65.1"],
        overrides=[O("exception", "135(1)", "No prosecution for an offence under this section shall be instituted if a penalty for that offence has been imposed under section 38, 39 or 65.1.")],
    ),
    R(
        "EI-135-3", "135(3)", "135", "penalty", "every person who commits an offence under section 135",
        "A person who commits a s. 135 offence is liable to (a) a fine of $200 to $5,000 plus up to double the affected/improperly paid benefits (under (i) for para. (1)(b.1) or (ii) in any other appropriate case), or (b) both that fine and imprisonment for up to 6 months.",
        "Every person who commits an offence under this section is liable to (a) a fine of not less than $200 and not more than $5,000 plus,",
        amounts=[
            ("minimum fine, $", 200, 1),
            ("maximum base fine, $", 5000, 1),
            ("maximum additional fine multiplier of benefits, times", 2, 1),
            ("maximum imprisonment, months", 6, 1),
        ],
    ),
    R(
        "EI-136-1", "136(1)", "136", "penalty", "every person",
        "Every person who contravenes the Act or the regulations is guilty of an offence.",
        "Every person who contravenes this Act or the regulations is guilty of an offence.",
    ),
    R(
        "EI-136-2", "136(2)", "136", "penalty", "every person",
        "Every person who delays or obstructs a person authorized by the Commission in exercising powers or performing duties under the Act or regulations is guilty of an offence.",
        "Every person who delays or obstructs a person authorized by the Commission in exercising their powers or performing their duties under this Act or the regulations is guilty of an offence.",
    ),
    R(
        "EI-137", "137", "137", "penalty", "every person guilty of an offence under the Act without a specific penalty",
        "Every person guilty of an offence under the Act for which no specific penalty is provided is liable on summary conviction to a fine of $100 to $2,000, imprisonment for up to 6 months, or both.",
        "Every person who is guilty of an offence under this Act for which no penalty is provided is liable on summary conviction to a fine of not less than $100 and not more than $2,000 or to imprisonment for a term of not more than six months, or to both.",
        amounts=[
            ("minimum fine, $", 100, 1),
            ("maximum fine, $", 2000, 1),
            ("maximum imprisonment, months", 6, 1),
        ],
    ),

    # --- ss. 138-140, 142: Social Insurance Numbers and reports ---
    R(
        "EI-138", "138", "138", "duty", "every person in insurable employment and every Part VII.1 self-employed person",
        "Every person employed in insurable employment and every self-employed person to whom Part VII.1 applies must have a Social Insurance Number assigned under an Act of Parliament.",
        "Every person employed in insurable employment, and every self-employed person in respect of whom Part VII.1 applies, must have a Social Insurance Number that has been assigned to that person under an Act of Parliament.",
    ),
    R(
        "EI-139", "139", "139", "duty", "a person whose name changes",
        "When the name of a person assigned a Social Insurance Number changes (by marriage or otherwise), the person shall inform the Commission within 60 days after the change takes effect, unless they have already informed another empowered authority.",
        "When the name of a person to whom a Social Insurance Number has been assigned changes because of marriage or otherwise, the person shall inform the Commission of their new name within 60 days after the day on which the change of name becomes effective, unless they have already so informed another authority empowered to receive that information.",
        conds=[
            "The name of a person assigned a Social Insurance Number changes",
            "The person has not already informed another authority empowered to receive that information",
        ],
        amounts=[("change-of-name reporting deadline, days", 60, 1)],
    ),
    R(
        "EI-140", "140", "140", "power", "the Commission",
        "For ss. 138 and 139, the Commission may, with Governor in Council approval, make regulations respecting (a) SIN applications, (b) assignment and use of SINs, (c) requirements for SIN holders, and (d) requirements for employers.",
        "For the purposes of sections 138 and 139, the Commission may, with the approval of the Governor in Council, make regulations respecting",
        conds=["The Governor in Council approves the regulations"],
    ),

    # --- s. 141: Repealed [2012, c. 19, s. 308] ---

    R(
        "EI-142", "142", "142", "duty", "the Commission or any other submitting body",
        "All reports, recommendations, and submissions required to be made to the Governor in Council under the Act, whether by the Commission or otherwise, shall be submitted through the Minister.",
        "All reports, recommendations and submissions required to be made to the Governor in Council under this Act, whether by the Commission or otherwise, shall be submitted through the Minister.",
    ),

    # --- s. 143: Repealed [2012, c. 19, s. 250] ---
]

COMBOS = [
    ("EI-126-10", "126(11)", "subjectTo"),
    ("EI-126-14", "126(15)", "subjectTo"),
    ("EI-134-4", "134(1)", "forGreaterCertainty"),
    ("EI-135-2", "135(1)", "exception"),
]


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Employment Insurance Act (E-5.6): rules block ei-admin-enforcement,",
        "-- Part VI, ss. 126 to 143: certificates, inspections, evidence, offences, SINs, reports.",
        "import CaLaw.Rules",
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
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}]",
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
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines += [
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "theorem golden_rule_count : rules.length = 44 := by decide",
        "",
    ]
    for i, (rid, target, kind) in enumerate(combos):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(target)} .{kind} = true := by decide")
    lines += ["", f"end {NAMESPACE}", ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    labels = load_section_labels()
    texts = load_xml_sections()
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
            if link not in definition_ids:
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
    render(rules, labels, definition_ids, COMBOS, SLICE)
    os.makedirs(os.path.dirname(EXPORT), exist_ok=True)
    with open(EXPORT, "w", encoding="utf-8") as f:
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
        f"{n_conds} prose conditions, {len(COMBOS)} combination theorems"
    )
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
