#!/usr/bin/env python3
# Drafter: Anthropic Claude, Muse Spark
# Reader: Anthropic Claude, Muse Spark (separate pass, second
# reading of the lifted fields only; same family as the drafter,
# so the reading stands as a second reading and earns no
# cross-family credit)
"""Rules block cc-parties-defences: Criminal Code (C-46), parties to
offences, counselling, accessories, attempts, organization liability,
self-induced extreme intoxication, defence of person factors, defence
of property, correction of child, surgical operations, and the
overt-act rule for treason: ss. 21 to 24, 33.1 to 35, 43, 45 and
46(4), split from cc-foundations per Steward's decision on claim
issue #888 (the same split Steward approved on claim issue #164,
which stays on the record).

Statement hash: stmt-619e39ee (the cc-foundations brief hash, from
claim issue #888; this sub-block has no brief page of its own yet).
Claim issue: #888.

Pilot reliance (brief: use pilot-cc's rules and definitions instead
of writing them again): pilot-cc already encodes ss. 21(1), 21(2),
22(1), 22(3), 34(1), 34(3) and 46(1) to (3) of this sub-block's
scope (CC-21-1, CC-21-2, CC-22-1, CC-22-3, CC-34-1, CC-34-3, CC-46-1,
CC-46-2, CC-46-3). None is duplicated here. This slice encodes every
remaining provision in the scope: ss. 22(2), 22.1, 22.2, 23(1),
23.1, 24(1), 24(2), 33.1(1) to (4), 34(2), 35(1) to (3), 43, 45 and
46(4). Section 23(2) is repealed and carries no rule.

No provision in this sub-block computes a numeric amount; no rule
carries a typed formula and no fact patterns are owed. Lift (claim
issue #1042): all 32 prose conditions across the 12 conditional
rules now also carry typed CcPdCond predicates over CcPdCase
(zero string atoms; this block has no numeric thresholds, so every
condition is a boolean combination of CcPdFact atoms). Evaluative
standards the text states in words (marked departure from a
standard of care, reasonableness) are carried as fact atoms; their
case-law content stays in the rules' statements, as before, and
is named as remaining debt in the lift pull request.

Marked gaps (definition closure = 12 terms: 5 encoded in-block,
1 relied on from pilot-cc, 6 named gaps):
  - Encoded in-block (5): organization (s. 2), representative
    (s. 2), senior officer (s. 2), weapon (s. 2), extreme
    intoxication (s. 33.1(4)).
  - Relied on from pilot-cc (1): counsel (s. 22(3), CC-22-3),
    used by s. 22(2).
  - Named gaps (6): offence, every one, and act or omission (no
    s. 2 definition; ordinary meaning), property (no s. 2
    definition; the term s. 35 turns on), peace officer (s. 2;
    consumed by pilot-cc's ss. 25 and 34(3), slated for
    cc-authority-peace-officers), bodily harm (s. 2; consumed by
    pilot-cc's s. 46(1)(a)), Canadian Forces (s. 2; consumed by
    pilot-cc's s. 46(1)(c)), and case-law content the text does
    not state (the weighing of the s. 34(2) factors, the reach of
    correction that is reasonable under s. 43).

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links, and renders
CaLaw/Rules/PartiesDefences.lean and
results/cc-parties-defences-rules.json.

Run: python3 tools/rules_cc-parties-defences.py
Then: lake env lean CaLaw/Rules/PartiesDefences.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "PartiesDefences.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-parties-defences-rules.json")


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


DATA = [
    # ---------------- s. 2 definitions consumed by this slice -------
    R(
        "CC-2-ORG",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “organization” means (a) a public body, "
        "body corporate, society, company, firm, partnership, trade "
        "union or municipality, or (b) an association of persons that "
        "is created for a common purpose, has an operational structure, "
        "and holds itself out to the public as an association of persons.",
        [],
        "organization means (a) a public body, body corporate, society, "
        "company, firm, partnership, trade union or municipality, or "
        "(b) an association of persons that (i) is created for a common "
        "purpose, (ii) has an operational structure, and (iii) holds "
        "itself out to the public as an association of persons",
    ),
    R(
        "CC-2-REP",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “representative”, in respect of an "
        "organization, means a director, partner, employee, member, "
        "agent or contractor of the organization.",
        [],
        "representative , in respect of an organization, means a "
        "director, partner, employee, member, agent or contractor of "
        "the organization",
        defLinks=["CC-2-ORG"],
    ),
    R(
        "CC-2-SO",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “senior officer” means a representative "
        "who plays an important role in the establishment of an "
        "organization's policies or is responsible for managing an "
        "important aspect of the organization's activities and, in the "
        "case of a body corporate, includes a director, its chief "
        "executive officer and its chief financial officer.",
        [],
        "senior officer means a representative who plays an important "
        "role in the establishment of an organization’s policies or is "
        "responsible for managing an important aspect of the "
        "organization’s activities and, in the case of a body "
        "corporate, includes a director, its chief executive officer "
        "and its chief financial officer",
        defLinks=["CC-2-ORG", "CC-2-REP"],
    ),
    R(
        "CC-2-WPN",
        "2",
        "2",
        "definition",
        "the Act",
        "In the Criminal Code, “weapon” means any thing used, designed "
        "to be used or intended for use in causing death or injury to "
        "any person, or for the purpose of threatening or intimidating "
        "any person, and, without restricting the generality of the "
        "foregoing, includes a firearm; for the purposes of sections "
        "88, 267 and 272 it also includes any thing used, designed to "
        "be used or intended for use in binding or tying up a person "
        "against their will. External gap: 'firearm' (s. 2) is not "
        "encoded in this slice.",
        [],
        "weapon means any thing used, designed to be used or intended "
        "for use (a) in causing death or injury to any person, or "
        "(b) for the purpose of threatening or intimidating any person "
        "and, without restricting the generality of the foregoing, "
        "includes a firearm and, for the purposes of sections 88, 267 "
        "and 272, any thing used, designed to be used or intended for "
        "use in binding or tying up a person against their will",
    ),
    # ---------------- s. 22(2): Counselling, further offences --------
    R(
        "CC-22-2",
        "22(2)",
        "22",
        "definition",
        "the Act",
        "Every one who counsels another person to be a party to an "
        "offence is a party to every offence that the other person "
        "commits in consequence of the counselling, if the counsellor "
        "knew or ought to have known that the offence was likely to be "
        "committed in consequence of the counselling. The s. 22(1) "
        "counselling rule itself is encoded in pilot-cc (CC-22-1), "
        "and 'counsel' is defined by s. 22(3), encoded in pilot-cc "
        "(CC-22-3); this rule extends party liability to the further "
        "offences the counselling produces. Party attribution is "
        "carried as a definition, following the pilot's convention "
        "for ss. 21 and 22 (CC-21-1, CC-21-2, CC-22-1); no separate "
        "attribution kind exists. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the person counsels another person to be a party to an "
            "offence",
            "the other person commits the offence in consequence of "
            "the counselling",
            "the person who counselled knew or ought to have known "
            "the offence was likely to be committed in consequence of "
            "the counselling",
        ],
        "Every one who counsels another person to be a party to an "
        "offence is a party to every offence that the other commits in "
        "consequence of the counselling that the person who counselled "
        "knew or ought to have known was likely to be committed in "
        "consequence of the counselling.",
    ),
    # ---------------- ss. 22.1 and 22.2: Organizations ---------------
    R(
        "CC-22.1-NEGL",
        "22.1",
        "22.1",
        "definition",
        "the Act",
        "In respect of an offence that requires the prosecution to "
        "prove negligence, an organization is a party to the offence "
        "if a representative (or two or more representatives whose "
        "combined conduct would make one representative a party) is a "
        "party to the offence acting within the scope of their "
        "authority, and the senior officer responsible for the "
        "relevant aspect of the organization's activities departs, or "
        "the senior officers collectively depart, markedly from the "
        "standard of care that could reasonably be expected to prevent "
        "a representative of the organization from being a party to "
        "the offence. Party attribution is carried as a definition, "
        "following the pilot's convention for ss. 21 and 22; no "
        "separate attribution kind exists. Bilingual escalation: the "
        "French text restructures the attribution test (a "
        "representative's conduct, taken individually or collectively, "
        "that “vaut participation à sa perpétration”, and a standard "
        "of care “pour empêcher la participation à l'infraction”, "
        "without the English text's 'a representative of the "
        "organization'); the English text is encoded and the "
        "divergence is marked pending adjudication. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the offence is one that requires the prosecution to prove "
            "negligence",
            "acting within the scope of their authority, one of the "
            "organization's representatives is a party to the offence, "
            "or two or more of its representatives engage in conduct, "
            "whether by act or omission, such that, if it had been the "
            "conduct of only one representative, that representative "
            "would have been a party to the offence",
            "the senior officer who is responsible for the aspect of "
            "the organization's activities that is relevant to the "
            "offence departs, or the senior officers collectively "
            "depart, markedly from the standard of care that, in the "
            "circumstances, could reasonably be expected to prevent a "
            "representative of the organization from being a party to "
            "the offence",
        ],
        "In respect of an offence that requires the prosecution to "
        "prove negligence, an organization is a party to the offence "
        "if (a) acting within the scope of their authority (i) one of "
        "its representatives is a party to the offence, or (ii) two "
        "or more of its representatives engage in conduct, whether by "
        "act or omission, such that, if it had been the conduct of "
        "only one representative, that representative would have been "
        "a party to the offence; and (b) the senior officer who is "
        "responsible for the aspect of the organization’s activities "
        "that is relevant to the offence departs — or the senior "
        "officers, collectively, depart — markedly from the standard "
        "of care that, in the circumstances, could reasonably be "
        "expected to prevent a representative of the organization "
        "from being a party to the offence.",
        defLinks=["CC-2-ORG", "CC-2-REP", "CC-2-SO"],
    ),
    R(
        "CC-22.2-FAULT",
        "22.2",
        "22.2",
        "definition",
        "the Act",
        "In respect of an offence that requires the prosecution to "
        "prove fault other than negligence, an organization is a party "
        "to the offence if, with the intent at least in part to "
        "benefit the organization, one of its senior officers, acting "
        "within the scope of their authority, is a party to the "
        "offence; or, having the mental state required to be a party "
        "to the offence and acting within the scope of their "
        "authority, directs the work of other representatives of the "
        "organization so that they do the act or make the omission "
        "specified in the offence; or, knowing that a representative "
        "of the organization is or is about to be a party to the "
        "offence, does not take all reasonable measures to stop them "
        "from being a party to the offence. Party attribution is "
        "carried as a definition, following the pilot's convention "
        "for ss. 21 and 22; no separate attribution kind exists. "
        "Bilingual escalation: the French text of branch (b) has the "
        "senior officer make “un agent” do “le fait — action ou "
        "omission — constituant l'élément matériel de l'infraction” "
        "(a singular agent and an added actus reus qualifier the "
        "English text does not state); branch (b)'s mental state "
        "reads “l'état d'esprit requis par la définition de "
        "l'infraction” where the English text reads 'the mental "
        "state required to be a party to the offence'; and branch "
        "(c) reads “les "
        "mesures voulues” where the English text reads 'all "
        "reasonable measures'; the English text is encoded and the "
        "divergence is marked pending adjudication. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the offence is one that requires the prosecution to prove "
            "fault other than negligence",
            "the senior officer acts with the intent at least in part "
            "to benefit the organization",
            "one of: the senior officer, acting within the scope of "
            "their authority, is a party to the offence; the senior "
            "officer, having the mental state required to be a party "
            "to the offence and acting within the scope of their "
            "authority, directs the work of other representatives of "
            "the organization so that they do the act or make the "
            "omission specified in the offence; or the senior officer, "
            "knowing that a representative of the organization is or "
            "is about to be a party to the offence, does not take all "
            "reasonable measures to stop them from being a party to "
            "the offence",
        ],
        "In respect of an offence that requires the prosecution to "
        "prove fault — other than negligence — an organization is a "
        "party to the offence if, with the intent at least in part to "
        "benefit the organization, one of its senior officers "
        "(a) acting within the scope of their authority, is a party "
        "to the offence; (b) having the mental state required to be a "
        "party to the offence and acting within the scope of their "
        "authority, directs the work of other representatives of the "
        "organization so that they do the act or make the omission "
        "specified in the offence; or (c) knowing that a "
        "representative of the organization is or is about to be a "
        "party to the offence, does not take all reasonable measures "
        "to stop them from being a party to the offence.",
        defLinks=["CC-2-ORG", "CC-2-REP", "CC-2-SO"],
    ),
    # ---------------- ss. 23 and 23.1: Accessories -------------------
    R(
        "CC-23-1",
        "23(1)",
        "23",
        "definition",
        "the Act",
        "An accessory after the fact to an offence is a person who, "
        "knowing that another person has been a party to the offence, "
        "receives, comforts or assists that person for the purpose of "
        "enabling that person to escape. Subsection 23(2) is repealed "
        "and carries no rule. Bilingual escalation: where the English "
        "text reads 'receives, comforts or assists', the French text "
        "reads “la reçoit, l'aide ou assiste”; 'comforts' has no exact "
        "French counterpart. The English text is encoded and the "
        "divergence is marked pending adjudication. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the person knows that another person has been a party to "
            "the offence",
            "the person receives, comforts or assists that other "
            "person for the purpose of enabling them to escape",
        ],
        "An accessory after the fact to an offence is one who, "
        "knowing that a person has been a party to the offence, "
        "receives, comforts or assists that person for the purpose of "
        "enabling that person to escape.",
    ),
    R(
        "CC-23.1-FGC",
        "23.1",
        "23.1",
        "definition",
        "the Act",
        "For greater certainty, sections 21 to 23 (parties to "
        "offences, counselling, and accessory after the fact, encoded "
        "in pilot-cc and in this slice) apply in respect of an accused "
        "even though the person whom the accused aids or abets, "
        "counsels or procures, or receives, comforts or assists "
        "cannot be convicted of the offence. A scope provision, "
        "carried as a definition under docs/rule-shape.md. The "
        "non-conviction fact is carried in the notwithstanding edge, "
        "not as a condition: the sections apply generally, and the "
        "fact does not defeat them.",
        [],
        "For greater certainty, sections 21 to 23 apply in respect of "
        "an accused notwithstanding the fact that the person whom the "
        "accused aids or abets, counsels or procures or receives, "
        "comforts or assists cannot be convicted of the offence.",
        overrides=[
            E(
                "forGreaterCertainty",
                "21",
                "For greater certainty, sections 21 to 23 apply in "
                "respect of an accused",
                "Section-level targets: the edges target the sections "
                "as wholes ('21', '22', '23'). Section 21 is encoded "
                "in pilot-cc (CC-21-1, CC-21-2); ss. 22 and 23 are "
                "encoded in this slice only at subsection level "
                "(22(2), 23(1)), so no edge is marked encoded here. "
                "One quoted phrase carries all three "
                "for-greater-certainty edges. The fourth edge on this "
                "rule is a notwithstanding edge aimed at the stated "
                "fact, not at a provision.",
            ),
            E(
                "forGreaterCertainty",
                "22",
                "For greater certainty, sections 21 to 23 apply in "
                "respect of an accused",
            ),
            E(
                "forGreaterCertainty",
                "23",
                "For greater certainty, sections 21 to 23 apply in "
                "respect of an accused",
            ),
            E(
                "notwithstanding",
                "the fact that the person aided, abetted, counselled, "
                "procured, received, comforted or assisted cannot be "
                "convicted of the offence",
                "notwithstanding the fact that the person whom the "
                "accused aids or abets, counsels or procures or "
                "receives, comforts or assists cannot be convicted of "
                "the offence",
                "Fact-based notwithstanding edge (not a provision "
                "override): the other person's immunity from conviction "
                "does not remove the accused's party liability.",
            ),
        ],
    ),
    # ---------------- s. 24: Attempts --------------------------------
    R(
        "CC-24-1",
        "24(1)",
        "24",
        "definition",
        "the Act",
        "Every one who, having an intent to commit an offence, does "
        "or omits to do anything for the purpose of carrying out the "
        "intention is guilty of an attempt to commit the offence, "
        "whether or not it was possible under the circumstances to "
        "commit the offence: impossibility is no answer to attempt "
        "liability. Attempt liability is carried as a definition, "
        "following the pilot's convention for the party rules in "
        "ss. 21 and 22; no separate kind exists for it. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the person has an intent to commit an offence",
            "the person does or omits to do anything for the purpose "
            "of carrying out the intention",
        ],
        "Every one who, having an intent to commit an offence, does "
        "or omits to do anything for the purpose of carrying out the "
        "intention is guilty of an attempt to commit the offence "
        "whether or not it was possible under the circumstances to "
        "commit the offence.",
    ),
    R(
        "CC-24-2",
        "24(2)",
        "24",
        "definition",
        "the Act",
        "The question whether an act or omission by a person who has "
        "an intent to commit an offence is or is not mere preparation "
        "to commit the offence, and too remote to constitute an "
        "attempt to commit the offence, is a question of law.",
        [],
        "The question whether an act or omission by a person who has "
        "an intent to commit an offence is or is not mere preparation "
        "to commit the offence, and too remote to constitute an "
        "attempt to commit the offence, is a question of law.",
    ),
    # ---------------- s. 33.1: Self-induced extreme intoxication -----
    R(
        "CC-33.1-1",
        "33.1(1)",
        "33.1",
        "definition",
        "the Act",
        "A person who, by reason of self-induced extreme intoxication, "
        "lacks the general intent or voluntariness ordinarily required "
        "to commit an offence to which section 33.1 applies "
        "nonetheless commits the offence if all the other elements of "
        "the offence are present and, before they were in a state of "
        "extreme intoxication, they departed markedly from the "
        "standard of care expected of a reasonable person in the "
        "circumstances with respect to the consumption of "
        "intoxicating substances. The provision is carried as a "
        "definition of when the offence is committed in this state. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the offence is an offence referred to in subsection "
            "33.1(3)",
            "by reason of self-induced extreme intoxication, the "
            "person lacks the general intent or voluntariness "
            "ordinarily required to commit the offence",
            "all the other elements of the offence are present",
            "before they were in a state of extreme intoxication, the "
            "person departed markedly from the standard of care "
            "expected of a reasonable person in the circumstances "
            "with respect to the consumption of intoxicating substances",
        ],
        "A person who, by reason of self-induced extreme intoxication, "
        "lacks the general intent or voluntariness ordinarily required "
        "to commit an offence referred to in subsection (3), "
        "nonetheless commits the offence if (a) all the other elements "
        "of the offence are present; and (b) before they were in a "
        "state of extreme intoxication, they departed markedly from "
        "the standard of care expected of a reasonable person in the "
        "circumstances with respect to the consumption of intoxicating "
        "substances.",
        overrides=[
            E(
                "notwithstanding",
                "the general intent or voluntariness ordinarily "
                "required to commit the offence",
                "nonetheless commits the offence",
                "Carried as a notwithstanding edge on the strength of "
                "'nonetheless' alone: the provision contains no "
                "'notwithstanding' words, and 'nonetheless' is "
                "recorded here as the functional override word. The "
                "target is the requirement the provision displaces, "
                "an unencoded subject matter, so the edge is not "
                "marked encoded.",
            )
        ],
        defLinks=["CC-33.1-3", "CC-33.1-4"],
    ),
    R(
        "CC-33.1-2",
        "33.1(2)",
        "33.1",
        "duty",
        "the court",
        "In determining whether the person departed markedly from the "
        "standard of care, the court must consider the objective "
        "foreseeability of the risk that the consumption of the "
        "intoxicating substances could cause extreme intoxication and "
        "lead the person to harm another person, and must also "
        "consider all relevant circumstances, including anything that "
        "the person did to avoid the risk.",
        [],
        "For the purposes of determining whether the person departed "
        "markedly from the standard of care, the court must consider "
        "the objective foreseeability of the risk that the consumption "
        "of the intoxicating substances could cause extreme "
        "intoxication and lead the person to harm another person. The "
        "court must, in making the determination, also consider all "
        "relevant circumstances, including anything that the person "
        "did to avoid the risk.",
        defLinks=["CC-33.1-4"],
    ),
    R(
        "CC-33.1-3",
        "33.1(3)",
        "33.1",
        "definition",
        "the Act",
        "Section 33.1 applies in respect of an offence under the "
        "Criminal Code or any other Act of Parliament that includes "
        "as an element an assault or any other interference or threat "
        "of interference by a person with the bodily integrity of "
        "another person. This is a scope provision, carried as a "
        "definition under docs/rule-shape.md.",
        [],
        "This section applies in respect of an offence under this Act "
        "or any other Act of Parliament that includes as an element "
        "an assault or any other interference or threat of "
        "interference by a person with the bodily integrity of "
        "another person.",
    ),
    R(
        "CC-33.1-4",
        "33.1(4)",
        "33.1",
        "definition",
        "the Act",
        "In section 33.1, “extreme intoxication” means intoxication "
        "that renders a person unaware of, or incapable of "
        "consciously controlling, their behaviour.",
        [],
        "In this section, extreme intoxication means intoxication "
        "that renders a person unaware of, or incapable of "
        "consciously controlling, their behaviour.",
    ),
    # ---------------- s. 34(2): Defence of person factors ------------
    R(
        "CC-34-2",
        "34(2)",
        "34",
        "duty",
        "the court",
        "In determining whether an act committed is reasonable in the "
        "circumstances for the s. 34(1) defence (encoded in pilot-cc, "
        "CC-34-1), the court shall consider the relevant circumstances "
        "of the person, the other parties and the act, including, but "
        "not limited to: the nature of the force or threat; the extent "
        "to which the use of force was imminent and whether there were "
        "other means available to respond to the potential use of "
        "force; the person's role in the incident; whether any party "
        "to the incident used or threatened to use a weapon; the size, "
        "age, gender and physical capabilities of the parties to the "
        "incident; the nature, duration and history of any relationship "
        "between the parties to the incident, including any prior use "
        "or threat of force and the nature of that force or threat; "
        "any history of interaction or communication between the "
        "parties to the incident; the nature and proportionality of "
        "the person's response to the use or threat of force; and "
        "whether the act committed was in response to a use or threat "
        "of force that the person knew was lawful. The factor list is "
        "the provision's whole content; how the factors weigh is case "
        "law and is not encoded.",
        [],
        "In determining whether the act committed is reasonable in "
        "the circumstances, the court shall consider the relevant "
        "circumstances of the person, the other parties and the act, "
        "including, but not limited to, the following factors: "
        "(a) the nature of the force or threat; (b) the extent to "
        "which the use of force was imminent and whether there were "
        "other means available to respond to the potential use of "
        "force; (c) the person’s role in the incident; (d) whether "
        "any party to the incident used or threatened to use a "
        "weapon; (e) the size, age, gender and physical capabilities "
        "of the parties to the incident; (f) the nature, duration and "
        "history of any relationship between the parties to the "
        "incident, including any prior use or threat of force and the "
        "nature of that force or threat; (f.1) any history of "
        "interaction or communication between the parties to the "
        "incident; (g) the nature and proportionality of the person’s "
        "response to the use or threat of force; and (h) whether the "
        "act committed was in response to a use or threat of force "
        "that the person knew was lawful.",
        defLinks=["CC-2-WPN"],
    ),
    # ---------------- s. 35: Defence of property ---------------------
    R(
        "CC-35-1",
        "35(1)",
        "35",
        "exemption",
        "a person charged with an offence",
        "A person is not guilty of an offence if they believe on "
        "reasonable grounds that they are in peaceable possession of "
        "property, or are acting under the authority of, or lawfully "
        "assisting, a person whom they believe on reasonable grounds "
        "is in peaceable possession of property; they believe on "
        "reasonable grounds that another person is about to enter, is "
        "entering or has entered the property without being entitled "
        "by law to do so, is about to take the property, is doing so "
        "or has just done so, or is about to damage or destroy the "
        "property or make it inoperative, or is doing so; the act "
        "that constitutes the offence is committed to prevent the "
        "other person from entering the property or to remove them, "
        "or to prevent the other person from taking, damaging or "
        "destroying the property or making it inoperative, or to "
        "retake the property; and the act committed is reasonable in "
        "the circumstances. The exemption is the defence of property. "
        "External gap: 'property' has no definition in s. 2 and is "
        "not encoded in this slice. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "belief on reasonable grounds that they are in peaceable "
            "possession of property, or are acting under the authority "
            "of, or lawfully assisting, a person whom they believe on "
            "reasonable grounds is in peaceable possession of the "
            "property",
            "belief on reasonable grounds that another person is about "
            "to enter, is entering or has entered the property without "
            "being entitled by law to do so, is about to take the "
            "property, is doing so or has just done so, or is about to "
            "damage or destroy the property, or make it inoperative, "
            "or is doing so",
            "the act that constitutes the offence is committed for the "
            "purpose of preventing the other person from entering the "
            "property, or removing that person from the property, or "
            "preventing the other person from taking, damaging or "
            "destroying the property or from making it inoperative, or "
            "retaking the property from that person",
            "the act committed is reasonable in the circumstances",
        ],
        "A person is not guilty of an offence if (a) they either "
        "believe on reasonable grounds that they are in peaceable "
        "possession of property or are acting under the authority of, "
        "or lawfully assisting, a person whom they believe on "
        "reasonable grounds is in peaceable possession of property; "
        "(b) they believe on reasonable grounds that another person "
        "(i) is about to enter, is entering or has entered the "
        "property without being entitled by law to do so, (ii) is "
        "about to take the property, is doing so or has just done so, "
        "or (iii) is about to damage or destroy the property, or make "
        "it inoperative, or is doing so; (c) the act that constitutes "
        "the offence is committed for the purpose of (i) preventing "
        "the other person from entering the property, or removing "
        "that person from the property, or (ii) preventing the other "
        "person from taking, damaging or destroying the property or "
        "from making it inoperative, or retaking the property from "
        "that person; and (d) the act committed is reasonable in the "
        "circumstances.",
    ),
    R(
        "CC-35-2",
        "35(2)",
        "35",
        "definition",
        "the Act",
        "The s. 35(1) defence does not apply if the person who "
        "believes on reasonable grounds that they are, or who is "
        "believed on reasonable grounds to be, in peaceable possession "
        "of the property does not have a claim of right to it and the "
        "other person is entitled to its possession by law. The "
        "provision gates the s. 35(1) defence and is carried as a "
        "definition of the gated rule's reach, per docs/rule-shape.md, "
        "with the gate carried as the subjectTo edge. The pilot "
        "carries the mirror provision s. 34(3) as a prohibition "
        "(CC-34-3); the difference between the slices is recorded "
        "here. Bilingual escalation: where the English text "
        "reads 'does not have a claim of right to it', the French "
        "text reads “n'invoque pas de droit sur le bien” (does not "
        "invoke a right), which is not the same fact; the English "
        "text is encoded and the divergence is marked pending "
        "adjudication. Prose conditions marked debt (Design Plan v2).",
        [
            "the person who believes on reasonable grounds that they "
            "are, or who is believed on reasonable grounds to be, in "
            "peaceable possession of the property does not have a "
            "claim of right to it",
            "the other person is entitled to possession of the "
            "property by law",
        ],
        "Subsection (1) does not apply if the person who believes on "
        "reasonable grounds that they are, or who is believed on "
        "reasonable grounds to be, in peaceable possession of the "
        "property does not have a claim of right to it and the other "
        "person is entitled to its possession by law.",
        overrides=[
            E(
                "subjectTo",
                "35(1)",
                "Subsection (1) does not apply if",
                "The gate sits on this provision, where the gating "
                "words appear; the encoded target is the gated rule, "
                "s. 35(1).",
            )
        ],
    ),
    R(
        "CC-35-3",
        "35(3)",
        "35",
        "definition",
        "the Act",
        "The s. 35(1) defence does not apply if the other person is "
        "doing something that they are required or authorized by law "
        "to do in the administration or enforcement of the law, "
        "unless the person who commits the act that constitutes the "
        "offence believes on reasonable grounds that the other person "
        "is acting unlawfully. The provision gates the s. 35(1) "
        "defence and is carried as a definition of the gated rule's "
        "reach, per docs/rule-shape.md, with the gate carried as the "
        "subjectTo edge. This rule mirrors s. 34(3), which the pilot "
        "carries as a prohibition (CC-34-3, pilot-cc); the difference "
        "between the slices is recorded here. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "the other person is doing something that they are "
            "required or authorized by law to do in the administration "
            "or enforcement of the law",
            "the person who commits the act that constitutes the "
            "offence does not believe on reasonable grounds that the "
            "other person is acting unlawfully",
        ],
        "Subsection (1) does not apply if the other person is doing "
        "something that they are required or authorized by law to do "
        "in the administration or enforcement of the law, unless the "
        "person who commits the act that constitutes the offence "
        "believes on reasonable grounds that the other person is "
        "acting unlawfully.",
        overrides=[
            E(
                "subjectTo",
                "35(1)",
                "Subsection (1) does not apply if",
                "The gate sits on this provision, where the gating "
                "words appear; the encoded target is the gated rule, "
                "s. 35(1).",
            )
        ],
    ),
    # ---------------- s. 43: Correction of child ----------------------
    R(
        "CC-43",
        "43",
        "43",
        "permission",
        "a schoolteacher, parent or person standing in the place of "
        "a parent",
        "Every schoolteacher, parent or person standing in the place "
        "of a parent is justified in using force by way of correction "
        "toward a pupil or child, as the case may be, who is under "
        "their care, if the force does not exceed what is reasonable "
        "under the circumstances. What force by way of correction is "
        "reasonable is settled by case law and is not encoded. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the force is used by way of correction",
            "the force is used toward a pupil or child, as the case "
            "may be, who is under the person's care",
            "the force does not exceed what is reasonable under the "
            "circumstances"
        ],
        "Every schoolteacher, parent or person standing in the place "
        "of a parent is justified in using force by way of correction "
        "toward a pupil or child, as the case may be, who is under "
        "his care, if the force does not exceed what is reasonable "
        "under the circumstances.",
    ),
    # ---------------- s. 45: Surgical operations ----------------------
    R(
        "CC-45",
        "45",
        "45",
        "exemption",
        "a person who performs a surgical operation",
        "Every one is protected from criminal responsibility for "
        "performing a surgical operation on any person for the "
        "benefit of that person if the operation is performed with "
        "reasonable care and skill and it is reasonable to perform "
        "the operation, having regard to the state of health of the "
        "person at the time the operation is performed and to all the "
        "circumstances of the case. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the operation is performed on a person for the benefit of "
            "that person",
            "the operation is performed with reasonable care and skill",
            "it is reasonable to perform the operation, having regard "
            "to the state of health of the person at the time the "
            "operation is performed and to all the circumstances of "
            "the case",
        ],
        "Every one is protected from criminal responsibility for "
        "performing a surgical operation on any person for the "
        "benefit of that person if (a) the operation is performed "
        "with reasonable care and skill; and (b) it is reasonable to "
        "perform the operation, having regard to the state of health "
        "of the person at the time the operation is performed and to "
        "all the circumstances of the case.",
    ),
    # ---------------- s. 46(4): Overt act of treason ------------------
    R(
        "CC-46-4",
        "46(4)",
        "46",
        "definition",
        "the Act",
        "Where it is treason to conspire with any person, the act of "
        "conspiring is an overt act of treason: the provision deems "
        "conspiring to be an overt act of treason, where conspiring "
        "is treason. Conspiring is treason under s. 46(2)(c) and "
        "under the conspiracy limb of s. 46(2)(e). The s. 46 rules "
        "are encoded in pilot-cc (CC-46-1, CC-46-2, CC-46-3). The "
        "deeming is carried as an override edge, per "
        "docs/rule-shape.md. Prose conditions marked debt "
        "(Design Plan v2).",
        ["it is treason to conspire with any person"],
        "Where it is treason to conspire with any person, the act of "
        "conspiring is an overt act of treason.",
        overrides=[
            E(
                "deeming",
                "an overt act of treason",
                "the act of conspiring is an overt act of treason",
                "A deeming: where conspiring is treason, the act of "
                "conspiring is treated as an overt act of treason. "
                "The target is a subject matter, not a provision, so "
                "the edge is never marked encoded "
                "(docs/rule-shape.md).",
            )
        ],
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
    ("CC-23.1-FGC", "21", "forGreaterCertainty"),
    ("CC-23.1-FGC", "22", "forGreaterCertainty"),
    ("CC-23.1-FGC", "23", "forGreaterCertainty"),
    ("CC-35-2", "35(1)", "subjectTo"),
    ("CC-35-3", "35(1)", "subjectTo"),
    ("CC-46-4", "an overt act of treason", "deeming"),
]

# Pre-drafting golden cases fixed from the provision text (no typed
# formulas and no amounts in ss. 21 to 24, 33.1 to 35, 43, 45, 46(4);
# the golden cases pin the block's load-bearing structure).
GOLDEN = [
    (
        "golden_35_property_defence_gated_twice",
        '(rule_CC_35_1.kind == .exemption && '
        'edgeExists rules "CC-35-2" "35(1)" .subjectTo && '
        'edgeExists rules "CC-35-3" "35(1)" .subjectTo) = true',
    ),
    (
        "golden_23_1_party_rules_apply_for_greater_certainty",
        '(rule_CC_23_1_FGC.kind == .definition && '
        'edgeExists rules "CC-23.1-FGC" "21" .forGreaterCertainty && '
        'edgeExists rules "CC-23.1-FGC" "22" .forGreaterCertainty && '
        'edgeExists rules "CC-23.1-FGC" "23" .forGreaterCertainty) = true',
    ),
    (
        "golden_22_organization_definitions_close",
        '(rule_CC_22_1_NEGL.defLinks.contains "CC-2-ORG" && '
        'rule_CC_22_1_NEGL.defLinks.contains "CC-2-REP" && '
        'rule_CC_22_1_NEGL.defLinks.contains "CC-2-SO" && '
        'rule_CC_22_2_FAULT.defLinks.contains "CC-2-ORG" && '
        'rule_CC_22_2_FAULT.defLinks.contains "CC-2-SO") = true',
    ),
    (
        "golden_33_1_extreme_intoxication_defined_and_linked",
        '(rule_CC_33_1_1.defLinks.contains "CC-33.1-4" && '
        'rule_CC_33_1_2.defLinks.contains "CC-33.1-4" && '
        'rule_CC_33_1_4.kind == .definition && '
        'rule_CC_33_1_3.kind == .definition) = true',
    ),
    (
        "golden_46_4_conspiring_deemed_overt_act",
        '(rule_CC_46_4.kind == .definition && '
        'edgeExists rules "CC-46-4" "an overt act of treason" '
        '.deeming) = true',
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



CCPD_FACTS = {
    "counselsAnotherToBeParty",
    "otherCommitsOffenceInConsequenceOfCounselling",
    "knewOrOughtToHaveKnownOffenceLikely",
    "offenceRequiresProofOfNegligence",
    "representativePartyWithinAuthority",
    "seniorOfficerMarkedlyDepartsStandardOfCare",
    "offenceRequiresProofOfFaultOtherThanNegligence",
    "intentAtLeastInPartToBenefitOrganization",
    "seniorOfficerPartyWithinAuthority",
    "seniorOfficerDirectsWorkOfRepresentatives",
    "seniorOfficerFailsToStopRepresentative",
    "knowsOtherHasBeenPartyToOffence",
    "receivesComfortsOrAssistsToEnableEscape",
    "intentToCommitOffence",
    "actOrOmissionToCarryOutIntention",
    "offenceWithin33_1_3",
    "lacksGeneralIntentOrVoluntarinessByExtremeIntoxication",
    "allOtherElementsOfOffencePresent",
    "markedDepartureBeforeExtremeIntoxication",
    "beliefOnReasonableGroundsPeaceablePossession",
    "beliefOnReasonableGroundsOtherEnteringTakingOrDamaging",
    "actForPurposeOfPreventingOrRetaking",
    "actReasonableInCircumstances",
    "possessorHasNoClaimOfRight",
    "otherEntitledToPossessionByLaw",
    "otherActingUnderLawInAdministrationOrEnforcement",
    "beliefOnReasonableGroundsOtherActingUnlawfully",
    "forceUsedByWayOfCorrection",
    "forceTowardPupilOrChildUnderCare",
    "forceDoesNotExceedReasonable",
    "operationForBenefitOfPerson",
    "operationWithReasonableCareAndSkill",
    "reasonableToPerformOperation",
    "treasonToConspire",
}


def pf(x):
    return {"hasFact": x}


def pand(a, b):
    return {"and": [a, b]}


def por(a, b):
    return {"or": [a, b]}


def pnot(a):
    return {"not": a}


def pall(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = pand(res, x)
    return res


def pany(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = por(res, x)
    return res


# Stage 4a typed CcPdCond predicates for all 12 conditional rules
# (32 prose condition entries, 0 string atoms).
CCPD_CONDS = {
    "CC-22-2": pall(
        pf("counselsAnotherToBeParty"),
        pf("otherCommitsOffenceInConsequenceOfCounselling"),
        pf("knewOrOughtToHaveKnownOffenceLikely"),
    ),
    "CC-22.1-NEGL": pall(
        pf("offenceRequiresProofOfNegligence"),
        pf("representativePartyWithinAuthority"),
        pf("seniorOfficerMarkedlyDepartsStandardOfCare"),
    ),
    "CC-22.2-FAULT": pall(
        pf("offenceRequiresProofOfFaultOtherThanNegligence"),
        pf("intentAtLeastInPartToBenefitOrganization"),
        pany(
            pf("seniorOfficerPartyWithinAuthority"),
            pf("seniorOfficerDirectsWorkOfRepresentatives"),
            pf("seniorOfficerFailsToStopRepresentative"),
        ),
    ),
    "CC-23-1": pand(
        pf("knowsOtherHasBeenPartyToOffence"),
        pf("receivesComfortsOrAssistsToEnableEscape"),
    ),
    "CC-24-1": pand(
        pf("intentToCommitOffence"),
        pf("actOrOmissionToCarryOutIntention"),
    ),
    "CC-33.1-1": pall(
        pf("offenceWithin33_1_3"),
        pf("lacksGeneralIntentOrVoluntarinessByExtremeIntoxication"),
        pf("allOtherElementsOfOffencePresent"),
        pf("markedDepartureBeforeExtremeIntoxication"),
    ),
    "CC-35-1": pall(
        pf("beliefOnReasonableGroundsPeaceablePossession"),
        pf("beliefOnReasonableGroundsOtherEnteringTakingOrDamaging"),
        pf("actForPurposeOfPreventingOrRetaking"),
        pf("actReasonableInCircumstances"),
    ),
    "CC-35-2": pand(
        pf("possessorHasNoClaimOfRight"),
        pf("otherEntitledToPossessionByLaw"),
    ),
    "CC-35-3": pand(
        pf("otherActingUnderLawInAdministrationOrEnforcement"),
        pnot(pf("beliefOnReasonableGroundsOtherActingUnlawfully")),
    ),
    "CC-43": pall(
        pf("forceUsedByWayOfCorrection"),
        pf("forceTowardPupilOrChildUnderCare"),
        pf("forceDoesNotExceedReasonable"),
    ),
    "CC-45": pall(
        pf("operationForBenefitOfPerson"),
        pf("operationWithReasonableCareAndSkill"),
        pf("reasonableToPerformOperation"),
    ),
    "CC-46-4": pf("treasonToConspire"),
}

COND_CASES = [
    ("cond_ccpd_22_2_true", "evalRuleCcPdCond rule_CC_22_2 { facts := [.counselsAnotherToBeParty, .otherCommitsOffenceInConsequenceOfCounselling, .knewOrOughtToHaveKnownOffenceLikely] } = true"),
    ("cond_ccpd_22_2_no_knowledge_false", "evalRuleCcPdCond rule_CC_22_2 { facts := [.counselsAnotherToBeParty, .otherCommitsOffenceInConsequenceOfCounselling] } = false"),
    ("cond_ccpd_22_1_negl_true", "evalRuleCcPdCond rule_CC_22_1_NEGL { facts := [.offenceRequiresProofOfNegligence, .representativePartyWithinAuthority, .seniorOfficerMarkedlyDepartsStandardOfCare] } = true"),
    ("cond_ccpd_22_1_negl_no_departure_false", "evalRuleCcPdCond rule_CC_22_1_NEGL { facts := [.offenceRequiresProofOfNegligence, .representativePartyWithinAuthority] } = false"),
    ("cond_ccpd_22_1_negl_fault_offence_false", "evalRuleCcPdCond rule_CC_22_1_NEGL { facts := [.offenceRequiresProofOfFaultOtherThanNegligence, .representativePartyWithinAuthority, .seniorOfficerMarkedlyDepartsStandardOfCare] } = false"),
    ("cond_ccpd_22_2_fault_branch_a_true", "evalRuleCcPdCond rule_CC_22_2_FAULT { facts := [.offenceRequiresProofOfFaultOtherThanNegligence, .intentAtLeastInPartToBenefitOrganization, .seniorOfficerPartyWithinAuthority] } = true"),
    ("cond_ccpd_22_2_fault_branch_b_true", "evalRuleCcPdCond rule_CC_22_2_FAULT { facts := [.offenceRequiresProofOfFaultOtherThanNegligence, .intentAtLeastInPartToBenefitOrganization, .seniorOfficerDirectsWorkOfRepresentatives] } = true"),
    ("cond_ccpd_22_2_fault_branch_c_true", "evalRuleCcPdCond rule_CC_22_2_FAULT { facts := [.offenceRequiresProofOfFaultOtherThanNegligence, .intentAtLeastInPartToBenefitOrganization, .seniorOfficerFailsToStopRepresentative] } = true"),
    ("cond_ccpd_22_2_fault_no_branch_false", "evalRuleCcPdCond rule_CC_22_2_FAULT { facts := [.offenceRequiresProofOfFaultOtherThanNegligence, .intentAtLeastInPartToBenefitOrganization] } = false"),
    ("cond_ccpd_22_2_fault_no_benefit_intent_false", "evalRuleCcPdCond rule_CC_22_2_FAULT { facts := [.offenceRequiresProofOfFaultOtherThanNegligence, .seniorOfficerPartyWithinAuthority] } = false"),
    ("cond_ccpd_23_1_true", "evalRuleCcPdCond rule_CC_23_1 { facts := [.knowsOtherHasBeenPartyToOffence, .receivesComfortsOrAssistsToEnableEscape] } = true"),
    ("cond_ccpd_23_1_no_knowledge_false", "evalRuleCcPdCond rule_CC_23_1 { facts := [.receivesComfortsOrAssistsToEnableEscape] } = false"),
    ("cond_ccpd_24_1_true", "evalRuleCcPdCond rule_CC_24_1 { facts := [.intentToCommitOffence, .actOrOmissionToCarryOutIntention] } = true"),
    ("cond_ccpd_24_1_intent_only_false", "evalRuleCcPdCond rule_CC_24_1 { facts := [.intentToCommitOffence] } = false"),
    ("cond_ccpd_33_1_1_true", "evalRuleCcPdCond rule_CC_33_1_1 { facts := [.offenceWithin33_1_3, .lacksGeneralIntentOrVoluntarinessByExtremeIntoxication, .allOtherElementsOfOffencePresent, .markedDepartureBeforeExtremeIntoxication] } = true"),
    ("cond_ccpd_33_1_1_no_departure_false", "evalRuleCcPdCond rule_CC_33_1_1 { facts := [.offenceWithin33_1_3, .lacksGeneralIntentOrVoluntarinessByExtremeIntoxication, .allOtherElementsOfOffencePresent] } = false"),
    ("cond_ccpd_33_1_1_outside_scope_false", "evalRuleCcPdCond rule_CC_33_1_1 { facts := [.lacksGeneralIntentOrVoluntarinessByExtremeIntoxication, .allOtherElementsOfOffencePresent, .markedDepartureBeforeExtremeIntoxication] } = false"),
    ("cond_ccpd_35_1_true", "evalRuleCcPdCond rule_CC_35_1 { facts := [.beliefOnReasonableGroundsPeaceablePossession, .beliefOnReasonableGroundsOtherEnteringTakingOrDamaging, .actForPurposeOfPreventingOrRetaking, .actReasonableInCircumstances] } = true"),
    ("cond_ccpd_35_1_unreasonable_act_false", "evalRuleCcPdCond rule_CC_35_1 { facts := [.beliefOnReasonableGroundsPeaceablePossession, .beliefOnReasonableGroundsOtherEnteringTakingOrDamaging, .actForPurposeOfPreventingOrRetaking] } = false"),
    ("cond_ccpd_35_2_gate_true", "evalRuleCcPdCond rule_CC_35_2 { facts := [.possessorHasNoClaimOfRight, .otherEntitledToPossessionByLaw] } = true"),
    ("cond_ccpd_35_2_claim_of_right_false", "evalRuleCcPdCond rule_CC_35_2 { facts := [.otherEntitledToPossessionByLaw] } = false"),
    ("cond_ccpd_35_3_gate_true", "evalRuleCcPdCond rule_CC_35_3 { facts := [.otherActingUnderLawInAdministrationOrEnforcement] } = true"),
    ("cond_ccpd_35_3_unless_belief_unlawful_false", "evalRuleCcPdCond rule_CC_35_3 { facts := [.otherActingUnderLawInAdministrationOrEnforcement, .beliefOnReasonableGroundsOtherActingUnlawfully] } = false"),
    ("cond_ccpd_35_3_not_law_enforcement_false", "evalRuleCcPdCond rule_CC_35_3 { facts := [] } = false"),
    ("cond_ccpd_43_true", "evalRuleCcPdCond rule_CC_43 { facts := [.forceUsedByWayOfCorrection, .forceTowardPupilOrChildUnderCare, .forceDoesNotExceedReasonable] } = true"),
    ("cond_ccpd_43_excessive_false", "evalRuleCcPdCond rule_CC_43 { facts := [.forceUsedByWayOfCorrection, .forceTowardPupilOrChildUnderCare] } = false"),
    ("cond_ccpd_45_true", "evalRuleCcPdCond rule_CC_45 { facts := [.operationForBenefitOfPerson, .operationWithReasonableCareAndSkill, .reasonableToPerformOperation] } = true"),
    ("cond_ccpd_45_no_reasonable_care_false", "evalRuleCcPdCond rule_CC_45 { facts := [.operationForBenefitOfPerson, .reasonableToPerformOperation] } = false"),
    ("cond_ccpd_46_4_true", "evalRuleCcPdCond rule_CC_46_4 { facts := [.treasonToConspire] } = true"),
    ("cond_ccpd_46_4_false", "evalRuleCcPdCond rule_CC_46_4 { facts := [] } = false"),
]


def render_ccpd_cond(c):
    (k, v), = c.items()
    if k == "hasFact":
        return f"CcPdCond.hasFact .{v}"
    if k == "not":
        return f"CcPdCond.not ({render_ccpd_cond(v)})"
    a, b = v
    return f"CcPdCond.{k} ({render_ccpd_cond(a)}) ({render_ccpd_cond(b)})"


def check_ccpd_cond(c, rid, failures):
    if not isinstance(c, dict) or len(c) != 1:
        failures.append(f"{rid}: malformed ccPdCond node {c!r}")
        return
    (k, v), = c.items()
    if k == "hasFact":
        if v not in CCPD_FACTS:
            failures.append(f"{rid}: unknown CcPdFact {v!r}")
    elif k == "not":
        check_ccpd_cond(v, rid, failures)
    elif k in ("and", "or"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_ccpd_cond(v[0], rid, failures)
        check_ccpd_cond(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown ccPdCond node {k!r}")


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-parties-defences.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-parties-defences "
        "(ss. 21 to 24, 33.1 to 35, 43, 45 and 46(4), extending "
        "pilot-cc)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.PartiesDefences")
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
        if r.get("ccPdCond") is not None:
            lines.append(f"    defLinks := [{links}],")
            lines.append(
                f"    ccPdCond := some ({render_ccpd_cond(r['ccPdCond'])}) }}"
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
        "rules.all (fun r => r.conditions.isEmpty || r.ccPdCond.isSome) = true := by decide"
    )
    for name, stmt in COND_CASES:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.PartiesDefences")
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
        dc = CCPD_CONDS.get(r["id"])
        r["ccPdCond"] = dc
        if dc is not None:
            check_ccpd_cond(dc, r["id"], failures)
        elif r["conditions"]:
            failures.append(
                f"{r['id']}: conditional rule missing ccPdCond"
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
        f"{CHAPTER} cc-parties-defences: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{sum(1 for r in rules if r.get('ccPdCond') is not None)} lifted conditions "
        f"({len(COND_CASES)} cond cases + coverage theorem), "
        f"rendered PartiesDefences.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, defLink, and ccPdCond checks pass"
    )


if __name__ == "__main__":
    main()
