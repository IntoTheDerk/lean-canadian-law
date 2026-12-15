#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
# Drafting family: Google Gemini (Stage 4 condition lift, Claim #1151, Google Gemini 4 Neon)
# Reading family: Anthropic Claude (independent cross-family review of Stage 4 condition lift, Claude Code CLI, Fable 5.2)
"""Rules block cc-bodily-harm-threats: Criminal Code (C-46), Part VIII,
ss. 244 to 264: discharging a firearm with intent (s. 244), an air or
compressed gas gun or pistol (s. 244.1), reckless discharge (s. 244.2),
administering a noxious thing and its medical assistance in dying
exemption (s. 245), overcoming resistance (s. 246), traps (s. 247),
interfering with transportation facilities (s. 248), impeding an
attempt to save life (s. 262), the duties to safeguard an opening in
ice or an excavation (s. 263), violence against an intimate partner
(s. 263.1) and criminal harassment, s. 264(2), (4) and (5). Sections
249 to 261 are repealed. Section 264(1), (3) and (6) are encoded in
pilot-cc (CC-264-1, CC-264-3, CC-264-6) and are relied on here, not
duplicated. Split from cc-offences-person per Steward's decision on
claim issue #180.

Statement hash: stmt-fc509f1b (the cc-offences-person brief hash, from
claim issue #180; this sub-block has no brief page of its own yet).
Claim issue: #947.

No provision computes an amount from inputs; no rule carries a typed
formula. The minimum terms of imprisonment in ss. 244(2)(a) and
244.2(3)(a) and the 10-year lapse in ss. 244(3) and 244.2(4) are
recorded in `amounts`, and the tool checks that each number and its
unit are printed in the rule's quote. Prose conditions in `conditions`
are recorded as marked debt under Design Plan v2.

Marked gaps (definition closure): encoded in-block: place (s. 244.2(2)),
the earlier-offence and sequence-of-convictions rules (s. 244(3) and
(4), s. 244.2(4) and (5)), the s. 245(3) meanings, and the prohibited
conduct of s. 264(2). Relied on by reference: firearm, bodily harm,
weapon, criminal organization and intimate partner (s. 2), restricted
firearm and prohibited firearm (s. 84(1)), medical assistance in
dying, medical practitioner and nurse practitioner (s. 241.1,
cc-maid-suicide-organs), the s. 241.2 conditions, manslaughter
(s. 234, cc-murder-manslaughter),
the s. 269 offence (cc-assaults-sexual), the offences listed in
ss. 244(3) and 244.2(4), the orders and recognizances listed in
s. 264(4)(a), and criminal harassment itself (s. 264(1), (3), (6),
pilot-cc). Named gaps: every intent, knowledge or recklessness element
(case law), air or compressed gas gun or pistol, poison and destructive
or noxious thing, stupefying or overpowering drug, trap or device,
opening in ice, excavation, reasonable cause, violence and the included
offence's maximum term, conduct that is "threatening", monitoring, and
the s. 787(1) summary conviction penalty.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/BodilyHarmThreats.lean and
results/cc-bodily-harm-threats-rules.json.

Run: python3 tools/rules_cc-bodily-harm-threats.py
Then: lake env lean CaLaw/Rules/BodilyHarmThreats.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "BodilyHarmThreats.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-bodily-harm-threats-rules.json")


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

# s. 244(3)-(4) and s. 244.2(4)-(5): earlier-offence and sequence rules.
SUBSEQ_244 = ["CC-244-3", "CC-244-4"]
SUBSEQ_2442 = ["CC-244.2-4", "CC-244.2-5"]
PLACE = ["CC-244.2-2"]
MEANINGS_245 = ["CC-245-3"]

RESTRICTED_OR_GANG = (
    "a restricted firearm or prohibited firearm is used in the commission "
    "of the offence, or the offence is committed for the benefit of, at the "
    "direction of, or in association with, a criminal organization"
)


def earlier_offence_rule(id, provision, section, purpose, other, quote):
    return R(
        id,
        provision,
        section,
        "definition",
        "the Act",
        f"For {purpose}, in deciding whether a convicted person has committed "
        "a second or subsequent offence, an earlier conviction for (a) an "
        f"offence under s. {section}, (b) an offence under s. 85(1) or (2) or "
        f"s. {other}, or (c) an offence under s. 220, 236, 239, 272 or 273, "
        "s. 279(1) or s. 279.1, 344 or 346 if a firearm was used in its "
        "commission, counts as an earlier offence; but an earlier offence is "
        "not taken into account if 10 years have elapsed between the day of "
        "that conviction and the day of the conviction for which sentence is "
        "being imposed, not counting time in custody. The listed offences "
        "are relied on by reference. The French (\u00ab de plus de dix "
        "ans \u00bb) excludes only convictions more than 10 years earlier; at "
        "exactly 10 years the versions diverge, and the condition follows "
        "the English." + DEBT,
        [
            "the person was earlier convicted of an offence listed in "
            "paragraph (a), (b) or (c), and, for an offence listed in "
            "paragraph (c), a firearm was used in its commission",
            "10 years have not elapsed between the day of the earlier "
            "conviction and the day of the conviction for which sentence is "
            "being imposed, not taking into account any time in custody",
        ],
        quote,
        overrides=[
            E(
                "deeming",
                "an earlier offence",
                "that offence is to be considered as an earlier offence",
                "An earlier conviction of a listed kind is treated as an "
                "earlier offence for the minimum punishment tier. The target "
                "is a subject matter, not a provision, so the edge is never "
                "marked encoded (docs/rule-shape.md).",
            )
        ],
        amounts=[
            ("lapse after which an earlier offence is not taken into "
             "account, years", 10, 1),
        ],
    )


def sequence_rule(id, provision, section, purpose, quote):
    return R(
        id,
        provision,
        section,
        "definition",
        "the Act",
        f"For {purpose}, the only question is the sequence of convictions; "
        "no consideration is given to the sequence in which the offences "
        "were committed or to whether any offence occurred before or after "
        "any conviction.",
        [],
        quote,
    )


D1 = [
    # ---------------- s. 244: discharging firearm with intent ----------------
    R(
        "CC-244-1",
        "244(1)",
        "244",
        "prohibition",
        "every person",
        "Every person commits an offence who discharges a firearm at a person "
        "with intent to wound, maim or disfigure, to endanger the life of, or "
        "to prevent the arrest or detention of, any person, whether or not "
        "that person is the one at whom the firearm is discharged; the "
        "punishment tiers are in s. 244(2)(a) and (b), encoded separately. "
        "Firearm (s. 2) is relied on by reference. Gap: the intent element "
        "lives in case law." + DEBT,
        [
            "the person discharges a firearm at a person",
            "the person intends to wound, maim or disfigure, to endanger the "
            "life of, or to prevent the arrest or detention of, any person, "
            "whether or not that person is the one at whom the firearm is "
            "discharged",
        ],
        "Every person commits an offence who discharges a firearm at a person "
        "with intent to wound, maim or disfigure, to endanger the life of or "
        "to prevent the arrest or detention of any person — whether or not "
        "that person is the one at whom the firearm is discharged.",
    ),
    R(
        "CC-244-2-a",
        "244(2)(a)",
        "244",
        "penalty",
        "a court sentencing a person who commits an offence under s. 244(1)",
        "If a restricted firearm or prohibited firearm is used, or the "
        "offence is committed for the benefit of, at the direction of, or in "
        "association with, a criminal organization, the offender is guilty "
        "of an indictable offence and liable to imprisonment for not more "
        "than 14 years, with a minimum punishment of imprisonment for five "
        "years for a first offence and seven years for a second or "
        "subsequent offence. Restricted firearm and prohibited firearm "
        "(s. 84(1)) and criminal organization (s. 2) are relied on by "
        "reference." + DEBT,
        [
            "the person commits an offence under s. 244(1)",
            RESTRICTED_OR_GANG,
        ],
        "(a) if a restricted firearm or prohibited firearm is used in the "
        "commission of the offence or if the offence is committed for the "
        "benefit of, at the direction of, or in association with, a criminal "
        "organization, to imprisonment for a term not exceeding 14 years and "
        "to a minimum punishment of imprisonment for a term of (i) in the "
        "case of a first offence, five years, and (ii) in the case of a "
        "second or subsequent offence, seven years; and",
        amounts=[
            ("minimum term of imprisonment, first offence, years", 5, 1),
            ("minimum term of imprisonment, second or subsequent offence, "
             "years", 7, 1),
        ],
        defLinks=SUBSEQ_244,
    ),
    R(
        "CC-244-2-b",
        "244(2)(b)",
        "244",
        "penalty",
        "a court sentencing a person who commits an offence under s. 244(1)",
        "In any other case, the offender is guilty of an indictable offence "
        "and liable to imprisonment for not more than 14 years, with no "
        "minimum punishment." + DEBT,
        [
            "the person commits an offence under s. 244(1)",
            "the case does not fall under paragraph 244(2)(a)",
        ],
        "(b) in any other case, to imprisonment for a term of not more than "
        "14 years.",
    ),
    earlier_offence_rule(
        "CC-244-3",
        "244(3)",
        "244",
        "s. 244(2)(a)",
        "244.2",
        "In determining, for the purpose of paragraph (2)(a), whether a "
        "convicted person has committed a second or subsequent offence, if "
        "the person was earlier convicted of any of the following offences, "
        "that offence is to be considered as an earlier offence: (a) an "
        "offence under this section; (b) an offence under subsection 85(1) "
        "or (2) or section 244.2; or (c) an offence under section 220, 236, "
        "239, 272 or 273, subsection 279(1) or section 279.1, 344 or 346 if "
        "a firearm was used in the commission of the offence. However, an "
        "earlier offence shall not be taken into account if 10 years have "
        "elapsed between the day on which the person was convicted of the "
        "earlier offence and the day on which the person was convicted of "
        "the offence for which sentence is being imposed, not taking into "
        "account any time in custody.",
    ),
    sequence_rule(
        "CC-244-4",
        "244(4)",
        "244",
        "s. 244(3)",
        "For the purposes of subsection (3), the only question to be "
        "considered is the sequence of convictions and no consideration "
        "shall be given to the sequence of commission of offences or whether "
        "any offence occurred before or after any conviction.",
    ),
    # ---------------- s. 244.1: air or compressed gas gun ----------------
    # Id suffixed: "CC-244.1" would render to the same Lean name as
    # "CC-244-1".
    R(
        "CC-244.1-AIRGUN",
        "244.1",
        "244.1",
        "prohibition",
        "every person",
        "Every person who, with intent to wound, maim or disfigure any "
        "person, to endanger the life of any person, or to prevent the "
        "arrest or detention of any person, discharges an air or compressed "
        "gas gun or pistol at any person, whether or not that person is the "
        "person mentioned in the intent, is guilty of an indictable offence "
        "and liable to imprisonment for not more than fourteen years. Gaps: "
        "air or compressed gas gun or pistol (no statutory definition) and "
        "the intent element (case law)." + DEBT,
        [
            "the person discharges an air or compressed gas gun or pistol at "
            "any person",
            "the person intends (a) to wound, maim or disfigure any person, "
            "(b) to endanger the life of any person, or (c) to prevent the "
            "arrest or detention of any person, whether or not that person "
            "is the person at whom the gun or pistol is discharged",
        ],
        "Every person who, with intent (a) to wound, maim or disfigure any "
        "person, (b) to endanger the life of any person, or (c) to prevent "
        "the arrest or detention of any person, discharges an air or "
        "compressed gas gun or pistol at any person, whether or not that "
        "person is the person mentioned in paragraph (a), (b) or (c), is "
        "guilty of an indictable offence and liable to imprisonment for a "
        "term not exceeding fourteen years.",
    ),
    # ---------------- s. 244.2: reckless discharge ----------------
    R(
        "CC-244.2-1-a",
        "244.2(1)(a)",
        "244.2",
        "prohibition",
        "every person",
        "Every person commits an offence who intentionally discharges a "
        "firearm into or at a place, knowing that or being reckless as to "
        "whether another person is present in the place; the punishment "
        "tiers are in s. 244.2(3)(a) and (b), encoded separately. Firearm "
        "(s. 2) is relied on by reference. Gap: the knowledge and "
        "recklessness elements live in case law." + DEBT,
        [
            "the person intentionally discharges a firearm into or at a "
            "place, within the meaning of s. 244.2(2)",
            "the person knows that, or is reckless as to whether, another "
            "person is present in the place",
        ],
        "(a) who intentionally discharges a firearm into or at a place, "
        "knowing that or being reckless as to whether another person is "
        "present in the place; or",
        defLinks=PLACE,
    ),
    R(
        "CC-244.2-1-b",
        "244.2(1)(b)",
        "244.2",
        "prohibition",
        "every person",
        "Every person commits an offence who intentionally discharges a "
        "firearm while being reckless as to the life or safety of another "
        "person; the punishment tiers are in s. 244.2(3)(a) and (b), "
        "encoded separately. Firearm (s. 2) is relied on by reference. Gap: "
        "recklessness lives in case law." + DEBT,
        [
            "the person intentionally discharges a firearm",
            "the person is reckless as to the life or safety of another "
            "person",
        ],
        "(b) who intentionally discharges a firearm while being reckless as "
        "to the life or safety of another person.",
    ),
    R(
        "CC-244.2-2",
        "244.2(2)",
        "244.2",
        "definition",
        "the Act",
        "For s. 244.2(1)(a), place means any building or structure, or part "
        "of one, or any motor vehicle, vessel, aircraft, railway vehicle, "
        "container or trailer. Motor vehicle (s. 2) is relied on by "
        "reference. Gaps: building, structure, vessel, aircraft, railway "
        "vehicle, container and trailer (no definition that applies here). "
        "The French uses \u00ab mat\u00e9riel ferroviaire \u00bb, the French "
        "form of the s. 2 term railway equipment, where the English uses "
        "the undefined railway vehicle; the rule follows the English.",
        [],
        "For the purpose of paragraph (1)(a), place means any building or "
        "structure — or part of one — or any motor vehicle, vessel, "
        "aircraft, railway vehicle, container or trailer.",
    ),
    R(
        "CC-244.2-3-a",
        "244.2(3)(a)",
        "244.2",
        "penalty",
        "a court sentencing a person who commits an offence under "
        "s. 244.2(1)",
        "If a restricted firearm or prohibited firearm is used, or the "
        "offence is committed for the benefit of, at the direction of or in "
        "association with a criminal organization, the offender is guilty "
        "of an indictable offence and liable to imprisonment for not more "
        "than 14 years, with a minimum punishment of imprisonment for five "
        "years for a first offence and seven years for a second or "
        "subsequent offence. Restricted firearm and prohibited firearm "
        "(s. 84(1)) and criminal organization (s. 2) are relied on by "
        "reference." + DEBT,
        [
            "the person commits an offence under s. 244.2(1)",
            RESTRICTED_OR_GANG,
        ],
        "(a) if a restricted firearm or prohibited firearm is used in the "
        "commission of the offence or if the offence is committed for the "
        "benefit of, at the direction of or in association with a criminal "
        "organization, is liable to imprisonment for a term of not more than "
        "14 years and to a minimum punishment of imprisonment for a term of "
        "(i) five years, in the case of a first offence, and (ii) seven "
        "years, in the case of a second or subsequent offence; and",
        amounts=[
            ("minimum term of imprisonment, first offence, years", 5, 1),
            ("minimum term of imprisonment, second or subsequent offence, "
             "years", 7, 1),
        ],
        defLinks=SUBSEQ_2442,
    ),
    R(
        "CC-244.2-3-b",
        "244.2(3)(b)",
        "244.2",
        "penalty",
        "a court sentencing a person who commits an offence under "
        "s. 244.2(1)",
        "In any other case, the offender is guilty of an indictable offence "
        "and liable to imprisonment for not more than 14 years, with no "
        "minimum punishment." + DEBT,
        [
            "the person commits an offence under s. 244.2(1)",
            "the case does not fall under paragraph 244.2(3)(a)",
        ],
        "(b) in any other case, is liable to imprisonment for a term of not "
        "more than 14 years.",
    ),
    earlier_offence_rule(
        "CC-244.2-4",
        "244.2(4)",
        "244.2",
        "s. 244.2(3)(a)",
        "244",
        "In determining, for the purpose of paragraph (3)(a), whether a "
        "convicted person has committed a second or subsequent offence, if "
        "the person was earlier convicted of any of the following offences, "
        "that offence is to be considered as an earlier offence: (a) an "
        "offence under this section; (b) an offence under subsection 85(1) "
        "or (2) or section 244; or (c) an offence under section 220, 236, "
        "239, 272 or 273, subsection 279(1) or section 279.1, 344 or 346 if "
        "a firearm was used in the commission of the offence. However, an "
        "earlier offence shall not be taken into account if 10 years have "
        "elapsed between the day on which the person was convicted of the "
        "earlier offence and the day on which the person was convicted of "
        "the offence for which sentence is being imposed, not taking into "
        "account any time in custody.",
    ),
    sequence_rule(
        "CC-244.2-5",
        "244.2(5)",
        "244.2",
        "s. 244.2(4)",
        "For the purpose of subsection (4), the only question to be "
        "considered is the sequence of convictions and no consideration "
        "shall be given to the sequence of commission of offences or whether "
        "any offence occurred before or after any conviction.",
    ),
    # ---------------- s. 245: administering noxious thing ----------------
    R(
        "CC-245-1-a",
        "245(1)(a)",
        "245",
        "prohibition",
        "every person",
        "Every person who administers or causes to be administered to any "
        "other person, or causes any other person to take, poison or any "
        "other destructive or noxious thing, with intent to endanger the "
        "life of or to cause bodily harm to that person, is guilty of an "
        "indictable offence and liable to imprisonment for not more than 14 "
        "years. Bodily harm (s. 2) is relied on by reference. Gaps: poison "
        "and destructive or noxious thing (no statutory definition) and the "
        "intent element (case law)." + DEBT,
        [
            "the person administers or causes to be administered to any "
            "other person, or causes any other person to take, poison or any "
            "other destructive or noxious thing",
            "the person did so with intent to endanger the life of or to "
            "cause bodily harm to that person",
            "the person is not exempted by s. 245(2)",
        ],
        "Every person who administers or causes to be administered to any "
        "other person or causes any other person to take poison or any other "
        "destructive or noxious thing is guilty (a) of an indictable offence "
        "and liable to imprisonment for a term of not more than 14 years, if "
        "they did so with intent to endanger the life of or to cause bodily "
        "harm to that person; or",
    ),
    R(
        "CC-245-1-b",
        "245(1)(b)",
        "245",
        "prohibition",
        "every person",
        "Every person who administers or causes to be administered to any "
        "other person, or causes any other person to take, poison or any "
        "other destructive or noxious thing, with intent to aggrieve or "
        "annoy that person, is guilty of an indictable offence and liable to "
        "imprisonment for not more than two years, or of an offence "
        "punishable on summary conviction (s. 787(1), named gap). Gaps: "
        "poison and destructive or noxious thing, and the intent element "
        "(case law)." + DEBT,
        [
            "the person administers or causes to be administered to any "
            "other person, or causes any other person to take, poison or any "
            "other destructive or noxious thing",
            "the person did so with intent to aggrieve or annoy that person",
            "the person is not exempted by s. 245(2)",
        ],
        "(b) of an indictable offence and liable to imprisonment for a term "
        "of not more than two years or of an offence punishable on summary "
        "conviction, if they did so with intent to aggrieve or annoy that "
        "person.",
    ),
    R(
        "CC-245-2-a",
        "245(2)(a)",
        "245",
        "exemption",
        "a medical practitioner or nurse practitioner",
        "Section 245(1) does not apply to a medical practitioner or nurse "
        "practitioner who provides medical assistance in dying in accordance "
        "with s. 241.2. The s. 241.2 conditions (cc-maid-suicide-organs) are "
        "relied on by reference." + DEBT,
        [
            "the person is a medical practitioner or nurse practitioner",
            "the person provides medical assistance in dying in accordance "
            "with section 241.2",
        ],
        "(a) a medical practitioner or nurse practitioner who provides "
        "medical assistance in dying in accordance with section 241.2; and",
        overrides=[
            E(
                "exception",
                "245(1)(a)",
                "Subsection (1) does not apply to",
                "The exemption takes the conduct out of both tiers of the "
                "noxious-thing offence in s. 245(1).",
            ),
            E("exception", "245(1)(b)", "Subsection (1) does not apply to"),
        ],
        defLinks=MEANINGS_245,
    ),
    R(
        "CC-245-2-b",
        "245(2)(b)",
        "245",
        "exemption",
        "a person aiding a medical practitioner or nurse practitioner",
        "Section 245(1) does not apply to a person who does anything for the "
        "purpose of aiding a medical practitioner or nurse practitioner to "
        "provide medical assistance in dying in accordance with s. 241.2." +
        DEBT,
        [
            "the person does anything for the purpose of aiding a medical "
            "practitioner or nurse practitioner to provide medical assistance "
            "in dying",
            "the medical assistance in dying is provided in accordance with "
            "section 241.2",
        ],
        "(b) a person who does anything for the purpose of aiding a medical "
        "practitioner or nurse practitioner to provide medical assistance in "
        "dying in accordance with section 241.2.",
        overrides=[
            E("exception", "245(1)(a)", "Subsection (1) does not apply to"),
            E("exception", "245(1)(b)", "Subsection (1) does not apply to"),
        ],
        defLinks=MEANINGS_245,
    ),
    R(
        "CC-245-3",
        "245(3)",
        "245",
        "definition",
        "the Act",
        "In s. 245(2), medical assistance in dying, medical practitioner and "
        "nurse practitioner have the same meanings as in s. 241.1 "
        "(cc-maid-suicide-organs, relied on by reference).",
        [],
        # The XML marks the defined terms; the tool's text keeps the space
        # left by the tag before the comma, as other blocks' quotes do.
        "In subsection (2), medical assistance in dying , medical "
        "practitioner and nurse practitioner have the same meanings as in "
        "section 241.1.",
    ),
    # ---------------- s. 246: overcoming resistance ----------------
    R(
        "CC-246-a",
        "246(a)",
        "246",
        "prohibition",
        "every one",
        "Every one who, with intent to enable or assist himself or another "
        "person to commit an indictable offence, attempts by any means to "
        "choke, suffocate or strangle another person, or by any means "
        "calculated to choke, suffocate or strangle attempts to render "
        "another person insensible, unconscious or incapable of resistance, "
        "is guilty of an indictable offence and liable to imprisonment for "
        "life. Gap: the intent element (case law)." + DEBT,
        [
            "the person intends to enable or assist himself or another person "
            "to commit an indictable offence",
            "the person attempts, by any means, to choke, suffocate or "
            "strangle another person, or, by any means calculated to choke, "
            "suffocate or strangle, attempts to render another person "
            "insensible, unconscious or incapable of resistance",
        ],
        "Every one who, with intent to enable or assist himself or another "
        "person to commit an indictable offence, (a) attempts, by any means, "
        "to choke, suffocate or strangle another person, or by any means "
        "calculated to choke, suffocate or strangle, attempts to render "
        "another person insensible, unconscious or incapable of resistance, "
        "or",
    ),
    R(
        "CC-246-b",
        "246(b)",
        "246",
        "prohibition",
        "every one",
        "Every one who, with intent to enable or assist himself or another "
        "person to commit an indictable offence, administers or causes to be "
        "administered to any person, or attempts to administer to any "
        "person, or causes or attempts to cause any person to take, a "
        "stupefying or overpowering drug, matter or thing, is guilty of an "
        "indictable offence and liable to imprisonment for life. Gaps: "
        "stupefying or overpowering drug, matter or thing (no statutory "
        "definition) and the intent element (case law)." + DEBT,
        [
            "the person intends to enable or assist himself or another person "
            "to commit an indictable offence",
            "the person administers or causes to be administered to any "
            "person, or attempts to administer to any person, or causes or "
            "attempts to cause any person to take, a stupefying or "
            "overpowering drug, matter or thing",
        ],
        "(b) administers or causes to be administered to any person, or "
        "attempts to administer to any person, or causes or attempts to "
        "cause any person to take a stupefying or overpowering drug, matter "
        "or thing, is guilty of an indictable offence and liable to "
        "imprisonment for life.",
    ),
]


TRAP_OFFENCE = "the person commits an offence under s. 247(1)"
OFFENCE_PLACE = (
    "the offence is committed in a place kept or used for the purpose of "
    "committing another indictable offence"
)
DUTY_263 = (
    "the person fails to perform a duty imposed by s. 263(1) or (2)"
)
INCLUDED = (
    "the person is found guilty of an indictable offence under "
    "s. 263.1(1)"
)
GATE_263_1 = (
    "Subject to paragraphs (1)(a) and (b) and subsections (2) and (3)"
)
SENT_264 = "a court imposing sentence on a person convicted under s. 264"


def tier_263_1(letter, cap, low, high, quote):
    return R(
        f"CC-263.1-3-{letter}",
        f"263.1(3)({letter})",
        "263.1",
        "penalty",
        "a court sentencing a person found guilty of an indictable offence "
        "under s. 263.1(1)",
        f"The offender is liable to imprisonment for not more than {cap} if "
        f"the maximum term of imprisonment for the included offence is "
        f"{low}{high}. Gap: the included offence's maximum term comes from "
        "the provision that creates it, outside this block." + DEBT,
        [
            INCLUDED,
            f"the maximum term of imprisonment for the included offence is "
            f"{low}{high}",
        ],
        quote,
    )


D2 = [
    # ---------------- s. 247: traps ----------------
    R(
        "CC-247-1-a",
        "247(1)(a)",
        "247",
        "prohibition",
        "every person",
        "Every person who, with intent to cause death or bodily harm to a "
        "person, whether ascertained or not, sets or places a trap, device "
        "or other thing that is likely to cause death or bodily harm to a "
        "person is guilty of an indictable offence and liable to "
        "imprisonment for not more than five years, or of an offence "
        "punishable on summary conviction (s. 787(1), named gap). Gaps: "
        "trap or device (no statutory definition) and the intent element "
        "(case law). Bodily harm (s. 2) is relied on by reference." + DEBT,
        [
            "the person intends to cause death or bodily harm to a person, "
            "whether ascertained or not",
            "the person sets or places a trap, device or other thing that is "
            "likely to cause death or bodily harm to a person",
        ],
        "Every person is guilty of an indictable offence and liable to "
        "imprisonment for a term of not more than five years or is guilty of "
        "an offence punishable on summary conviction who with intent to "
        "cause death or bodily harm to a person, whether ascertained or not, "
        "(a) sets or places a trap, device or other thing that is likely to "
        "cause death or bodily harm to a person; or",
    ),
    R(
        "CC-247-1-b",
        "247(1)(b)",
        "247",
        "prohibition",
        "every person in occupation or possession of a place",
        "Every person who, with intent to cause death or bodily harm to a "
        "person, whether ascertained or not, being in occupation or "
        "possession of a place, knowingly permits a trap, device or other "
        "thing likely to cause death or bodily harm to a person to remain in "
        "that place is guilty of an indictable offence and liable to "
        "imprisonment for not more than five years, or of an offence "
        "punishable on summary conviction (s. 787(1), named gap). Gaps: "
        "place, and trap or device (no statutory definition; the s. 244.2(2) "
        "definition of place applies only to s. 244.2(1)(a)), and the intent "
        "and knowledge elements (case law). Bodily harm (s. 2) is relied on "
        "by reference." + DEBT,
        [
            "the person intends to cause death or bodily harm to a person, "
            "whether ascertained or not",
            "the person is in occupation or possession of a place",
            "the person knowingly permits a trap, device or other thing that "
            "is likely to cause death or bodily harm to a person to remain in "
            "that place",
        ],
        "(b) being in occupation or possession of a place, knowingly permits "
        "such a trap, device or other thing to remain in that place.",
    ),
    R(
        "CC-247-2",
        "247(2)",
        "247",
        "prohibition",
        "every person",
        "Every person who commits an offence under s. 247(1), and by doing "
        "so causes bodily harm to any other person, is guilty of an "
        "indictable offence and liable to imprisonment for not more than 10 "
        "years, or of an offence punishable on summary conviction. Bodily "
        "harm (s. 2) is relied on by reference." + DEBT,
        [
            TRAP_OFFENCE,
            "by doing so the person causes bodily harm to any other person",
        ],
        "Every person who commits an offence under subsection (1), and by "
        "doing so causes bodily harm to any other person, is guilty of (a) "
        "an indictable offence and liable to imprisonment for a term of not "
        "more than 10 years; or (b) an offence punishable on summary "
        "conviction.",
    ),
    R(
        "CC-247-3",
        "247(3)",
        "247",
        "prohibition",
        "every person",
        "Every person who commits an offence under s. 247(1) in a place kept "
        "or used for the purpose of committing another indictable offence "
        "is guilty of an indictable offence and liable to imprisonment for "
        "not more than 10 years, or of an offence punishable on summary "
        "conviction." + DEBT,
        [TRAP_OFFENCE, OFFENCE_PLACE],
        "Every person who commits an offence under subsection (1), in a "
        "place kept or used for the purpose of committing another indictable "
        "offence, is guilty of (a) an indictable offence and liable to "
        "imprisonment for a term of not more than 10 years; or (b) an "
        "offence punishable on summary conviction.",
    ),
    R(
        "CC-247-4",
        "247(4)",
        "247",
        "prohibition",
        "every one",
        "Every one who commits an offence under s. 247(1) in a place kept or "
        "used for the purpose of committing another indictable offence, and "
        "thereby causes bodily harm to a person, is guilty of an indictable "
        "offence and liable to imprisonment for not more than fourteen "
        "years. Bodily harm (s. 2) is relied on by reference. The French "
        "(\u00ab \u00e0 une autre personne \u00bb) says another person, as "
        "in s. 247(2) and (5); the rule follows the English." + DEBT,
        [
            TRAP_OFFENCE,
            OFFENCE_PLACE,
            "the person thereby causes bodily harm to a person",
        ],
        "Every one who commits an offence under subsection (1), in a place "
        "kept or used for the purpose of committing another indictable "
        "offence, and thereby causes bodily harm to a person is guilty of an "
        "indictable offence and liable to a term of imprisonment not "
        "exceeding fourteen years.",
    ),
    R(
        "CC-247-5",
        "247(5)",
        "247",
        "prohibition",
        "every one",
        "Every one who commits an offence under s. 247(1) and thereby causes "
        "the death of any other person is guilty of an indictable offence "
        "and liable to imprisonment for life." + DEBT,
        [
            TRAP_OFFENCE,
            "the person thereby causes the death of any other person",
        ],
        "Every one who commits an offence under subsection (1) and thereby "
        "causes the death of any other person is guilty of an indictable "
        "offence and liable to imprisonment for life.",
    ),
    # ---------------- s. 248: transportation facilities ----------------
    R(
        "CC-248",
        "248",
        "248",
        "prohibition",
        "every one",
        "Every one who, with intent to endanger the safety of any person, "
        "places anything on or does anything to any property used for or in "
        "connection with the transportation of persons or goods by land, "
        "water or air that is likely to cause death or bodily harm to "
        "persons is guilty of an indictable offence and liable to "
        "imprisonment for life. Bodily harm (s. 2) is relied on by "
        "reference. Gap: the intent element (case law)." + DEBT,
        [
            "the person intends to endanger the safety of any person",
            "the person places anything on or does anything to any property "
            "that is used for or in connection with the transportation of "
            "persons or goods by land, water or air",
            "what the person places or does is likely to cause death or "
            "bodily harm to persons",
        ],
        "Every one who, with intent to endanger the safety of any person, "
        "places anything on or does anything to any property that is used "
        "for or in connection with the transportation of persons or goods by "
        "land, water or air that is likely to cause death or bodily harm to "
        "persons is guilty of an indictable offence and liable to "
        "imprisonment for life.",
    ),
    # ---------------- s. 262: impeding attempt to save life ----------------
    R(
        "CC-262-a",
        "262(a)",
        "262",
        "prohibition",
        "every person",
        "Every person who prevents or impedes, or attempts to prevent or "
        "impede, any person who is attempting to save his own life is guilty "
        "of an indictable offence and liable to imprisonment for not more "
        "than 10 years, or of an offence punishable on summary conviction." +
        DEBT,
        [
            "the person prevents or impedes, or attempts to prevent or "
            "impede, another person",
            "that other person is attempting to save his own life",
        ],
        "Every person is guilty of an indictable offence and liable to "
        "imprisonment for a term of not more than 10 years or is guilty of "
        "an offence punishable on summary conviction who (a) prevents or "
        "impedes or attempts to prevent or impede any person who is "
        "attempting to save his own life, or",
    ),
    R(
        "CC-262-b",
        "262(b)",
        "262",
        "prohibition",
        "every person",
        "Every person who, without reasonable cause, prevents or impedes, or "
        "attempts to prevent or impede, any person who is attempting to save "
        "the life of another person is guilty of an indictable offence and "
        "liable to imprisonment for not more than 10 years, or of an offence "
        "punishable on summary conviction. Gap: reasonable cause (no "
        "statutory definition)." + DEBT,
        [
            "the person prevents or impedes, or attempts to prevent or "
            "impede, another person",
            "that other person is attempting to save the life of another "
            "person",
            "the person acts without reasonable cause",
        ],
        "(b) without reasonable cause prevents or impedes or attempts to "
        "prevent or impede any person who is attempting to save the life of "
        "another person.",
    ),
    # ---------------- s. 263: openings in ice and excavations ----------------
    R(
        "CC-263-1",
        "263(1)",
        "263",
        "duty",
        "every one who makes or causes to be made an opening in ice that is "
        "open to or frequented by the public",
        "Every one who makes or causes to be made an opening in ice that is "
        "open to or frequented by the public is under a legal duty to guard "
        "it in a manner that is adequate to prevent persons from falling in "
        "by accident and adequate to warn them that the opening exists." +
        DEBT,
        [
            "the person makes or causes to be made an opening in ice",
            "the ice is open to or frequented by the public",
        ],
        "Every one who makes or causes to be made an opening in ice that is "
        "open to or frequented by the public is under a legal duty to guard "
        "it in a manner that is adequate to prevent persons from falling in "
        "by accident and is adequate to warn them that the opening exists.",
    ),
    R(
        "CC-263-2",
        "263(2)",
        "263",
        "duty",
        "every one who leaves an excavation on land that he owns or of which "
        "he has charge or supervision",
        "Every one who leaves an excavation on land that he owns, or of "
        "which he has charge or supervision, is under a legal duty to guard "
        "it in a manner that is adequate to prevent persons from falling in "
        "by accident and adequate to warn them that the excavation exists. "
        "Gap: excavation (no statutory definition)." + DEBT,
        [
            "the person leaves an excavation on land",
            "the person owns the land or has charge or supervision of it",
        ],
        "Every one who leaves an excavation on land that he owns or of which "
        "he has charge or supervision is under a legal duty to guard it in a "
        "manner that is adequate to prevent persons from falling in by "
        "accident and is adequate to warn them that the excavation exists.",
    ),
    R(
        "CC-263-3-a",
        "263(3)(a)",
        "263",
        "prohibition",
        "every one under a duty imposed by s. 263(1) or (2)",
        "Every one who fails to perform a duty imposed by s. 263(1) or (2) "
        "is guilty of manslaughter if the death of any person results. "
        "Manslaughter and its punishment (ss. 234 and 236, "
        "cc-murder-manslaughter) are relied on by reference." + DEBT,
        [DUTY_263, "the death of any person results from the failure"],
        "Every one who fails to perform a duty imposed by subsection (1) or "
        "(2) is guilty of (a) manslaughter, if the death of any person "
        "results therefrom;",
    ),
    R(
        "CC-263-3-b",
        "263(3)(b)",
        "263",
        "prohibition",
        "every one under a duty imposed by s. 263(1) or (2)",
        "Every one who fails to perform a duty imposed by s. 263(1) or (2) "
        "is guilty of an offence under s. 269 (unlawfully causing bodily "
        "harm, cc-assaults-sexual, relied on by reference) if bodily harm to "
        "any person results. Bodily harm (s. 2) is relied on by "
        "reference." + DEBT,
        [DUTY_263, "bodily harm to any person results from the failure"],
        "(b) an offence under section 269, if bodily harm to any person "
        "results therefrom; or",
    ),
    R(
        "CC-263-3-c",
        "263(3)(c)",
        "263",
        "prohibition",
        "every one under a duty imposed by s. 263(1) or (2)",
        "Every one who fails to perform a duty imposed by s. 263(1) or (2) "
        "is guilty of an offence punishable on summary conviction (s. 787(1), "
        "named gap). Gap: the text does not say whether paragraph (c) "
        "applies only where neither death nor bodily harm results, or in "
        "any case as an alternative charge; the rule states the text and "
        "names that question." + DEBT,
        [DUTY_263],
        "(c) an offence punishable on summary conviction.",
    ),
    # ---------------- s. 263.1: violence against intimate partner ----------
    R(
        "CC-263.1-1",
        "263.1(1)",
        "263.1",
        "prohibition",
        "everyone",
        "Everyone who commits an offence (the included offence) in which "
        "violence is used, threatened or attempted against their intimate "
        "partner is guilty of an indictable offence and liable to the "
        "punishment in s. 263.1(3), or of an offence punishable on summary "
        "conviction. Intimate partner (s. 2) is relied on by reference. "
        "Gap: violence (no statutory definition)." + DEBT,
        [
            "the person commits an offence, the included offence",
            "violence is used, threatened or attempted in the included "
            "offence against the person's intimate partner",
        ],
        "Everyone who commits an offence — referred to in this section as "
        "the “included offence” — in which violence is used, threatened or "
        "attempted against their intimate partner is (a) guilty of an "
        "indictable offence and liable to the punishment provided for in "
        "subsection (3); or (b) guilty of an offence punishable on summary "
        "conviction.",
    ),
    R(
        "CC-263.1-2-a",
        "263.1(2)(a)",
        "263.1",
        "prohibition",
        "a prosecutor commencing proceedings under s. 263.1(1)",
        "No proceedings under s. 263.1(1) may be commenced by way of "
        "indictment if the included offence may be prosecuted only by way "
        "of summary conviction proceedings." + DEBT,
        [
            "proceedings are taken under s. 263.1(1)",
            "the included offence may be prosecuted only by way of summary "
            "conviction proceedings",
        ],
        "No proceedings under subsection (1) shall be (a) commenced by way "
        "of indictment if the included offence may be prosecuted only by "
        "way of summary conviction proceedings; or",
    ),
    R(
        "CC-263.1-2-b",
        "263.1(2)(b)",
        "263.1",
        "prohibition",
        "a prosecutor commencing proceedings under s. 263.1(1)",
        "No proceedings under s. 263.1(1) may be commenced by way of summary "
        "conviction proceedings if the included offence may be prosecuted "
        "only by way of indictment." + DEBT,
        [
            "proceedings are taken under s. 263.1(1)",
            "the included offence may be prosecuted only by way of "
            "indictment",
        ],
        "(b) commenced by way of summary conviction proceedings if the "
        "included offence may be prosecuted only by way of indictment.",
    ),
    tier_263_1(
        "a", "five years", "two years or more but less than five years", "",
        "(a) five years, if the maximum term of imprisonment for the "
        "included offence is two years or more but less than five years;",
    ),
    tier_263_1(
        "b", "10 years", "five years or more but less than 10 years", "",
        "(b) 10 years, if the maximum term of imprisonment for the included "
        "offence is five years or more but less than 10 years;",
    ),
    tier_263_1(
        "c", "14 years", "10 years or more but less than 14 years", "",
        "(c) 14 years, if the maximum term of imprisonment for the included "
        "offence is 10 years or more but less than 14 years; or",
    ),
    tier_263_1(
        "d", "life", "14 years or more and up to imprisonment for life", "",
        "(d) life, if the maximum term of imprisonment for the included "
        "offence is 14 years or more and up to imprisonment for life.",
    ),
    R(
        "CC-263.1-4",
        "263.1(4)",
        "263.1",
        "applicationGate",
        "the Act",
        "Subject to s. 263.1(1)(a) and (b), (2) and (3), any provision of "
        "the Criminal Code or any other Act of Parliament, including one in "
        "respect of procedure, orders or consequences, that would have been "
        "applicable in relation to the included offence applies in relation "
        "to an offence under s. 263.1(1). The provisions so applied are "
        "outside this block." + DEBT,
        [
            "the offence is an offence under s. 263.1(1)",
            "the provision would have been applicable in relation to the "
            "included offence",
        ],
        "Subject to paragraphs (1)(a) and (b) and subsections (2) and (3), "
        "any provision of this Act or any other Act of Parliament — "
        "including one in respect of procedure, orders or consequences — "
        "that would have been applicable in relation to the included offence "
        "applies in relation to an offence under subsection (1).",
        overrides=[
            E(
                "subjectTo",
                "263.1(1)",
                GATE_263_1,
                "The included offence's provisions apply only so far as they "
                "do not displace the s. 263.1 mode of trial in (1)(a) and "
                "(b) and (2) or the s. 263.1(3) punishment tiers. "
                "Paragraphs (1)(a) and (b) are carried by CC-263.1-1, which "
                "encodes s. 263.1(1) whole, so the edge targets 263.1(1).",
            ),
            E("subjectTo", "263.1(2)(a)", GATE_263_1),
            E("subjectTo", "263.1(2)(b)", GATE_263_1),
            E("subjectTo", "263.1(3)(a)", GATE_263_1),
            E("subjectTo", "263.1(3)(b)", GATE_263_1),
            E("subjectTo", "263.1(3)(c)", GATE_263_1),
            E("subjectTo", "263.1(3)(d)", GATE_263_1),
        ],
    ),
    # ---------------- s. 264(2), (4), (5): criminal harassment ----------
    # s. 264(1), (3) and (6) are pilot-cc's CC-264-1, CC-264-3 and
    # CC-264-6, relied on here and not duplicated.
    R(
        "CC-264-2",
        "264(2)",
        "264",
        "definition",
        "the Act",
        "The conduct mentioned in s. 264(1) (pilot-cc's CC-264-1) is doing "
        "any of the following, in person, by a means of telecommunication or "
        "by any other means: (a) repeatedly following from place to place "
        "the other person or anyone known to them; (a.1) monitoring the "
        "location, movements, actions or social interactions of the other "
        "person or of anyone known to them; (b) repeatedly communicating "
        "with, directly or indirectly, the other person or anyone known to "
        "them; (c) besetting or watching the dwelling-house or place where "
        "the other person, or anyone known to them, resides, works, carries "
        "on business or happens to be; or (d) engaging in threatening "
        "conduct directed at the other person or at anyone or any animal "
        "known to them. Dwelling-house (s. 2) and telecommunications "
        "(Interpretation Act s. 35(1), carried to other forms of the word by "
        "s. 33(3)) are relied on by reference. Gaps: repeatedly, monitoring, "
        "besetting and threatening conduct (no statutory definition)." + DEBT,
        [
            "the person does, in person, by a means of telecommunication or "
            "by any other means, one of the following: (a) repeatedly "
            "following the other person or anyone known to them from place "
            "to place; (a.1) monitoring the location, movements, actions or "
            "social interactions of the other person or of anyone known to "
            "them; (b) repeatedly communicating, directly or indirectly, "
            "with the other person or anyone known to them; (c) besetting or "
            "watching the dwelling-house, or place where the other person or "
            "anyone known to them resides, works, carries on business or "
            "happens to be; or (d) engaging in threatening conduct directed "
            "at the other person or at anyone or any animal known to them",
        ],
        "The conduct mentioned in subsection (1) consists of doing any of "
        "the following in person, by a means of telecommunication or by any "
        "other means: (a) repeatedly following from place to place the other "
        "person or anyone known to them; (a.1) monitoring the location, "
        "movements, actions or social interactions of the other person or of "
        "anyone known to them; (b) repeatedly communicating with, either "
        "directly or indirectly, the other person or anyone known to them; "
        "(c) besetting or watching the dwelling-house, or place where the "
        "other person, or anyone known to them, resides, works, carries on "
        "business or happens to be; or (d) engaging in threatening conduct "
        "directed at the other person or at anyone or any animal known to "
        "them.",
    ),
    R(
        "CC-264-4",
        "264(4)",
        "264",
        "duty",
        SENT_264,
        "Where a person is convicted under s. 264, the court imposing the "
        "sentence shall consider as an aggravating factor that, at the time "
        "of the offence, the person contravened (a) the terms or conditions "
        "of an order made under s. 161 or a recognizance entered into under "
        "s. 810, 810.03, 810.1 or 810.2, or (b) the terms or conditions of "
        "any other order or recognizance, or of an undertaking, made or "
        "entered into under the common law, the Criminal Code or any other "
        "Act of Parliament or of a provincial legislature, that is similar "
        "in effect to one in (a). The listed orders and recognizances are "
        "relied on by reference; gap: similar in effect (no statutory "
        "test)." + DEBT,
        [
            "the person is convicted of an offence under s. 264",
            "at the time the offence was committed, the person contravened "
            "the terms or conditions of an order made under s. 161 or a "
            "recognizance entered into under s. 810, 810.03, 810.1 or "
            "810.2, or of any other order, recognizance or undertaking made "
            "or entered into under the common law, the Criminal Code or any "
            "other Act of Parliament or of a provincial legislature that is "
            "similar in effect",
        ],
        "Where a person is convicted of an offence under this section, the "
        "court imposing the sentence on the person shall consider as an "
        "aggravating factor that, at the time the offence was committed, the "
        "person contravened (a) the terms or conditions of an order made "
        "under section 161 or a recognizance entered into under section 810, "
        "810.03, 810.1 or 810.2; or (b) the terms or conditions of any other "
        "order or recognizance, or of an undertaking, made or entered into "
        "under the common law, this Act or any other Act of Parliament or of "
        "a provincial legislature that is similar in effect to an order or "
        "recognizance referred to in paragraph (a).",
    ),
    R(
        "CC-264-5",
        "264(5)",
        "264",
        "duty",
        SENT_264,
        "Where the court is satisfied that an aggravating factor in "
        "s. 264(4) exists but decides not to give effect to it for "
        "sentencing purposes, the court shall give reasons for its "
        "decision." + DEBT,
        [
            "the court is satisfied of the existence of an aggravating factor "
            "referred to in s. 264(4)",
            "the court decides not to give effect to it for sentencing "
            "purposes",
        ],
        "Where the court is satisfied of the existence of an aggravating "
        "factor referred to in subsection (4), but decides not to give "
        "effect to it for sentencing purposes, the court shall give reasons "
        "for its decision.",
    ),
]


DATA = D1 + D2

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-244-3", "an earlier offence", "deeming"),
    ("CC-244.2-4", "an earlier offence", "deeming"),
    ("CC-245-2-a", "245(1)(a)", "exception"),
    ("CC-245-2-b", "245(1)(b)", "exception"),
    ("CC-263.1-4", "263.1(1)", "subjectTo"),
    ("CC-263.1-4", "263.1(3)(d)", "subjectTo"),
]


# Pre-drafting golden cases fixed from the provision text before the draft
# was run (13 Dec 2026). See notes golden.md and claim #947.
GOLDEN = [
    (
        "golden_244_minimums_five_and_seven_years",
        '(rule_CC_244_2_a.amounts.map (·.2) = [⟨5, 1⟩, ⟨7, 1⟩] && '
        'rule_CC_244_2_3_a.amounts.map (·.2) = [⟨5, 1⟩, ⟨7, 1⟩] && '
        'rule_CC_244_2_b.amounts.isEmpty && '
        'rule_CC_244_2_3_b.amounts.isEmpty && '
        'rule_CC_244_2_a.kind == .penalty && '
        'rule_CC_244_2_3_a.kind == .penalty) = true',
    ),
    (
        "golden_244_earlier_offences_are_deemed_not_encoded",
        '(edgeExists rules "CC-244-3" "an earlier offence" .deeming && '
        'edgeExists rules "CC-244.2-4" "an earlier offence" .deeming && '
        'rule_CC_244_3.overrides.all (fun o => !o.targetEncoded) && '
        'rule_CC_244_2_4.overrides.all (fun o => !o.targetEncoded) && '
        'rule_CC_244_2_a.defLinks == ["CC-244-3", "CC-244-4"] && '
        'rule_CC_244_2_3_a.defLinks == ["CC-244.2-4", "CC-244.2-5"]) = true',
    ),
    (
        "golden_245_maid_exemption_reaches_both_tiers_only",
        '(["CC-245-2-a", "CC-245-2-b"].all (fun i => '
        'edgeExists rules i "245(1)(a)" .exception && '
        'edgeExists rules i "245(1)(b)" .exception) && '
        'rule_CC_245_2_a.overrides.length == 2 && '
        'rule_CC_245_2_b.overrides.length == 2 && '
        'rule_CC_245_2_a.overrides.all (·.targetEncoded) && '
        'rule_CC_245_2_b.overrides.all (·.targetEncoded) && '
        'rule_CC_245_2_a.defLinks == ["CC-245-3"] && '
        'rule_CC_245_2_b.defLinks == ["CC-245-3"]) = true',
    ),
    (
        "golden_263_ice_and_excavation_duties",
        '(rule_CC_263_1.kind == .duty && rule_CC_263_2.kind == .duty && '
        '[rule_CC_263_3_a, rule_CC_263_3_b, rule_CC_263_3_c].all '
        '(·.kind == .prohibition)) = true',
    ),
    (
        "golden_263_1_four_tiers_and_the_gate",
        '((rules.filter (fun r => r.kind == .penalty && '
        'r.sectionLabel == "263.1")).length == 4 && '
        'rule_CC_263_1_4.kind == .applicationGate && '
        '["263.1(1)", "263.1(2)(a)", "263.1(2)(b)", "263.1(3)(a)", '
        '"263.1(3)(b)", "263.1(3)(c)", "263.1(3)(d)"].all (fun t => '
        'edgeExists rules "CC-263.1-4" t .subjectTo) && '
        'rule_CC_263_1_4.overrides.all (·.targetEncoded)) = true',
    ),
    (
        "golden_264_extends_pilot_without_duplicating",
        '(!(rules.any (fun r => r.provision == "264(1)" || '
        'r.provision == "264(3)" || r.provision == "264(6)")) && '
        '(rules.filter (fun r => r.sectionLabel == "264")).length == 3 && '
        'rule_CC_264_2.kind == .definition && '
        'rule_CC_264_4.kind == .duty && rule_CC_264_5.kind == .duty) = true',
    ),
]


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {2: "two", 5: "five", 7: "seven", 10: "ten", 14: "fourteen"}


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


CC_BHT_CONDS = {
    'CC-244-1': '(.and (.atom .dischargesFirearmAtPerson) (.or (.or (.atom .intendsToWoundMaimOrDisfigure) (.atom .intendsToEndangerLife)) (.atom .intendsToPreventArrestOrDetention)))',
    'CC-244-2-a': '(.and (.atom .commitsOffenceUnderS244_1) (.or (.atom .restrictedOrProhibitedFirearmUsed) (.atom .committedForCriminalOrganization)))',
    'CC-244-2-b': '(.and (.atom .commitsOffenceUnderS244_1) (.not (.or (.atom .restrictedOrProhibitedFirearmUsed) (.atom .committedForCriminalOrganization))))',
    'CC-244-3': '(.and (.or (.or (.or (.atom .earlierConvictionS244) (.atom .earlierConvictionS85_1Or2)) (.atom .earlierConvictionS244_2)) (.and (.atom .earlierConvictionListedParaC) (.atom .firearmUsedInEarlierParaCOffence))) (.yearsElapsedNonCustodyUnder 10))',
    'CC-244.1-AIRGUN': '(.and (.atom .dischargesAirOrCompressedGasGunAtPerson) (.or (.or (.atom .intendsToWoundMaimOrDisfigure) (.atom .intendsToEndangerLife)) (.atom .intendsToPreventArrestOrDetention)))',
    'CC-244.2-1-a': '(.and (.and (.atom .intentionallyDischargesFirearm) (.atom .dischargeIsIntoOrAtPlace)) (.or (.atom .knowsAnotherPersonPresentInPlace) (.atom .recklessWhetherAnotherPersonPresentInPlace)))',
    'CC-244.2-1-b': '(.and (.atom .intentionallyDischargesFirearm) (.atom .recklessAsToLifeOrSafetyOfAnotherPerson))',
    'CC-244.2-3-a': '(.and (.atom .commitsOffenceUnderS244_2_1) (.or (.atom .restrictedOrProhibitedFirearmUsed) (.atom .committedForCriminalOrganization)))',
    'CC-244.2-3-b': '(.and (.atom .commitsOffenceUnderS244_2_1) (.not (.or (.atom .restrictedOrProhibitedFirearmUsed) (.atom .committedForCriminalOrganization))))',
    'CC-244.2-4': '(.and (.or (.or (.or (.atom .earlierConvictionS244) (.atom .earlierConvictionS85_1Or2)) (.atom .earlierConvictionS244_2)) (.and (.atom .earlierConvictionListedParaC) (.atom .firearmUsedInEarlierParaCOffence))) (.yearsElapsedNonCustodyUnder 10))',
    'CC-245-1-a': '(.and (.and (.atom .administersOrCausesTakenPoisonOrNoxiousThing) (.atom .intendsToEndangerLifeOrCauseBodilyHarm)) (.not (.or (.and (.atom .isMedicalOrNursePractitioner) (.atom .providesMaidInAccordanceWithS241_2)) (.and (.atom .aidsPractitionerToProvideMaid) (.atom .maidProvidedInAccordanceWithS241_2)))))',
    'CC-245-1-b': '(.and (.and (.atom .administersOrCausesTakenPoisonOrNoxiousThing) (.atom .intendsToAggrieveOrAnnoy)) (.not (.or (.and (.atom .isMedicalOrNursePractitioner) (.atom .providesMaidInAccordanceWithS241_2)) (.and (.atom .aidsPractitionerToProvideMaid) (.atom .maidProvidedInAccordanceWithS241_2)))))',
    'CC-245-2-a': '(.and (.atom .isMedicalOrNursePractitioner) (.atom .providesMaidInAccordanceWithS241_2))',
    'CC-245-2-b': '(.and (.atom .aidsPractitionerToProvideMaid) (.atom .maidProvidedInAccordanceWithS241_2))',
    'CC-246-a': '(.and (.atom .intendsToEnableOrAssistIndictableOffence) (.or (.atom .attemptsToChokeSuffocateOrStrangle) (.atom .attemptsByChokingMeansToRenderInsensibleOrIncapable)))',
    'CC-246-b': '(.and (.atom .intendsToEnableOrAssistIndictableOffence) (.atom .administersOrAttemptsStupefyingOrOverpoweringDrug))',
    'CC-247-1-a': '(.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .setsOrPlacesLikelyHarmfulTrap))',
    'CC-247-1-b': '(.and (.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .occupiesOrPossessesPlace)) (.atom .knowinglyPermitsLikelyHarmfulTrapToRemain))',
    'CC-247-2': '(.and (.or (.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .setsOrPlacesLikelyHarmfulTrap)) (.and (.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .occupiesOrPossessesPlace)) (.atom .knowinglyPermitsLikelyHarmfulTrapToRemain))) (.atom .trapCausesBodilyHarm))',
    'CC-247-3': '(.and (.or (.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .setsOrPlacesLikelyHarmfulTrap)) (.and (.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .occupiesOrPossessesPlace)) (.atom .knowinglyPermitsLikelyHarmfulTrapToRemain))) (.atom .placeKeptForAnotherIndictableOffence))',
    'CC-247-4': '(.and (.and (.or (.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .setsOrPlacesLikelyHarmfulTrap)) (.and (.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .occupiesOrPossessesPlace)) (.atom .knowinglyPermitsLikelyHarmfulTrapToRemain))) (.atom .placeKeptForAnotherIndictableOffence)) (.atom .trapCausesBodilyHarm))',
    'CC-247-5': '(.and (.or (.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .setsOrPlacesLikelyHarmfulTrap)) (.and (.and (.atom .intendsToCauseDeathOrBodilyHarmByTrap) (.atom .occupiesOrPossessesPlace)) (.atom .knowinglyPermitsLikelyHarmfulTrapToRemain))) (.atom .trapCausesDeath))',
    'CC-248': '(.and (.and (.atom .intendsToEndangerSafetyOfAnyPerson) (.atom .placesOrDoesAnythingToTransportationProperty)) (.atom .transportationActLikelyToCauseDeathOrBodilyHarm))',
    'CC-262-a': '(.and (.atom .preventsImpedesOrAttemptsToPreventImpedeOther) (.atom .otherAttemptingToSaveOwnLife))',
    'CC-262-b': '(.and (.and (.atom .preventsImpedesOrAttemptsToPreventImpedeOther) (.atom .otherAttemptingToSaveAnotherPersonsLife)) (.not (.atom .hasReasonableCause)))',
    'CC-263-1': '(.and (.atom .makesOrCausesOpeningInIce) (.atom .iceOpenToOrFrequentedByPublic))',
    'CC-263-2': '(.and (.atom .leavesExcavationOnLand) (.atom .ownsOrHasChargeOrSupervisionOfLand))',
    'CC-263-3-a': '(.and (.atom .failsToPerformS263Duty) (.atom .deathResultsFromFailure))',
    'CC-263-3-b': '(.and (.atom .failsToPerformS263Duty) (.atom .bodilyHarmResultsFromFailure))',
    'CC-263-3-c': '(.atom .failsToPerformS263Duty)',
    'CC-263.1-1': '(.and (.atom .commitsIncludedOffence) (.atom .violenceUsedThreatenedOrAttemptedAgainstIntimatePartner))',
    'CC-263.1-2-a': '(.and (.atom .proceedingsTakenUnderS263_1_1) (.atom .includedOffenceSummaryOnly))',
    'CC-263.1-2-b': '(.and (.atom .proceedingsTakenUnderS263_1_1) (.atom .includedOffenceIndictableOnly))',
    'CC-263.1-3-a': '(.and (.and (.and (.atom .foundGuiltyIndictableUnderS263_1_1) (.not (.atom .includedMaxIsLife))) (.includedMaxYearsAtLeast 2)) (.includedMaxYearsUnder 5))',
    'CC-263.1-3-b': '(.and (.and (.and (.atom .foundGuiltyIndictableUnderS263_1_1) (.not (.atom .includedMaxIsLife))) (.includedMaxYearsAtLeast 5)) (.includedMaxYearsUnder 10))',
    'CC-263.1-3-c': '(.and (.and (.and (.atom .foundGuiltyIndictableUnderS263_1_1) (.not (.atom .includedMaxIsLife))) (.includedMaxYearsAtLeast 10)) (.includedMaxYearsUnder 14))',
    'CC-263.1-3-d': '(.and (.atom .foundGuiltyIndictableUnderS263_1_1) (.or (.includedMaxYearsAtLeast 14) (.atom .includedMaxIsLife)))',
    'CC-263.1-4': '(.and (.atom .offenceUnderS263_1_1) (.atom .provisionApplicableToIncludedOffence))',
    'CC-264-2': '(.or (.or (.or (.or (.atom .repeatedlyFollowsFromPlaceToPlace) (.atom .monitorsLocationMovementsActionsOrSocialInteractions)) (.atom .repeatedlyCommunicatesDirectlyOrIndirectly)) (.atom .besetsOrWatchesDwellingOrPlace)) (.atom .engagesInThreateningConductTowardPersonOrAnimal))',
    'CC-264-4': '(.and (.atom .convictedOfS264Offence) (.or (.or (.atom .contravenedS161Order) (.atom .contravenedS810Recognizance)) (.atom .contravenedSimilarOrderRecognizanceOrUndertaking)))',
    'CC-264-5': '(.and (.atom .courtSatisfiedOfS264_4AggravatingFactor) (.atom .courtDecidesNotToGiveEffectForSentencing))',
}

CC_BHT_WITNESSES = {
    'CC-244-1': [(['dischargesFirearmAtPerson', 'intendsToEndangerLife'], 0, 0, True), (['dischargesFirearmAtPerson', 'intendsToPreventArrestOrDetention'], 0, 0, True), (['dischargesFirearmAtPerson', 'intendsToWoundMaimOrDisfigure'], 0, 0, True), (['dischargesFirearmAtPerson'], 0, 0, False), (['intendsToEndangerLife'], 0, 0, False)],
    'CC-244-2-a': [(['commitsOffenceUnderS244_1', 'committedForCriminalOrganization'], 0, 0, True), (['commitsOffenceUnderS244_1', 'restrictedOrProhibitedFirearmUsed'], 0, 0, True), (['commitsOffenceUnderS244_1'], 0, 0, False), (['committedForCriminalOrganization'], 0, 0, False)],
    'CC-244-2-b': [(['commitsOffenceUnderS244_1'], 0, 0, True), ([], 0, 0, False), (['commitsOffenceUnderS244_1', 'committedForCriminalOrganization'], 0, 0, False), (['commitsOffenceUnderS244_1', 'restrictedOrProhibitedFirearmUsed'], 0, 0, False)],
    'CC-244-3': [(['earlierConvictionS244'], 9, 0, True), (['earlierConvictionS244_2'], 9, 0, True), (['earlierConvictionS85_1Or2'], 9, 0, True), (['earlierConvictionListedParaC', 'firearmUsedInEarlierParaCOffence'], 9, 0, True), (['earlierConvictionListedParaC'], 9, 0, False), (['firearmUsedInEarlierParaCOffence'], 9, 0, False), (['earlierConvictionS244'], 10, 0, False)],
    'CC-244.1-AIRGUN': [(['dischargesAirOrCompressedGasGunAtPerson', 'intendsToEndangerLife'], 0, 0, True), (['dischargesAirOrCompressedGasGunAtPerson', 'intendsToPreventArrestOrDetention'], 0, 0, True), (['dischargesAirOrCompressedGasGunAtPerson', 'intendsToWoundMaimOrDisfigure'], 0, 0, True), (['dischargesAirOrCompressedGasGunAtPerson'], 0, 0, False), (['intendsToEndangerLife'], 0, 0, False)],
    'CC-244.2-1-a': [(['dischargeIsIntoOrAtPlace', 'intentionallyDischargesFirearm', 'knowsAnotherPersonPresentInPlace'], 0, 0, True), (['dischargeIsIntoOrAtPlace', 'intentionallyDischargesFirearm', 'recklessWhetherAnotherPersonPresentInPlace'], 0, 0, True), (['dischargeIsIntoOrAtPlace', 'intentionallyDischargesFirearm'], 0, 0, False), (['dischargeIsIntoOrAtPlace', 'knowsAnotherPersonPresentInPlace'], 0, 0, False), (['intentionallyDischargesFirearm', 'knowsAnotherPersonPresentInPlace'], 0, 0, False)],
    'CC-244.2-1-b': [(['intentionallyDischargesFirearm', 'recklessAsToLifeOrSafetyOfAnotherPerson'], 0, 0, True), (['intentionallyDischargesFirearm'], 0, 0, False), (['recklessAsToLifeOrSafetyOfAnotherPerson'], 0, 0, False)],
    'CC-244.2-3-a': [(['commitsOffenceUnderS244_2_1', 'committedForCriminalOrganization'], 0, 0, True), (['commitsOffenceUnderS244_2_1', 'restrictedOrProhibitedFirearmUsed'], 0, 0, True), (['commitsOffenceUnderS244_2_1'], 0, 0, False), (['committedForCriminalOrganization'], 0, 0, False)],
    'CC-244.2-3-b': [(['commitsOffenceUnderS244_2_1'], 0, 0, True), ([], 0, 0, False), (['commitsOffenceUnderS244_2_1', 'committedForCriminalOrganization'], 0, 0, False), (['commitsOffenceUnderS244_2_1', 'restrictedOrProhibitedFirearmUsed'], 0, 0, False)],
    'CC-244.2-4': [(['earlierConvictionS244'], 9, 0, True), (['earlierConvictionS244_2'], 9, 0, True), (['earlierConvictionS85_1Or2'], 9, 0, True), (['earlierConvictionListedParaC', 'firearmUsedInEarlierParaCOffence'], 9, 0, True), (['earlierConvictionListedParaC'], 9, 0, False), (['firearmUsedInEarlierParaCOffence'], 9, 0, False), (['earlierConvictionS244'], 10, 0, False)],
    'CC-245-1-a': [(['administersOrCausesTakenPoisonOrNoxiousThing', 'aidsPractitionerToProvideMaid', 'intendsToEndangerLifeOrCauseBodilyHarm', 'isMedicalOrNursePractitioner'], 0, 0, True), (['administersOrCausesTakenPoisonOrNoxiousThing', 'intendsToEndangerLifeOrCauseBodilyHarm', 'maidProvidedInAccordanceWithS241_2', 'providesMaidInAccordanceWithS241_2'], 0, 0, True), (['administersOrCausesTakenPoisonOrNoxiousThing'], 0, 0, False), (['intendsToEndangerLifeOrCauseBodilyHarm'], 0, 0, False), (['administersOrCausesTakenPoisonOrNoxiousThing', 'aidsPractitionerToProvideMaid', 'intendsToEndangerLifeOrCauseBodilyHarm', 'maidProvidedInAccordanceWithS241_2'], 0, 0, False), (['administersOrCausesTakenPoisonOrNoxiousThing', 'intendsToEndangerLifeOrCauseBodilyHarm', 'isMedicalOrNursePractitioner', 'providesMaidInAccordanceWithS241_2'], 0, 0, False)],
    'CC-245-1-b': [(['administersOrCausesTakenPoisonOrNoxiousThing', 'aidsPractitionerToProvideMaid', 'intendsToAggrieveOrAnnoy', 'isMedicalOrNursePractitioner'], 0, 0, True), (['administersOrCausesTakenPoisonOrNoxiousThing', 'intendsToAggrieveOrAnnoy', 'maidProvidedInAccordanceWithS241_2', 'providesMaidInAccordanceWithS241_2'], 0, 0, True), (['administersOrCausesTakenPoisonOrNoxiousThing'], 0, 0, False), (['intendsToAggrieveOrAnnoy'], 0, 0, False), (['administersOrCausesTakenPoisonOrNoxiousThing', 'aidsPractitionerToProvideMaid', 'intendsToAggrieveOrAnnoy', 'maidProvidedInAccordanceWithS241_2'], 0, 0, False), (['administersOrCausesTakenPoisonOrNoxiousThing', 'intendsToAggrieveOrAnnoy', 'isMedicalOrNursePractitioner', 'providesMaidInAccordanceWithS241_2'], 0, 0, False)],
    'CC-245-2-a': [(['isMedicalOrNursePractitioner', 'providesMaidInAccordanceWithS241_2'], 0, 0, True), (['isMedicalOrNursePractitioner'], 0, 0, False), (['providesMaidInAccordanceWithS241_2'], 0, 0, False)],
    'CC-245-2-b': [(['aidsPractitionerToProvideMaid', 'maidProvidedInAccordanceWithS241_2'], 0, 0, True), (['aidsPractitionerToProvideMaid'], 0, 0, False), (['maidProvidedInAccordanceWithS241_2'], 0, 0, False)],
    'CC-246-a': [(['attemptsByChokingMeansToRenderInsensibleOrIncapable', 'intendsToEnableOrAssistIndictableOffence'], 0, 0, True), (['attemptsToChokeSuffocateOrStrangle', 'intendsToEnableOrAssistIndictableOffence'], 0, 0, True), (['attemptsByChokingMeansToRenderInsensibleOrIncapable'], 0, 0, False), (['intendsToEnableOrAssistIndictableOffence'], 0, 0, False)],
    'CC-246-b': [(['administersOrAttemptsStupefyingOrOverpoweringDrug', 'intendsToEnableOrAssistIndictableOffence'], 0, 0, True), (['administersOrAttemptsStupefyingOrOverpoweringDrug'], 0, 0, False), (['intendsToEnableOrAssistIndictableOffence'], 0, 0, False)],
    'CC-247-1-a': [(['intendsToCauseDeathOrBodilyHarmByTrap', 'setsOrPlacesLikelyHarmfulTrap'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap'], 0, 0, False), (['setsOrPlacesLikelyHarmfulTrap'], 0, 0, False)],
    'CC-247-1-b': [(['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'occupiesOrPossessesPlace'], 0, 0, False), (['knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace'], 0, 0, False)],
    'CC-247-2': [(['intendsToCauseDeathOrBodilyHarmByTrap', 'setsOrPlacesLikelyHarmfulTrap', 'trapCausesBodilyHarm'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace', 'trapCausesBodilyHarm'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap', 'setsOrPlacesLikelyHarmfulTrap'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain', 'trapCausesBodilyHarm'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'occupiesOrPossessesPlace', 'trapCausesBodilyHarm'], 0, 0, False), (['knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace', 'setsOrPlacesLikelyHarmfulTrap', 'trapCausesBodilyHarm'], 0, 0, False)],
    'CC-247-3': [(['intendsToCauseDeathOrBodilyHarmByTrap', 'placeKeptForAnotherIndictableOffence', 'setsOrPlacesLikelyHarmfulTrap'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace', 'placeKeptForAnotherIndictableOffence'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap', 'setsOrPlacesLikelyHarmfulTrap'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain', 'placeKeptForAnotherIndictableOffence'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'occupiesOrPossessesPlace', 'placeKeptForAnotherIndictableOffence'], 0, 0, False), (['knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace', 'placeKeptForAnotherIndictableOffence', 'setsOrPlacesLikelyHarmfulTrap'], 0, 0, False)],
    'CC-247-4': [(['intendsToCauseDeathOrBodilyHarmByTrap', 'placeKeptForAnotherIndictableOffence', 'setsOrPlacesLikelyHarmfulTrap', 'trapCausesBodilyHarm'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace', 'placeKeptForAnotherIndictableOffence', 'trapCausesBodilyHarm'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap', 'placeKeptForAnotherIndictableOffence', 'setsOrPlacesLikelyHarmfulTrap'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'setsOrPlacesLikelyHarmfulTrap', 'trapCausesBodilyHarm'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain', 'placeKeptForAnotherIndictableOffence', 'trapCausesBodilyHarm'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'occupiesOrPossessesPlace', 'placeKeptForAnotherIndictableOffence', 'trapCausesBodilyHarm'], 0, 0, False), (['knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace', 'placeKeptForAnotherIndictableOffence', 'setsOrPlacesLikelyHarmfulTrap', 'trapCausesBodilyHarm'], 0, 0, False)],
    'CC-247-5': [(['intendsToCauseDeathOrBodilyHarmByTrap', 'setsOrPlacesLikelyHarmfulTrap', 'trapCausesDeath'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace', 'trapCausesDeath'], 0, 0, True), (['intendsToCauseDeathOrBodilyHarmByTrap', 'setsOrPlacesLikelyHarmfulTrap'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'knowinglyPermitsLikelyHarmfulTrapToRemain', 'trapCausesDeath'], 0, 0, False), (['intendsToCauseDeathOrBodilyHarmByTrap', 'occupiesOrPossessesPlace', 'trapCausesDeath'], 0, 0, False), (['knowinglyPermitsLikelyHarmfulTrapToRemain', 'occupiesOrPossessesPlace', 'setsOrPlacesLikelyHarmfulTrap', 'trapCausesDeath'], 0, 0, False)],
    'CC-248': [(['intendsToEndangerSafetyOfAnyPerson', 'placesOrDoesAnythingToTransportationProperty', 'transportationActLikelyToCauseDeathOrBodilyHarm'], 0, 0, True), (['intendsToEndangerSafetyOfAnyPerson', 'placesOrDoesAnythingToTransportationProperty'], 0, 0, False), (['intendsToEndangerSafetyOfAnyPerson', 'transportationActLikelyToCauseDeathOrBodilyHarm'], 0, 0, False), (['placesOrDoesAnythingToTransportationProperty', 'transportationActLikelyToCauseDeathOrBodilyHarm'], 0, 0, False)],
    'CC-262-a': [(['otherAttemptingToSaveOwnLife', 'preventsImpedesOrAttemptsToPreventImpedeOther'], 0, 0, True), (['otherAttemptingToSaveOwnLife'], 0, 0, False), (['preventsImpedesOrAttemptsToPreventImpedeOther'], 0, 0, False)],
    'CC-262-b': [(['otherAttemptingToSaveAnotherPersonsLife', 'preventsImpedesOrAttemptsToPreventImpedeOther'], 0, 0, True), (['otherAttemptingToSaveAnotherPersonsLife'], 0, 0, False), (['preventsImpedesOrAttemptsToPreventImpedeOther'], 0, 0, False), (['hasReasonableCause', 'otherAttemptingToSaveAnotherPersonsLife', 'preventsImpedesOrAttemptsToPreventImpedeOther'], 0, 0, False)],
    'CC-263-1': [(['iceOpenToOrFrequentedByPublic', 'makesOrCausesOpeningInIce'], 0, 0, True), (['iceOpenToOrFrequentedByPublic'], 0, 0, False), (['makesOrCausesOpeningInIce'], 0, 0, False)],
    'CC-263-2': [(['leavesExcavationOnLand', 'ownsOrHasChargeOrSupervisionOfLand'], 0, 0, True), (['leavesExcavationOnLand'], 0, 0, False), (['ownsOrHasChargeOrSupervisionOfLand'], 0, 0, False)],
    'CC-263-3-a': [(['deathResultsFromFailure', 'failsToPerformS263Duty'], 0, 0, True), (['deathResultsFromFailure'], 0, 0, False), (['failsToPerformS263Duty'], 0, 0, False)],
    'CC-263-3-b': [(['bodilyHarmResultsFromFailure', 'failsToPerformS263Duty'], 0, 0, True), (['bodilyHarmResultsFromFailure'], 0, 0, False), (['failsToPerformS263Duty'], 0, 0, False)],
    'CC-263-3-c': [(['failsToPerformS263Duty'], 0, 0, True), ([], 0, 0, False)],
    'CC-263.1-1': [(['commitsIncludedOffence', 'violenceUsedThreatenedOrAttemptedAgainstIntimatePartner'], 0, 0, True), (['commitsIncludedOffence'], 0, 0, False), (['violenceUsedThreatenedOrAttemptedAgainstIntimatePartner'], 0, 0, False)],
    'CC-263.1-2-a': [(['includedOffenceSummaryOnly', 'proceedingsTakenUnderS263_1_1'], 0, 0, True), (['includedOffenceSummaryOnly'], 0, 0, False), (['proceedingsTakenUnderS263_1_1'], 0, 0, False)],
    'CC-263.1-2-b': [(['includedOffenceIndictableOnly', 'proceedingsTakenUnderS263_1_1'], 0, 0, True), (['includedOffenceIndictableOnly'], 0, 0, False), (['proceedingsTakenUnderS263_1_1'], 0, 0, False)],
    'CC-263.1-3-a': [(['foundGuiltyIndictableUnderS263_1_1'], 0, 2, True), (['foundGuiltyIndictableUnderS263_1_1'], 0, 4, True), ([], 0, 2, False), (['foundGuiltyIndictableUnderS263_1_1'], 0, 1, False), (['foundGuiltyIndictableUnderS263_1_1'], 0, 5, False), (['foundGuiltyIndictableUnderS263_1_1', 'includedMaxIsLife'], 0, 2, False)],
    'CC-263.1-3-b': [(['foundGuiltyIndictableUnderS263_1_1'], 0, 5, True), (['foundGuiltyIndictableUnderS263_1_1'], 0, 9, True), ([], 0, 5, False), (['foundGuiltyIndictableUnderS263_1_1'], 0, 4, False), (['foundGuiltyIndictableUnderS263_1_1'], 0, 10, False), (['foundGuiltyIndictableUnderS263_1_1', 'includedMaxIsLife'], 0, 5, False)],
    'CC-263.1-3-c': [(['foundGuiltyIndictableUnderS263_1_1'], 0, 10, True), (['foundGuiltyIndictableUnderS263_1_1'], 0, 13, True), ([], 0, 10, False), (['foundGuiltyIndictableUnderS263_1_1'], 0, 9, False), (['foundGuiltyIndictableUnderS263_1_1'], 0, 14, False), (['foundGuiltyIndictableUnderS263_1_1', 'includedMaxIsLife'], 0, 10, False)],
    'CC-263.1-3-d': [(['foundGuiltyIndictableUnderS263_1_1'], 0, 14, True), (['foundGuiltyIndictableUnderS263_1_1', 'includedMaxIsLife'], 0, 13, True), ([], 0, 14, False), (['foundGuiltyIndictableUnderS263_1_1'], 0, 13, False)],
    'CC-263.1-4': [(['offenceUnderS263_1_1', 'provisionApplicableToIncludedOffence'], 0, 0, True), (['offenceUnderS263_1_1'], 0, 0, False), (['provisionApplicableToIncludedOffence'], 0, 0, False)],
    'CC-264-2': [(['besetsOrWatchesDwellingOrPlace'], 0, 0, True), (['engagesInThreateningConductTowardPersonOrAnimal'], 0, 0, True), (['monitorsLocationMovementsActionsOrSocialInteractions'], 0, 0, True), (['repeatedlyCommunicatesDirectlyOrIndirectly'], 0, 0, True), (['repeatedlyFollowsFromPlaceToPlace'], 0, 0, True), ([], 0, 0, False)],
    'CC-264-4': [(['contravenedS161Order', 'convictedOfS264Offence'], 0, 0, True), (['contravenedS810Recognizance', 'convictedOfS264Offence'], 0, 0, True), (['contravenedSimilarOrderRecognizanceOrUndertaking', 'convictedOfS264Offence'], 0, 0, True), (['contravenedS161Order'], 0, 0, False), (['convictedOfS264Offence'], 0, 0, False)],
    'CC-264-5': [(['courtDecidesNotToGiveEffectForSentencing', 'courtSatisfiedOfS264_4AggravatingFactor'], 0, 0, True), (['courtDecidesNotToGiveEffectForSentencing'], 0, 0, False), (['courtSatisfiedOfS264_4AggravatingFactor'], 0, 0, False)],
}

def render_case(facts, lapse, maxy):
    if not facts:
        fact_fn = "fun _ => false"
    else:
        arms = " | ".join(f".{f} => true" for f in facts)
        fact_fn = f"fun | {arms} | _ => false"
    parts = [f"facts := {fact_fn}"]
    if lapse != 0:
        parts.append(f"yearsElapsedNonCustody := {lapse}")
    if maxy != 0:
        parts.append(f"includedMaxImprisonmentYears := {maxy}")
    return "{ " + ", ".join(parts) + " }"

def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-bodily-harm-threats.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-bodily-harm-threats "
        "(ss. 244 to 264)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.BodilyHarmThreats")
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
        lines.append(f"    defLinks := [{links}],")
        cond_expr = CC_BHT_CONDS.get(r["id"])
        if cond_expr is not None:
            lines.append(f"    ccBhtCond := some {cond_expr} }}")
        else:
            lines.append("    ccBhtCond := none }")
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
    lines.append("-- Stage 4 Lift: witness theorems (100% single-node AST mutation kill)")
    for r in rules:
        rid = r["id"]
        rname = "rule_" + rid.replace("-", "_").replace(".", "_")
        ws = CC_BHT_WITNESSES.get(rid, [])
        pos_i = 0
        neg_i = 0
        for facts, lapse, maxy, expected in ws:
            if expected:
                pos_i += 1
                tname = f"lift_{rid.replace('-', '_').replace('.', '_')}_pos_{pos_i}"
                val = "true"
            else:
                neg_i += 1
                tname = f"lift_{rid.replace('-', '_').replace('.', '_')}_neg_{neg_i}"
                val = "false"
            case_expr = render_case(facts, lapse, maxy)
            lines.append(
                f"theorem {tname} : evalRuleCcBhtCond {rname} {case_expr} = {val} := by decide"
            )
    lines.append("")
    lines.append("-- Stage 4 Lift: structural and boundary theorems")
    lines.extend([
        "theorem all_conditional_rules_lifted :",
        "    rules.all (fun r => r.conditions.isEmpty != r.ccBhtCond.isSome) = true := by decide",
        "",
        "theorem s244_2_exact_partition :",
        "    ∀ c : CcBhtCase,",
        "      ¬(evalRuleCcBhtCond rule_CC_244_2_a c = true ∧ evalRuleCcBhtCond rule_CC_244_2_b c = true) ∧",
        "      (c.facts .commitsOffenceUnderS244_1 = true →",
        "        evalRuleCcBhtCond rule_CC_244_2_a c = true ∨ evalRuleCcBhtCond rule_CC_244_2_b c = true) := by",
        "  intro c",
        "  dsimp only [evalRuleCcBhtCond, rule_CC_244_2_a, rule_CC_244_2_b, evalCcBhtCond]",
        "  cases c.facts .commitsOffenceUnderS244_1 <;>",
        "    cases c.facts .restrictedOrProhibitedFirearmUsed <;>",
        "    cases c.facts .committedForCriminalOrganization <;> decide",
        "",
        "theorem s244_2_3_exact_partition :",
        "    ∀ c : CcBhtCase,",
        "      ¬(evalRuleCcBhtCond rule_CC_244_2_3_a c = true ∧ evalRuleCcBhtCond rule_CC_244_2_3_b c = true) ∧",
        "      (c.facts .commitsOffenceUnderS244_2_1 = true →",
        "        evalRuleCcBhtCond rule_CC_244_2_3_a c = true ∨ evalRuleCcBhtCond rule_CC_244_2_3_b c = true) := by",
        "  intro c",
        "  dsimp only [evalRuleCcBhtCond, rule_CC_244_2_3_a, rule_CC_244_2_3_b, evalCcBhtCond]",
        "  cases c.facts .commitsOffenceUnderS244_2_1 <;>",
        "    cases c.facts .restrictedOrProhibitedFirearmUsed <;>",
        "    cases c.facts .committedForCriminalOrganization <;> decide",
        "",
        "theorem s244_3_iff_s244_2_4 :",
        "    ∀ c : CcBhtCase, evalRuleCcBhtCond rule_CC_244_3 c = evalRuleCcBhtCond rule_CC_244_2_4 c := by",
        "  intro c",
        "  rfl",
        "",
        "theorem s244_3_and_s244_2_4_ten_year_lapse_boundaries :",
        "    let mk244 (y : Nat) : CcBhtCase := { facts := fun | .earlierConvictionS244 => true | _ => false, yearsElapsedNonCustody := y }",
        "    let mk2442 (y : Nat) : CcBhtCase := { facts := fun | .earlierConvictionS244_2 => true | _ => false, yearsElapsedNonCustody := y }",
        "    evalRuleCcBhtCond rule_CC_244_3 (mk244 9) = true ∧",
        "    evalRuleCcBhtCond rule_CC_244_3 (mk244 10) = false ∧",
        "    evalRuleCcBhtCond rule_CC_244_2_4 (mk2442 9) = true ∧",
        "    evalRuleCcBhtCond rule_CC_244_2_4 (mk2442 10) = false := by decide",
        "",
        "theorem s245_1_and_s245_2_maid_disjoint :",
        "    ∀ c : CcBhtCase,",
        "      ¬((evalRuleCcBhtCond rule_CC_245_1_a c = true ∨ evalRuleCcBhtCond rule_CC_245_1_b c = true) ∧",
        "        (evalRuleCcBhtCond rule_CC_245_2_a c = true ∨ evalRuleCcBhtCond rule_CC_245_2_b c = true)) := by",
        "  intro c",
        "  dsimp only [evalRuleCcBhtCond, rule_CC_245_1_a, rule_CC_245_1_b, rule_CC_245_2_a, rule_CC_245_2_b, evalCcBhtCond]",
        "  cases c.facts .isMedicalOrNursePractitioner <;>",
        "    cases c.facts .providesMaidInAccordanceWithS241_2 <;>",
        "    cases c.facts .aidsPractitionerToProvideMaid <;>",
        "    cases c.facts .maidProvidedInAccordanceWithS241_2 <;> simp",
        "",
        "theorem s247_trap_lattice :",
        "    ∀ c : CcBhtCase,",
        "      (evalRuleCcBhtCond rule_CC_247_4 c = true →",
        "        evalRuleCcBhtCond rule_CC_247_2 c = true ∧ evalRuleCcBhtCond rule_CC_247_3 c = true) ∧",
        "      ((evalRuleCcBhtCond rule_CC_247_2 c = true ∨",
        "        evalRuleCcBhtCond rule_CC_247_3 c = true ∨",
        "        evalRuleCcBhtCond rule_CC_247_5 c = true) →",
        "        evalRuleCcBhtCond rule_CC_247_1_a c = true ∨ evalRuleCcBhtCond rule_CC_247_1_b c = true) := by",
        "  intro c",
        "  dsimp only [evalRuleCcBhtCond, rule_CC_247_1_a, rule_CC_247_1_b, rule_CC_247_2, rule_CC_247_3, rule_CC_247_4, rule_CC_247_5, evalCcBhtCond]",
        "  cases c.facts .intendsToCauseDeathOrBodilyHarmByTrap <;>",
        "    cases c.facts .setsOrPlacesLikelyHarmfulTrap <;>",
        "    cases c.facts .occupiesOrPossessesPlace <;>",
        "    cases c.facts .knowinglyPermitsLikelyHarmfulTrapToRemain <;>",
        "    cases c.facts .trapCausesBodilyHarm <;>",
        "    cases c.facts .placeKeptForAnotherIndictableOffence <;>",
        "    cases c.facts .trapCausesDeath <;> decide",
        "",
        "theorem s262_a_ignores_reasonable_cause :",
        "    let c : CcBhtCase := { facts := fun",
        "      | .preventsImpedesOrAttemptsToPreventImpedeOther => true",
        "      | .otherAttemptingToSaveOwnLife => true",
        "      | .otherAttemptingToSaveAnotherPersonsLife => true",
        "      | .hasReasonableCause => true",
        "      | _ => false }",
        "    evalRuleCcBhtCond rule_CC_262_a c = true ∧",
        "    evalRuleCcBhtCond rule_CC_262_b c = false := by decide",
        "",
        "theorem s263_3_aggravated_imply_base :",
        "    ∀ c : CcBhtCase,",
        "      (evalRuleCcBhtCond rule_CC_263_3_a c = true ∨ evalRuleCcBhtCond rule_CC_263_3_b c = true) →",
        "        evalRuleCcBhtCond rule_CC_263_3_c c = true := by",
        "  intro c",
        "  dsimp only [evalRuleCcBhtCond, rule_CC_263_3_a, rule_CC_263_3_b, rule_CC_263_3_c, evalCcBhtCond]",
        "  cases c.facts .failsToPerformS263Duty <;> simp",
        "",
        "theorem s263_1_3_boundaries :",
        "    let mk (y : Nat) (life : Bool) : CcBhtCase := {",
        "      facts := fun | .foundGuiltyIndictableUnderS263_1_1 => true | .includedMaxIsLife => life | _ => false,",
        "      includedMaxImprisonmentYears := y }",
        "    evalRuleCcBhtCond rule_CC_263_1_3_a (mk 1 false) = false ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_a (mk 2 false) = true ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_a (mk 4 false) = true ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_a (mk 5 false) = false ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_b (mk 5 false) = true ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_b (mk 9 false) = true ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_b (mk 10 false) = false ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_c (mk 10 false) = true ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_c (mk 13 false) = true ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_c (mk 14 false) = false ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_d (mk 14 false) = true ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_d (mk 0 true) = true ∧",
        "    evalRuleCcBhtCond rule_CC_263_1_3_a (mk 2 true) = false := by decide",
        "",
        "theorem s263_1_3_pairwise_disjoint :",
        "    ∀ c : CcBhtCase,",
        "      ¬(evalRuleCcBhtCond rule_CC_263_1_3_a c = true ∧ evalRuleCcBhtCond rule_CC_263_1_3_b c = true) ∧",
        "      ¬(evalRuleCcBhtCond rule_CC_263_1_3_a c = true ∧ evalRuleCcBhtCond rule_CC_263_1_3_c c = true) ∧",
        "      ¬(evalRuleCcBhtCond rule_CC_263_1_3_a c = true ∧ evalRuleCcBhtCond rule_CC_263_1_3_d c = true) ∧",
        "      ¬(evalRuleCcBhtCond rule_CC_263_1_3_b c = true ∧ evalRuleCcBhtCond rule_CC_263_1_3_c c = true) ∧",
        "      ¬(evalRuleCcBhtCond rule_CC_263_1_3_b c = true ∧ evalRuleCcBhtCond rule_CC_263_1_3_d c = true) ∧",
        "      ¬(evalRuleCcBhtCond rule_CC_263_1_3_c c = true ∧ evalRuleCcBhtCond rule_CC_263_1_3_d c = true) := by",
        "  intro c",
        "  dsimp only [evalRuleCcBhtCond, rule_CC_263_1_3_a, rule_CC_263_1_3_b, rule_CC_263_1_3_c, rule_CC_263_1_3_d, evalCcBhtCond]",
        "  cases c.facts .foundGuiltyIndictableUnderS263_1_1 <;> cases c.facts .includedMaxIsLife <;> simp <;> omega",
        "",
        "theorem s263_1_3_exhaustive :",
        "    ∀ c : CcBhtCase,",
        "      c.facts .foundGuiltyIndictableUnderS263_1_1 = true →",
        "      (c.includedMaxImprisonmentYears ≥ 2 ∨ c.facts .includedMaxIsLife = true) →",
        "      evalRuleCcBhtCond rule_CC_263_1_3_a c = true ∨",
        "      evalRuleCcBhtCond rule_CC_263_1_3_b c = true ∨",
        "      evalRuleCcBhtCond rule_CC_263_1_3_c c = true ∨",
        "      evalRuleCcBhtCond rule_CC_263_1_3_d c = true := by",
        "  intro c hguilty hbound",
        "  dsimp only [evalRuleCcBhtCond, rule_CC_263_1_3_a, rule_CC_263_1_3_b, rule_CC_263_1_3_c, rule_CC_263_1_3_d, evalCcBhtCond]",
        "  rw [hguilty]",
        "  cases hlife : c.facts .includedMaxIsLife",
        "  · simp only [Bool.not_false, Bool.true_and, Bool.or_false, decide_eq_true_eq, Bool.and_eq_true]",
        "    rcases hbound with hy | hcontra",
        "    · omega",
        "    · rw [hlife] at hcontra; cases hcontra",
        "  · simp",
        "",
    ])
    lines.append("end CaLaw.Rules.BodilyHarmThreats")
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
        f"{CHAPTER} cc-bodily-harm-threats: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered BodilyHarmThreats.lean"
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
