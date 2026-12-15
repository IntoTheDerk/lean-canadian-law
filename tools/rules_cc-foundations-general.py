#!/usr/bin/env python3
# Drafter: Anthropic Claude, Muse Spark
# Reader: Anthropic Claude, Muse Spark (separate pass, second
# reading of the lifted fields only; same family as the drafter,
# so the reading stands as a second reading and earns no
# cross-family credit)
"""Rules block cc-foundations-general: Criminal Code (C-46),
Part I general provisions: ss. 2.1 to 6 and 8 to 20 (general
interpretation, territorial application, presumption of
innocence, child under 12, consent to death, mental disorder,
compulsion, ignorance of law, holidays), extending pilot-cc's
ss. 8, 9 and 19. Split from cc-foundations per Steward's
decision on claim issue #888; claimed under claim issue #960
and approved whole by Steward's decision on that issue
(2026-12-13).

Statement hash: stmt-cca79138 (from claim issue #960, computed
by the site's statementHash over this block's registry scope).
Claim issue: #960.

Pilot reliance (brief: use pilot-cc's rules and definitions
instead of writing them again): pilot-cc already encodes
ss. 8(1), 8(2), 8(3), 9 and 19 of this block's scope (CC-8-1,
CC-8-2, CC-8-3, CC-9, CC-19) and the s. 2 definitions mental
disorder (CC-2-MD), motor vehicle (CC-2-MV) and indictment
(CC-2-IND). None is duplicated here. This slice encodes every
remaining provision in the scope: ss. 2.1, 2.2, 2.3, 3, 3.1,
4, 5, 6, 10, 11, 12, 13, 14, 15, 16, 17, 18 and 20, closed
over the s. 2 definitions those provisions use.

No provision in this block computes a numeric amount; no rule
carries a typed formula. Prose conditions in `conditions` are
recorded as marked debt under Design Plan v2 until Stage 4
Criminal Code domain structures land.

Marked gaps (definition closure = 38 terms: 32 of the 87 s. 2
terms appear in the scope text; 6 encoded in-block, 2 relied
on from pilot-cc, 24 named gaps; plus 3 terms defined inside
the scope provisions themselves, each encoded as its own
rule, and 3 terms with no s. 2 definition or a definition
outside this Act):
  - Encoded in-block (6): Attorney General, Canadian Forces,
    common-law partner, property, valuable security, victim
    (all s. 2).
  - Relied on from pilot-cc (2): mental disorder (s. 2,
    CC-2-MD; used by ss. 2.2(2) and 16), indictment (s. 2,
    CC-2-IND; used by s. 12).
  - Defined inside the scope and encoded from their own
    provisions (3): possession (s. 4(3)), enactment
    (s. 6(3)), sexual intercourse (s. 4(5)).
  - Named gaps (24 s. 2 terms used but not encoded): Act,
    appearance notice, associated personnel, bodily harm,
    clerk of the court, court of appeal, criminal
    organization, criminal organization offence, person,
    firearm, justice, peace officer (slated for
    cc-authority-peace-officers, per the cc-parties-defences
    record), organization, provincial court judge,
    recognizance, release order, summons, terrorism offence,
    terrorist activity, undertaking, unfit to stand trial,
    United Nations personnel, weapon, writing. The content of
    the 18 firearms terms that s. 2.1 imports from s. 84(1)
    sits in s. 84(1), outside this block's scope; CC-2.1
    encodes the import itself.
  - Outside terms (3): offence and spouse (no s. 2
    definition; ordinary meaning), holiday (defined in the
    Interpretation Act, not in this Act).
  - Case-law content the text does not state: what makes an
    act or omission wrong under s. 16 in a given case, and
    the reach of the s. 17 excluded-offence list at its
    edges, are not encoded.

This tool is the checker and renderer. It checks sections,
verbatim quotes, override words, definition links, and renders
CaLaw/Rules/FoundationsGeneral.lean and
results/cc-foundations-general-rules.json.

Run: python3 tools/rules_cc-foundations-general.py
Then: lake env lean CaLaw/Rules/FoundationsGeneral.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "FoundationsGeneral.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-foundations-general-rules.json")


def E(kind, target, words, note=""):
    """An override edge; targetEncoded is computed by main()."""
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
        "ccFgCond": None,
    }


DATA = [
    # ---------------- s. 2 definitions consumed by this slice -------
    R(
        "CC-2-AG",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “Attorney General” means (a) with "
        "respect to proceedings to which this Act applies, the "
        "Attorney General or Solicitor General of the province in "
        "which those proceedings are taken, including his or her "
        "lawful deputy, or, if those proceedings are referred to "
        "in subsection 2.3(1), the Attorney General of Canada or "
        "the Attorney General or Solicitor General of the province "
        "in which those proceedings are taken, including the "
        "lawful deputy of any of them; (b) the Attorney General of "
        "Canada, including his or her lawful deputy, with respect "
        "to Yukon, the Northwest Territories and Nunavut, or "
        "proceedings commenced at the instance of the Government "
        "of Canada and conducted by or on behalf of that "
        "Government in respect of an offence under any Act of "
        "Parliament, other than this Act or the Canada Elections "
        "Act, or any regulation made under such an Act; and (c) "
        "the Director of Public Prosecutions appointed under "
        "subsection 3(1) of the Director of Public Prosecutions "
        "Act with respect to proceedings in relation to an "
        "offence under the Canada Elections Act.",
        [],
        "Attorney General (a) with respect to proceedings to which "
        "this Act applies, means the Attorney General or Solicitor "
        "General of the province in which those proceedings are "
        "taken and includes his or her lawful deputy or, if those "
        "proceedings are referred to in subsection 2.3(1), the "
        "Attorney General of Canada or the Attorney General or "
        "Solicitor General of the province in which those "
        "proceedings are taken and includes the lawful deputy of "
        "any of them, (b) means the Attorney General of Canada and "
        "includes his or her lawful deputy with respect to "
        "(i) Yukon, the Northwest Territories and Nunavut, or "
        "(ii) proceedings commenced at the instance of the "
        "Government of Canada and conducted by or on behalf of "
        "that Government in respect of an offence under any Act of "
        "Parliament — other than this Act or the Canada Elections "
        "Act — or any regulation made under such an Act, and "
        "(c) means the Director of Public Prosecutions appointed "
        "under subsection 3(1) of the Director of Public "
        "Prosecutions Act with respect to proceedings in relation "
        "to an offence under the Canada Elections Act",
    ),
    R(
        "CC-2-CF",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “Canadian Forces” means the armed "
        "forces of Her Majesty raised by Canada.",
        [],
        "Canadian Forces means the armed forces of Her Majesty "
        "raised by Canada",
    ),
    R(
        "CC-2-CLP",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “common-law partner”, in relation "
        "to an individual, means a person who is cohabiting with "
        "the individual in a conjugal relationship, having so "
        "cohabited for a period of at least one year.",
        [],
        "common-law partner , in relation to an individual, means "
        "a person who is cohabiting with the individual in a "
        "conjugal relationship, having so cohabited for a period "
        "of at least one year",
    ),
    R(
        "CC-2-PROP",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “property” includes (a) real and "
        "personal property of every description and deeds and "
        "instruments relating to or evidencing the title or right "
        "to property, or giving a right to recover or receive "
        "money or goods; (b) property originally in the possession "
        "or under the control of any person, and any property into "
        "or for which it has been converted or exchanged and "
        "anything acquired at any time by the conversion or "
        "exchange; and (c) any postal card, postage stamp or other "
        "stamp issued or prepared for issue under the authority of "
        "Parliament or the legislature of a province for the "
        "payment to the Crown or a corporate body of any fee, rate "
        "or duty, whether or not it is in the possession of the "
        "Crown or of any person.",
        [],
        "property includes (a) real and personal property of every "
        "description and deeds and instruments relating to or "
        "evidencing the title or right to property, or giving a "
        "right to recover or receive money or goods, (b) property "
        "originally in the possession or under the control of any "
        "person, and any property into or for which it has been "
        "converted or exchanged and anything acquired at any time "
        "by the conversion or exchange, and (c) any postal card, "
        "postage stamp or other stamp issued or prepared for issue "
        "under the authority of Parliament or the legislature of "
        "a province for the payment to the Crown or a corporate "
        "body of any fee, rate or duty, whether or not it is in "
        "the possession of the Crown or of any person",
    ),
    R(
        "CC-2-VICTIM",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “victim” means a person against "
        "whom an offence has been committed, or is alleged to "
        "have been committed, who has suffered, or is alleged to "
        "have suffered, physical or emotional harm, property "
        "damage or economic loss as the result of the commission "
        "or alleged commission of the offence; it also includes, "
        "for the purposes of sections 672.5, 722 and 745.63, a "
        "person who has suffered physical or emotional harm, "
        "property damage or economic loss as the result of the "
        "commission of an offence against any other person.",
        [],
        "victim means a person against whom an offence has been "
        "committed, or is alleged to have been committed, who has "
        "suffered, or is alleged to have suffered, physical or "
        "emotional harm, property damage or economic loss as the "
        "result of the commission or alleged commission of the "
        "offence and includes, for the purposes of sections "
        "672.5, 722 and 745.63, a person who has suffered physical "
        "or emotional harm, property damage or economic loss as "
        "the result of the commission of an offence against any "
        "other person",
    ),
    R(
        "CC-2-VS",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “valuable security” includes "
        "(a) an order, exchequer acquittance or other security "
        "that entitles or evidences the title of any person to a "
        "share or interest in a public stock or fund or in any "
        "fund of a body corporate, company or society, or to a "
        "deposit in a financial institution; (b) any debenture, "
        "deed, bond, bill, note, warrant, order or other security "
        "for money or for payment of money; (c) a document of "
        "title to lands or goods wherever situated; (d) a stamp "
        "or writing that secures or evidences title to or an "
        "interest in a chattel personal, or that evidences "
        "delivery of a chattel personal; and (e) a release, "
        "receipt, discharge or other instrument evidencing "
        "payment of money.",
        [],
        "valuable security includes (a) an order, exchequer "
        "acquittance or other security that entitles or evidences "
        "the title of any person (i) to a share or interest in a "
        "public stock or fund or in any fund of a body corporate, "
        "company or society, or (ii) to a deposit in a financial "
        "institution, (b) any debenture, deed, bond, bill, note, "
        "warrant, order or other security for money or for payment "
        "of money, (c) a document of title to lands or goods "
        "wherever situated, (d) a stamp or writing that secures "
        "or evidences title to or an interest in a chattel "
        "personal, or that evidences delivery of a chattel "
        "personal, and (e) a release, receipt, discharge or other "
        "instrument evidencing payment of money",
    ),
    # ---------------- s. 2.1: Firearms terms by reference -----------
    R(
        "CC-2.1",
        "2.1",
        "2.1",
        "definition",
        "the Act",
        "In this Act, the listed firearms terms (ammunition, "
        "antique firearm, automatic firearm, cartridge magazine, "
        "cross-bow, firearm part, handgun, imitation firearm, "
        "prohibited ammunition, prohibited device, prohibited "
        "firearm, prohibited weapon, replica firearm, restricted "
        "firearm and restricted weapon), and authorization, "
        "licence and registration certificate when used in "
        "relation to those words and expressions, have the same "
        "meaning as in subsection 84(1). A definition by "
        "cross-reference: the reference is recorded in this "
        "statement, per docs/rule-shape.md; the s. 84(1) "
        "definitions themselves are outside this block's scope "
        "and are a named gap.",
        [],
        "In this Act, ammunition , antique firearm , automatic "
        "firearm , cartridge magazine , cross-bow , firearm part , "
        "handgun , imitation firearm , prohibited ammunition , "
        "prohibited device , prohibited firearm , prohibited "
        "weapon , replica firearm , restricted firearm and "
        "restricted weapon , as well as authorization , licence "
        "and registration certificate when used in relation to "
        "those words and expressions, have the same meaning as in "
        "subsection 84(1)",
    ),
    # ---------------- s. 2.2: Acting on victim's behalf -------------
    R(
        "CC-2.2-1",
        "2.2(1)",
        "2.2",
        "permission",
        "an individual listed in paragraphs (a) to (e) acting on "
        "a victim's behalf",
        "For the purposes of sections 606, 672.5, 715.37, 722, "
        "737.1 and 745.63, any of the following individuals may "
        "act on the victim's behalf if the victim is dead or "
        "incapable of acting on their own behalf: (a) the "
        "victim's spouse, or if the victim is dead, their spouse "
        "at the time of death; (b) the victim's common-law "
        "partner, or if the victim is dead, their common-law "
        "partner at the time of death; (c) a relative or "
        "dependant of the victim; (d) an individual who has in "
        "law or fact custody, or is responsible for the care or "
        "support, of the victim; and (e) an individual who has "
        "in law or fact custody, or is responsible for the care "
        "or support, of a dependant of the victim. External gaps: "
        "'spouse' has no s. 2 definition and is not encoded; "
        "'victim' and 'common-law partner' are encoded in this "
        "slice (CC-2-VICTIM, CC-2-CLP). Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "the provision invoked is one of sections 606, 672.5, "
            "715.37, 722, 737.1 and 745.63",
            "the victim is dead or incapable of acting on their "
            "own behalf",
        ],
        "For the purposes of sections 606, 672.5, 715.37, 722, "
        "737.1 and 745.63, any of the following individuals may "
        "act on the victim’s behalf if the victim is dead or "
        "incapable of acting on their own behalf: (a) the "
        "victim’s spouse, or if the victim is dead, their spouse "
        "at the time of death; (b) the victim’s common-law "
        "partner, or if the victim is dead, their common-law "
        "partner at the time of death; (c) a relative or "
        "dependant of the victim; (d) an individual who has in "
        "law or fact custody, or is responsible for the care or "
        "support, of the victim; and (e) an individual who has "
        "in law or fact custody, or is responsible for the care "
        "or support, of a dependant of the victim",
        defLinks=["CC-2-VICTIM", "CC-2-CLP"],
    ),
    R(
        "CC-2.2-2",
        "2.2(2)",
        "2.2",
        "exemption",
        "an individual who would otherwise act on a victim's behalf",
        "An individual is not entitled to act on a victim's "
        "behalf if the individual is an accused in relation to "
        "the offence or alleged offence that resulted in the "
        "victim suffering harm or loss, or is an individual who "
        "is found guilty of that offence or who is found not "
        "criminally responsible on account of mental disorder or "
        "unfit to stand trial in respect of that offence. The "
        "exclusion is carried as an exemption from the s. 2.2(1) "
        "entitlement, with the exception edge on this rule. "
        "'Mental disorder' is encoded in pilot-cc (CC-2-MD) and "
        "relied on, not duplicated. 'Unfit to stand trial' is an "
        "s. 2 term used here and not encoded in this slice. "
        "Bilingual note: the French text reverses the order of "
        "the last two disqualifiers (unfit to stand trial before "
        "not criminally responsible on account of mental "
        "disorder); the set of disqualifiers and the effect are "
        "the same, and the English text is encoded. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the individual is an accused in relation to the "
            "offence or alleged offence that resulted in the "
            "victim suffering harm or loss, or has been found "
            "guilty of that offence, or found not criminally "
            "responsible on account of mental disorder or unfit "
            "to stand trial in respect of that offence",
        ],
        "An individual is not entitled to act on a victim’s "
        "behalf if the individual is an accused in relation to "
        "the offence or alleged offence that resulted in the "
        "victim suffering harm or loss or is an individual who is "
        "found guilty of that offence or who is found not "
        "criminally responsible on account of mental disorder or "
        "unfit to stand trial in respect of that offence",
        overrides=[
            E(
                "exception",
                "2.2(1)",
                "An individual is not entitled to act on a "
                "victim’s behalf if the individual is an accused "
                "in relation to the offence",
                "The disqualification sits on this provision, "
                "where the exception words appear; the encoded "
                "target is the entitlement rule, s. 2.2(1).",
            )
        ],
        defLinks=["CC-2-VICTIM"],
    ),
    # ---------------- s. 2.3: Attorney General proceedings ----------
    R(
        "CC-2.3-1",
        "2.3(1)",
        "2.3",
        "definition",
        "the Act",
        "The proceedings for the purposes of paragraph (a) of "
        "the definition Attorney General in section 2 are: "
        "(a) proceedings in relation to the listed offences "
        "under ss. 7(2.01), (2.3), (2.31), (2.35) or (2.36) or "
        "ss. 57, 58, 83.12, 103, 104, 121.1, 380, 382, 382.1, "
        "391, 400, 424.1, 431.1, 467.11 or 467.111, or in "
        "relation to any terrorism offence; (b) proceedings in "
        "relation to an offence against a member of United "
        "Nations personnel or associated personnel under "
        "sections 235, 236, 266 to 269, 269.1, 271 to 273, 279 "
        "or 279.1; (c) proceedings in relation to an "
        "offence referred to in s. 7(3.71), or a paragraph "
        "83.01(1)(a) terrorist activity offence committed "
        "outside Canada and deemed committed in Canada under "
        "the listed s. 7 subsections; (d) proceedings in "
        "relation to an offence whose act or omission is a "
        "paragraph 83.01(1)(b) terrorist activity committed "
        "outside Canada and deemed committed in Canada under "
        "s. 7(3.74) or (3.75); (e) a proceeding in relation to a "
        "s. 811 offence arising out of a breach of a recognizance "
        "made under s. 810.01 or 810.011, if the Attorney "
        "General has given consent to the information referred "
        "to in those sections; and (f) proceedings "
        "under ss. 83.13, 83.14, 83.222, 83.223 or 83.3. The "
        "deemings in paragraphs (c) and (d) are s. 7's "
        "deemings, incorporated here by reference; one deeming "
        "edge records the paragraph (c) incorporation. "
        "External gaps: 'terrorism offence', 'terrorist "
        "activity', 'United Nations personnel' and 'associated "
        "personnel' are s. 2 terms used here and not encoded "
        "in this slice.",
        [],
        "The proceedings for the purposes of paragraph (a) of "
        "the definition Attorney General in section 2 are "
        "(a) proceedings in relation to an offence under "
        "subsection 7(2.01), (2.3), (2.31), (2.35) or (2.36) or "
        "section 57, 58, 83.12, 103, 104, 121.1, 380, 382, "
        "382.1, 391, 400, 424.1, 431.1, 467.11 or 467.111 or in "
        "relation to any terrorism offence; (b) proceedings in "
        "relation to an offence against a member of United "
        "Nations personnel or associated personnel under "
        "section 235, 236, 266 to 269, 269.1, 271 to 273, 279 "
        "or 279.1; (c) proceedings in relation to an offence "
        "referred to in subsection 7(3.71) or in relation to an "
        "offence referred to in paragraph (a) of the definition "
        "terrorist activity in subsection 83.01(1) if the act or "
        "omission constituting the offence was committed "
        "outside Canada and is deemed under any of subsections "
        "7(2), (2.1) to (2.21), (3), (3.1), (3.72) and (3.73) "
        "to have been committed in Canada; (d) proceedings in "
        "relation to an offence if the act or omission "
        "constituting the offence is a terrorist activity "
        "referred to in paragraph (b) of the definition "
        "terrorist activity in subsection 83.01(1) and was "
        "committed outside Canada and is deemed by virtue of "
        "subsection 7(3.74) or (3.75) to have been committed in "
        "Canada; (e) a proceeding in relation to an offence "
        "under section 811 that arises out of a breach of a "
        "recognizance made under section 810.01 or 810.011, if "
        "he or she has given consent to the information "
        "referred to in those sections; and (f) proceedings "
        "under section 83.13, 83.14, 83.222, 83.223 or 83.3",
        overrides=[
            E(
                "deeming",
                "an offence committed outside Canada, deemed "
                "to have been committed in Canada under section 7",
                "is deemed under any of subsections 7(2), (2.1) "
                "to (2.21), (3), (3.1), (3.72) and (3.73) to have "
                "been committed in Canada",
                "The deeming is s. 7's, not this provision's: "
                "paragraph (c) incorporates it by reference, "
                "and the edge records the incorporation. The "
                "target is a subject matter, not a provision, "
                "so the edge is never marked encoded "
                "(docs/rule-shape.md). Paragraph (d)'s deeming "
                "under s. 7(3.74) or (3.75) is recorded in the "
                "statement.",
            )
        ],
        defLinks=["CC-2-AG"],
    ),
    R(
        "CC-2.3-2",
        "2.3(2)",
        "2.3",
        "power",
        "the Attorney General of Canada or his or her lawful "
        "deputy",
        "For greater certainty, the Attorney General of Canada "
        "or his or her lawful deputy may, in respect of an "
        "offence referred to in subsection 2.3(1) or an offence "
        "under any Act of Parliament, other than this Act or "
        "the Canada Elections Act, or any regulation made under "
        "such an Act, exercise all the powers and perform all "
        "the duties and functions assigned to the Attorney "
        "General by or under this Act; those powers include the "
        "power to commence and to conduct (a) a proceeding for "
        "conspiring or attempting to commit such an offence or "
        "for being an accessory after the fact or counselling a "
        "person to be a party to such an offence; (b) a "
        "proceeding in relation to a criminal organization "
        "offence that arises out of conduct that relates, in "
        "whole or in part, to any offence for which he or she "
        "has the power to commence and to conduct a proceeding; "
        "(c) a proceeding in relation to an offence referred to "
        "in section 354, 355.2, 355.4 or 462.31 that arises out "
        "of conduct that relates, in whole or in part, to any "
        "offence for which he or she has the power to commence "
        "and to conduct a proceeding or out of any act or "
        "omission that, if it had occurred in Canada, would "
        "have constituted such an offence; (d) a proceeding for "
        "the breach of any court order made in the course of a "
        "proceeding commenced or conducted by him or her; "
        "(e) a proceeding for the failure to comply with any "
        "condition associated with the release of a person by "
        "a peace officer or other competent authority, "
        "including a condition to appear at a specified time "
        "and place, in relation to any offence for which he or "
        "she has the power to commence and to conduct a "
        "proceeding; and (f) any ancillary proceedings in "
        "relation to any offence for which he or she has the "
        "power to commence and to conduct a proceeding. "
        "Bilingual note: the French text of paragraph (f) "
        "renders 'any ancillary proceedings' without the "
        "'ancillary' qualifier; the reach is the same in "
        "context, and the English text is encoded. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "for the proceedings described in paragraphs (b), "
            "(c), (e) and (f), the offence, failure or "
            "proceeding arises out of conduct that relates, in "
            "whole or in part, to an offence for which the "
            "Attorney General of Canada has the power to "
            "commence and to conduct a proceeding, or, for "
            "paragraph (c), out of any act or omission that, if "
            "it had occurred in Canada, would have constituted "
            "such an offence",
        ],
        "For greater certainty, the Attorney General of Canada "
        "or his or her lawful deputy may, in respect of an "
        "offence referred to in subsection (1) or an offence "
        "under any Act of Parliament — other than this Act or "
        "the Canada Elections Act — or any regulation made under "
        "such an Act, exercise all the powers and perform all "
        "the duties and functions assigned to the Attorney "
        "General by or under this Act, and those powers include "
        "the power to commence and to conduct (a) a proceeding "
        "for conspiring or attempting to commit such an offence "
        "or for being an accessory after the fact or counselling "
        "a person to be a party to such an offence; (b) a "
        "proceeding in relation to a criminal organization "
        "offence that arises out of conduct that relates, in "
        "whole or in part, to any offence for which he or she "
        "has the power to commence and to conduct a proceeding; "
        "(c) a proceeding in relation to an offence referred to "
        "in section 354, 355.2, 355.4 or 462.31 that arises out "
        "of conduct that relates, in whole or in part, to any "
        "offence for which he or she has the power to commence "
        "and to conduct a proceeding or out of any act or "
        "omission that, if it had occurred in Canada, would "
        "have constituted such an offence; (d) a proceeding for "
        "the breach of any court order made in the course of a "
        "proceeding commenced or conducted by him or her; "
        "(e) a proceeding for the failure to comply with any "
        "condition associated with the release of a person by a "
        "peace officer or other competent authority — including "
        "a condition to appear at a specified time and place — "
        "in relation to any offence for which he or she has the "
        "power to commence and to conduct a proceeding; and "
        "(f) any ancillary proceedings in relation to any "
        "offence for which he or she has the power to commence "
        "and to conduct a proceeding",
        overrides=[
            E(
                "forGreaterCertainty",
                "2",
                "For greater certainty, the Attorney General of "
                "Canada or his or her lawful deputy may, in "
                "respect of an offence referred to in subsection "
                "(1)",
                "The clarification operates on the s. 2 "
                "definition of Attorney General: subsection (1) "
                "is itself defined as the list of proceedings "
                "for the purposes of paragraph (a) of that "
                "definition, so the powers clarified here are "
                "powers the definition assigns, and the edge "
                "targets the definition, encoded in this slice "
                "(CC-2-AG).",
            )
        ],
        defLinks=["CC-2-AG"],
    ),
    R(
        "CC-2.3-3",
        "2.3(3)",
        "2.3",
        "power",
        "the Director of Public Prosecutions",
        "For greater certainty, in respect of an offence under "
        "the Canada Elections Act, the Director of Public "
        "Prosecutions, subject to the Director of Public "
        "Prosecutions Act, exercises the powers and performs "
        "the duties and functions of the Attorney General of "
        "Canada referred to in subsection 2.3(2). The rule "
        "operates by reference to the s. 2.3(2) powers rule "
        "(CC-2.3-2, a power rule, not a definition, so it "
        "carries no defLink) and to the s. 2 definition of "
        "Attorney General (CC-2-AG, linked). The 'subject to' "
        "limit is carried as a subjectTo edge and as a "
        "condition. Prose conditions marked debt (Design Plan "
        "v2).",
        [
            "subject to the Director of Public Prosecutions Act",
        ],
        "For greater certainty, in respect of an offence under "
        "the Canada Elections Act , the Director of Public "
        "Prosecutions, subject to the Director of Public "
        "Prosecutions Act , exercises the powers and performs "
        "the duties and functions of the Attorney General of "
        "Canada referred to in subsection (2)",
        overrides=[
            E(
                "forGreaterCertainty",
                "2.3(2)",
                "For greater certainty, in respect of an offence "
                "under the Canada Elections Act , the Director of "
                "Public Prosecutions",
                "The clarification sits on this provision; the "
                "encoded target is the s. 2.3(2) powers rule.",
            ),
            E(
                "subjectTo",
                "the Director of Public Prosecutions Act",
                "subject to the Director of Public Prosecutions "
                "Act",
                "The limit aims at another Act, not at one "
                "provision in this slice, so the edge is not "
                "marked encoded.",
            ),
        ],
        defLinks=["CC-2-AG"],
    ),
    # ---------------- s. 3: Descriptive cross-references ------------
    R(
        "CC-3",
        "3",
        "3",
        "definition",
        "the Act",
        "Where, in any provision of this Act, a reference to "
        "another provision of this Act or a provision of any "
        "other Act is followed by words in parenthesis that are "
        "or purport to be descriptive of the subject-matter of "
        "the provision referred to, the words in parenthesis "
        "form no part of the provision in which they occur but "
        "shall be deemed to have been inserted for convenience "
        "of reference only. A construction rule, carried as a "
        "definition under docs/rule-shape.md; the deeming is "
        "carried as an override edge.",
        [],
        "Where, in any provision of this Act, a reference to "
        "another provision of this Act or a provision of any "
        "other Act is followed by words in parenthesis that are "
        "or purport to be descriptive of the subject-matter of "
        "the provision referred to, the words in parenthesis "
        "form no part of the provision in which they occur but "
        "shall be deemed to have been inserted for convenience "
        "of reference only",
        overrides=[
            E(
                "deeming",
                "inserted for convenience of reference only",
                "shall be deemed to have been inserted for "
                "convenience of reference only",
                "A deeming: the descriptive words in "
                "parenthesis are treated as inserted for "
                "convenience of reference only. The target is a "
                "subject matter, not a provision, so the edge is "
                "never marked encoded (docs/rule-shape.md).",
            )
        ],
    ),
    # ---------------- s. 3.1: Effect of judicial acts ---------------
    R(
        "CC-3.1-1",
        "3.1(1)",
        "3.1",
        "definition",
        "the Act",
        "Unless otherwise provided or ordered, anything done by "
        "a court, justice or judge is effective from the moment "
        "it is done, whether or not it is reduced to writing. "
        "External gaps: 'court', 'justice' and 'judge' in their "
        "generic use are not encoded in this slice; s. 2 defines "
        "only specific courts and officers.",
        [
            "it is not otherwise provided or ordered",
        ],
        "Unless otherwise provided or ordered, anything done by "
        "a court, justice or judge is effective from the moment "
        "it is done, whether or not it is reduced to writing",
    ),
    R(
        "CC-3.1-2",
        "3.1(2)",
        "3.1",
        "permission",
        "the clerk of the court",
        "Unless otherwise provided or ordered, if anything is "
        "done from the bench by a court, justice or judge and "
        "it is reduced to writing, the clerk of the court may "
        "sign the writing. External gap: 'clerk of the court' "
        "is an s. 2 term used here and not encoded in this "
        "slice.",
        [
            "it is not otherwise provided or ordered",
            "the thing was done from the bench by a court, "
            "justice or judge and is reduced to writing",
        ],
        "Unless otherwise provided or ordered, if anything is "
        "done from the bench by a court, justice or judge and it "
        "is reduced to writing, the clerk of the court may sign "
        "the writing",
    ),
    # ---------------- s. 4: Interpretation rules --------------------
    R(
        "CC-4-1",
        "4(1)",
        "4",
        "definition",
        "the Act",
        "For the purposes of this Act, a postal card or stamp "
        "referred to in paragraph (c) of the definition property "
        "in section 2 shall be deemed to be a chattel and to be "
        "equal in value to the amount of the postage, rate or "
        "duty expressed on its face. The deeming is carried as "
        "an override edge, per docs/rule-shape.md.",
        [],
        "For the purposes of this Act, a postal card or stamp "
        "referred to in paragraph (c) of the definition property "
        "in section 2 shall be deemed to be a chattel and to be "
        "equal in value to the amount of the postage, rate or "
        "duty expressed on its face",
        overrides=[
            E(
                "deeming",
                "a chattel",
                "shall be deemed to be a chattel and to be equal "
                "in value to the amount of the postage, rate or "
                "duty expressed on its face",
                "A deeming: the card or stamp is treated as a "
                "chattel of the stated value. The target is a "
                "subject matter, not a provision, so the edge is "
                "never marked encoded (docs/rule-shape.md).",
            )
        ],
        defLinks=["CC-2-PROP"],
    ),
    R(
        "CC-4-2",
        "4(2)",
        "4",
        "definition",
        "the Act",
        "For the purposes of this Act, where value is material, "
        "the value of a valuable security is: (a) for a security "
        "mentioned in paragraph (a) or (b) of the definition "
        "valuable security in section 2, the value of the share, "
        "interest, deposit or unpaid money, as the case may be, "
        "that is secured by the valuable security; (b) for a "
        "security mentioned in paragraph (c) or (d) of that "
        "definition, the value of the lands, goods, chattel "
        "personal or interest in the chattel personal, as the "
        "case may be; and (c) for a security mentioned in "
        "paragraph (e) of that definition, the amount of money "
        "that has been paid.",
        [
            "the value of the valuable security is material",
        ],
        "the following rules apply for the purpose of "
        "determining the value of a valuable security where "
        "value is material: (a) where the valuable security is "
        "one mentioned in paragraph (a) or (b) of the definition "
        "valuable security in section 2, the value is the value "
        "of the share, interest, deposit or unpaid money, as the "
        "case may be, that is secured by the valuable security; "
        "(b) where the valuable security is one mentioned in "
        "paragraph (c) or (d) of the definition valuable "
        "security in section 2, the value is the value of the "
        "lands, goods, chattel personal or interest in the "
        "chattel personal, as the case may be; and (c) where the "
        "valuable security is one mentioned in paragraph (e) of "
        "the definition valuable security in section 2, the "
        "value is the amount of money that has been paid",
        defLinks=["CC-2-VS"],
    ),
    R(
        "CC-4-3",
        "4(3)",
        "4",
        "definition",
        "the Act",
        "For the purposes of this Act, (a) a person has anything "
        "in possession when he has it in his personal possession "
        "or knowingly has it in the actual possession or custody "
        "of another person, or has it in any place, whether or "
        "not that place belongs to or is occupied by him, for "
        "the use or benefit of himself or of another person; and "
        "(b) where one of two or more persons, with the "
        "knowledge and consent of the rest, has anything in his "
        "custody or possession, it shall be deemed to be in the "
        "custody and possession of each and all of them. The "
        "term 'possession' is defined by this provision itself; "
        "the joint-custody deeming is carried as an override "
        "edge, per docs/rule-shape.md.",
        [],
        "For the purposes of this Act, (a) a person has "
        "anything in possession when he has it in his personal "
        "possession or knowingly (i) has it in the actual "
        "possession or custody of another person, or (ii) has it "
        "in any place, whether or not that place belongs to or "
        "is occupied by him, for the use or benefit of himself "
        "or of another person; and (b) where one of two or more "
        "persons, with the knowledge and consent of the rest, "
        "has anything in his custody or possession, it shall be "
        "deemed to be in the custody and possession of each and "
        "all of them",
        overrides=[
            E(
                "deeming",
                "the custody and possession of each and all of "
                "them",
                "it shall be deemed to be in the custody and "
                "possession of each and all of them",
                "A deeming: joint custody with knowledge and "
                "consent is treated as custody and possession by "
                "every one of them. The target is a subject "
                "matter, not a provision, so the edge is never "
                "marked encoded (docs/rule-shape.md).",
            )
        ],
    ),
    R(
        "CC-4-4",
        "4(4)",
        "4",
        "definition",
        "the Act",
        "Where an offence that is dealt with in this Act relates "
        "to a subject that is dealt with in another Act, the "
        "words and expressions used in this Act with respect to "
        "that offence have, subject to this Act, the meaning "
        "assigned to them in that other Act.",
        [
            "the offence dealt with in this Act relates to a "
            "subject that is dealt with in another Act",
        ],
        "Where an offence that is dealt with in this Act relates "
        "to a subject that is dealt with in another Act, the "
        "words and expressions used in this Act with respect to "
        "that offence have, subject to this Act, the meaning "
        "assigned to them in that other Act",
        overrides=[
            E(
                "subjectTo",
                "this Act",
                "subject to this Act",
                "The borrowing of meaning is subordinated to "
                "this Act itself; the target names the whole Act, "
                "not one provision, so the edge is not marked "
                "encoded. Bilingual note: the French text reads "
                "'sous réserve des autres dispositions de la "
                "présente loi' (the other provisions of this "
                "Act); the subordinating effect is the same, and "
                "the English text is encoded.",
            )
        ],
    ),
    R(
        "CC-4-5",
        "4(5)",
        "4",
        "definition",
        "the Act",
        "For the purposes of this Act, sexual intercourse is "
        "complete on penetration to even the slightest degree, "
        "notwithstanding that seed is not emitted. The term "
        "'sexual intercourse' is defined by this provision "
        "itself. The 'notwithstanding' is concessive over a "
        "fact (non-emission), not over a provision, and is "
        "carried as a fact-based notwithstanding edge, on the "
        "precedent of CC-23.1-FGC in cc-parties-defences. "
        "Bilingual note: the French text is concessive without "
        "the override word ('bien qu'il n'y ait pas émission "
        "de semence'); the effect is the same, and the English "
        "text is encoded.",
        [],
        "For the purposes of this Act, sexual intercourse is "
        "complete on penetration to even the slightest degree, "
        "notwithstanding that seed is not emitted",
        overrides=[
            E(
                "notwithstanding",
                "that seed is not emitted",
                "notwithstanding that seed is not emitted",
                "Fact-based notwithstanding edge (not a "
                "provision override): non-emission does not "
                "defeat completeness.",
            )
        ],
    ),
    R(
        "CC-4-6",
        "4(6)",
        "4",
        "permission",
        "the person claiming to have served, given or sent the "
        "document or notice, or a peace officer",
        "For the purposes of this Act, the service of any "
        "document and the giving or sending of any notice may "
        "be proved (a) by oral evidence given under oath by, or "
        "by the affidavit or solemn declaration of, the person "
        "claiming to have served, given or sent it; or (b) in "
        "the case of a peace officer, by a statement in writing "
        "certifying that the document was served or the notice "
        "was given or sent by the peace officer, and such a "
        "statement is deemed to be a statement made under oath. "
        "The deeming is carried as an override edge, per "
        "docs/rule-shape.md. External gap: 'peace officer' is "
        "an s. 2 term used here and not encoded in this slice "
        "(slated for cc-authority-peace-officers).",
        [],
        "the service of any document and the giving or sending "
        "of any notice may be proved (a) by oral evidence given "
        "under oath by, or by the affidavit or solemn declaration "
        "of, the person claiming to have served, given or sent "
        "it; or (b) in the case of a peace officer, by a "
        "statement in writing certifying that the document was "
        "served or the notice was given or sent by the peace "
        "officer, and such a statement is deemed to be a "
        "statement made under oath",
        overrides=[
            E(
                "deeming",
                "a statement made under oath",
                "such a statement is deemed to be a statement "
                "made under oath",
                "A deeming: the peace officer's written "
                "certificate is treated as a statement made under "
                "oath. The target is a subject matter, not a "
                "provision, so the edge is never marked encoded "
                "(docs/rule-shape.md).",
            )
        ],
    ),
    R(
        "CC-4-61",
        "4(6.1)",
        "4",
        "permission",
        "a person proving service of documents",
        "Despite subsection 4(6), the service of documents may "
        "be proved in accordance with the laws of a province "
        "relating to offences created by the laws of that "
        "province.",
        [],
        "Despite subsection (6), the service of documents may "
        "be proved in accordance with the laws of a province "
        "relating to offences created by the laws of that "
        "province",
        overrides=[
            E(
                "notwithstanding",
                "4(6)",
                "Despite subsection (6)",
                "The displacement sits on this provision, where "
                "the despite words appear; the encoded target is "
                "the s. 4(6) proof-of-service rule.",
            )
        ],
    ),
    R(
        "CC-4-7",
        "4(7)",
        "4",
        "power",
        "the court",
        "Despite subsections 4(6) and 4(6.1), the court may "
        "require the person who appears to have signed an "
        "affidavit, a solemn declaration or a statement in "
        "accordance with that subsection to appear before it "
        "for examination or cross-examination in respect of the "
        "issue of proof of service or of the giving or sending "
        "of any notice.",
        [],
        "Despite subsection (6) or (6.1), the court may require "
        "the person who appears to have signed an affidavit, a "
        "solemn declaration or a statement in accordance with "
        "that subsection to appear before it for examination or "
        "cross-examination in respect of the issue of proof of "
        "service or of the giving or sending of any notice",
        overrides=[
            E(
                "notwithstanding",
                "4(6)",
                "Despite subsection (6) or (6.1)",
                "One quoted phrase carries both notwithstanding "
                "edges; the full note sits on the first edge. "
                "The displacement sits on this provision, where "
                "the despite words appear; the encoded targets "
                "are the s. 4(6) and s. 4(6.1) proof rules.",
            ),
            E(
                "notwithstanding",
                "4(6.1)",
                "Despite subsection (6) or (6.1)",
            ),
        ],
    ),
    R(
        "CC-4-8",
        "4(8)",
        "4",
        "definition",
        "the Act",
        "For greater certainty, for the purposes of this Act, "
        "if the elements of an offence contain an explicit or "
        "implicit element of communication without specifying "
        "the means of communication, the communication may also "
        "be made by a means of telecommunication.",
        [],
        "For greater certainty, for the purposes of this Act, "
        "if the elements of an offence contain an explicit or "
        "implicit element of communication without specifying "
        "the means of communication, the communication may also "
        "be made by a means of telecommunication",
        overrides=[
            E(
                "forGreaterCertainty",
                "the elements of an offence",
                "For greater certainty, for the purposes of this "
                "Act, if the elements of an offence contain an "
                "explicit or implicit element of communication "
                "without specifying the means of communication",
                "The clarification aims at offence elements "
                "generally, a subject matter rather than one "
                "provision, so the edge is not marked encoded.",
            )
        ],
    ),
    # ---------------- s. 5: Canadian Forces not affected ------------
    R(
        "CC-5",
        "5",
        "5",
        "saving",
        "the Act",
        "Nothing in this Act affects any law relating to the "
        "government of the Canadian Forces. A saving: the "
        "provision preserves the Canadian Forces law from this "
        "Act, carried with an exception edge naming the "
        "preserved law, per docs/rule-shape.md. Bilingual "
        "note: the French text preserves laws 'relatives à "
        "l'administration des Forces canadiennes' "
        "(administration) where the English text says "
        "'relating to the government of the Canadian Forces'; "
        "the meaning is shared, and the English text is "
        "encoded.",
        [],
        "Nothing in this Act affects any law relating to the "
        "government of the Canadian Forces",
        overrides=[
            E(
                "exception",
                "any law relating to the government of the "
                "Canadian Forces",
                "Nothing in this Act affects any law relating to "
                "the government of the Canadian Forces",
                "A saving recorded as an exception edge: the "
                "preserved target is a body of law, not a "
                "provision, so the edge is not marked encoded.",
            )
        ],
        defLinks=["CC-2-CF"],
    ),
    # ---------------- s. 6: Presumption of innocence ----------------
    R(
        "CC-6-1",
        "6(1)",
        "6",
        "definition",
        "the Act",
        "Where an enactment creates an offence and authorizes a "
        "punishment to be imposed in respect of that offence, "
        "a person shall be deemed not to be guilty of the "
        "offence until he is convicted or discharged under "
        "section 730 of the offence. The deeming is carried as "
        "an override edge, per docs/rule-shape.md. Paragraph "
        "(b) of s. 6(1), the punishment limit, is a free-"
        "standing prohibition and is encoded separately as "
        "CC-6-1B. 'Enactment' is defined by s. 6(3), encoded "
        "in this slice (CC-6-3, linked).",
        [
            "an enactment creates an offence and authorizes a "
            "punishment to be imposed in respect of that offence",
        ],
        "Where an enactment creates an offence and authorizes "
        "a punishment to be imposed in respect of that offence, "
        "(a) a person shall be deemed not to be guilty of the "
        "offence until he is convicted or discharged under "
        "section 730 of the offence",
        overrides=[
            E(
                "deeming",
                "guilt of the offence",
                "a person shall be deemed not to be guilty of "
                "the offence until he is convicted or discharged "
                "under section 730 of the offence",
                "A deeming: the person is treated as not guilty "
                "until conviction or discharge. The target is a "
                "subject matter, not a provision, so the edge is "
                "never marked encoded (docs/rule-shape.md).",
            )
        ],
        defLinks=["CC-6-3"],
    ),
    R(
        "CC-6-1B",
        "6(1)",
        "6",
        "prohibition",
        "a person who is convicted or discharged under section "
        "730 of the offence",
        "Where an enactment creates an offence and authorizes a "
        "punishment to be imposed in respect of that offence, "
        "a person who is convicted or discharged under section "
        "730 of the offence is not liable to any punishment in "
        "respect thereof other than the punishment prescribed "
        "by this Act or by the enactment that creates the "
        "offence. This is paragraph (b) of s. 6(1), split from "
        "CC-6-1 because it is a free-standing limit on "
        "punishment, not part of the paragraph (a) deeming. "
        "'Enactment' is defined by s. 6(3), encoded in this "
        "slice (CC-6-3, linked).",
        [
            "an enactment creates an offence and authorizes a "
            "punishment to be imposed in respect of that offence",
        ],
        "a person who is convicted or discharged under section "
        "730 of the offence is not liable to any punishment in "
        "respect thereof other than the punishment prescribed "
        "by this Act or by the enactment that creates the offence",
        defLinks=["CC-6-3"],
    ),
    R(
        "CC-6-2",
        "6(2)",
        "6",
        "prohibition",
        "a person",
        "Subject to this Act or any other Act of Parliament, "
        "no person shall be convicted or discharged under "
        "section 730 of an offence committed outside Canada. "
        "Bilingual note: the French text reads 'sous réserve "
        "des autres dispositions de la présente loi ou de "
        "toute autre loi fédérale' (the other provisions of "
        "this Act or any other federal Act) where the English "
        "text reads 'Subject to this Act or any other Act of "
        "Parliament'; the subordinating effect is the same, "
        "and the English text is encoded.",
        [],
        "Subject to this Act or any other Act of Parliament, no "
        "person shall be convicted or discharged under section "
        "730 of an offence committed outside Canada",
        overrides=[
            E(
                "subjectTo",
                "this Act or any other Act of Parliament",
                "Subject to this Act or any other Act of "
                "Parliament",
                "A general limit aimed at all federal "
                "legislation, not at one provision, so the edge "
                "is not marked encoded.",
            )
        ],
    ),
    R(
        "CC-6-3",
        "6(3)",
        "6",
        "definition",
        "the Act",
        "In section 6, “enactment” means (a) an Act of "
        "Parliament, or (b) an Act of the legislature of a "
        "province that creates an offence to which Part XXVII "
        "applies, or any regulation made thereunder. The term "
        "is defined by this provision itself, for section 6 "
        "only. Bilingual escalation: the French text of "
        "paragraph (a) includes a regulation made under a "
        "federal Act within 'disposition' ('une loi fédérale ou "
        "un règlement d'application de celle-ci'), where the "
        "English paragraph (a) names an Act of Parliament only "
        "and puts the regulation limb in paragraph (b), for "
        "provincial Acts. A federal regulation is an enactment "
        "for s. 6 on the French text and not on the English "
        "text; the English text is encoded and the divergence "
        "is marked pending adjudication.",
        [],
        "In this section, enactment means (a) an Act of "
        "Parliament, or (b) an Act of the legislature of a "
        "province that creates an offence to which Part XXVII "
        "applies, or any regulation made thereunder",
    ),
    # ---------------- s. 10: Contempt appeals -----------------------
    R(
        "CC-10-1",
        "10(1)",
        "10",
        "permission",
        "a person summarily convicted for a contempt of court "
        "committed in the face of the court",
        "Where a court, judge, justice or provincial court "
        "judge summarily convicts a person for a contempt of "
        "court committed in the face of the court and imposes "
        "punishment in respect thereof, that person may appeal "
        "from the conviction or against the punishment imposed. "
        "External gap: 'provincial court judge' is an s. 2 term "
        "used here and not encoded in this slice.",
        [
            "the conviction is a summary conviction for a "
            "contempt of court committed in the face of the "
            "court, and punishment is imposed in respect of it",
        ],
        "Where a court, judge, justice or provincial court "
        "judge summarily convicts a person for a contempt of "
        "court committed in the face of the court and imposes "
        "punishment in respect thereof, that person may appeal "
        "(a) from the conviction; or (b) against the punishment "
        "imposed",
    ),
    R(
        "CC-10-2",
        "10(2)",
        "10",
        "permission",
        "a person summarily convicted for a contempt of court "
        "not committed in the face of the court",
        "Where a court or judge summarily convicts a person "
        "for a contempt of court not committed in the face of "
        "the court and punishment is imposed in respect "
        "thereof, that person may appeal from the conviction or "
        "against the punishment imposed.",
        [
            "the conviction is a summary conviction for a "
            "contempt of court not committed in the face of the "
            "court, and punishment is imposed in respect of it",
        ],
        "Where a court or judge summarily convicts a person "
        "for a contempt of court not committed in the face of "
        "the court and punishment is imposed in respect thereof, "
        "that person may appeal (a) from the conviction; or "
        "(b) against the punishment imposed",
    ),
    R(
        "CC-10-3",
        "10(3)",
        "10",
        "applicationGate",
        "the Act",
        "An appeal under section 10 lies to the court of appeal "
        "of the province in which the proceedings take place, "
        "and, for the purposes of section 10, the provisions of "
        "Part XXI apply, with such modifications as the "
        "circumstances require. The provision gates the "
        "application of Part XXI to a s. 10 appeal and is "
        "carried as an applicationGate, per docs/rule-shape.md, "
        "with the gate carried as the exception edge. External "
        "gap: 'court of appeal' is an s. 2 term used here and "
        "not encoded in this slice.",
        [],
        "An appeal under this section lies to the court of "
        "appeal of the province in which the proceedings take "
        "place, and, for the purposes of this section, the "
        "provisions of Part XXI apply, with such modifications "
        "as the circumstances require",
        overrides=[
            E(
                "exception",
                "Part XXI",
                "the provisions of Part XXI apply, with such "
                "modifications as the circumstances require",
                "The gate sits on this provision: Part XXI "
                "applies to a s. 10 appeal only through this "
                "subsection. Part XXI is outside this slice, so "
                "the edge is not marked encoded.",
            )
        ],
    ),
    # ---------------- s. 11: Civil remedy not suspended -------------
    R(
        "CC-11",
        "11",
        "11",
        "saving",
        "the Act",
        "No civil remedy for an act or omission is suspended or "
        "affected by reason that the act or omission is a "
        "criminal offence. A saving: the provision preserves "
        "the civil remedy from the criminal character of the "
        "act, carried with an exception edge naming the "
        "preserved remedy, per docs/rule-shape.md.",
        [],
        "No civil remedy for an act or omission is suspended or "
        "affected by reason that the act or omission is a "
        "criminal offence",
        overrides=[
            E(
                "exception",
                "a civil remedy for an act or omission",
                "No civil remedy for an act or omission is "
                "suspended or affected",
                "A saving recorded as an exception edge: the "
                "preserved target is a remedy, not a provision, "
                "so the edge is not marked encoded.",
            )
        ],
    ),
    # ---------------- s. 12: More than one Act ----------------------
    R(
        "CC-12",
        "12",
        "12",
        "prohibition",
        "a person who does the act or makes the omission",
        "Where an act or omission is an offence under more than "
        "one Act of Parliament, whether punishable by indictment "
        "or on summary conviction, a person who does the act or "
        "makes the omission is, unless a contrary intention "
        "appears, subject to proceedings under any of those "
        "Acts, but is not liable to be punished more than once "
        "for the same offence. The rule is carried as a "
        "prohibition on the strength of the double-punishment "
        "bar; the subjection to proceedings under any of the "
        "Acts is the provision's first limb and rides in the "
        "same rule, because the two limbs share the one "
        "condition (an act or omission that is an offence "
        "under more than one Act). 'Indictment' is encoded in "
        "pilot-cc (CC-2-IND) and relied on, not duplicated. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the act or omission is an offence under more than "
            "one Act of Parliament",
            "no contrary intention appears",
        ],
        "Where an act or omission is an offence under more "
        "than one Act of Parliament, whether punishable by "
        "indictment or on summary conviction, a person who does "
        "the act or makes the omission is, unless a contrary "
        "intention appears, subject to proceedings under any of "
        "those Acts, but is not liable to be punished more than "
        "once for the same offence",
    ),
    # ---------------- s. 13: Child under twelve ---------------------
    R(
        "CC-13",
        "13",
        "13",
        "exemption",
        "a person under the age of twelve years",
        "No person shall be convicted of an offence in respect "
        "of an act or omission on his part while that person "
        "was under the age of twelve years.",
        [
            "the act or omission was on the person's part while "
            "the person was under the age of twelve years",
        ],
        "No person shall be convicted of an offence in respect "
        "of an act or omission on his part while that person "
        "was under the age of twelve years",
    ),
    # ---------------- s. 14: Consent to death -----------------------
    R(
        "CC-14",
        "14",
        "14",
        "prohibition",
        "a person (as to consenting to death) and a person who "
        "inflicts death on the person who gave consent",
        "No person is entitled to consent to have death "
        "inflicted on them, and such consent does not affect "
        "the criminal responsibility of any person who inflicts "
        "death on the person who gave consent.",
        [],
        "No person is entitled to consent to have death "
        "inflicted on them, and such consent does not affect "
        "the criminal responsibility of any person who inflicts "
        "death on the person who gave consent",
    ),
    # ---------------- s. 15: Obedience to de facto law --------------
    R(
        "CC-15",
        "15",
        "15",
        "exemption",
        "a person who acts or omits to act in obedience to de "
        "facto law",
        "No person shall be convicted of an offence in respect "
        "of an act or omission in obedience to the laws for the "
        "time being made and enforced by persons in de facto "
        "possession of the sovereign power in and over the "
        "place where the act or omission occurs.",
        [
            "the act or omission is in obedience to the laws for "
            "the time being made and enforced by persons in de "
            "facto possession of the sovereign power in and over "
            "the place where the act or omission occurs",
        ],
        "No person shall be convicted of an offence in respect "
        "of an act or omission in obedience to the laws for the "
        "time being made and enforced by persons in de facto "
        "possession of the sovereign power in and over the "
        "place where the act or omission occurs",
    ),
    # ---------------- s. 16: Defence of mental disorder -------------
    R(
        "CC-16-1",
        "16(1)",
        "16",
        "exemption",
        "a person suffering from a mental disorder",
        "No person is criminally responsible for an act "
        "committed or an omission made while suffering from a "
        "mental disorder that rendered the person incapable of "
        "appreciating the nature and quality of the act or "
        "omission or of knowing that it was wrong. 'Mental "
        "disorder' is encoded in pilot-cc (CC-2-MD) and relied "
        "on, not duplicated. What makes an act or omission "
        "wrong in a given case is case-law content the text "
        "does not state and is not encoded. Bilingual note: "
        "the French text reads 'de savoir que l'acte ou "
        "l'omission était mauvais' where the English text "
        "reads 'knowing that it was wrong'; 'mauvais' is wider "
        "on its face, the two are read together in practice, "
        "and the English text is encoded. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the person was suffering from a mental disorder "
            "when the act was committed or the omission was made",
            "the mental disorder rendered the person incapable "
            "of appreciating the nature and quality of the act "
            "or omission, or of knowing that it was wrong",
        ],
        "No person is criminally responsible for an act "
        "committed or an omission made while suffering from a "
        "mental disorder that rendered the person incapable of "
        "appreciating the nature and quality of the act or "
        "omission or of knowing that it was wrong",
    ),
    R(
        "CC-16-2",
        "16(2)",
        "16",
        "definition",
        "the Act",
        "Every person is presumed not to suffer from a mental "
        "disorder so as to be exempt from criminal "
        "responsibility by virtue of subsection 16(1), until "
        "the contrary is proved on the balance of "
        "probabilities. The presumption is carried as a "
        "definition under the convention in docs/rule-shape.md "
        "that the definition kind also carries principle "
        "statements; no separate presumption kind exists. "
        "'Mental disorder' is encoded in pilot-cc (CC-2-MD) "
        "and relied on, not duplicated.",
        [],
        "Every person is presumed not to suffer from a mental "
        "disorder so as to be exempt from criminal "
        "responsibility by virtue of subsection (1), until the "
        "contrary is proved on the balance of probabilities",
    ),
    R(
        "CC-16-3",
        "16(3)",
        "16",
        "definition",
        "the party that raises the issue",
        "The burden of proof that an accused was suffering "
        "from a mental disorder so as to be exempt from "
        "criminal responsibility is on the party that raises "
        "the issue. The actor departs from the definition-rule "
        "convention ('the Act') because the provision itself "
        "assigns the burden to the party that raises the "
        "issue. The burden allocation is carried as a "
        "definition under the convention in docs/rule-shape.md "
        "that the definition kind also carries principle "
        "statements; no separate burden kind exists. 'Mental "
        "disorder' is encoded in pilot-cc (CC-2-MD) and relied "
        "on, not duplicated.",
        [],
        "The burden of proof that an accused was suffering "
        "from a mental disorder so as to be exempt from "
        "criminal responsibility is on the party that raises "
        "the issue",
    ),
    # ---------------- s. 17: Compulsion by threats ------------------
    R(
        "CC-17",
        "17",
        "17",
        "exemption",
        "a person who commits an offence under compulsion by "
        "threats",
        "A person who commits an offence under compulsion by "
        "threats of immediate death or bodily harm from a "
        "person who is present when the offence is committed "
        "is excused for committing the offence if the person "
        "believes that the threats will be carried out and if "
        "the person is not a party to a conspiracy or "
        "association whereby the person is subject to "
        "compulsion; but this section does not apply where the "
        "offence committed is one of the excluded offences the "
        "section lists: high treason or treason, murder, "
        "piracy, attempted murder, sexual assault, sexual "
        "assault with a weapon, threats to a third party or "
        "causing bodily harm, aggravated sexual assault, "
        "forcible abduction, hostage taking, robbery, assault "
        "with a weapon or causing bodily harm, aggravated "
        "assault, unlawfully causing bodily harm, arson, or an "
        "offence under sections 280 to 283 (abduction and "
        "detention of young persons). The excluded-offence "
        "limit is carried in the conditions, where the "
        "provision's own text puts it. External gap: 'bodily "
        "harm' is an s. 2 term used here and not encoded in "
        "this slice. Prose conditions marked debt (Design "
        "Plan v2).",
        [
            "the offence is committed under compulsion by "
            "threats of immediate death or bodily harm from a "
            "person who is present when the offence is committed",
            "the person believes that the threats will be "
            "carried out",
            "the person is not a party to a conspiracy or "
            "association whereby the person is subject to "
            "compulsion",
            "the offence committed is not one of the offences "
            "the section excludes (high treason or treason, "
            "murder, piracy, attempted murder, sexual assault, "
            "sexual assault with a weapon, threats to a third "
            "party or causing bodily harm, aggravated sexual "
            "assault, forcible abduction, hostage taking, "
            "robbery, assault with a weapon or causing bodily "
            "harm, aggravated assault, unlawfully causing "
            "bodily harm, arson, or an offence under sections "
            "280 to 283)",
        ],
        "A person who commits an offence under compulsion by "
        "threats of immediate death or bodily harm from a person "
        "who is present when the offence is committed is "
        "excused for committing the offence if the person "
        "believes that the threats will be carried out and if "
        "the person is not a party to a conspiracy or association "
        "whereby the person is subject to compulsion, but this "
        "section does not apply where the offence that is "
        "committed is high treason or treason, murder, piracy, "
        "attempted murder, sexual assault, sexual assault with a "
        "weapon, threats to a third party or causing bodily "
        "harm, aggravated sexual assault, forcible abduction, "
        "hostage taking, robbery, assault with a weapon or "
        "causing bodily harm, aggravated assault, unlawfully "
        "causing bodily harm, arson or an offence under sections "
        "280 to 283 (abduction and detention of young persons)",
        overrides=[
            E(
                "exception",
                "17",
                "but this section does not apply where the "
                "offence that is committed is",
                "The excluded-offence limit sits on this "
                "provision, where the does-not-apply words "
                "appear; the encoded target is this section "
                "itself. The excluded list (high treason or "
                "treason, murder, piracy, attempted murder, "
                "sexual assault, sexual assault with a weapon, "
                "threats to a third party or causing bodily "
                "harm, aggravated sexual assault, forcible "
                "abduction, hostage taking, robbery, assault "
                "with a weapon or causing bodily harm, "
                "aggravated assault, unlawfully causing bodily "
                "harm, arson, and offences under ss. 280 to 283) "
                "is also carried in the conditions.",
            )
        ],
    ),
    # ---------------- s. 18: Compulsion of spouse -------------------
    R(
        "CC-18",
        "18",
        "18",
        "definition",
        "the Act",
        "No presumption arises that a married person who "
        "commits an offence does so under compulsion by reason "
        "only that the offence is committed in the presence of "
        "the spouse of that married person. The presumption-"
        "negating rule is carried as a definition under the "
        "convention in docs/rule-shape.md that the definition "
        "kind also carries principle statements; no separate "
        "presumption kind exists. External gap: 'spouse' has "
        "no s. 2 definition and is not encoded.",
        [],
        "No presumption arises that a married person who "
        "commits an offence does so under compulsion by reason "
        "only that the offence is committed in the presence of "
        "the spouse of that married person",
    ),
    # ---------------- s. 20: Certain acts on holidays valid ---------
    R(
        "CC-20",
        "20",
        "20",
        "permission",
        "a person authorized by this Act to execute, issue, "
        "give or enter into the instrument (the provision is "
        "passive and names no actor; the actor is supplied)",
        "A warrant, summons, appearance notice, undertaking, "
        "release order or recognizance that is authorized by "
        "this Act may be executed, issued, given or entered "
        "into, as the case may be, on a holiday. External gaps: "
        "'holiday' is defined in the Interpretation Act, not "
        "in this Act; 'appearance notice', 'release order', "
        "'summons', 'undertaking' and 'recognizance' are s. 2 "
        "terms used here and not encoded in this slice.",
        [],
        "A warrant, summons, appearance notice, undertaking, "
        "release order or recognizance that is authorized by "
        "this Act may be executed, issued, given or entered "
        "into, as the case may be, on a holiday",
    ),
]


KINDS = {
    "duty",
    "prohibition",
    "permission",
    "power",
    "definition",
    "penalty",
    "exemption",
    "applicationGate",
    "saving",
}
OKINDS = {
    "subjectTo",
    "notwithstanding",
    "forGreaterCertainty",
    "exception",
    "deeming",
}

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-2.2-2", "2.2(1)", "exception"),
    ("CC-2.3-2", "2", "forGreaterCertainty"),
    ("CC-2.3-3", "2.3(2)", "forGreaterCertainty"),
    ("CC-4-61", "4(6)", "notwithstanding"),
    ("CC-4-7", "4(6)", "notwithstanding"),
    ("CC-4-7", "4(6.1)", "notwithstanding"),
    ("CC-6-2", "this Act or any other Act of Parliament", "subjectTo"),
    ("CC-17", "17", "exception"),
    ("CC-10-3", "Part XXI", "exception"),
    ("CC-3", "inserted for convenience of reference only", "deeming"),
    ("CC-2.3-1", "an offence committed outside Canada, deemed "
     "to have been committed in Canada under section 7", "deeming"),
]


CCFG_FACTS = {
    "provisionInListedVictimSections",
    "victimDeadOrIncapable",
    "isAccusedInRelationToOffence",
    "foundGuiltyOfOffence",
    "foundNotCriminallyResponsibleMentalDisorder",
    "foundUnfitToStandTrial",
    "proceedingArisesFromRelatedConduct",
    "proceedingArisesFromActThatWouldBeOffenceInCanada",
    "subjectToDppAct",
    "otherwiseProvidedOrOrdered",
    "doneFromBenchAndReducedToWriting",
    "valueOfValuableSecurityIsMaterial",
    "offenceRelatesToSubjectDealtWithInAnotherAct",
    "enactmentCreatesOffenceAndAuthorizesPunishment",
    "summaryContemptInFaceOfCourt",
    "summaryContemptNotInFaceOfCourt",
    "punishmentImposed",
    "offenceUnderMoreThanOneAct",
    "contraryIntentionAppears",
    "actInObedienceToDeFactoSovereignLaws",
    "sufferingFromMentalDisorder",
    "incapableOfAppreciatingNatureAndQuality",
    "incapableOfKnowingActWasWrong",
    "compulsionByThreatsFromPresentPerson",
    "believesThreatsWillBeCarriedOut",
    "partyToConspiracyOrAssociationSubjectToCompulsion",
    "offenceIsExcludedFromS17",
}


def gf(x):
    return {"hasFact": x}


def gand(a, b):
    return {"and": [a, b]}


def gor(a, b):
    return {"or": [a, b]}


def gnot(a):
    return {"not": a}


def gall(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = gand(res, x)
    return res


def gany(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = gor(res, x)
    return res


# Stage 4a typed CcFgCond predicates for all 17 conditional rules
# (24 prose condition entries; 0 string atoms). Lift claim #1043.
CCFG_CONDS = {
    "CC-2.2-1": gall(
        gf("provisionInListedVictimSections"),
        gf("victimDeadOrIncapable"),
    ),
    "CC-2.2-2": gany(
        gf("isAccusedInRelationToOffence"),
        gf("foundGuiltyOfOffence"),
        gf("foundNotCriminallyResponsibleMentalDisorder"),
        gf("foundUnfitToStandTrial"),
    ),
    "CC-2.3-2": gor(
        gf("proceedingArisesFromRelatedConduct"),
        gf("proceedingArisesFromActThatWouldBeOffenceInCanada"),
    ),
    "CC-2.3-3": gf("subjectToDppAct"),
    "CC-3.1-1": gnot(gf("otherwiseProvidedOrOrdered")),
    "CC-3.1-2": gall(
        gnot(gf("otherwiseProvidedOrOrdered")),
        gf("doneFromBenchAndReducedToWriting"),
    ),
    "CC-4-2": gf("valueOfValuableSecurityIsMaterial"),
    "CC-4-4": gf("offenceRelatesToSubjectDealtWithInAnotherAct"),
    "CC-6-1": gf("enactmentCreatesOffenceAndAuthorizesPunishment"),
    "CC-6-1B": gf("enactmentCreatesOffenceAndAuthorizesPunishment"),
    "CC-10-1": gall(
        gf("summaryContemptInFaceOfCourt"),
        gf("punishmentImposed"),
    ),
    "CC-10-2": gall(
        gf("summaryContemptNotInFaceOfCourt"),
        gf("punishmentImposed"),
    ),
    "CC-12": gall(
        gf("offenceUnderMoreThanOneAct"),
        gnot(gf("contraryIntentionAppears")),
    ),
    "CC-13": {"ageBelow": 12},
    "CC-15": gf("actInObedienceToDeFactoSovereignLaws"),
    "CC-16-1": gall(
        gf("sufferingFromMentalDisorder"),
        gor(
            gf("incapableOfAppreciatingNatureAndQuality"),
            gf("incapableOfKnowingActWasWrong"),
        ),
    ),
    "CC-17": gall(
        gf("compulsionByThreatsFromPresentPerson"),
        gf("believesThreatsWillBeCarriedOut"),
        gnot(gf("partyToConspiracyOrAssociationSubjectToCompulsion")),
        gnot(gf("offenceIsExcludedFromS17")),
    ),
}

COND_CASES = [
    # s. 2.2(1) victim's-behalf permission: both entries, each missing fails
    ("cond_ccfg_2_2_1_true", "evalRuleCcFgCond rule_CC_2_2_1 { facts := [.provisionInListedVictimSections, .victimDeadOrIncapable] } = true"),
    ("cond_ccfg_2_2_1_unlisted_section_false", "evalRuleCcFgCond rule_CC_2_2_1 { facts := [.victimDeadOrIncapable] } = false"),
    ("cond_ccfg_2_2_1_victim_capable_false", "evalRuleCcFgCond rule_CC_2_2_1 { facts := [.provisionInListedVictimSections] } = false"),
    # s. 2.2(2) disqualification: each disqualifier, none fails
    ("cond_ccfg_2_2_2_accused_true", "evalRuleCcFgCond rule_CC_2_2_2 { facts := [.isAccusedInRelationToOffence] } = true"),
    ("cond_ccfg_2_2_2_guilty_true", "evalRuleCcFgCond rule_CC_2_2_2 { facts := [.foundGuiltyOfOffence] } = true"),
    ("cond_ccfg_2_2_2_ncr_true", "evalRuleCcFgCond rule_CC_2_2_2 { facts := [.foundNotCriminallyResponsibleMentalDisorder] } = true"),
    ("cond_ccfg_2_2_2_unfit_true", "evalRuleCcFgCond rule_CC_2_2_2 { facts := [.foundUnfitToStandTrial] } = true"),
    ("cond_ccfg_2_2_2_none_false", "evalRuleCcFgCond rule_CC_2_2_2 {} = false"),
    # s. 2.3(2) AG powers: either source of the proceeding, neither fails
    ("cond_ccfg_2_3_2_related_true", "evalRuleCcFgCond rule_CC_2_3_2 { facts := [.proceedingArisesFromRelatedConduct] } = true"),
    ("cond_ccfg_2_3_2_would_be_offence_true", "evalRuleCcFgCond rule_CC_2_3_2 { facts := [.proceedingArisesFromActThatWouldBeOffenceInCanada] } = true"),
    ("cond_ccfg_2_3_2_neither_false", "evalRuleCcFgCond rule_CC_2_3_2 {} = false"),
    # s. 2.3(3) DPP powers subject to the DPP Act
    ("cond_ccfg_2_3_3_true", "evalRuleCcFgCond rule_CC_2_3_3 { facts := [.subjectToDppAct] } = true"),
    ("cond_ccfg_2_3_3_false", "evalRuleCcFgCond rule_CC_2_3_3 {} = false"),
    # s. 3.1(1) judicial-act effect unless otherwise provided or ordered
    ("cond_ccfg_3_1_1_true", "evalRuleCcFgCond rule_CC_3_1_1 {} = true"),
    ("cond_ccfg_3_1_1_otherwise_ordered_false", "evalRuleCcFgCond rule_CC_3_1_1 { facts := [.otherwiseProvidedOrOrdered] } = false"),
    # s. 3.1(2) clerk signing: same carve-out plus bench-and-writing fact
    ("cond_ccfg_3_1_2_true", "evalRuleCcFgCond rule_CC_3_1_2 { facts := [.doneFromBenchAndReducedToWriting] } = true"),
    ("cond_ccfg_3_1_2_not_from_bench_false", "evalRuleCcFgCond rule_CC_3_1_2 {} = false"),
    ("cond_ccfg_3_1_2_otherwise_ordered_false", "evalRuleCcFgCond rule_CC_3_1_2 { facts := [.doneFromBenchAndReducedToWriting, .otherwiseProvidedOrOrdered] } = false"),
    # s. 4(2) value material
    ("cond_ccfg_4_2_true", "evalRuleCcFgCond rule_CC_4_2 { facts := [.valueOfValuableSecurityIsMaterial] } = true"),
    ("cond_ccfg_4_2_false", "evalRuleCcFgCond rule_CC_4_2 {} = false"),
    # s. 4(4) borrowed meaning
    ("cond_ccfg_4_4_true", "evalRuleCcFgCond rule_CC_4_4 { facts := [.offenceRelatesToSubjectDealtWithInAnotherAct] } = true"),
    ("cond_ccfg_4_4_false", "evalRuleCcFgCond rule_CC_4_4 {} = false"),
    # s. 6(1)(a) presumption of innocence deeming and s. 6(1)(b) punishment limit
    ("cond_ccfg_6_1_true", "evalRuleCcFgCond rule_CC_6_1 { facts := [.enactmentCreatesOffenceAndAuthorizesPunishment] } = true"),
    ("cond_ccfg_6_1_false", "evalRuleCcFgCond rule_CC_6_1 {} = false"),
    ("cond_ccfg_6_1b_true", "evalRuleCcFgCond rule_CC_6_1B { facts := [.enactmentCreatesOffenceAndAuthorizesPunishment] } = true"),
    ("cond_ccfg_6_1b_false", "evalRuleCcFgCond rule_CC_6_1B {} = false"),
    # s. 10(1) contempt in the face of the court, with punishment
    ("cond_ccfg_10_1_true", "evalRuleCcFgCond rule_CC_10_1 { facts := [.summaryContemptInFaceOfCourt, .punishmentImposed] } = true"),
    ("cond_ccfg_10_1_no_punishment_false", "evalRuleCcFgCond rule_CC_10_1 { facts := [.summaryContemptInFaceOfCourt] } = false"),
    ("cond_ccfg_10_1_not_in_face_false", "evalRuleCcFgCond rule_CC_10_1 { facts := [.summaryContemptNotInFaceOfCourt, .punishmentImposed] } = false"),
    # s. 10(2) contempt not in the face of the court, with punishment
    ("cond_ccfg_10_2_true", "evalRuleCcFgCond rule_CC_10_2 { facts := [.summaryContemptNotInFaceOfCourt, .punishmentImposed] } = true"),
    ("cond_ccfg_10_2_no_punishment_false", "evalRuleCcFgCond rule_CC_10_2 { facts := [.summaryContemptNotInFaceOfCourt] } = false"),
    ("cond_ccfg_10_2_in_face_false", "evalRuleCcFgCond rule_CC_10_2 { facts := [.summaryContemptInFaceOfCourt, .punishmentImposed] } = false"),
    ("cond_ccfg_10_1_10_2_mutual_exclusion", "(evalRuleCcFgCond rule_CC_10_1 { facts := [.summaryContemptInFaceOfCourt, .punishmentImposed] } && !evalRuleCcFgCond rule_CC_10_2 { facts := [.summaryContemptInFaceOfCourt, .punishmentImposed] }) = true"),
    # s. 12 double punishment: multi-Act offence, no contrary intention
    ("cond_ccfg_12_true", "evalRuleCcFgCond rule_CC_12 { facts := [.offenceUnderMoreThanOneAct] } = true"),
    ("cond_ccfg_12_contrary_intention_false", "evalRuleCcFgCond rule_CC_12 { facts := [.offenceUnderMoreThanOneAct, .contraryIntentionAppears] } = false"),
    ("cond_ccfg_12_single_act_false", "evalRuleCcFgCond rule_CC_12 {} = false"),
    # s. 13 child under 12: numeric boundary 11/12
    ("cond_ccfg_13_age11_true", "evalRuleCcFgCond rule_CC_13 { ageYears := 11 } = true"),
    ("cond_ccfg_13_age12_false", "evalRuleCcFgCond rule_CC_13 { ageYears := 12 } = false"),
    ("cond_ccfg_13_age0_true", "evalRuleCcFgCond rule_CC_13 { ageYears := 0 } = true"),
    # s. 15 de facto sovereign obedience
    ("cond_ccfg_15_true", "evalRuleCcFgCond rule_CC_15 { facts := [.actInObedienceToDeFactoSovereignLaws] } = true"),
    ("cond_ccfg_15_false", "evalRuleCcFgCond rule_CC_15 {} = false"),
    # s. 16(1) mental disorder: disorder plus either incapacity, neither incapacity fails
    ("cond_ccfg_16_1_appreciating_true", "evalRuleCcFgCond rule_CC_16_1 { facts := [.sufferingFromMentalDisorder, .incapableOfAppreciatingNatureAndQuality] } = true"),
    ("cond_ccfg_16_1_knowing_wrong_true", "evalRuleCcFgCond rule_CC_16_1 { facts := [.sufferingFromMentalDisorder, .incapableOfKnowingActWasWrong] } = true"),
    ("cond_ccfg_16_1_no_incapacity_false", "evalRuleCcFgCond rule_CC_16_1 { facts := [.sufferingFromMentalDisorder] } = false"),
    ("cond_ccfg_16_1_no_disorder_false", "evalRuleCcFgCond rule_CC_16_1 { facts := [.incapableOfAppreciatingNatureAndQuality] } = false"),
    # s. 17 compulsion: all four entries, each failure mode
    ("cond_ccfg_17_true", "evalRuleCcFgCond rule_CC_17 { facts := [.compulsionByThreatsFromPresentPerson, .believesThreatsWillBeCarriedOut] } = true"),
    ("cond_ccfg_17_no_belief_false", "evalRuleCcFgCond rule_CC_17 { facts := [.compulsionByThreatsFromPresentPerson] } = false"),
    ("cond_ccfg_17_no_compulsion_false", "evalRuleCcFgCond rule_CC_17 { facts := [.believesThreatsWillBeCarriedOut] } = false"),
    ("cond_ccfg_17_party_to_conspiracy_false", "evalRuleCcFgCond rule_CC_17 { facts := [.compulsionByThreatsFromPresentPerson, .believesThreatsWillBeCarriedOut, .partyToConspiracyOrAssociationSubjectToCompulsion] } = false"),
    ("cond_ccfg_17_excluded_offence_false", "evalRuleCcFgCond rule_CC_17 { facts := [.compulsionByThreatsFromPresentPerson, .believesThreatsWillBeCarriedOut, .offenceIsExcludedFromS17] } = false"),
]


def render_ccfg_cond(c):
    (k, v), = c.items()
    if k == "hasFact":
        return f"CcFgCond.hasFact .{v}"
    if k == "ageBelow":
        return f"CcFgCond.{k} {v}"
    if k == "not":
        return f"CcFgCond.not ({render_ccfg_cond(v)})"
    a, b = v
    return f"CcFgCond.{k} ({render_ccfg_cond(a)}) ({render_ccfg_cond(b)})"


def check_ccfg_cond(c, rid, failures):
    if not isinstance(c, dict) or len(c) != 1:
        failures.append(f"{rid}: malformed ccFgCond node {c!r}")
        return
    (k, v), = c.items()
    if k == "hasFact":
        if v not in CCFG_FACTS:
            failures.append(f"{rid}: unknown CcFgFact {v!r}")
    elif k == "ageBelow":
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            failures.append(f"{rid}: bad numeric bound for {k}: {v!r}")
    elif k == "not":
        check_ccfg_cond(v, rid, failures)
    elif k in ("and", "or"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_ccfg_cond(v[0], rid, failures)
        check_ccfg_cond(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown ccFgCond node {k!r}")


# Pre-drafting golden cases fixed from the provision text (no typed
# formulas and no amounts in ss. 2.1 to 6 and 8 to 20 beyond what
# pilot-cc encodes; the golden cases pin the block's load-bearing
# structure: the age floor, the three-part mental disorder scheme,
# the compulsion conditions, the presumption-of-innocence deeming,
# the proof-of-service despite chain, and the victim closure).
GOLDEN = [
    (
        "golden_13_child_under_twelve_exempt",
        '(rule_CC_13.kind == .exemption) = true',
    ),
    (
        "golden_16_mental_disorder_three_parts",
        '(rule_CC_16_1.kind == .exemption && '
        'rule_CC_16_2.kind == .definition && '
        'rule_CC_16_3.kind == .definition) = true',
    ),
    (
        "golden_17_compulsion_four_conditions",
        '(rule_CC_17.kind == .exemption && '
        'rule_CC_17.conditions.length == 4) = true',
    ),
    (
        "golden_6_presumption_deeming_and_territorial_bar",
        '(edgeExists rules "CC-6-1" "guilt of the offence" '
        '.deeming && rule_CC_6_2.kind == .prohibition) = true',
    ),
    (
        "golden_4_7_court_power_despite_both_proof_rules",
        '(edgeExists rules "CC-4-7" "4(6)" .notwithstanding && '
        'edgeExists rules "CC-4-7" "4(6.1)" '
        '.notwithstanding) = true',
    ),
    (
        "golden_2_2_victim_definitions_close",
        '(rule_CC_2_2_1.defLinks.contains "CC-2-VICTIM" && '
        'rule_CC_2_2_1.defLinks.contains "CC-2-CLP") = true',
    ),
]


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    """First Section element per label, in document order (the
    body section; schedules come later in the file)."""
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
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-foundations-general.py "
        "from its encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block "
        "cc-foundations-general (ss. 2.1 to 6 and 8 to 20, "
        "extending pilot-cc)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.FoundationsGeneral")
    lines.append("")
    lines.append("open CaLaw.Rules")
    lines.append("")
    lines.append(
        f"def sectionLabels : List String := "
        f"[{', '.join(lean_str(x) for x in labels)}]"
    )
    lines.append("")
    lines.append(
        f"def definitionIds : List String := "
        f"[{', '.join(lean_str(x) for x in definition_ids)}]"
    )
    lines.append("")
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
                    f"      {{ kind := .{o['kind']}, "
                    f"target := {lean_str(o['target'])}, "
                    f"targetEncoded := "
                    f"{'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, "
                    f"note := {lean_str(o['note'])} }},"
                )
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append("    formula := none,")
        lines.append("    amounts := [],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        if r.get("ccFgCond") is not None:
            lines.append(f"    defLinks := [{links}],")
            lines.append(
                f"    ccFgCond := some ({render_ccfg_cond(r['ccFgCond'])}) }}"
            )
        else:
            lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append(
        "theorem sections_exist : sectionsExist sectionLabels rules = true "
        ":= by decide"
    )
    lines.append(
        "theorem provisions_match_sections : provisionsMatchSections rules "
        "= true := by decide"
    )
    lines.append(
        "theorem quotes_present : quotesPresent rules = true := by decide"
    )
    lines.append(
        "theorem overrides_resolve : overridesResolve rules = true "
        ":= by decide"
    )
    lines.append(
        "theorem def_links_resolve : defLinksResolve definitionIds rules "
        "= true := by decide"
    )
    for i, (rid, target, kind) in enumerate(COMBOS):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules "
            f"{lean_str(rid)} {lean_str(target)} .{kind} = true := by decide"
        )
    lines.append("")
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append(
        "theorem all_conditional_rules_lifted : "
        "rules.all (fun r => r.conditions.isEmpty || r.ccFgCond.isSome) = true := by decide"
    )
    for name, stmt in COND_CASES:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.FoundationsGeneral")
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(lines)


def main():
    cache = json.load(open(CACHE))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    lean_names = [
        "rule_" + r["id"].replace("-", "_").replace(".", "_") for r in rules
    ]
    if len(lean_names) != len(set(lean_names)):
        failures.append("duplicate generated Lean rule names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(
                f"{r['id']}: section {r['section']} not in the "
                f"structural layer for {CHAPTER}"
            )
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if r["quote"] not in text:
            failures.append(
                f"{r['id']}: quote is not a verbatim substring of "
                f"s. {r['section']} text"
            )
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(
                    f"{r['id']}: override words for target {o['target']} "
                    f"not a verbatim substring of s. {r['section']} text"
                )
            o["targetEncoded"] = (
                o["kind"] != "deeming" and o["target"] in provisions
            )
        fg = CCFG_CONDS.get(r["id"])
        r["ccFgCond"] = fg
        if fg is not None:
            check_ccfg_cond(fg, r["id"], failures)
        elif r["conditions"]:
            failures.append(
                f"{r['id']}: conditional rule missing ccFgCond"
            )
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(
                    f"{r['id']}: defLink {link} is not an encoded "
                    f"definition rule"
                )
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, SLICE)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
    total_edges = sum(len(r["overrides"]) for r in rules)
    encoded_edges = sum(
        1 for r in rules for o in r["overrides"] if o["targetEncoded"]
    )
    unencoded_edges = total_edges - encoded_edges
    lifted = sum(1 for r in rules if r.get("ccFgCond") is not None)
    print(
        f"{CHAPTER} cc-foundations-general: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{lifted} lifted conditions ({len(COND_CASES)} cond cases + coverage theorem), "
        f"rendered FoundationsGeneral.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, defLink, and ccFgCond checks pass"
    )


if __name__ == "__main__":
    main()
