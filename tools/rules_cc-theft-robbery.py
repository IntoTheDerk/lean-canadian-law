#!/usr/bin/env python3
# Drafter: Muse Spark
# Reader: Muse Spark (separate same-family bilingual second reading, filed openly as a second reading)
"""Rules block cc-theft-robbery: Criminal Code (C-46), Part IX selected
sections: s. 321 (definitions for the Part), s. 322 (theft), s. 333.1
(motor vehicle theft), s. 334 (punishment for theft), s. 343 (robbery),
s. 344 (robbery punishment), s. 346 (extortion), s. 348 (breaking and
entering), s. 349 (being unlawfully in a dwelling-house), s. 350
(entrance), s. 354 (possession of property obtained by crime) and
s. 355 (punishment). First sub-block of cc-offences-property, split
per Steward's decision on claim issue #976.

Statement hash: stmt-6f9f8b01. Claim issue: #976.

No provision in scope computes a numeric amount from a formula; the
dollar thresholds ($5,000 in ss. 334 and 355) and imprisonment terms
are recorded in statements, conditions and (for terms printed with
their unit in the quote) in `amounts`. No rule carries a typed
formula, so comparators, boundary and properties are not-applicable.
Prose conditions in `conditions` are recorded as marked debt under
Design Plan v2 until Stage 4a Criminal Code domain structures land.

Definition closure: encoded in-block are the seven s. 321 terms
(break, credit card, document, exchequer bill, exchequer bill paper,
false document, revenue paper), s. 348(3) place, s. 350 entrance and
deemed breaking and entering, s. 354(3) vehicle identification
number, and the timing, secrecy, purpose, subsequent-offence and
sequence-of-convictions rules of ss. 322, 333.1(2), 344(2)-(3) and
346(1.2)-(1.3). Named external gaps: theft and robbery themselves
are offences, not s. 2 definitions; dwelling-house, motor vehicle,
criminal organization, firearm classes, peace officer and
testamentary instrument take their meanings from s. 2 and other
Parts (cc-foundations and related blocks) and are relied on by
reference; colour of right, fraudulent intent and reasonable
justification or excuse are case-law territory, marked as gaps,
never as satisfied rules.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/TheftRobbery.lean and results/cc-theft-robbery-rules.json.

Run: python3 tools/rules_cc-theft-robbery.py
Then: lake env lean CaLaw/Rules/TheftRobbery.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "TheftRobbery.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-theft-robbery-rules.json")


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
    }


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

DEBT = " Prose conditions marked debt (Design Plan v2)."
BREAK = ["CC-321-BREAK"]
PLACE = ["CC-348-3"]


def theft_punishment_exceptions():
    words = "Except where otherwise provided by law"
    return [
        E("exception", "theft punishment otherwise provided by law", words,
          "Section 334 yields to applicable theft punishments elsewhere "
          "in law. This residual edge records alternatives outside the block."),
        E("exception", "333.1(1)", words,
          "Section 333.1(1) provides the ordinary motor vehicle theft penalty."),
        E("exception", "333.1(3)", words,
          "Section 333.1(3) provides the penalty for motor vehicle theft involving violence."),
        E("exception", "333.1(4)", words,
          "Section 333.1(4) provides the penalty for motor vehicle theft connected to a criminal organization."),
    ]


DATA = [
    # ---------------- s. 321: definitions for Part IX ----------------
    R(
        "CC-321-BREAK",
        "321",
        "321",
        "definition",
        "the Act",
        "In Part IX, 'break' means (a) to break any part, internal or "
        "external, or (b) to open any thing that is used or intended to be "
        "used to close or to cover an internal or external opening.",
        [],
        "break means (a) to break any part, internal or external, or (b) to "
        "open any thing that is used or intended to be used to close or to "
        "cover an internal or external opening;",
    ),
    R(
        "CC-321-CREDIT-CARD",
        "321",
        "321",
        "definition",
        "the Act",
        "In Part IX, 'credit card' means any card, plate, coupon book or "
        "other device issued or otherwise distributed for the purpose of "
        "being used (a) on presentation to obtain, on credit, money, goods, "
        "services or any other thing of value, or (b) in an automated "
        "teller machine, a remote service unit or a similar automated "
        "banking device to obtain any of the services offered through the "
        "machine, unit or device.",
        [],
        "credit card means any card, plate, coupon book or other device "
        "issued or otherwise distributed for the purpose of being used (a) "
        "on presentation to obtain, on credit, money, goods, services or "
        "any other thing of value, or (b) in an automated teller machine, a "
        "remote service unit or a similar automated banking device to "
        "obtain any of the services offered through the machine, unit or "
        "device;",
    ),
    R(
        "CC-321-DOCUMENT",
        "321",
        "321",
        "definition",
        "the Act",
        "In Part IX, 'document' means any paper, parchment or other "
        "material on which is recorded or marked anything that is capable "
        "of being read or understood by a person, computer system or other "
        "device, and includes a credit card, but does not include "
        "trademarks on articles of commerce or inscriptions on stone or "
        "metal or other like material.",
        [],
        "document means any paper, parchment or other material on which is "
        "recorded or marked anything that is capable of being read or "
        "understood by a person, computer system or other device, and "
        "includes a credit card, but does not include trademarks on "
        "articles of commerce or inscriptions on stone or metal or other "
        "like material;",
        defLinks=["CC-321-CREDIT-CARD"],
    ),
    R(
        "CC-321-EXCHEQUER-BILL",
        "321",
        "321",
        "definition",
        "the Act",
        "In Part IX, 'exchequer bill' means a bank-note, bond, note, "
        "debenture or security that is issued or guaranteed by Her Majesty "
        "under the authority of Parliament or the legislature of a province.",
        [],
        "exchequer bill means a bank-note, bond, note, debenture or security "
        "that is issued or guaranteed by Her Majesty under the authority of "
        "Parliament or the legislature of a province;",
    ),
    R(
        "CC-321-EXCHEQUER-BILL-PAPER",
        "321",
        "321",
        "definition",
        "the Act",
        "In Part IX, 'exchequer bill paper' means paper that is used to "
        "manufacture exchequer bills.",
        [],
        "exchequer bill paper means paper that is used to manufacture "
        "exchequer bills;",
        defLinks=["CC-321-EXCHEQUER-BILL"],
    ),
    R(
        "CC-321-FALSE-DOCUMENT",
        "321",
        "321",
        "definition",
        "the Act",
        "In Part IX, a 'false document' is a document (a) the whole or a "
        "material part of which purports to be made by or on behalf of a "
        "person who did not make it or authorize it to be made, or who did "
        "not in fact exist, (b) that is made by or on behalf of the person "
        "who purports to make it but is false in some material particular, "
        "or (c) that is made in the name of an existing person, by them or "
        "under their authority, with a fraudulent intention that it should "
        "pass as being made by a person, real or fictitious, other than "
        "the person who makes it or under whose authority it is made.",
        [],
        "false document means a document (a) the whole or a material part "
        "of which purports to be made by or on behalf of a person (i) who "
        "did not make it or authorize it to be made, or (ii) who did not "
        "in fact exist, (b) that is made by or on behalf of the person who "
        "purports to make it but is false in some material particular, (c) "
        "that is made in the name of an existing person, by him or under "
        "his authority, with a fraudulent intention that it should pass as "
        "being made by a person, real or fictitious, other than the person "
        "who makes it or under whose authority it is made;",
        defLinks=["CC-321-DOCUMENT"],
    ),
    R(
        "CC-321-REVENUE-PAPER",
        "321",
        "321",
        "definition",
        "the Act",
        "In Part IX, 'revenue paper' means paper that is used to make "
        "stamps, licences or permits or for any purpose connected with the "
        "public revenue.",
        [],
        "revenue paper means paper that is used to make stamps, licences "
        "or permits or for any purpose connected with the public revenue.",
    ),
    # ---------------- s. 322: theft ----------------
    R(
        "CC-322-1",
        "322(1)",
        "322",
        "prohibition",
        "every one",
        "Every one commits theft who fraudulently and without colour of "
        "right takes, or fraudulently and without colour of right converts "
        "to their use or to the use of another person, anything, whether "
        "animate or inanimate, with intent (a) to deprive, temporarily or "
        "absolutely, the owner of it, or a person who has a special "
        "property or interest in it, of the thing or of their property or "
        "interest in it; (b) to pledge it or deposit it as security; (c) "
        "to part with it under a condition with respect to its return "
        "that the person who parts with it may be unable to perform; or "
        "(d) to deal with it in such a manner that it cannot be restored "
        "in the condition in which it was at the time it was taken or "
        "converted. External gaps: 'colour of right' and fraudulent "
        "intent are case-law territory." + DEBT,
        [
            "the taking or conversion is fraudulent and without colour of right",
            "the thing taken or converted is anything, whether animate or inanimate",
            "the taking or conversion is with intent to deprive the owner or a person with a special property or interest, temporarily or absolutely, or to pledge or deposit the thing as security, or to part with it under a return condition the person may be unable to perform, or to deal with it so it cannot be restored in its condition at the time it was taken or converted",
        ],
        "(1) Every one commits theft who fraudulently and without colour "
        "of right takes, or fraudulently and without colour of right "
        "converts to his use or to the use of another person, anything, "
        "whether animate or inanimate, with intent (a) to deprive, "
        "temporarily or absolutely, the owner of it, or a person who has "
        "a special property or interest in it, of the thing or of his "
        "property or interest in it; (b) to pledge it or deposit it as "
        "security; (c) to part with it under a condition with respect to "
        "its return that the person who parts with it may be unable to "
        "perform; or (d) to deal with it in such a manner that it cannot "
        "be restored in the condition in which it was at the time it was "
        "taken or converted.",
    ),
    R(
        "CC-322-2",
        "322(2)",
        "322",
        "definition",
        "the Act",
        "A person commits theft when, with intent to steal anything, they "
        "move it or cause it to move or to be moved, or begin to cause it "
        "to become movable (the time when theft is completed)." + DEBT,
        [
            "with intent to steal anything, the person moves it or causes it to move or to be moved, or begins to cause it to become movable",
        ],
        "A person commits theft when, with intent to steal anything, he "
        "moves it or causes it to move or to be moved, or begins to cause "
        "it to become movable.",
    ),
    R(
        "CC-322-3",
        "322(3)",
        "322",
        "definition",
        "the Act",
        "A taking or conversion of anything may be fraudulent "
        "notwithstanding that it is effected without secrecy or attempt "
        "at concealment.",
        [],
        "A taking or conversion of anything may be fraudulent "
        "notwithstanding that it is effected without secrecy or attempt "
        "at concealment.",
        overrides=[
            E(
                "notwithstanding",
                "secrecy or attempt at concealment in the taking or conversion",
                "notwithstanding that it is effected without secrecy or attempt at concealment",
                "Fact-based notwithstanding edge (not a provision override): absence of secrecy does not defeat fraudulence.",
            ),
        ],
    ),
    R(
        "CC-322-4",
        "322(4)",
        "322",
        "definition",
        "the Act",
        "For the purposes of the Criminal Code, the question whether "
        "anything that is converted is taken for the purpose of "
        "conversion, or whether it is, at the time it is converted, in "
        "the lawful possession of the person who converts it, is not "
        "material.",
        [],
        "For the purposes of this Act, the question whether anything "
        "that is converted is taken for the purpose of conversion, or "
        "whether it is, at the time it is converted, in the lawful "
        "possession of the person who converts it is not material.",
    ),
    R(
        "CC-322-5",
        "322(5)",
        "322",
        "definition",
        "the Act",
        "For the purposes of s. 322, a person who has a wild living "
        "creature in captivity is deemed to have a special property or "
        "interest in it while it is in captivity and after it has escaped "
        "from captivity." + DEBT,
        [
            "the person has a wild living creature in captivity",
        ],
        "For the purposes of this section, a person who has a wild "
        "living creature in captivity shall be deemed to have a special "
        "property or interest in it while it is in captivity and after "
        "it has escaped from captivity.",
        overrides=[
            E(
                "deeming",
                "a person who has a wild living creature in captivity, deemed to have a special property or interest in it",
                "shall be deemed to have a special property or interest in it while it is in captivity and after it has escaped from captivity",
                "Deeming of the special property or interest that s. 322(1) theft can deprive.",
            ),
        ],
    ),
    # ---------------- s. 333.1: motor vehicle theft ----------------
    R(
        "CC-333_1-1",
        "333.1(1)",
        "333.1",
        "penalty",
        "everyone who commits theft of a motor vehicle",
        "Everyone who commits theft is, if the property stolen is a "
        "motor vehicle, guilty of an offence and liable (a) on "
        "proceedings by way of indictment, to imprisonment for not more "
        "than 10 years, and to a minimum punishment of imprisonment for "
        "six months in the case of a third or subsequent offence under "
        "this subsection; or (b) on summary conviction, to imprisonment "
        "for not more than two years less a day. This mixed-unit "
        "duration is recorded in prose. External gap: 'motor "
        "vehicle' (s. 2, cc-foundations)." + DEBT,
        [
            "the person commits theft",
            "the property stolen is a motor vehicle",
        ],
        "(1) Everyone who commits theft is, if the property stolen is a "
        "motor vehicle, guilty of an offence and liable (a) on "
        "proceedings by way of indictment, to imprisonment for a term of "
        "not more than 10 years, and to a minimum punishment of "
        "imprisonment for a term of six months in the case of a third or "
        "subsequent offence under this subsection; or (b) on summary "
        "conviction, to imprisonment for a term of not more than two "
        "years less a day.",
        amounts=[
            ("maximum term of imprisonment on indictment, years", 10, 1),
            ("minimum term of imprisonment for a third or subsequent offence, months", 6, 1),
        ],
    ),
    R(
        "CC-333_1-2",
        "333.1(2)",
        "333.1",
        "definition",
        "the Act",
        "For the purpose of determining whether a convicted person has "
        "committed a third or subsequent offence under s. 333.1(1), an "
        "offence for which the person was previously convicted is "
        "considered to be an earlier offence whether it was prosecuted "
        "by indictment or by way of summary conviction proceedings.",
        [],
        "For the purpose of determining whether a convicted person has "
        "committed a third or subsequent offence, an offence for which "
        "the person was previously convicted is considered to be an "
        "earlier offence whether it was prosecuted by indictment or by "
        "way of summary conviction proceedings.",
    ),
    R(
        "CC-333_1-3",
        "333.1(3)",
        "333.1",
        "penalty",
        "everyone who commits theft of a motor vehicle in the commission of which violence against a person is used, threatened or attempted",
        "Everyone who commits theft in the commission of which violence "
        "against a person is used, threatened or attempted is, if the "
        "property stolen is a motor vehicle, guilty of an indictable "
        "offence and liable to imprisonment for a term not exceeding 14 "
        "years." + DEBT,
        [
            "the person commits theft of a motor vehicle",
            "in the commission of the theft, violence against a person is used, threatened or attempted",
        ],
        "(3) Everyone who commits theft in the commission of which "
        "violence against a person is used, threatened or attempted is, "
        "if the property stolen is a motor vehicle, guilty of an "
        "indictable offence and liable to imprisonment for a term not "
        "exceeding 14 years.",
        amounts=[
            ("maximum term of imprisonment, years", 14, 1),
        ],
    ),
    R(
        "CC-333_1-4",
        "333.1(4)",
        "333.1",
        "penalty",
        "everyone who commits theft of a motor vehicle for the benefit of, at the direction of or in association with a criminal organization",
        "Everyone who commits theft for the benefit of, at the direction "
        "of or in association with a criminal organization is, if the "
        "property stolen is a motor vehicle, guilty of an indictable "
        "offence and liable to imprisonment for a term not exceeding 14 "
        "years. External gap: 'criminal organization' (s. 467.1, outside "
        "this block)." + DEBT,
        [
            "the person commits theft of a motor vehicle",
            "the theft is for the benefit of, at the direction of or in association with a criminal organization",
        ],
        "(4) Everyone who commits theft for the benefit of, at the "
        "direction of or in association with a criminal organization "
        "is, if the property stolen is a motor vehicle, guilty of an "
        "indictable offence and liable to imprisonment for a term not "
        "exceeding 14 years.",
        amounts=[
            ("maximum term of imprisonment, years", 14, 1),
        ],
    ),
    # ---------------- s. 334: punishment for theft ----------------
    R(
        "CC-334-A",
        "334",
        "334",
        "penalty",
        "every one who commits theft",
        "Except where otherwise provided by law, every one who commits "
        "theft, if the property stolen is a testamentary instrument or "
        "the value of what is stolen is more than $5,000, is guilty of "
        "(i) an indictable offence and liable to imprisonment for not "
        "more than 10 years, or (ii) an offence punishable on summary "
        "conviction. External gap: 'testamentary instrument' (s. 2, "
        "cc-foundations)." + DEBT,
        [
            "the person commits theft",
            "the property stolen is a testamentary instrument or the value of what is stolen is more than $5,000",
        ],
        "Except where otherwise provided by law, every one who commits "
        "theft (a) if the property stolen is a testamentary instrument "
        "or the value of what is stolen is more than $5,000, is guilty "
        "of (i) an indictable offence and liable to imprisonment for a "
        "term of not more than 10 years, or (ii) an offence punishable "
        "on summary conviction;",
        overrides=theft_punishment_exceptions(),
        amounts=[
            ("maximum term of imprisonment on indictment, years", 10, 1),
        ],
    ),
    R(
        "CC-334-B",
        "334",
        "334",
        "penalty",
        "every one who commits theft",
        "Except where otherwise provided by law, every one who commits "
        "theft, if the value of what is stolen is "
        "not more than $5,000, is guilty (i) of an indictable offence "
        "and liable to imprisonment for a term not exceeding two years, "
        "or (ii) of an offence punishable on summary conviction." + DEBT,
        [
            "the person commits theft",
            "the value of what is stolen is not more than $5,000",
        ],
        "(b) if the value of what is stolen is not more than $5,000, "
        "is guilty (i) of an indictable offence and is liable to "
        "imprisonment for a term not exceeding two years, or (ii) of an "
        "offence punishable on summary conviction.",
        overrides=theft_punishment_exceptions(),
        amounts=[
            ("maximum term of imprisonment on indictment, years", 2, 1),
        ],
    ),
    # ---------------- s. 343: robbery ----------------
    R(
        "CC-343",
        "343",
        "343",
        "prohibition",
        "every one",
        "Every one commits robbery who (a) steals, and for the purpose "
        "of extorting whatever is stolen or to prevent or overcome "
        "resistance to the stealing, uses violence or threats of "
        "violence to a person or property; (b) steals from any person "
        "and, at the time they steal or immediately before or "
        "immediately thereafter, wounds, beats, strikes or uses any "
        "personal violence to that person; (c) assaults any person with "
        "intent to steal from them; or (d) steals from any person while "
        "armed with an offensive weapon or imitation thereof." + DEBT,
        [
            "any one of: (a) the person steals and, to extort what is stolen or to prevent or overcome resistance to the stealing, uses violence or threats of violence to a person or property; (b) the person steals from a person and, at the time of stealing or immediately before or immediately thereafter, wounds, beats, strikes or uses personal violence to that person; (c) the person assaults a person with intent to steal from them; or (d) the person steals from a person while armed with an offensive weapon or imitation of one",
        ],
        "Every one commits robbery who (a) steals, and for the purpose "
        "of extorting whatever is stolen or to prevent or overcome "
        "resistance to the stealing, uses violence or threats of "
        "violence to a person or property; (b) steals from any person "
        "and, at the time he steals or immediately before or immediately "
        "thereafter, wounds, beats, strikes or uses any personal "
        "violence to that person; (c) assaults any person with intent "
        "to steal from him; or (d) steals from any person while armed "
        "with an offensive weapon or imitation thereof.",
    ),
    # ---------------- s. 344: robbery punishment ----------------
    R(
        "CC-344-1",
        "344(1)",
        "344",
        "penalty",
        "every person who commits robbery",
        "Every person who commits robbery is guilty of an indictable "
        "offence and liable (a) if a restricted firearm or prohibited "
        "firearm is used in the commission of the offence or if any "
        "firearm is used in the commission of the offence and the "
        "offence is committed for the benefit of, at the direction of, "
        "or in association with, a criminal organization, to "
        "imprisonment for life and to a minimum punishment of "
        "imprisonment for (i) five years for a first offence, and (ii) "
        "seven years for a second or subsequent offence; or (b) in any "
        "other case, to imprisonment for life. External gaps: firearm "
        "classes and 'criminal organization' (ss. 2 and 467.1, outside "
        "this block)." + DEBT,
        [
            "the person commits robbery",
            "for the paragraph (a) minimums: a restricted or prohibited firearm is used, or a firearm is used and the offence is committed for the benefit of, at the direction of, or in association with a criminal organization",
        ],
        "(1) Every person who commits robbery is guilty of an "
        "indictable offence and liable (a) if a restricted firearm or "
        "prohibited firearm is used in the commission of the offence "
        "or if any firearm is used in the commission of the offence "
        "and the offence is committed for the benefit of, at the "
        "direction of, or in association with, a criminal organization, "
        "to imprisonment for life and to a minimum punishment of "
        "imprisonment for a term of (i) in the case of a first offence, "
        "five years, and (ii) in the case of a second or subsequent "
        "offence, seven years; (a.1) [Repealed, 2022, c. 15, s. 12] "
        "(b) in any other case, to imprisonment for life.",
        amounts=[
            ("minimum term of imprisonment, first offence, years", 5, 1),
            ("minimum term of imprisonment, second or subsequent offence, years", 7, 1),
        ],
    ),
    R(
        "CC-344-2",
        "344(2)",
        "344",
        "definition",
        "the Act",
        "In determining, for the purpose of s. 344(1)(a), whether a "
        "convicted person has committed a second or subsequent offence, "
        "an earlier conviction for an offence under s. 344, under s. "
        "85(1) or (2) or s. 244 or 244.2, or under s. 220, 236, 239, "
        "272 or 273, s. 279(1) or s. 279.1 or 346 where a firearm was "
        "used, is considered an earlier offence; however, an earlier "
        "offence is not taken into account if 10 years have elapsed "
        "between the conviction for it and the conviction for the "
        "offence being sentenced, not counting time in custody.",
        [],
        "In determining, for the purpose of paragraph (1)(a), whether "
        "a convicted person has committed a second or subsequent "
        "offence, if the person was earlier convicted of any of the "
        "following offences, that offence is to be considered as an "
        "earlier offence: (a) an offence under this section; (b) an "
        "offence under subsection 85(1) or (2) or section 244 or "
        "244.2; or (c) an offence under section 220, 236, 239, 272 or "
        "273, subsection 279(1) or section 279.1 or 346 if a firearm "
        "was used in the commission of the offence. However, an "
        "earlier offence shall not be taken into account if 10 years "
        "have elapsed between the day on which the person was "
        "convicted of the earlier offence and the day on which the "
        "person was convicted of the offence for which sentence is "
        "being imposed, not taking into account any time in custody.",
        overrides=[
            E(
                "exception",
                "344(1)",
                "However, an earlier offence shall not be taken into account if 10 years have elapsed between the day on which the person was convicted of the earlier offence and the day on which the person was convicted of the offence for which sentence is being imposed, not taking into account any time in custody",
                "Ten-year lapse carve-out from the subsequent-offence counting that feeds the s. 344(1)(a) minimums.",
            ),
        ],
        amounts=[
            ("lapse after which an earlier offence is not taken into account, years", 10, 1),
        ],
    ),
    R(
        "CC-344-3",
        "344(3)",
        "344",
        "definition",
        "the Act",
        "For the purposes of s. 344(2), the only question to be "
        "considered is the sequence of convictions; no consideration "
        "is given to the sequence of commission of offences or whether "
        "any offence occurred before or after any conviction.",
        [],
        "For the purposes of subsection (2), the only question to be "
        "considered is the sequence of convictions and no consideration "
        "shall be given to the sequence of commission of offences or "
        "whether any offence occurred before or after any conviction.",
    ),
    # ---------------- s. 346: extortion ----------------
    R(
        "CC-346-1",
        "346(1)",
        "346",
        "prohibition",
        "every one",
        "Every one commits extortion who, without reasonable "
        "justification or excuse and with intent to obtain anything, "
        "by threats, accusations, menaces or violence induces or "
        "attempts to induce any person, whether or not they are the "
        "person threatened, accused or menaced or to whom violence is "
        "shown, to do anything or cause anything to be done. External "
        "gap: 'reasonable justification or excuse' is case-law "
        "territory." + DEBT,
        [
            "without reasonable justification or excuse and with intent to obtain anything",
            "by threats, accusations, menaces or violence, the person induces or attempts to induce any person to do anything or cause anything to be done",
        ],
        "(1) Every one commits extortion who, without reasonable "
        "justification or excuse and with intent to obtain anything, "
        "by threats, accusations, menaces or violence induces or "
        "attempts to induce any person, whether or not he is the "
        "person threatened, accused or menaced or to whom violence is "
        "shown, to do anything or cause anything to be done.",
        defLinks=[],
    ),
    R(
        "CC-346-1_1",
        "346(1.1)",
        "346",
        "penalty",
        "every person who commits extortion",
        "Every person who commits extortion is guilty of an indictable "
        "offence and liable (a) if a restricted firearm or prohibited "
        "firearm is used in the commission of the offence or if any "
        "firearm is used in the commission of the offence and the "
        "offence is committed for the benefit of, at the direction of, "
        "or in association with, a criminal organization, to "
        "imprisonment for life and to a minimum punishment of "
        "imprisonment for (i) five years for a first offence, and (ii) "
        "seven years for a second or subsequent offence; or (b) in any "
        "other case, to imprisonment for life." + DEBT,
        [
            "the person commits extortion",
            "for the paragraph (a) minimums: a restricted or prohibited firearm is used, or a firearm is used and the offence is committed for the benefit of, at the direction of, or in association with a criminal organization",
        ],
        "(1.1) Every person who commits extortion is guilty of an "
        "indictable offence and liable (a) if a restricted firearm or "
        "prohibited firearm is used in the commission of the offence "
        "or if any firearm is used in the commission of the offence "
        "and the offence is committed for the benefit of, at the "
        "direction of, or in association with, a criminal organization, "
        "to imprisonment for life and to a minimum punishment of "
        "imprisonment for a term of (i) in the case of a first offence, "
        "five years, and (ii) in the case of a second or subsequent "
        "offence, seven years; (a.1) [Repealed, 2022, c. 15, s. 13] "
        "(b) in any other case, to imprisonment for life.",
        amounts=[
            ("minimum term of imprisonment, first offence, years", 5, 1),
            ("minimum term of imprisonment, second or subsequent offence, years", 7, 1),
        ],
    ),
    R(
        "CC-346-1_2",
        "346(1.2)",
        "346",
        "definition",
        "the Act",
        "In determining, for the purpose of s. 346(1.1)(a), whether a "
        "convicted person has committed a second or subsequent "
        "offence, an earlier conviction for an offence under s. 346, "
        "under s. 85(1) or (2) or s. 244 or 244.2, or under s. 220, "
        "236, 239, 272 or 273, s. 279(1) or s. 279.1 or 344 where a "
        "firearm was used, is considered an earlier offence; however, "
        "an earlier offence is not taken into account if 10 years "
        "have elapsed between the conviction for it and the conviction "
        "for the offence being sentenced, not counting time in custody.",
        [],
        "In determining, for the purpose of paragraph (1.1)(a), "
        "whether a convicted person has committed a second or "
        "subsequent offence, if the person was earlier convicted of "
        "any of the following offences, that offence is to be "
        "considered as an earlier offence: (a) an offence under this "
        "section; (b) an offence under subsection 85(1) or (2) or "
        "section 244 or 244.2; or (c) an offence under section 220, "
        "236, 239, 272 or 273, subsection 279(1) or section 279.1 or "
        "344 if a firearm was used in the commission of the offence. "
        "However, an earlier offence shall not be taken into account "
        "if 10 years have elapsed between the day on which the person "
        "was convicted of the earlier offence and the day on which the "
        "person was convicted of the offence for which sentence is "
        "being imposed, not taking into account any time in custody.",
        overrides=[
            E(
                "exception",
                "346(1.1)",
                "However, an earlier offence shall not be taken into account if 10 years have elapsed between the day on which the person was convicted of the earlier offence and the day on which the person was convicted of the offence for which sentence is being imposed, not taking into account any time in custody",
                "Ten-year lapse carve-out from the subsequent-offence counting that feeds the s. 346(1.1)(a) minimums.",
            ),
        ],
        amounts=[
            ("lapse after which an earlier offence is not taken into account, years", 10, 1),
        ],
    ),
    R(
        "CC-346-1_3",
        "346(1.3)",
        "346",
        "definition",
        "the Act",
        "For the purposes of s. 346(1.2), the only question to be "
        "considered is the sequence of convictions; no consideration "
        "is given to the sequence of commission of offences or whether "
        "any offence occurred before or after any conviction.",
        [],
        "For the purposes of subsection (1.2), the only question to be "
        "considered is the sequence of convictions and no consideration "
        "shall be given to the sequence of commission of offences or "
        "whether any offence occurred before or after any conviction.",
    ),
    R(
        "CC-346-1_4",
        "346(1.4)",
        "346",
        "duty",
        "the court that imposes the sentence for an offence under s. 346",
        "If a person has been determined by a court to be guilty of an "
        "offence under s. 346, the court that imposes the sentence must "
        "consider as an aggravating factor the fact that the offence "
        "was of a sexual nature or committed for a sexual purpose." + DEBT,
        [
            "a person has been determined by a court to be guilty of an offence under s. 346",
            "the offence was of a sexual nature or committed for a sexual purpose",
        ],
        "If a person has been determined by a court to be guilty of an "
        "offence under this section, the court that imposes the "
        "sentence must consider as an aggravating factor the fact that "
        "the offence was of a sexual nature or committed for a sexual "
        "purpose.",
    ),
    R(
        "CC-346-2",
        "346(2)",
        "346",
        "saving",
        "the Act",
        "A threat to institute civil proceedings is not a threat for "
        "the purposes of s. 346.",
        [],
        "A threat to institute civil proceedings is not a threat for "
        "the purposes of this section.",
        overrides=[
            E(
                "exception",
                "346(1)",
                "A threat to institute civil proceedings is not a threat for the purposes of this section",
                "Saving: a threat to institute civil proceedings is carved out of the threats that can ground extortion under s. 346(1).",
            ),
        ],
    ),
    # ---------------- s. 348: breaking and entering ----------------
    R(
        "CC-348-1",
        "348(1)",
        "348",
        "prohibition",
        "every one",
        "Every one who (a) breaks and enters a place with intent to "
        "commit an indictable offence therein, (b) breaks and enters a "
        "place and commits an indictable offence therein, or (c) "
        "breaks out of a place after committing an indictable offence "
        "therein, or after entering the place with intent to commit an "
        "indictable offence therein, is guilty of the s. 348(1) offence; "
        "the penalties are CC-348-1D and CC-348-1E." + DEBT,
        [
            "any one of: (a) the person breaks and enters a place with intent to commit an indictable offence therein; (b) the person breaks and enters a place and commits an indictable offence therein; or (c) the person breaks out of a place after committing an indictable offence therein or after entering with intent to commit one",
        ],
        "(1) Every one who (a) breaks and enters a place with intent "
        "to commit an indictable offence therein, (b) breaks and "
        "enters a place and commits an indictable offence therein, or "
        "(c) breaks out of a place after (i) committing an indictable "
        "offence therein, or (ii) entering the place with intent to "
        "commit an indictable offence therein, is guilty",
        defLinks=["CC-321-BREAK", "CC-348-3"],
    ),
    R(
        "CC-348-1D",
        "348(1)",
        "348",
        "penalty",
        "every one who commits the s. 348(1) offence in relation to a dwelling-house",
        "If the s. 348(1) offence is committed in relation to a "
        "dwelling-house, the person is guilty of an indictable offence "
        "and liable to imprisonment for life. External gap: "
        "'dwelling-house' (s. 2, cc-foundations)." + DEBT,
        [
            "the s. 348(1) offence is committed in relation to a dwelling-house",
        ],
        "(d) if the offence is committed in relation to a "
        "dwelling-house, of an indictable offence and liable to "
        "imprisonment for life,",
        defLinks=["CC-321-BREAK", "CC-348-3"],
    ),
    R(
        "CC-348-1E",
        "348(1)",
        "348",
        "penalty",
        "every one who commits the s. 348(1) offence in relation to a place other than a dwelling-house",
        "If the s. 348(1) offence is committed in relation to a place "
        "other than a dwelling-house, the person is guilty of an "
        "indictable offence and liable to imprisonment for a term not "
        "exceeding ten years or of an offence punishable on summary "
        "conviction." + DEBT,
        [
            "the s. 348(1) offence is committed in relation to a place other than a dwelling-house",
        ],
        "(e) if the offence is committed in relation to a place other "
        "than a dwelling-house, of an indictable offence and liable to "
        "imprisonment for a term not exceeding ten years or of an "
        "offence punishable on summary conviction.",
        amounts=[
            ("maximum term of imprisonment, years", 10, 1),
        ],
        defLinks=["CC-321-BREAK", "CC-348-3"],
    ),
    R(
        "CC-348-2",
        "348(2)",
        "348",
        "definition",
        "the Act",
        "For the purposes of proceedings under s. 348, evidence that "
        "an accused (a) broke and entered a place or attempted to "
        "break and enter a place is, in the absence of evidence to the "
        "contrary, proof that they broke and entered or attempted to "
        "do so with intent to commit an indictable offence therein; or "
        "(b) broke out of a place is, in the absence of any evidence "
        "to the contrary, proof that they broke out after committing "
        "an indictable offence therein, or after entering with intent "
        "to commit an indictable offence therein (evidentiary "
        "presumptions)." + DEBT,
        [
            "evidence is led in proceedings under s. 348 that the accused broke and entered, attempted to break and enter, or broke out of a place",
        ],
        "For the purposes of proceedings under this section, evidence "
        "that an accused (a) broke and entered a place or attempted to "
        "break and enter a place is, in the absence of evidence to the "
        "contrary, proof that he broke and entered the place or "
        "attempted to do so, as the case may be, with intent to commit "
        "an indictable offence therein; or (b) broke out of a place "
        "is, in the absence of any evidence to the contrary, proof "
        "that he broke out after (i) committing an indictable offence "
        "therein, or (ii) entering with intent to commit an indictable "
        "offence therein.",
        defLinks=["CC-321-BREAK", "CC-348-3"],
    ),
    R(
        "CC-348-3",
        "348(3)",
        "348",
        "definition",
        "the Act",
        "For the purposes of s. 348 and s. 351, 'place' means (a) a "
        "dwelling-house; (b) a building or structure or any part "
        "thereof, other than a dwelling-house; (c) a railway vehicle, "
        "a vessel, an aircraft or a trailer; or (d) a pen or an "
        "enclosure in which fur-bearing animals are kept in captivity "
        "for breeding or commercial purposes.",
        [],
        "For the purposes of this section and section 351, place "
        "means (a) a dwelling-house; (b) a building or structure or "
        "any part thereof, other than a dwelling-house; (c) a railway "
        "vehicle, a vessel, an aircraft or a trailer; or (d) a pen or "
        "an enclosure in which fur-bearing animals are kept in "
        "captivity for breeding or commercial purposes.",
    ),
    # ---------------- s. 349: unlawfully in a dwelling-house ----------------
    R(
        "CC-349-1",
        "349(1)",
        "349",
        "prohibition",
        "every person",
        "Every person who, without lawful excuse, enters or is in a "
        "dwelling-house with intent to commit an indictable offence in "
        "it is guilty of an indictable offence and liable to "
        "imprisonment for a term of not more than 10 years or of an "
        "offence punishable on summary conviction. External gaps: "
        "'dwelling-house' (s. 2) and 'lawful excuse' (case law)." + DEBT,
        [
            "without lawful excuse, the person enters or is in a dwelling-house",
            "with intent to commit an indictable offence in it",
        ],
        "Every person who, without lawful excuse, enters or is in a "
        "dwelling-house with intent to commit an indictable offence in "
        "it is guilty of an indictable offence and liable to "
        "imprisonment for a term of not more than 10 years or of an "
        "offence punishable on summary conviction.",
        amounts=[
            ("maximum term of imprisonment, years", 10, 1),
        ],
        defLinks=["CC-350-A", "CC-350-B"],
    ),
    R(
        "CC-349-2",
        "349(2)",
        "349",
        "definition",
        "the Act",
        "For the purposes of proceedings under s. 349, evidence that "
        "an accused, without lawful excuse, entered or was in a "
        "dwelling-house is, in the absence of any evidence to the "
        "contrary, proof that they entered or were in the "
        "dwelling-house with intent to commit an indictable offence "
        "therein (evidentiary presumption)." + DEBT,
        [
            "evidence is led in proceedings under s. 349 that the accused, without lawful excuse, entered or was in a dwelling-house",
        ],
        "For the purposes of proceedings under this section, evidence "
        "that an accused, without lawful excuse, entered or was in a "
        "dwelling-house is, in the absence of any evidence to the "
        "contrary, proof that he entered or was in the dwelling-house "
        "with intent to commit an indictable offence therein.",
        defLinks=["CC-350-A", "CC-350-B"],
    ),
    # ---------------- s. 350: entrance ----------------
    R(
        "CC-350-A",
        "350",
        "350",
        "definition",
        "the Act",
        "For the purposes of ss. 348 and 349, a person enters as soon "
        "as any part of their body or any part of an instrument that "
        "they use is within any thing that is being entered.",
        [],
        "a person enters as soon as any part of his body or any part "
        "of an instrument that he uses is within any thing that is "
        "being entered;",
    ),
    R(
        "CC-350-B",
        "350",
        "350",
        "definition",
        "the Act",
        "For the purposes of ss. 348 and 349, a person is deemed to "
        "have broken and entered if (i) they obtained entrance by a "
        "threat or an artifice or by collusion with a person within, "
        "or (ii) they entered without lawful justification or excuse "
        "by a permanent or temporary opening." + DEBT,
        [
            "the person obtained entrance by a threat or an artifice or by collusion with a person within, or entered without lawful justification or excuse by a permanent or temporary opening",
        ],
        "a person shall be deemed to have broken and entered if (i) "
        "he obtained entrance by a threat or an artifice or by "
        "collusion with a person within, or (ii) he entered without "
        "lawful justification or excuse by a permanent or temporary "
        "opening.",
        overrides=[
            E(
                "deeming",
                "a person who obtained entrance by threat, artifice or collusion, or who entered without lawful justification or excuse by a permanent or temporary opening, deemed to have broken and entered",
                "a person shall be deemed to have broken and entered",
                "Deeming of breaking and entering for ss. 348 and 349.",
            ),
        ],
        defLinks=["CC-321-BREAK"],
    ),
    # ---------------- s. 354: possession of property obtained by crime ----------------
    R(
        "CC-354-1",
        "354(1)",
        "354",
        "prohibition",
        "every one",
        "Every one commits an offence who has in their possession any "
        "property or thing or any proceeds of any property or thing "
        "knowing that all or part of it was obtained by or derived "
        "directly or indirectly from (a) the commission in Canada of "
        "an offence punishable by indictment; or (b) an act or "
        "omission anywhere that, if it had occurred in Canada, would "
        "have constituted an offence punishable by indictment. The "
        "punishment is CC-355-A and CC-355-B." + DEBT,
        [
            "the person has in their possession property, a thing, or proceeds of property or a thing",
            "knowing that all or part of it was obtained by or derived directly or indirectly from an indictable offence in Canada, or from an act or omission anywhere that would have been an indictable offence in Canada",
        ],
        "Every one commits an offence who has in his possession any "
        "property or thing or any proceeds of any property or thing "
        "knowing that all or part of the property or thing or of the "
        "proceeds was obtained by or derived directly or indirectly "
        "from (a) the commission in Canada of an offence punishable by "
        "indictment; or (b) an act or omission anywhere that, if it "
        "had occurred in Canada, would have constituted an offence "
        "punishable by indictment.",
    ),
    R(
        "CC-354-2",
        "354(2)",
        "354",
        "definition",
        "the Act",
        "In proceedings for an offence under s. 354(1), evidence that "
        "a person has in their possession a motor vehicle whose "
        "vehicle identification number has been wholly or partially "
        "removed or obliterated, or a part of a motor vehicle bearing "
        "such a number, is, in the absence of any evidence to the "
        "contrary, proof that the motor vehicle or part was obtained "
        "by the commission in Canada of an offence punishable by "
        "indictment, or by an act or omission anywhere that would have "
        "constituted such an offence in Canada (evidentiary "
        "presumption)." + DEBT,
        [
            "evidence is led in proceedings under s. 354(1) that the person possesses a motor vehicle, or a part of one, whose vehicle identification number has been wholly or partially removed or obliterated",
        ],
        "In proceedings in respect of an offence under subsection "
        "(1), evidence that a person has in their possession a motor "
        "vehicle the vehicle identification number of which has been "
        "wholly or partially removed or obliterated or a part of a "
        "motor vehicle being a part bearing a vehicle identification "
        "number that has been wholly or partially removed or "
        "obliterated is, in the absence of any evidence to the "
        "contrary, proof that the motor vehicle or part, as the case "
        "may be, was obtained, (a) by the commission in Canada of an "
        "offence punishable by indictment; or (b) by an act or omission "
        "anywhere that, if it had occurred in Canada, would have "
        "constituted an offence punishable by indictment.",
        defLinks=["CC-354-3"],
    ),
    R(
        "CC-354-3",
        "354(3)",
        "354",
        "definition",
        "the Act",
        "For the purposes of s. 354(2), 'vehicle identification "
        "number' means any number or other mark placed on a motor "
        "vehicle for the purpose of distinguishing the motor vehicle "
        "from other similar motor vehicles.",
        [],
        "For the purposes of subsection (2), vehicle identification "
        "number means any number or other mark placed on a motor "
        "vehicle for the purpose of distinguishing the motor vehicle "
        "from other similar motor vehicles.",
    ),
    R(
        "CC-354-4",
        "354(4)",
        "354",
        "exemption",
        "a peace officer or a person acting under the direction of a peace officer",
        "A peace officer or a person acting under the direction of a "
        "peace officer is not guilty of an offence under s. 354 by "
        "reason only that they possess property or a thing or the "
        "proceeds of property or a thing mentioned in s. 354(1) for "
        "the purposes of an investigation or otherwise in the "
        "execution of the peace officer's duties. External gap: 'peace "
        "officer' (s. 2, cc-authority-peace-officers)." + DEBT,
        [
            "the possession is by a peace officer, or a person acting under a peace officer's direction, for the purposes of an investigation or otherwise in the execution of the peace officer's duties",
        ],
        "A peace officer or a person acting under the direction of a "
        "peace officer is not guilty of an offence under this section "
        "by reason only that the peace officer or person possesses "
        "property or a thing or the proceeds of property or a thing "
        "mentioned in subsection (1) for the purposes of an "
        "investigation or otherwise in the execution of the peace "
        "officer’s duties.",
        overrides=[
            E(
                "exception",
                "354(1)",
                "is not guilty of an offence under this section by reason only that the peace officer or person possesses property or a thing or the proceeds of property or a thing mentioned in subsection (1)",
                "Peace-officer carve-out from the s. 354(1) possession offence.",
            ),
        ],
    ),
    # ---------------- s. 355: punishment for s. 354 ----------------
    R(
        "CC-355-A",
        "355",
        "355",
        "penalty",
        "every one who commits an offence under s. 354",
        "Every one who commits an offence under s. 354, if the "
        "subject matter of the offence is a testamentary instrument "
        "or the value of the subject matter of the offence is more "
        "than $5,000, is guilty of (i) an indictable offence and "
        "liable to imprisonment for a term of not more than 10 years, "
        "or (ii) an offence punishable on summary conviction." + DEBT,
        [
            "the person commits an offence under s. 354",
            "the subject matter is a testamentary instrument or its value is more than $5,000",
        ],
        "(a) if the subject matter of the offence is a testamentary "
        "instrument or the value of the subject matter of the offence "
        "is more than $5,000, is guilty of (i) an indictable offence "
        "and liable to imprisonment for a term of not more than 10 "
        "years, or (ii) an offence punishable on summary conviction;",
        amounts=[
            ("maximum term of imprisonment on indictment, years", 10, 1),
        ],
    ),
    R(
        "CC-355-B",
        "355",
        "355",
        "penalty",
        "every one who commits an offence under s. 354",
        "Every one who commits an offence under s. 354, if the value "
        "of the subject matter of the offence is not more than "
        "$5,000, is guilty (i) of an indictable offence and liable to "
        "imprisonment for a term not exceeding two years, or (ii) of "
        "an offence punishable on summary conviction." + DEBT,
        [
            "the person commits an offence under s. 354",
            "the value of the subject matter of the offence is not more than $5,000",
        ],
        "(b) if the value of the subject matter of the offence is not "
        "more than $5,000, is guilty (i) of an indictable offence and "
        "is liable to imprisonment for a term not exceeding two years, "
        "or (ii) of an offence punishable on summary conviction.",
        amounts=[
            ("maximum term of imprisonment on indictment, years", 2, 1),
        ],
    ),
]


COMBOS = [
    ("CC-322-3", "secrecy or attempt at concealment in the taking or conversion", "notwithstanding"),
    ("CC-322-5", "a person who has a wild living creature in captivity, deemed to have a special property or interest in it", "deeming"),
    *((rid, edge["target"], edge["kind"])
      for rid in ("CC-334-A", "CC-334-B")
      for edge in theft_punishment_exceptions()),
    ("CC-344-2", "344(1)", "exception"),
    ("CC-346-1_2", "346(1.1)", "exception"),
    ("CC-346-2", "346(1)", "exception"),
    ("CC-350-B", "a person who obtained entrance by threat, artifice or collusion, or who entered without lawful justification or excuse by a permanent or temporary opening, deemed to have broken and entered", "deeming"),
    ("CC-354-4", "354(1)", "exception"),
]


GOLDEN = [
    (
        "golden_321_definitions_close_part_ix_terms",
        '(rule_CC_321_BREAK.kind == .definition && '
        'rule_CC_321_DOCUMENT.defLinks == ["CC-321-CREDIT-CARD"] && '
        'rule_CC_321_FALSE_DOCUMENT.defLinks == ["CC-321-DOCUMENT"]) = true',
    ),
    (
        "golden_322_theft_and_333_1_motor_vehicle_tiers",
        '(rule_CC_322_1.kind == .prohibition && '
        'rule_CC_333_1_1.kind == .penalty && '
        'rule_CC_333_1_1.amounts.map (·.2) = [⟨10, 1⟩, ⟨6, 1⟩]) = true',
    ),
    (
        "golden_334_b_otherwise_provided_motor_vehicle_penalty",
        '(rule_CC_334_B.amounts.map (·.2) = [⟨2, 1⟩] && '
        'rule_CC_333_1_1.amounts.head?.map (·.2) == some ⟨10, 1⟩ && '
        'edgeExists rules "CC-334-B" "333.1(1)" .exception && '
        'edgeExists rules "CC-334-A" "333.1(1)" .exception && '
        'edgeExists rules "CC-334-B" '
        '"theft punishment otherwise provided by law" .exception) = true',
    ),
    (
        "golden_343_robbery_and_344_minimums",
        '(rule_CC_343.kind == .prohibition && '
        'rule_CC_344_1.kind == .penalty && '
        'rule_CC_344_1.amounts.map (·.2) = [⟨5, 1⟩, ⟨7, 1⟩] && '
        'edgeExists rules "CC-344-2" "344(1)" .exception) = true',
    ),
    (
        "golden_346_extortion_saving_and_354_peace_officer_carveout",
        '(rule_CC_346_1.kind == .prohibition && '
        'rule_CC_346_2.kind == .saving && '
        'edgeExists rules "CC-346-2" "346(1)" .exception && '
        'edgeExists rules "CC-354-4" "354(1)" .exception) = true',
    ),
    (
        "golden_348_350_place_break_and_entrance_links",
        '(rule_CC_348_1.defLinks == ["CC-321-BREAK", "CC-348-3"] && '
        'rule_CC_349_1.defLinks == ["CC-350-A", "CC-350-B"] && '
        'rule_CC_350_B.defLinks == ["CC-321-BREAK"]) = true',
    ),
]


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {2: "two", 5: "five", 6: "six", 7: "seven", 10: "ten"}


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
        "-- Generated by tools/rules_cc-theft-robbery.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-theft-robbery "
        "(ss. 321 to 355 (selected sections))."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.TheftRobbery")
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
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"]
        )
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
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
    lines.append("end CaLaw.Rules.TheftRobbery")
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
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(
                    f"{r['id']}: defLink {link} is not an encoded "
                    f"definition rule"
                )
        for a in r["amounts"]:
            # Every recorded amount is a whole number. Its label ends with the
            # unit as the statute prints it, after the last comma (for
            # example "..., years"), and the number followed by that unit
            # must appear verbatim in the rule's quote, in figures or, where
            # the statute spells it out ("five years"), in words.
            unit = a[0].rsplit(", ", 1)[-1]
            printed = f"{a[1]:,} " + unit
            forms = [printed]
            if a[1] in NUMBER_WORDS:
                forms.append(NUMBER_WORDS[a[1]] + " " + unit)
            if a[2] != 1 or not any(f in r["quote"] for f in forms):
                failures.append(
                    f"{r['id']}: amount {a[0]!r} ({a[1]}/{a[2]}) is not "
                    f"printed in the quote as {printed!r}"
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
    print(
        f"{CHAPTER} cc-theft-robbery: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered TheftRobbery.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, and defLink checks pass"
    )


if __name__ == "__main__":
    main()
