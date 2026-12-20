#!/usr/bin/env python3
"""Check and render operative Criminal Code ss. 444–447.1 (claim #1465)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element


ROOT = Path(__file__).resolve().parents[1]


BLOCK = "cc-animal-offences-orders"
MODULE = "CcAnimalOffencesOrders"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("445", "445.01", "445.1", "445.2", "446", "447", "447.1")
SOURCE_DATES = ("2018-12-13", "2015-06-23", "2008-04-17", "2019-06-21", "2008-04-17", "2008-04-17", "2018-12-13")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"

PERSON = "CC-2-PERSON"
ORGANIZATION = "CC-2-ORGANIZATION"
AG = "CC-2-AG"
POLICE_ANIMAL = "CC-445.01-4-LAW-ENFORCEMENT-ANIMAL"
POLICE_OFFICER = "CC-445.01-4-LAW-ENFORCEMENT-OFFICER"
MILITARY_ANIMAL = "CC-445.01-4-MILITARY-ANIMAL"
SERVICE_ANIMAL = "CC-445.01-4-SERVICE-ANIMAL"
CETACEAN = "CC-445.2-1"
EXTERNAL_DEFINITIONS = {
    "cc-appeals-supreme-court": {PERSON, ORGANIZATION},
    "cc-foundations-general": {AG},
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


ACTOR = "every person"
GUILT_COURT = "the court determining guilt"
SENTENCING_COURT = "the sentencing court"
WILFUL_AND_NO_EXCUSE = "The person acts wilfully and without lawful excuse."
LAWFUL_ANIMAL = "The animal or bird is kept for a lawful purpose in the shared case."
SERVICE_SCOPE = "The definition is applied within section 445.01."
POLICE_AID = "The qualifying law enforcement animal is aiding a law enforcement officer in carrying out that officer’s duties."
MILITARY_AID = "The qualifying military animal is aiding a Canadian Forces member in carrying out that member’s duties."
REBUTTAL = "There is no evidence to the contrary."
CAPTIVE = "The subject is a cetacean kept in captivity."
CETACEAN_CAPTURE = "The issue concerns the ownership, custody or control offence in paragraph 445.2(2)(a)."
GESTATING = "The cetacean was gestating on June 21, 2019, the day subsection 445.2(2.1) came into force."
CETACEAN_SCOPE = "The definition is applied within section 445.2."
QUALIFYING_ORDERS = "Sentencing concerns a conviction punishable under subsection 445(2), 445.1(2), 446(2) or 447(2)."
SECOND_OFFENCE = "The court makes a paragraph 447.1(1)(a) order for a second or subsequent qualifying offence."
CAREGIVER = "The payee is a person or organization that took care of the animal or bird because of the offence."
COSTS = "The care costs are reasonable and readily ascertainable."
INDICTMENT_QUOTE = "an indictable offence and liable to imprisonment for a term of not more than five years"
SUMMARY_QUOTE = "an offence punishable on summary conviction and liable to a fine of not more than $10,000"


def indictment(provision, offence):
    return rule(
        provision, "penalty", SENTENCING_COURT,
        f"On indictment, the offence under {offence} is punishable by imprisonment up to five years.",
        INDICTMENT_QUOTE,
        conditions=(f"The person is convicted on indictment of the offence under {offence}.",),
    )


def summary(provision, offence):
    return rule(
        provision, "penalty", SENTENCING_COURT,
        f"On summary conviction of the offence under {offence}, the maximum fine is $10,000 and the maximum imprisonment is two years less a day. Either or both may be imposed.",
        SUMMARY_QUOTE,
        conditions=(f"The person is convicted summarily of the offence under {offence}.",),
    )


DATA = [
    rule(
        "445(1)(a)", "prohibition", ACTOR,
        "Wilfully causing a form of death or injury listed in paragraph 445(1)(a) to a dog, bird or other animal kept for a lawful purpose is an offence when there is no lawful excuse.",
        "animals that are kept for a lawful purpose",
        conditions=(LAWFUL_ANIMAL, WILFUL_AND_NO_EXCUSE, "The person causes a death or injury listed in paragraph 445(1)(a)."),
        definitions=(PERSON,),
    ),
    rule(
        "445(1)(b)", "prohibition", ACTOR,
        "Wilfully exposing a dog, bird or other animal kept for a lawful purpose to a readily accessible poisonous hazard described in paragraph 445(1)(b) is an offence when there is no lawful excuse. The statutory predicate concerns ready consumption without requiring actual harm.",
        "may easily be consumed by dogs, birds or animals that are kept for a lawful purpose",
        conditions=(LAWFUL_ANIMAL, WILFUL_AND_NO_EXCUSE, "The person places the hazard in the situation described in paragraph 445(1)(b), such that it can be readily consumed by the qualifying animal."),
        definitions=(PERSON,),
    ),
    indictment("445(2)(a)", "subsection 445(1)"),
    summary("445(2)(b)", "subsection 445(1)"),
    rule(
        "445.01(1)", "prohibition", ACTOR,
        "Wilfully causing a listed form of death or injury without lawful excuse is an offence where the affected law enforcement animal is aiding a law enforcement officer in performing that officer’s duties.",
        "while it is aiding a law enforcement officer in carrying out that officer’s duties",
        suffix="-LAW-ENFORCEMENT",
        conditions=(WILFUL_AND_NO_EXCUSE, "The person causes a death or injury listed in subsection 445.01(1).", POLICE_AID),
        definitions=(PERSON, POLICE_ANIMAL, POLICE_OFFICER),
    ),
    rule(
        "445.01(1)", "prohibition", ACTOR,
        "Wilfully causing a listed form of death or injury without lawful excuse is an offence where the affected military animal is aiding a Canadian Forces member in performing official duties.",
        "while it is aiding a member of the Canadian Forces in carrying out that member’s duties",
        suffix="-MILITARY",
        conditions=(WILFUL_AND_NO_EXCUSE, "The person causes a death or injury listed in subsection 445.01(1).", MILITARY_AID),
        definitions=(PERSON, MILITARY_ANIMAL),
    ),
    rule(
        "445.01(1)", "prohibition", ACTOR,
        "Wilfully causing a listed form of death or injury to a service animal as defined in subsection (4), without lawful excuse, constitutes the service-animal branch of the offence.",
        "a member of the Canadian Forces in carrying out that member’s duties or a service animal",
        suffix="-SERVICE",
        conditions=(WILFUL_AND_NO_EXCUSE, "The affected animal is a service animal within subsection (4).", "The person causes a death or injury listed in subsection 445.01(1)."),
        definitions=(PERSON, SERVICE_ANIMAL),
    ),
    rule(
        "445.01(2)(a)", "penalty", SENTENCING_COURT,
        "On indictment the offence under subsection 445.01(1) is punishable by imprisonment up to five years. The statutory minimum for a specified killing of a law enforcement animal is recorded separately.",
        INDICTMENT_QUOTE,
        suffix="-MAXIMUM",
        conditions=("The person is convicted on indictment of the offence under subsection 445.01(1).",),
    ),
    rule(
        "445.01(2)(a)", "penalty", SENTENCING_COURT,
        "The enacted minimum on indictment is six months of imprisonment when a law enforcement animal is killed in the commission of the subsection 445.01(1) offence. Case-specific constitutional application and the separate section 718.4 sentencing rule are reserved.",
        "to a minimum punishment of imprisonment for a term of six months",
        suffix="-MINIMUM",
        conditions=("The person is convicted on indictment of the offence under subsection 445.01(1).", "A law enforcement animal was killed in the commission of the offence."),
        definitions=(POLICE_ANIMAL,),
    ),
    summary("445.01(2)(b)", "subsection 445.01(1)"),
    rule(
        "445.01(3)", "duty", "the sentencing court",
        "Require the sentence for the subsection (1) offence against a law enforcement animal to be served consecutively to any other punishment for an offence arising from the same event or series of events. English names ‘the same event or series of events’, French ‘les mêmes faits’. Outcome-sensitive series cases are reserved.",
        "shall be served consecutively to any other punishment imposed on the person",
        conditions=(
            "The person is sentenced for the subsection (1) offence committed against a law enforcement animal.",
            "The person also receives punishment for another offence from the same event or series, insofar as the shared same-facts criterion is satisfied.",
        ),
        definitions=(PERSON, POLICE_ANIMAL),
    ),
    rule(
        "445.01(4)", "definition", "the Act",
        "For section 445.01, a law enforcement animal is a dog or horse trained to aid a law enforcement officer in carrying out the officer’s duties.",
        "law enforcement animal means a dog or horse that is trained to aid a law enforcement officer",
        suffix="-LAW-ENFORCEMENT-ANIMAL",
        conditions=(SERVICE_SCOPE,),
        definitions=(POLICE_OFFICER,),
    ),
    rule(
        "445.01(4)", "definition", "the Act",
        "For section 445.01, a law enforcement officer is a police officer or police constable, or a person covered by paragraph (b), (c.1), (d), (d.1), (e) or (g) of the section 2 peace officer definition.",
        "law enforcement officer means a police officer, a police constable",
        suffix="-LAW-ENFORCEMENT-OFFICER",
        conditions=(SERVICE_SCOPE,),
        definitions=(PERSON,),
    ),
    rule(
        "445.01(4)", "definition", "the Act",
        "For section 445.01, a military animal is an animal trained to aid a Canadian Forces member in performing the member’s duties.",
        "military animal means an animal that is trained to aid a member of the Canadian Forces",
        suffix="-MILITARY-ANIMAL",
        conditions=(SERVICE_SCOPE,),
    ),
    rule(
        "445.01(4)", "definition", "the Act",
        "For section 445.01, a service animal is required by a person with a disability for assistance and is certified as having been trained by a professional service-animal institution to assist a person with a disability. English expressly says ‘in writing’ and French refers to a certificate. A case turning on the express written wording is reserved.",
        "is certified, in writing, as having been trained by a professional service animal institution",
        suffix="-SERVICE-ANIMAL",
        conditions=(SERVICE_SCOPE, "The person with a disability requires the animal for assistance and there is a written certificate of qualifying training in the shared case."),
        definitions=(PERSON,),
    ),
    rule(
        "445.1(1)(a)", "prohibition", ACTOR,
        "Wilfully causing unnecessary pain, suffering or injury to an animal or bird, or wilfully permitting such an outcome as its owner, constitutes an offence.",
        "unnecessary pain, suffering or injury to an animal or a bird",
        conditions=("The person wilfully causes unnecessary pain, suffering or injury to an animal or bird, or owns the animal or bird and wilfully permits that unnecessary pain, suffering or injury.",),
        definitions=(PERSON,),
    ),
    rule(
        "445.1(1)(b)(i)", "prohibition", ACTOR,
        "Encouraging, aiding, promoting, arranging, assisting at, receiving money for or taking part in the fighting or baiting of animals or birds constitutes an offence.",
        "the fighting or baiting of animals or birds",
        conditions=("The person takes one of the roles specified in paragraph (1)(b) with respect to fighting or baiting involving animals or birds.",),
        definitions=(PERSON,),
    ),
    rule(
        "445.1(1)(b)(ii)", "prohibition", ACTOR,
        "Taking any role specified in paragraph (1)(b) with respect to training, transporting or breeding animals or birds for the fighting or baiting named in subparagraph (i) constitutes an offence.",
        "for the purposes of subparagraph (i)",
        conditions=("The person takes one of the roles specified in paragraph (1)(b) with respect to the training, transporting or breeding of animals or birds for the purpose specified in subparagraph (i).",),
        definitions=(PERSON,),
    ),
    rule(
        "445.1(1)(c)", "prohibition", ACTOR,
        "Wilfully administering a substance of the kind prohibited in paragraph (1)(c), without reasonable excuse, to a domestic animal or bird or a captive wild animal or bird constitutes an offence. The separate owner-permission route is addressed in this paragraph.",
        "wilfully, without reasonable excuse",
        suffix="-DIRECT",
        conditions=("The animal or bird is domestic or wild by nature and held in captivity.", "The person wilfully administers a substance described in paragraph (1)(c) and has no reasonable excuse."),
        definitions=(PERSON,),
    ),
    rule(
        "445.1(1)(c)", "prohibition", "the owner of the animal or bird",
        "An owner who wilfully permits the administration of a substance described in paragraph (1)(c) to their domestic animal or bird or captive wild animal or bird commits the stated owner-permission offence in the shared case. Cases turning on how the reasonable-excuse words extend to owner permission remain reserved.",
        "being the owner of such an animal or a bird",
        suffix="-PERMISSION",
        conditions=(
            "The owner owns the domestic animal or bird or the animal or bird wild by nature and held in captivity.",
            "The owner wilfully permits the administration described in paragraph (1)(c) and lacks a reasonable excuse in the common case.",
        ),
        definitions=(PERSON,),
    ),
    rule(
        "445.1(1)(d)", "prohibition", ACTOR,
        "Taking a listed role in the specifically prohibited captive-bird event constitutes an offence. The actor’s role is promoting, arranging, conducting, assisting in, receiving money for or taking part, and the event must satisfy the release and immediate shooting-purpose criteria in paragraph (1)(d).",
        "any meeting, competition, exhibition, pastime, practice, display or event",
        conditions=("An event satisfies paragraph (1)(d)’s captive-bird release and immediate shooting-purpose criteria.", "The person takes a role listed in paragraph (1)(d) in respect of that event."),
        definitions=(PERSON,),
    ),
    rule(
        "445.1(1)(e)", "prohibition", "the owner, occupier or person in charge of the premises",
        "An owner, occupier or person in charge who permits any part of the premises to be used for a purpose described in paragraph (1)(d) commits an offence.",
        "permits the premises or any part thereof to be used for a purpose mentioned in paragraph (d)",
        conditions=("The person owns, occupies or is in charge of the premises.", "The person permits all or part of those premises to be used for a paragraph (1)(d) purpose."),
        definitions=(PERSON,),
    ),
    indictment("445.1(2)(a)", "subsection 445.1(1)"),
    summary("445.1(2)(b)", "subsection 445.1(1)"),
    rule(
        "445.1(3)", "definition", GUILT_COURT,
        "In paragraph (1)(a) proceedings, evidence that failure to provide reasonable care or supervision caused pain, suffering or injury proves wilful causation or wilful permission as applicable, in the absence of contrary evidence.",
        "in the absence of any evidence to the contrary",
        conditions=(
            "The proceedings concern paragraph 445.1(1)(a).",
            "Evidence shows that the person failed to exercise reasonable care or supervision of the animal or bird and thereby caused pain, suffering or injury.",
            REBUTTAL,
        ),
        definitions=(PERSON,),
    ),
    rule(
        "445.1(4)", "definition", GUILT_COURT,
        "In paragraph (1)(b) proceedings, evidence of the accused’s presence at the fighting or baiting proves encouragement, aid or assistance at that fighting or baiting, in the absence of contrary evidence.",
        "proof that he or she encouraged, aided or assisted at the fighting or baiting",
        conditions=("The proceedings concern paragraph 445.1(1)(b).", "Evidence shows the accused was present at the actual fighting or baiting involving animals or birds.", REBUTTAL),
        definitions=(PERSON,),
    ),
    rule(
        "445.2(1)", "definition", "the Act",
        "For section 445.2, cetacean includes any member of the cetacean order. Whales, dolphins and porpoises are examples.",
        "cetacean includes any member of the cetacean order",
        conditions=(CETACEAN_SCOPE,),
    ),
    rule(
        "445.2(2)", "applicationGate", GUILT_COURT,
        "The three offence routes in paragraphs (a) through (c) are subject to the distinct non-application provisions in subsections (2.1) through (3.1). Separate Fisheries Act exceptions have their own predicates.",
        "Subject to subsections (2.1) to (3.1)",
        conditions=("The court considers a charge under one of the three paragraphs of subsection 445.2(2).",),
        overrides=(
            edge("subjectTo", "445.2(2.1)", "Subject to subsections (2.1) to (3.1)", "Each subsection affects only the offence branch or branches it expressly names."),
            edge("subjectTo", "445.2(2.2)", "Subject to subsections (2.1) to (3.1)"),
            edge("subjectTo", "445.2(3)", "Subject to subsections (2.1) to (3.1)"),
            edge("subjectTo", "445.2(3.1)", "Subject to subsections (2.1) to (3.1)"),
        ),
    ),
    rule(
        "445.2(2)(a)", "prohibition", ACTOR,
        "Owning or having custody or control of a cetacean kept in captivity is an offence under this paragraph, subject to the applicable statutory exceptions. French uses ‘a la garde ou assure la surveillance’. A case that turns on custody, control or oversight wording is reserved.",
        "owns, has the custody of or controls a cetacean that is kept in captivity",
        conditions=(CAPTIVE, "The person owns, has custody of or controls the cetacean in the shared case."),
        definitions=(PERSON, CETACEAN),
    ),
    rule(
        "445.2(2)(b)", "prohibition", ACTOR,
        "Breeding or impregnating a cetacean constitutes an offence under this paragraph, subject to the applicable statutory exceptions.",
        "breeds or impregnates a cetacean",
        conditions=("The person breeds or impregnates a cetacean.",),
        definitions=(PERSON, CETACEAN),
    ),
    rule(
        "445.2(2)(c)", "prohibition", ACTOR,
        "Possessing or seeking to obtain reproductive material of a cetacean constitutes an offence under this paragraph, subject to the applicable statutory exceptions.",
        "possesses or seeks to obtain reproductive materials of cetaceans",
        conditions=("The person possesses or seeks to obtain reproductive material of a cetacean.",),
        definitions=(PERSON, CETACEAN),
    ),
    rule(
        "445.2(2.1)", "applicationGate", GUILT_COURT,
        "Paragraphs (2)(b) and (c) do not apply in respect of a cetacean that was gestating at the June 21, 2019 commencement, for the gestation that includes that day.",
        "paragraphs (2)(b) and (c) do not apply in respect of that cetacean",
        conditions=(GESTATING, "The act concerns the same cetacean during that same gestation period."),
        overrides=(
            edge("exception", "445.2(2)(b)", "paragraphs (2)(b) and (c) do not apply"),
            edge("exception", "445.2(2)(c)", "paragraphs (2)(b) and (c) do not apply"),
        ),
        definitions=(CETACEAN,),
    ),
    rule(
        "445.2(2.2)", "applicationGate", GUILT_COURT,
        "Paragraph (2)(a) does not apply to offspring born immediately after a gestation that included the June 21, 2019 commencement. The exception concerns offspring from that specific gestation.",
        "Paragraph (2)(a) does not apply to the offspring of a cetacean",
        conditions=("The offspring was born immediately after a gestation including June 21, 2019, the day subsection (2.2) came into force.",),
        overrides=(
            edge("exception", "445.2(2)(a)", "Paragraph (2)(a) does not apply to the offspring of a cetacean"),
        ),
        definitions=(CETACEAN,),
    ),
    rule(
        "445.2(3)", "applicationGate", GUILT_COURT,
        "The offence in paragraph (2)(a) of owning or having custody or control of a cetacean kept in captivity does not apply where any of paragraphs (3)(a), (b) or (c) applies.",
        "Paragraph (2)(a) does not apply to a person who",
        conditions=(CETACEAN_CAPTURE, "The circumstances satisfy at least one of paragraphs 445.2(3)(a) through (c)."),
        overrides=(
            edge("exception", "445.2(2)(a)", "Paragraph (2)(a) does not apply to a person who"),
        ),
        definitions=(PERSON, CETACEAN),
    ),
    rule(
        "445.2(3)(a)", "applicationGate", GUILT_COURT,
        "For paragraph (2)(a), the continuing-captivity exception covers an owner or person with custody or control of a cetacean that was captive at commencement on June 21, 2019 and has remained continuously captive thereafter.",
        "remains continuously in captivity thereafter",
        conditions=(CETACEAN_CAPTURE, "The person owns, has custody of or controls the cetacean, which was kept in captivity at the section’s commencement and continuously thereafter."),
        definitions=(PERSON, CETACEAN),
    ),
    rule(
        "445.2(3)(b)", "applicationGate", GUILT_COURT,
        "For paragraph (2)(a), a person having custody or control of a captive cetacean may qualify on the statutory assistance, care or rehabilitation purpose following injury or another state of distress. Cases turning on whether the final injury-or-distress wording also attaches to the independent assistance or care purposes are reserved.",
        "for the purpose of providing it with assistance or care or to rehabilitate it",
        conditions=(CETACEAN_CAPTURE, "In the shared case the person has custody or control of the captive cetacean to assist, care for or rehabilitate it following injury or distress."),
        definitions=(PERSON, CETACEAN),
    ),
    rule(
        "445.2(3)(c)", "applicationGate", GUILT_COURT,
        "For paragraph (2)(a), authorization under the specified provincial licence to keep a cetacean captive in the best interests of its welfare qualifies for the exception.",
        "is authorized to keep a cetacean in captivity in the best interests of the cetacean’s welfare",
        conditions=(
            CETACEAN_CAPTURE,
            "A licence authorizes the person to keep the cetacean in captivity in the best interests of its welfare.",
            "The licence was issued by the provincial Lieutenant Governor in Council or the person or authority in the province it specified.",
        ),
        definitions=(PERSON, CETACEAN),
    ),
    rule(
        "445.2(3.1)", "applicationGate", GUILT_COURT,
        "Subsection (2) does not apply to a person conducting scientific research pursuant to the specified provincial licence.",
        "Subsection (2) does not apply to a person who is conducting scientific research",
        conditions=(
            "The person is conducting scientific research under a licence issued by the provincial Lieutenant Governor in Council or a person or authority it specified in the province.",
        ),
        overrides=(
            edge("exception", "445.2(2)", "Subsection (2) does not apply to a person who is conducting scientific research", "Applies to all three offence routes under subsection (2)."),
        ),
        definitions=(PERSON,),
    ),
    rule(
        "445.2(4)", "prohibition", ACTOR,
        "Taking a role named in subsection (4) in an event in the shared domestic captive-cetacean entertainment case is an offence unless the performance is authorized by the specified provincial licence. English expressly describes captive cetaceans and performance in Canada, and identifies a specified authority as alternate issuer. French locates the conduct in Canada, refers to cetaceans presented in a show, and includes a specified person or authority. Outcome-sensitive cases remain reserved.",
        "unless the performance is authorized under a licence",
        conditions=(
            "The person promotes, arranges, conducts, assists in, receives money for or takes part in a qualifying event.",
            "Captive cetaceans are used in the event for an entertainment performance in the shared domestic case.",
            "The performance lacks a licence issued by the Lieutenant Governor in Council of a province or by an authority in the province it specified in the shared case.",
        ),
        overrides=(
            edge("exception", "offence of taking a role in captive cetacean entertainment under subsection 445.2(4)", "unless the performance is authorized under a licence", "This authorization has its own entertainment-performance scope."),
        ),
        definitions=(PERSON, CETACEAN),
    ),
    rule(
        "445.2(5)", "penalty", SENTENCING_COURT,
        "An offence under subsection (2) or (4) is punishable on summary conviction by a fine up to $200,000.",
        "liable to a fine not exceeding $200,000",
        conditions=("The person is convicted under subsection 445.2(2) or 445.2(4).",),
    ),
    rule(
        "446(1)(a)", "prohibition", ACTOR,
        "Causing damage or injury to animals or birds by wilful neglect while they are being driven or conveyed constitutes an offence.",
        "by wilful neglect causes damage or injury to animals or birds while they are being driven or conveyed",
        conditions=("The animals or birds are being driven or conveyed.", "The person causes damage or injury to them by wilful neglect."),
        definitions=(PERSON,),
    ),
    rule(
        "446(1)(b)", "prohibition", "the owner or person having custody or control of the animal or bird",
        "Abandoning the animal or bird in distress constitutes an offence when the person is its owner or has its custody or control, and it is domestic or is wild by nature and held in captivity.",
        "abandons it in distress",
        suffix="-ABANDONMENT",
        conditions=("The person owns or has custody or control of the domestic or captive wild animal or bird.", "The person abandons it in distress."),
        definitions=(PERSON,),
    ),
    rule(
        "446(1)(b)", "prohibition", "the owner or person having custody or control of the animal or bird",
        "The owner or person having custody or control of the domestic or captive wild animal or bird commits the care offence by wilfully neglecting or failing to provide suitable and adequate food, water, shelter and care in the shared case. English says ‘wilfully neglects or fails’ and French ‘volontairement néglige ou omet’. Cases involving a disputed mental element on the failure alternative are reserved.",
        "wilfully neglects or fails to provide suitable and adequate food, water, shelter and care",
        suffix="-CARE",
        conditions=("The person owns or has custody or control of the domestic or captive wild animal or bird.", "In the shared case the person wilfully neglects or wilfully fails to provide suitable and adequate food, water, shelter and care."),
        definitions=(PERSON,),
    ),
    rule(
        "446(2)(a)", "penalty", SENTENCING_COURT,
        "On indictment, the subsection 446(1) offence is punishable by imprisonment up to two years.",
        "liable to imprisonment for a term of not more than two years",
        conditions=("The person is convicted on indictment of the offence under subsection 446(1).",),
    ),
    rule(
        "446(2)(b)", "penalty", SENTENCING_COURT,
        "The subsection 446(1) offence may be prosecuted on summary conviction. Paragraph (2)(b) supplies the classification, with any general punishment governed by the separate section 787 rule as applicable.",
        "an offence punishable on summary conviction",
        conditions=("The person is convicted summarily of the offence under subsection 446(1).",),
    ),
    rule(
        "446(3)", "definition", GUILT_COURT,
        "In proceedings under paragraph (1)(a), evidence that failure of reasonable care or supervision caused damage or injury to the animal or bird proves the damage or injury was caused by wilful neglect, in the absence of contrary evidence.",
        "proof that the damage or injury was caused by wilful neglect",
        conditions=(
            "Proceedings concern paragraph 446(1)(a).",
            "Evidence shows that the person failed to exercise reasonable care or supervision of the animal or bird and thereby caused damage or injury.",
            REBUTTAL,
        ),
        definitions=(PERSON,),
    ),
    rule(
        "447(1)", "prohibition", "the owner or occupier of the premises",
        "Building, making, maintaining or keeping an arena for animal fighting on premises owned or occupied by the person constitutes an offence.",
        "an arena for animal fighting on premises that he or she owns or occupies",
        suffix="-ACTING",
        conditions=("The person owns or occupies the premises.", "The person builds, makes, maintains or keeps an animal fighting arena there."),
        definitions=(PERSON,),
    ),
    rule(
        "447(1)", "prohibition", "the owner or occupier of the premises",
        "Allowing the creation, maintenance or keeping of an arena for animal fighting on premises owned or occupied by the person independently constitutes an offence.",
        "allows such an arena to be built, made, maintained or kept on such premises",
        suffix="-ALLOWING",
        conditions=("The person owns or occupies the premises.", "The person allows the arena for animal fighting to be built, made, maintained or kept there."),
        definitions=(PERSON,),
    ),
    indictment("447(2)(a)", "subsection 447(1)"),
    summary("447(2)(b)", "subsection 447(1)"),
    rule(
        "447.1(1)(a)", "power", SENTENCING_COURT,
        "In addition to any sentence under one of the four listed punishment subsections, the court may prohibit the accused from owning, having custody or control of, or residing at the same premises as, an animal or bird, for a period the court considers appropriate. The second or subsequent offence minimum applies if an order is made. The French residence words name an animal, while English expressly names an animal or bird. A residence case turning on the wording is reserved.",
        "make an order prohibiting the accused from owning, having the custody or control of or residing in the same premises",
        suffix="-ORDER",
        conditions=(QUALIFYING_ORDERS,),
        definitions=(PERSON,),
    ),
    rule(
        "447.1(1)(a)", "duty", SENTENCING_COURT,
        "If the court makes the prohibition order for a second or subsequent qualifying offence, set its period at no less than five years.",
        "in the case of a second or subsequent offence, for a minimum of five years",
        suffix="-MINIMUM",
        conditions=(QUALIFYING_ORDERS, SECOND_OFFENCE),
        definitions=(PERSON,),
    ),
    rule(
        "447.1(1)(b)", "power", SENTENCING_COURT,
        "On the Attorney General’s application or on the court’s own motion, the court may order the accused to pay the readily ascertainable reasonable costs incurred by the person or organization in caring for the animal or bird because of the offence.",
        "the reasonable costs that the person or organization incurred",
        conditions=(QUALIFYING_ORDERS, "The Attorney General applies or the court acts on its own motion.", CAREGIVER, COSTS),
        definitions=(AG, PERSON, ORGANIZATION),
    ),
    rule(
        "447.1(2)", "prohibition", ACTOR,
        "Contravening a prohibition order made under paragraph (1)(a) is an offence punishable on summary conviction.",
        "contravenes an order made under paragraph (1)(a)",
        conditions=("The order was made under paragraph 447.1(1)(a).", "The person contravenes that order."),
        definitions=(PERSON,),
    ),
    rule(
        "447.1(3)", "applicationGate", "the court applying the restitution provisions",
        "Apply sections 740 to 741.2 with the modifications required by the circumstances to a restitution order under paragraph (1)(b).",
        "Sections 740 to 741.2 apply, with any modifications that the circumstances require",
        conditions=("The order was made under paragraph 447.1(1)(b).",),
    ),
]

COMBINATIONS = [
    ("CC-445.2-2", "445.2(2.1)", "subjectTo"),
    ("CC-445.2-2", "445.2(2.2)", "subjectTo"),
    ("CC-445.2-2", "445.2(3)", "subjectTo"),
    ("CC-445.2-2", "445.2(3.1)", "subjectTo"),
    ("CC-445.2-2.1", "445.2(2)(b)", "exception"),
    ("CC-445.2-2.1", "445.2(2)(c)", "exception"),
    ("CC-445.2-2.2", "445.2(2)(a)", "exception"),
    ("CC-445.2-3", "445.2(2)(a)", "exception"),
    ("CC-445.2-3.1", "445.2(2)", "exception"),
    ("CC-445.2-4", "offence of taking a role in captive cetacean entertainment under subsection 445.2(4)", "exception"),
]

GOLDEN_KINDS = [
    ("service_animal_definition", "CC-445.01-4-SERVICE-ANIMAL", "definition"),
    ("consecutive_service", "CC-445.01-3", "duty"),
    ("captivity_offence", "CC-445.2-2-a", "prohibition"),
    ("research_exception", "CC-445.2-3.1", "applicationGate"),
    ("restitution_power", "CC-447.1-1-b", "power"),
    ("prohibition_breach", "CC-447.1-2", "prohibition"),
]

GOLDEN_CONDITIONS = [
    ("police_assistance", "CC-445.01-1-LAW-ENFORCEMENT", POLICE_AID),
    ("military_assistance", "CC-445.01-1-MILITARY", MILITARY_AID),
    ("offence_445_1_proof_rebuttable", "CC-445.1-3", REBUTTAL),
    ("neglect_proof_rebuttable", "CC-446-3", REBUTTAL),
    ("gestation_commencement", "CC-445.2-2.1", GESTATING),
    ("minimum_order", "CC-447.1-1-a-MINIMUM", SECOND_OFFENCE),
    ("caregiver_costs", "CC-447.1-1-b", COSTS),
]

def load_operating_sections(xml_path):
    root = ET.parse(xml_path).getroot()
    body = root.find("Body")
    if body is None or root.get("{http://justice.gc.ca/lims}pit-date") != "2026-07-18":
        raise ValueError(f"Missing operative Criminal Code Body or wrong source pin in {xml_path}")
    sections = {}
    for section in body.iter("Section"):
        label = section.findtext("Label")
        if label not in (*SCOPE, "444"):
            continue
        if label in sections or section.get("in-force") == "no":
            raise ValueError(f"Duplicate or inactive Body section {label} in {xml_path}")
        sections[label] = section
    if set(sections) != {*SCOPE, "444"}:
        raise ValueError(f"Incomplete operative scope in {xml_path}: {list(sections)}")
    dates = dict(zip(SCOPE, SOURCE_DATES, strict=True))
    for label, date in dates.items():
        if sections[label].get("{http://justice.gc.ca/lims}inforce-start-date") != date:
            raise ValueError(f"Incorrect source version for section {label} in {xml_path}")
    namespace = "{http://justice.gc.ca/lims}"
    repealed_section = sections.pop("444")
    repealed_subsection = find_labelled(sections["447"], "3")
    for node, date in ((repealed_section, "2018-12-13"), (repealed_subsection, "2019-06-21")):
        if (node is None or node.find("./Text/Repealed") is None
                or node.get(namespace + "inforce-start-date") != date):
            raise ValueError(f"Missing exact repeal marker in {xml_path}")
    for label in ("445", "445.01", "445.1", "446", "447"):
        subsection = find_labelled(sections[label], "2")
        paragraph = find_labelled(subsection, "b") if subsection is not None else None
        if paragraph is None or paragraph.get(namespace + "inforce-start-date") != "2019-09-19":
            raise ValueError(f"Incorrect 2019 penalty date for section {label} in {xml_path}")
    coordinated = ("2", "2.1", "2.2", "4")
    for label in coordinated:
        subsection = find_labelled(sections["445.2"], label)
        if subsection is None or subsection.get(namespace + "inforce-start-date") != "2019-06-21":
            raise ValueError(f"Incorrect coordination date in section 445.2({label}) in {xml_path}")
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
        "-- Claim Claim #1465, parent stmt-671411fd. Criminal Code ss. 445–447.1 and repeal metadata.",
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
