#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
# Drafting family: Google Gemini 4 Neon (via Antigravity; Lift claim #1071)
# Reading family: Anthropic Claude Fable 5.2 (via Claude Code CLI; cross-family second reading of lift)
"""Rules block cc-kidnapping-trafficking-abduction: Criminal Code (C-46),
Part VIII, ss. 279 to 286: kidnapping and forcible confinement
(s. 279), trafficking in persons and of a person under 18 (ss. 279.01
and 279.011), material benefit (s. 279.02), withholding or destroying
documents (s. 279.03), the meaning of exploitation (s. 279.04), hostage
taking (s. 279.1), the abduction offences (ss. 280 to 283) and their
defences (ss. 284 to 286). Subsections 279(3) and 279.1(3) are
repealed. Split from cc-offences-person per Steward's decision on claim
issue #180; claimed whole as issue #963 (Steward approved whole,
13 Dec 2026).

Statement hash: stmt-fc509f1b (the cc-offences-person brief hash, from
claim issue #180, accepted for this sub-block on claim issue #963).
Claim issue: #963.

No provision computes an amount from inputs; no rule carries a typed
formula. The minimum terms of imprisonment in ss. 279(1.1), 279.01(1),
279.011(1), 279.02(2), 279.03(2) and 279.1(2) and the 10-year lapse in
ss. 279(1.2) and 279.1(2.1) are recorded in `amounts`, and the tool
checks that each number and its unit are printed in the rule's quote.
Prose conditions in `conditions` are recorded as marked debt under
Design Plan v2.

Marked gaps (definition closure): encoded in-block: exploits
(s. 279.04(1) and (3)), psychological safety (s. 279.04(4)), taking a
person hostage (s. 279.1(1)), guardian (s. 280(2)), and the
earlier-offence and sequence-of-convictions rules (s. 279(1.2) and
(1.3), s. 279.1(2.1) and (2.2)). Relied on by reference: firearm,
criminal organization, bodily harm and Attorney General (s. 2),
restricted firearm and prohibited firearm (s. 84(1)), aggravated
assault (s. 268) and aggravated sexual assault (s. 273), and the
offences listed in ss. 279(1.2) and 279.1(2.1). Named gaps: kidnaps,
confines, imprisons, forcibly seizes, detains, lawful authority, labour
or service, organ or tissue, travel document, identity or immigration
status document, financial or other material benefit, custody order
and parenting order, lawful care or charge, possession of a child,
young person, imminent harm, consent, every intent or knowledge
element (case law), and the s. 787(1) summary conviction penalty.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/KidnappingTraffickingAbduction.lean and
results/cc-kidnapping-trafficking-abduction-rules.json.

Run: python3 tools/rules_cc-kidnapping-trafficking-abduction.py
Then: lake env lean CaLaw/Rules/KidnappingTraffickingAbduction.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "KidnappingTraffickingAbduction.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-kidnapping-trafficking-abduction-rules.json")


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

# s. 279(1.2)-(1.3) and s. 279.1(2.1)-(2.2): earlier-offence and sequence
# rules.
SUBSEQ_279 = ["CC-279-1.2", "CC-279-1.3"]
SUBSEQ_2791 = ["CC-279.1-2.1", "CC-279.1-2.2"]
# s. 279.04(1) and (3): the two meanings of "exploits", for ss. 279.01
# to 279.03.
EXPLOITS = ["CC-279.04-1", "CC-279.04-3"]
# s. 280(2): guardian, for ss. 280 to 283.
GUARDIAN = ["CC-280-2"]

FIREARM_GANG = (
    "a restricted firearm or prohibited firearm is used in the commission "
    "of the offence, or any firearm is used in the commission of the "
    "offence and the offence is committed for the benefit of, at the "
    "direction of, or in association with, a criminal organization"
)

FRENCH_TEN_YEARS = (
    " The French (« de plus de dix ans ») excludes only "
    "convictions more than 10 years earlier; at exactly 10 years the "
    "versions diverge, and the condition follows the English."
)


def earlier_offence_rule(id, provision, section, purpose, listed, quote):
    return R(
        id,
        provision,
        section,
        "definition",
        "the Act",
        f"For {purpose}, in deciding whether a convicted person has committed "
        f"a second or subsequent offence, an earlier conviction for {listed} "
        "counts as an earlier offence; but an earlier offence is not taken "
        "into account if 10 years have elapsed between the day of that "
        "conviction and the day of the conviction for which sentence is "
        "being imposed, not counting time in custody. The listed offences "
        "are relied on by reference." + FRENCH_TEN_YEARS + DEBT,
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


TRAFFICKING_CONDUCT = (
    "the person recruits, transports, transfers, receives, holds, conceals "
    "or harbours {who}, or exercises control, direction or influence over "
    "the movements of {who}"
)
TRAFFICKING_PURPOSE = (
    "the person acts for the purpose of exploiting them or facilitating "
    "their exploitation"
)
AGGRAVATED = (
    "the person kidnaps, commits an aggravated assault or aggravated sexual "
    "assault against, or causes death to, the victim during the commission "
    "of the offence"
)

D1 = [
    # ---------------- s. 279: kidnapping, forcible confinement -------------
    R(
        "CC-279-1",
        "279(1)",
        "279",
        "prohibition",
        "every person",
        "Every person commits an offence who kidnaps a person with intent (a) "
        "to cause the person to be confined or imprisoned against their will, "
        "(b) to cause the person to be unlawfully sent or transported out of "
        "Canada against their will, or (c) to hold the person for ransom or "
        "to service against their will; the punishment tiers are in "
        "s. 279(1.1), encoded separately. Gaps: kidnaps (no statutory "
        "definition; case law), and the intent element lives in case law."
        + DEBT,
        [
            "the person kidnaps a person",
            "the person intends to cause the person to be confined or "
            "imprisoned against the person's will, to cause the person to be "
            "unlawfully sent or transported out of Canada against the "
            "person's will, or to hold the person for ransom or to service "
            "against the person's will",
        ],
        "(1) Every person commits an offence who kidnaps a person with intent "
        "(a) to cause the person to be confined or imprisoned against the "
        "person’s will; (b) to cause the person to be unlawfully sent or "
        "transported out of Canada against the person’s will; or (c) to hold "
        "the person for ransom or to service against the person’s will.",
    ),
    R(
        "CC-279-1.1-a",
        "279(1.1)(a)",
        "279",
        "penalty",
        "a court sentencing a person who commits an offence under s. 279(1)",
        "If a restricted firearm or prohibited firearm is used, or any "
        "firearm is used and the offence is committed for the benefit of, at "
        "the direction of, or in association with, a criminal organization, "
        "the offender is guilty of an indictable offence and liable to "
        "imprisonment for life, with a minimum punishment of imprisonment "
        "for five years for a first offence and seven years for a second or "
        "subsequent offence. Firearm and criminal organization (s. 2) and "
        "restricted firearm and prohibited firearm (s. 84(1)) are relied on "
        "by reference." + DEBT,
        [
            "the person commits an offence under s. 279(1)",
            FIREARM_GANG,
        ],
        "(a) if a restricted firearm or prohibited firearm is used in the "
        "commission of the offence or if any firearm is used in the "
        "commission of the offence and the offence is committed for the "
        "benefit of, at the direction of, or in association with, a criminal "
        "organization, to imprisonment for life and to a minimum punishment "
        "of imprisonment for a term of (i) in the case of a first offence, "
        "five years, and (ii) in the case of a second or subsequent offence, "
        "seven years;",
        amounts=[
            ("minimum term of imprisonment, first offence, years", 5, 1),
            ("minimum term of imprisonment, second or subsequent offence, "
             "years", 7, 1),
        ],
        defLinks=SUBSEQ_279,
    ),
    R(
        "CC-279-1.1-a.1",
        "279(1.1)(a.1)",
        "279",
        "penalty",
        "a court sentencing a person who commits an offence under s. 279(1)",
        "In any other case where a firearm is used in the commission of the "
        "offence, the offender is guilty of an indictable offence and liable "
        "to imprisonment for life, with a minimum punishment of imprisonment "
        "for four years." + DEBT,
        [
            "the person commits an offence under s. 279(1)",
            "a firearm is used in the commission of the offence",
            "the case does not fall under paragraph 279(1.1)(a)",
        ],
        "(a.1) in any other case where a firearm is used in the commission "
        "of the offence, to imprisonment for life and to a minimum punishment "
        "of imprisonment for a term of four years;",
        amounts=[("minimum term of imprisonment, years", 4, 1)],
    ),
    R(
        "CC-279-1.1-a.2",
        "279(1.1)(a.2)",
        "279",
        "penalty",
        "a court sentencing a person who commits an offence under s. 279(1)",
        "If the person kidnapped is under 16 years of age, the offender is "
        "guilty of an indictable offence and liable to imprisonment for life "
        "and, unless the offender is a parent, guardian or person having the "
        "lawful care or charge of the person kidnapped, to a minimum "
        "punishment of imprisonment for five years. The statute does not say "
        "how this paragraph ranks against paragraphs (a) and (a.1) when a "
        "firearm is also used; the rule records the paragraph as enacted. "
        "Gaps: lawful care or charge and guardian (no statutory definition "
        "here; the s. 280(2) definition reaches only ss. 280 to 283)."
        + DEBT,
        [
            "the person commits an offence under s. 279(1)",
            "the person kidnapped is under 16 years of age",
            "the minimum punishment applies only if the offender is not a "
            "parent, guardian or person having the lawful care or charge of "
            "the person kidnapped",
        ],
        "(a.2) if the person referred to in paragraph (1)(a), (b) or (c) is "
        "under 16 years of age, to imprisonment for life and, unless the "
        "person who commits the offence is a parent, guardian or person "
        "having the lawful care or charge of the person referred to in that "
        "paragraph, to a minimum punishment of imprisonment for a term of "
        "five years; and",
        amounts=[("minimum term of imprisonment, years", 5, 1)],
    ),
    R(
        "CC-279-1.1-b",
        "279(1.1)(b)",
        "279",
        "penalty",
        "a court sentencing a person who commits an offence under s. 279(1)",
        "In any other case, the offender is guilty of an indictable offence "
        "and liable to imprisonment for life, with no minimum punishment."
        + DEBT,
        [
            "the person commits an offence under s. 279(1)",
            "the case does not fall under paragraph 279(1.1)(a), (a.1) or "
            "(a.2)",
        ],
        "(b) in any other case, to imprisonment for life.",
    ),
    earlier_offence_rule(
        "CC-279-1.2",
        "279(1.2)",
        "279",
        "s. 279(1.1)(a)",
        "(a) an offence under s. 279(1), (b) an offence under s. 85(1) or (2) "
        "or s. 244 or 244.2, or (c) an offence under s. 220, 236, 239, 272, "
        "273, 279.1, 344 or 346 if a firearm was used in its commission,",
        "In determining, for the purpose of paragraph (1.1)(a), whether a "
        "convicted person has committed a second or subsequent offence, if "
        "the person was earlier convicted of any of the following offences, "
        "that offence is to be considered as an earlier offence: (a) an "
        "offence under subsection (1); (b) an offence under subsection 85(1) "
        "or (2) or section 244 or 244.2; or (c) an offence under section 220, "
        "236, 239, 272, 273, 279.1, 344 or 346 if a firearm was used in the "
        "commission of the offence. However, an earlier offence shall not be "
        "taken into account if 10 years have elapsed between the day on "
        "which the person was convicted of the earlier offence and the day "
        "on which the person was convicted of the offence for which sentence "
        "is being imposed, not taking into account any time in custody.",
    ),
    R(
        "CC-279-1.21",
        "279(1.21)",
        "279",
        "duty",
        "a court imposing a sentence under s. 279(1.1)(a.2)",
        "In imposing a sentence under s. 279(1.1)(a.2), the court shall take "
        "into account the age and vulnerability of the victim." + DEBT,
        ["the court is imposing a sentence under s. 279(1.1)(a.2)"],
        "(1.21) In imposing a sentence under paragraph (1.1)(a.2), the court "
        "shall take into account the age and vulnerability of the victim.",
    ),
    sequence_rule(
        "CC-279-1.3",
        "279(1.3)",
        "279",
        "s. 279(1.2)",
        "(1.3) For the purposes of subsection (1.2), the only question to be "
        "considered is the sequence of convictions and no consideration "
        "shall be given to the sequence of commission of offences or whether "
        "any offence occurred before or after any conviction.",
    ),
    R(
        "CC-279-2",
        "279(2)",
        "279",
        "prohibition",
        "every one",
        "Every one who, without lawful authority, confines, imprisons or "
        "forcibly seizes another person is guilty of an indictable offence "
        "and liable to imprisonment for not more than ten years, or of an "
        "offence punishable on summary conviction. Gaps: lawful "
        "authority, confines, imprisons and forcibly seizes (no statutory "
        "definition; case law)." + DEBT,
        [
            "the person confines, imprisons or forcibly seizes another person",
            "the person acts without lawful authority",
        ],
        "(2) Every one who, without lawful authority, confines, imprisons or "
        "forcibly seizes another person is guilty of (a) an indictable "
        "offence and liable to imprisonment for a term not exceeding ten "
        "years; or (b) an offence punishable on summary conviction.",
    ),
    # ---------------- s. 279.01: trafficking in persons ----------------
    R(
        "CC-279.01-1-a",
        "279.01(1)(a)",
        "279.01",
        "prohibition",
        "every person",
        "Every person who recruits, transports, transfers, receives, holds, "
        "conceals or harbours a person, or exercises control, direction or "
        "influence over the movements of a person, for the purpose of "
        "exploiting them or facilitating their exploitation, and who "
        "kidnaps, commits an aggravated assault or aggravated sexual assault "
        "against, or causes death to, the victim during the commission of "
        "the offence, is guilty of an indictable offence and liable to "
        "imprisonment for life, with a minimum punishment of imprisonment "
        "for five years. Aggravated assault (s. 268) and aggravated sexual "
        "assault (s. 273) are relied on by reference; exploits is defined in "
        "s. 279.04(1) and (3). Gaps: the purpose element lives in case law; "
        "the listed conduct words have no statutory definition." + DEBT,
        [
            TRAFFICKING_CONDUCT.format(who="a person"),
            TRAFFICKING_PURPOSE,
            AGGRAVATED,
        ],
        "(1) Every person who recruits, transports, transfers, receives, "
        "holds, conceals or harbours a person, or exercises control, "
        "direction or influence over the movements of a person, for the "
        "purpose of exploiting them or facilitating their exploitation is "
        "guilty of an indictable offence and liable (a) to imprisonment for "
        "life and to a minimum punishment of "
        "imprisonment for a term of five years if they kidnap, commit an "
        "aggravated assault or aggravated sexual assault against, or cause "
        "death to, the victim during the commission of the offence; or",
        amounts=[("minimum term of imprisonment, years", 5, 1)],
        defLinks=EXPLOITS,
    ),
    R(
        "CC-279.01-1-b",
        "279.01(1)(b)",
        "279.01",
        "prohibition",
        "every person",
        "In any other case, the trafficking offence in s. 279.01(1) is an "
        "indictable offence punishable by imprisonment for not more than 14 "
        "years, with a minimum punishment of imprisonment for four years."
        + DEBT,
        [
            TRAFFICKING_CONDUCT.format(who="a person"),
            TRAFFICKING_PURPOSE,
            "the case does not fall under paragraph 279.01(1)(a)",
        ],
        "(b) to imprisonment for a term of not more than 14 years and to a "
        "minimum punishment of imprisonment for a term of four years in any "
        "other case.",
        amounts=[("minimum term of imprisonment, years", 4, 1)],
        defLinks=EXPLOITS,
    ),
    R(
        "CC-279.01-2",
        "279.01(2)",
        "279.01",
        "definition",
        "the Act",
        "No consent to the activity that forms the subject-matter of a charge "
        "under s. 279.01(1) is valid. Gap: consent (case law).",
        [],
        "(2) No consent to the activity that forms the subject-matter of a "
        "charge under subsection (1) is valid.",
    ),
    R(
        "CC-279.01-3",
        "279.01(3)",
        "279.01",
        "definition",
        "the Act",
        "For ss. 279.01(1) and 279.011(1), evidence that a person who is not "
        "exploited lives with or is habitually in the company of a person "
        "who is exploited is, in the absence of evidence to the contrary, "
        "proof that the person exercises control, direction or influence "
        "over the movements of that person for the purpose of exploiting "
        "them or facilitating their exploitation." + DEBT,
        [
            "there is evidence that a person who is not exploited lives with "
            "or is habitually in the company of a person who is exploited",
            "there is no evidence to the contrary",
        ],
        "(3) For the purposes of subsections (1) and 279.011(1), evidence "
        "that a person who is not exploited lives with or is habitually in "
        "the company of a person who is exploited is, in the absence of "
        "evidence to the contrary, proof that the person exercises control, "
        "direction or influence over the movements of that person for the "
        "purpose of exploiting them or facilitating their exploitation.",
        defLinks=EXPLOITS,
    ),
    # ---------------- s. 279.011: trafficking of a person under 18 ---------
    R(
        "CC-279.011-1-a",
        "279.011(1)(a)",
        "279.011",
        "prohibition",
        "every person",
        "Every person who recruits, transports, transfers, receives, holds, "
        "conceals or harbours a person under the age of eighteen years, or "
        "exercises control, direction or influence over the movements of a "
        "person under the age of eighteen years, for the purpose of "
        "exploiting them or facilitating their exploitation, and who "
        "kidnaps, commits an aggravated assault or aggravated sexual assault "
        "against, or causes death to, the victim during the commission of "
        "the offence, is guilty of an indictable offence and liable to "
        "imprisonment for life, with a minimum punishment of imprisonment "
        "for six years. Aggravated assault (s. 268) and aggravated sexual "
        "assault (s. 273) are relied on by reference. Gaps: the purpose "
        "element lives in case law; the listed conduct words have no "
        "statutory definition." + DEBT,
        [
            TRAFFICKING_CONDUCT.format(
                who="a person under the age of eighteen years"),
            TRAFFICKING_PURPOSE,
            AGGRAVATED,
        ],
        "(1) Every person who recruits, transports, transfers, receives, "
        "holds, conceals or harbours a person under the age of eighteen "
        "years, or exercises control, direction or influence over the "
        "movements of a person under the age of eighteen years, for the "
        "purpose of exploiting them or facilitating their exploitation is "
        "guilty of an indictable offence and liable (a) to imprisonment for "
        "life and to a minimum punishment of "
        "imprisonment for a term of six years if they kidnap, commit an "
        "aggravated assault or aggravated sexual assault against, or cause "
        "death to, the victim during the commission of the offence; or",
        amounts=[("minimum term of imprisonment, years", 6, 1)],
        defLinks=EXPLOITS,
    ),
    R(
        "CC-279.011-1-b",
        "279.011(1)(b)",
        "279.011",
        "prohibition",
        "every person",
        "In any other case, the offence in s. 279.011(1) is an indictable "
        "offence punishable by imprisonment for not more than fourteen "
        "years, with a minimum punishment of imprisonment for five years."
        + DEBT,
        [
            TRAFFICKING_CONDUCT.format(
                who="a person under the age of eighteen years"),
            TRAFFICKING_PURPOSE,
            "the case does not fall under paragraph 279.011(1)(a)",
        ],
        "(b) to imprisonment for a term of not more than fourteen years and "
        "to a minimum punishment of imprisonment for a term of five years, "
        "in any other case.",
        amounts=[("minimum term of imprisonment, years", 5, 1)],
        defLinks=EXPLOITS,
    ),
    R(
        "CC-279.011-2",
        "279.011(2)",
        "279.011",
        "definition",
        "the Act",
        "No consent to the activity that forms the subject-matter of a charge "
        "under s. 279.011(1) is valid. Gap: consent (case law).",
        [],
        "(2) No consent to the activity that forms the subject-matter of a "
        "charge under subsection (1) is valid.",
    ),
    # ---------------- s. 279.02: material benefit ----------------
    R(
        "CC-279.02-1",
        "279.02(1)",
        "279.02",
        "prohibition",
        "every person",
        "Every person who receives a financial or other material benefit, "
        "knowing that it is obtained by or derived directly or indirectly "
        "from the commission of an offence under s. 279.01(1), is guilty of "
        "an indictable offence and liable to imprisonment for not more than "
        "10 years, or of an offence punishable on summary conviction. Gaps: "
        "financial or other material benefit (no statutory "
        "definition); the knowledge element lives in case law." + DEBT,
        [
            "the person receives a financial or other material benefit",
            "the person knows that it is obtained by or derived directly or "
            "indirectly from the commission of an offence under s. 279.01(1)",
        ],
        "(1) Every person who receives a financial or other material "
        "benefit, knowing that it is obtained by or derived directly or "
        "indirectly from the commission of an offence under subsection "
        "279.01(1), is guilty of (a) an indictable offence and liable to "
        "imprisonment for a term of not more than 10 years; or (b) an "
        "offence punishable on summary conviction.",
    ),
    R(
        "CC-279.02-2",
        "279.02(2)",
        "279.02",
        "prohibition",
        "everyone",
        "Everyone who receives a financial or other material benefit, "
        "knowing that it is obtained by or derived directly or indirectly "
        "from the commission of an offence under s. 279.011(1), is guilty of "
        "an indictable offence and liable to imprisonment for not more than "
        "14 years, with a minimum punishment of imprisonment for two years. "
        "Gaps: financial or other material benefit (no statutory "
        "definition); the knowledge element lives in case law." + DEBT,
        [
            "the person receives a financial or other material benefit",
            "the person knows that it is obtained by or derived directly or "
            "indirectly from the commission of an offence under "
            "s. 279.011(1)",
        ],
        "(2) Everyone who receives a financial or other material benefit, "
        "knowing that it is obtained by or derived directly or indirectly "
        "from the commission of an offence under subsection 279.011(1), is "
        "guilty of an indictable offence and liable to imprisonment for a "
        "term of not more than 14 years and to a minimum punishment of "
        "imprisonment for a term of two years.",
        amounts=[("minimum term of imprisonment, years", 2, 1)],
    ),
    # ---------------- s. 279.03: withholding or destroying documents -------
    R(
        "CC-279.03-1",
        "279.03(1)",
        "279.03",
        "prohibition",
        "every person",
        "Every person who, for the purpose of committing or facilitating an "
        "offence under s. 279.01(1), conceals, removes, withholds or destroys "
        "any travel document that belongs to another person or any document "
        "that establishes or purports to establish another person's identity "
        "or immigration status, whether or not the document is of Canadian "
        "origin or is authentic, is guilty of an indictable offence and "
        "liable to imprisonment for not more than five years, or of an offence "
        "punishable on summary conviction. Gaps: travel "
        "document and identity or immigration status document (no statutory "
        "definition in the Code); the purpose element lives in case law. The "
        "French reads \u00ab d\u2019une personne \u00bb with no equivalent of "
        "\"another person\"; the conditions follow the English."
        + DEBT,
        [
            "the person conceals, removes, withholds or destroys any travel "
            "document that belongs to another person or any document that "
            "establishes or purports to establish another person's identity "
            "or immigration status, whether or not the document is of "
            "Canadian origin or is authentic",
            "the person acts for the purpose of committing or facilitating "
            "an offence under s. 279.01(1)",
        ],
        "(1) Every person who, for the purpose of committing or facilitating "
        "an offence under subsection 279.01(1), conceals, removes, withholds "
        "or destroys any travel document that belongs to another person or "
        "any document that establishes or purports to establish another "
        "person’s identity or immigration status — whether or not the "
        "document is of Canadian origin or is authentic — is guilty of (a) "
        "an indictable offence and liable to imprisonment for a term of not "
        "more than five years; or (b) an offence punishable on summary "
        "conviction.",
    ),
    R(
        "CC-279.03-2",
        "279.03(2)",
        "279.03",
        "prohibition",
        "everyone",
        "Everyone who, for the purpose of committing or facilitating an "
        "offence under s. 279.011(1), conceals, removes, withholds or "
        "destroys any travel document that belongs to another person or any "
        "document that establishes or purports to establish another person's "
        "identity or immigration status, whether or not the document is of "
        "Canadian origin or is authentic, is guilty of an indictable offence "
        "and liable to imprisonment for not more than 10 years, with a "
        "minimum punishment of imprisonment for one year. Gaps: travel "
        "document and identity or immigration status document (no statutory "
        "definition in the Code); the purpose element lives in case law. The "
        "French reads \u00ab d\u2019une personne \u00bb with no equivalent of "
        "\"another person\"; the conditions follow the English."
        + DEBT,
        [
            "the person conceals, removes, withholds or destroys any travel "
            "document that belongs to another person or any document that "
            "establishes or purports to establish another person's identity "
            "or immigration status, whether or not the document is of "
            "Canadian origin or is authentic",
            "the person acts for the purpose of committing or facilitating "
            "an offence under s. 279.011(1)",
        ],
        "(2) Everyone who, for the purpose of committing or facilitating an "
        "offence under subsection 279.011(1), conceals, removes, withholds "
        "or destroys any travel document that belongs to another person or "
        "any document that establishes or purports to establish another "
        "person’s identity or immigration status — whether or not the "
        "document is of Canadian origin or is authentic — is guilty of an "
        "indictable offence and liable to imprisonment for a term of not "
        "more than 10 years and to a minimum punishment of imprisonment for "
        "a term of one year.",
        amounts=[("minimum term of imprisonment, year", 1, 1)],
    ),
    # ---------------- s. 279.04: exploitation ----------------
    R(
        "CC-279.04-1",
        "279.04(1)",
        "279.04",
        "definition",
        "the Act",
        "For ss. 279.01 to 279.03, a person exploits another person if they "
        "cause them to provide, or offer to provide, labour or a service by "
        "engaging in conduct that, in all the circumstances, could "
        "reasonably be expected to cause the other person to believe that "
        "their safety or the safety of a person known to them would be "
        "threatened if they failed to provide, or offer to provide, the "
        "labour or service. Safety includes psychological safety "
        "(s. 279.04(4)). Gap: labour or service (no statutory definition)."
        + DEBT,
        [
            "the person causes the other person to provide, or offer to "
            "provide, labour or a service",
            "the person does so by engaging in conduct that, in all the "
            "circumstances, could reasonably be expected to cause the other "
            "person to believe that their safety or the safety of a person "
            "known to them would be threatened if they failed to provide, or "
            "offer to provide, the labour or service",
        ],
        "(1) For the purposes of sections 279.01 to 279.03, a person exploits "
        "another person if they cause them to provide, or offer to provide, "
        "labour or a service by engaging in conduct that, in all the "
        "circumstances, could reasonably be expected to cause the other "
        "person to believe that their safety or the safety of a person known "
        "to them would be threatened if they failed to provide, or offer to "
        "provide, the labour or service.",
        defLinks=["CC-279.04-4"],
    ),
    R(
        "CC-279.04-2",
        "279.04(2)",
        "279.04",
        "duty",
        "a court determining whether an accused exploits a complainant "
        "under s. 279.04(1)",
        "In determining whether an accused exploits a complainant under "
        "s. 279.04(1), the court must consider all the circumstances, "
        "including the nature of the relationship between the accused and "
        "the complainant and each of the following facts for which there is "
        "evidence: (a) force or another form of coercion used, threatened or "
        "attempted; (b) deception; (c) abuse of a position of trust, power "
        "or authority; (d) controlling or directive behaviour, including "
        "over finances, living conditions, appearance, communications, the "
        "labour or service, its advertising, or identity or immigration "
        "status documents; (e) degrading or humiliating behaviour; (e.1) "
        "violence used, threatened or attempted against any animal known to "
        "the complainant; (e.2) damage done, threatened or attempted, to the "
        "property of the complainant or of anyone known to them; (f) "
        "exposure to behaviour in (a) to (e.2) directed at another person; "
        "(g) an undue benefit received in relation to the labour or "
        "service; (h) the complainant's vulnerability, including because of "
        "age, mental or physical disability or personal circumstances such "
        "as the use of intoxicating substances, isolation, social or "
        "economic disadvantage, immigration status or any circumstance that "
        "has resulted or may result in victimization; and "
        "(i) manipulation by targeting the complainant's vulnerabilities. "
        "The list is not exhaustive (\"including\"); the provision does not "
        "say what weight any fact carries." + DEBT,
        [
            "the court is determining whether an accused exploits a "
            "complainant under s. 279.04(1)",
            "a fact listed in paragraphs (a) to (i) must be considered where "
            "there is evidence of it; the duty to consider all the "
            "circumstances, including the nature of the relationship between "
            "the accused and the complainant, does not depend on that "
            "evidence",
        ],
        "(2) In determining whether an accused exploits a complainant under "
        "subsection (1), the Court must consider all the circumstances, "
        "including the nature of the relationship between the accused and "
        "the complainant and all of the following facts with respect to "
        "which there is evidence:",
        defLinks=["CC-279.04-1"],
    ),
    R(
        "CC-279.04-3",
        "279.04(3)",
        "279.04",
        "definition",
        "the Act",
        "For ss. 279.01 to 279.03, a person also exploits another person if "
        "they cause them, by means of deception or the use or threat of "
        "force or of any other form of coercion, to have an organ or tissue "
        "removed. Gap: organ or tissue (no statutory definition)." + DEBT,
        [
            "the person causes the other person to have an organ or tissue "
            "removed",
            "the person does so by means of deception or the use or threat "
            "of force or of any other form of coercion",
        ],
        "(3) For the purposes of sections 279.01 to 279.03, a person "
        "exploits another person if they cause them, by means of deception "
        "or the use or threat of force or of any other form of coercion, to "
        "have an organ or tissue removed.",
    ),
    R(
        "CC-279.04-4",
        "279.04(4)",
        "279.04",
        "definition",
        "the Act",
        "For s. 279.04, and for greater certainty, a person's safety "
        "includes their psychological safety.",
        [],
        "(4) For the purposes of this section, and for greater certainty, a "
        "person’s safety includes their psychological safety.",
        overrides=[
            E(
                "forGreaterCertainty",
                "279.04(1)",
                "for greater certainty",
                "Clarifies that the safety referred to in the s. 279.04(1) "
                "meaning of exploits includes psychological safety.",
            )
        ],
    ),
]


PARENT_282_283 = (
    "the person is the parent, guardian or person having the lawful care "
    "or charge of a child under the age of 14 years"
)
TAKES_CHILD = (
    "the person takes, entices away, conceals, detains, receives or "
    "harbours that child"
)


def defence_edges(targets, words, note):
    out = []
    for i, t in enumerate(targets):
        out.append(E("exception", t, words, note if i == 0 else ""))
    return out


D2 = [
    # ---------------- s. 279.1: hostage taking ----------------
    R(
        "CC-279.1-1",
        "279.1(1)",
        "279.1",
        "definition",
        "the Act",
        "Everyone takes a person hostage who, with intent to induce any "
        "person other than the hostage, or any group of persons, or any "
        "state or international or intergovernmental organization, to commit "
        "or cause to be committed any act or omission as a condition, "
        "whether express or implied, of the release of the hostage, (a) "
        "confines, imprisons, forcibly seizes or detains that person, and "
        "(b) in any manner utters, conveys or causes any person to receive a "
        "threat that the death of, or bodily harm to, the hostage will be "
        "caused or that the confinement, imprisonment or detention of the "
        "hostage will be continued. Bodily harm (s. 2) is relied on by "
        "reference. Gaps: confines, imprisons, forcibly seizes and detains "
        "(case law); the intent element lives in case law. The French has no "
        "equivalent of \"other than the hostage\" or of \"causes any person "
        "to receive a threat\"; the conditions follow the English." + DEBT,
        [
            "the person confines, imprisons, forcibly seizes or detains "
            "another person",
            "the person in any manner utters, conveys or causes any person to "
            "receive a threat that the death of, or bodily harm to, the "
            "hostage will be caused or that the confinement, imprisonment or "
            "detention of the hostage will be continued",
            "the person intends to induce any person other than the hostage, "
            "or any group of persons or any state or international or "
            "intergovernmental organization, to commit or cause to be "
            "committed any act or omission as a condition, whether express "
            "or implied, of the release of the hostage",
        ],
        "(1) Everyone takes a person hostage who — with intent to induce any "
        "person, other than the hostage, or any group of persons or any "
        "state or international or intergovernmental organization to commit "
        "or cause to be committed any act or omission as a condition, "
        "whether express or implied, of the release of the hostage — (a) "
        "confines, imprisons, forcibly seizes or detains that person; and (b) "
        "in any manner utters, conveys or causes any person to receive a "
        "threat that the death of, or bodily harm to, the hostage will be "
        "caused or that the confinement, imprisonment or detention of the "
        "hostage will be continued.",
    ),
    R(
        "CC-279.1-2-a",
        "279.1(2)(a)",
        "279.1",
        "prohibition",
        "every person",
        "Every person who takes a person hostage is guilty of an indictable "
        "offence and, if a restricted firearm or prohibited firearm is used, "
        "or any firearm is used and the offence is committed for the benefit "
        "of, at the direction of, or in association with, a criminal "
        "organization, liable to imprisonment for life, with a minimum "
        "punishment of imprisonment for five years for a first offence and "
        "seven years for a second or subsequent offence. Firearm and "
        "criminal organization (s. 2) and restricted firearm and prohibited "
        "firearm (s. 84(1)) are relied on by reference." + DEBT,
        [
            "the person takes a person hostage",
            FIREARM_GANG,
        ],
        "(2) Every person who takes a person hostage is guilty of an "
        "indictable offence and liable (a) if a restricted firearm or "
        "prohibited firearm is used in the commission of the offence or if "
        "any firearm is used in the commission of the offence and the "
        "offence is committed for the benefit of, at the direction of, or in "
        "association with, a criminal organization, to imprisonment for life "
        "and to a minimum punishment of imprisonment for a term of (i) in "
        "the case of a first offence, five years, and (ii) in the case of a "
        "second or subsequent offence, seven years;",
        amounts=[
            ("minimum term of imprisonment, first offence, years", 5, 1),
            ("minimum term of imprisonment, second or subsequent offence, "
             "years", 7, 1),
        ],
        defLinks=["CC-279.1-1"] + SUBSEQ_2791,
    ),
    R(
        "CC-279.1-2-a.1",
        "279.1(2)(a.1)",
        "279.1",
        "prohibition",
        "every person",
        "In any other case where a firearm is used in the commission of the "
        "offence, a person who takes a person hostage is guilty of an "
        "indictable offence and liable to imprisonment for life, with a "
        "minimum punishment of imprisonment for four years." + DEBT,
        [
            "the person takes a person hostage",
            "a firearm is used in the commission of the offence",
            "the case does not fall under paragraph 279.1(2)(a)",
        ],
        "(a.1) in any other case where a firearm is used in the commission "
        "of the offence, to imprisonment for life and to a minimum punishment "
        "of imprisonment for a term of four years; and",
        amounts=[("minimum term of imprisonment, years", 4, 1)],
        defLinks=["CC-279.1-1"],
    ),
    R(
        "CC-279.1-2-b",
        "279.1(2)(b)",
        "279.1",
        "prohibition",
        "every person",
        "In any other case, a person who takes a person hostage is guilty of "
        "an indictable offence and liable to imprisonment for life, with no "
        "minimum punishment." + DEBT,
        [
            "the person takes a person hostage",
            "the case does not fall under paragraph 279.1(2)(a) or (a.1)",
        ],
        "(b) in any other case, to imprisonment for life.",
        defLinks=["CC-279.1-1"],
    ),
    earlier_offence_rule(
        "CC-279.1-2.1",
        "279.1(2.1)",
        "279.1",
        "s. 279.1(2)(a)",
        "(a) an offence under s. 279.1, (b) an offence under s. 85(1) or (2) "
        "or s. 244 or 244.2, or (c) an offence under s. 220, 236, 239, 272 or "
        "273, s. 279(1) or s. 344 or 346 if a firearm was used in its "
        "commission,",
        "(2.1) In determining, for the purpose of paragraph (2)(a), whether a "
        "convicted person has committed a second or subsequent offence, if "
        "the person was earlier convicted of any of the following offences, "
        "that offence is to be considered as an earlier offence: (a) an "
        "offence under this section; (b) an offence under subsection 85(1) "
        "or (2) or section 244 or 244.2; or (c) an offence under section 220, "
        "236, 239, 272 or 273, subsection 279(1) or section 344 or 346 if a "
        "firearm was used in the commission of the offence. However, an "
        "earlier offence shall not be taken into account if 10 years have "
        "elapsed between the day on which the person was convicted of the "
        "earlier offence and the day on which the person was convicted of "
        "the offence for which sentence is being imposed, not taking into "
        "account any time in custody.",
    ),
    sequence_rule(
        "CC-279.1-2.2",
        "279.1(2.2)",
        "279.1",
        "s. 279.1(2.1)",
        "(2.2) For the purposes of subsection (2.1), the only question to be "
        "considered is the sequence of convictions and no consideration "
        "shall be given to the sequence of commission of offences or whether "
        "any offence occurred before or after any conviction.",
    ),
    # ---------------- ss. 280 to 283: abduction ----------------
    R(
        "CC-280-1",
        "280(1)",
        "280",
        "prohibition",
        "every person",
        "Every person who, without lawful authority, takes or causes to be "
        "taken a person under the age of 16 years out of the possession of "
        "and against the will of the parent or guardian of that person, or "
        "of any other person who has the lawful care or charge of that "
        "person, is guilty of an indictable offence and liable to "
        "imprisonment for not more than five years, or of an offence "
        "punishable on summary conviction. Gaps: lawful authority, "
        "possession, and lawful care or charge (no statutory definition)."
        + DEBT,
        [
            "the person takes or causes to be taken a person under the age "
            "of 16 years out of the possession of the parent or guardian of "
            "that person or of any other person who has the lawful care or "
            "charge of that person",
            "the taking is against the will of that parent, guardian or "
            "other person",
            "the person acts without lawful authority",
        ],
        "(1) Every person who, without lawful authority, takes or causes to "
        "be taken a person under the age of 16 years out of the possession "
        "of and against the will of the parent or guardian of that person or "
        "of any other person who has the lawful care or charge of that "
        "person is guilty of (a) an indictable offence and liable to "
        "imprisonment for a term of not more than five years; or (b) an "
        "offence punishable on summary conviction.",
        defLinks=GUARDIAN,
    ),
    R(
        "CC-280-2",
        "280(2)",
        "280",
        "definition",
        "the Act",
        "In ss. 280 to 283, guardian includes any person who has in law or "
        "in fact the custody or control of another person. The definition "
        "is inclusive.",
        [],
        "(2) In this section and sections 281 to 283, guardian includes any "
        "person who has in law or in fact the custody or control of another "
        "person.",
    ),
    R(
        "CC-281",
        "281",
        "281",
        "prohibition",
        "every person",
        "Every person who, not being the parent, guardian or person having "
        "the lawful care or charge of a person under the age of 14 years, "
        "unlawfully takes, entices away, conceals, detains, receives or "
        "harbours that person with intent to deprive a parent or guardian, "
        "or any other person who has the lawful care or charge of that "
        "person, of the possession of that person is guilty of an indictable "
        "offence and liable to imprisonment for not more than 10 years, or "
        "of an offence punishable on summary conviction. Gaps: unlawfully, "
        "possession, and lawful care or charge (no statutory definition); "
        "the intent element lives in case law. The French has no equivalent "
        "of \"unlawfully\"; the condition follows the English." + DEBT,
        [
            "the person is not the parent, guardian or person having the "
            "lawful care or charge of a person under the age of 14 years",
            "the person unlawfully takes, entices away, conceals, detains, "
            "receives or harbours that person",
            "the person intends to deprive a parent or guardian, or any other "
            "person who has the lawful care or charge of that person, of the "
            "possession of that person",
        ],
        "Every person who, not being the parent, guardian or person having "
        "the lawful care or charge of a person under the age of 14 years, "
        "unlawfully takes, entices away, conceals, detains, receives or "
        "harbours that person with intent to deprive a parent or guardian, "
        "or any other person who has the lawful care or charge of that "
        "person, of the possession of that person is guilty of (a) an "
        "indictable offence and liable to imprisonment for a term of not "
        "more than 10 years; or (b) an offence punishable on summary "
        "conviction.",
        defLinks=GUARDIAN,
    ),
    R(
        "CC-282-1",
        "282(1)",
        "282",
        "prohibition",
        "every one who is the parent, guardian or person having the lawful "
        "care or charge of a child under the age of 14 years",
        "Every one who, being the parent, guardian or person having the "
        "lawful care or charge of a child under the age of 14 years, takes, "
        "entices away, conceals, detains, receives or harbours that child, in "
        "contravention of a custody order or a parenting order made by a "
        "court anywhere in Canada, with intent to deprive a parent or "
        "guardian, or any other person who has the lawful care or charge of "
        "that child, of the possession of that child is guilty of an "
        "indictable offence and liable to imprisonment for not more than ten "
        "years, or of an offence punishable on summary conviction. Gaps: "
        "custody order and parenting order (made under federal or provincial "
        "family law, not defined in the Code), possession, and lawful care or "
        "charge (no statutory definition); the intent element lives in case "
        "law." + DEBT,
        [
            PARENT_282_283,
            TAKES_CHILD,
            "the taking or other conduct contravenes a custody order or a "
            "parenting order made by a court anywhere in Canada",
            "the person intends to deprive a parent or guardian, or any other "
            "person who has the lawful care or charge of that child, of the "
            "possession of that child",
        ],
        "(1) Every one who, being the parent, guardian or person having the "
        "lawful care or charge of a child under the age of 14 years, takes, "
        "entices away, conceals, detains, receives or harbours that child, "
        "in contravention of a custody order or a parenting order made by a "
        "court anywhere in Canada, with intent to deprive a parent or "
        "guardian, or any other person who has the lawful care or charge of "
        "that child, of the possession of that child is guilty of (a) an "
        "indictable offence and is liable to imprisonment for a term not "
        "exceeding ten years; or (b) an offence punishable on summary "
        "conviction.",
        defLinks=GUARDIAN,
    ),
    R(
        "CC-282-2",
        "282(2)",
        "282",
        "power",
        "a court trying a count that charges an offence under s. 282(1)",
        "If a count charges an offence under s. 282(1) and the offence is not "
        "proven only because the accused did not believe that there was a "
        "valid custody order or parenting order, but the evidence does prove "
        "an offence under s. 283, the accused may be convicted of an offence "
        "under s. 283." + DEBT,
        [
            "a count charges an offence under s. 282(1)",
            "the offence is not proven only because the accused did not "
            "believe that there was a valid custody order or parenting order",
            "the evidence proves an offence under s. 283",
        ],
        "(2) If a count charges an offence under subsection (1) and the "
        "offence is not proven only because the accused did not believe that "
        "there was a valid custody order or parenting order but the evidence "
        "does prove an offence under section 283, the accused may be "
        "convicted of an offence under that section.",
    ),
    R(
        "CC-283-1",
        "283(1)",
        "283",
        "prohibition",
        "everyone who is the parent, guardian or person having the lawful "
        "care or charge of a child under the age of 14 years",
        "Everyone who, being the parent, guardian or person having the "
        "lawful care or charge of a child under the age of 14 years, takes, "
        "entices away, conceals, detains, receives or harbours that child, "
        "whether or not there is a custody or parenting order referred to in "
        "s. 282(1) in respect of the child, with intent to deprive a parent, "
        "guardian or any other person who has the lawful care or charge of "
        "that child of the possession of that child, is guilty of an "
        "indictable offence and liable to imprisonment for not more than ten "
        "years, or of an offence punishable on summary conviction. "
        "Proceedings need the Attorney General's consent (s. 283(2)). Gaps: "
        "possession, and lawful care or charge (no statutory definition); the "
        "intent element lives in case law." + DEBT,
        [
            PARENT_282_283,
            TAKES_CHILD,
            "the person intends to deprive a parent, guardian or any other "
            "person who has the lawful care or charge of that child of the "
            "possession of that child",
        ],
        "(1) Everyone who, being the parent, guardian or person having the "
        "lawful care or charge of a child under the age of 14 years, takes, "
        "entices away, conceals, detains, receives or harbours that child, "
        "whether or not there is an order referred to in subsection 282(1) "
        "in respect of the child , with intent to deprive a parent, guardian "
        "or any other person who has the lawful care or charge of that "
        "child, of the possession of that child, is guilty of (a) an "
        "indictable offence and is liable to imprisonment for a term not "
        "exceeding ten years; or (b) an offence punishable on summary "
        "conviction.",
        defLinks=GUARDIAN,
    ),
    R(
        "CC-283-2",
        "283(2)",
        "283",
        "prohibition",
        "a person commencing proceedings under s. 283(1)",
        "No proceedings may be commenced under s. 283(1) without the consent "
        "of the Attorney General or counsel instructed by the Attorney "
        "General for that purpose. Attorney General (s. 2) is relied on by "
        "reference." + DEBT,
        [
            "proceedings are to be commenced under s. 283(1)",
            "the Attorney General, or counsel instructed by the Attorney "
            "General for that purpose, has not consented",
        ],
        "(2) No proceedings may be commenced under subsection (1) without "
        "the consent of the Attorney General or counsel instructed by him "
        "for that purpose.",
    ),
    # ---------------- ss. 284 to 286: defences ----------------
    R(
        "CC-284",
        "284",
        "284",
        "exemption",
        "a person charged with an offence under ss. 281 to 283",
        "No one is found guilty of an offence under ss. 281 to 283 if they "
        "establish that the taking, enticing away, concealing, detaining, "
        "receiving or harbouring of any young person was done with the "
        "consent of the parent, guardian or other person having the lawful "
        "possession, care or charge of that young person. The accused bears "
        "the burden (\"if he establishes\"). Gap: young person (not defined "
        "in English; the French reads \u00ab la personne \u00e2g\u00e9e de moins "
        "de quatorze ans \u00bb). Guardian here is outside the s. 280(2) "
        "definition, which reaches only ss. 280 to 283. The French has no "
        "equivalent of \"lawful possession\"; the condition follows the "
        "English. Gaps: lawful possession, care or charge (no statutory "
        "definition)." + DEBT,
        [
            "the person is charged with an offence under s. 281, 282 or 283",
            "the person establishes that the taking, enticing away, "
            "concealing, detaining, receiving or harbouring of the young "
            "person was done with the consent of the parent, guardian or "
            "other person having the lawful possession, care or charge of "
            "that young person",
        ],
        "No one shall be found guilty of an offence under sections 281 to "
        "283 if he establishes that the taking, enticing away, concealing, "
        "detaining, receiving or harbouring of any young person was done "
        "with the consent of the parent, guardian or other person having the "
        "lawful possession, care or charge of that young person.",
        overrides=defence_edges(
            ["281", "282(1)", "283(1)"],
            "No one shall be found guilty of an offence under sections 281 "
            "to 283",
            "The consent defence takes the conduct out of each abduction "
            "offence in ss. 281 to 283 (not s. 280).",
        ),
    ),
    R(
        "CC-285",
        "285",
        "285",
        "exemption",
        "a person charged with an offence under ss. 280 to 283",
        "No one is found guilty of an offence under ss. 280 to 283 if the "
        "court is satisfied that the taking, enticing away, concealing, "
        "detaining, receiving or harbouring of any young person was "
        "necessary to protect the young person from danger of imminent harm, "
        "or if the person charged was escaping from danger of imminent harm. "
        "Gaps: young person and imminent harm (no statutory definition)."
        + DEBT,
        [
            "the person is charged with an offence under s. 280, 281, 282 or "
            "283",
            "either the court is satisfied that the taking, enticing away, "
            "concealing, detaining, receiving or harbouring of the young "
            "person was necessary to protect the young person from danger of "
            "imminent harm, or the person charged with the offence was "
            "escaping from danger of imminent harm",
        ],
        "No one shall be found guilty of an offence under sections 280 to "
        "283 if the court is satisfied that the taking, enticing away, "
        "concealing, detaining, receiving or harbouring of any young person "
        "was necessary to protect the young person from danger of imminent "
        "harm or if the person charged with the offence was escaping from "
        "danger of imminent harm.",
        overrides=defence_edges(
            ["280(1)", "281", "282(1)", "283(1)"],
            "No one shall be found guilty of an offence under sections 280 "
            "to 283",
            "The imminent harm defence takes the conduct out of each "
            "abduction offence in ss. 280 to 283.",
        ),
    ),
    R(
        "CC-286",
        "286",
        "286",
        "definition",
        "the Act",
        "In proceedings in respect of an offence under ss. 280 to 283, it is "
        "not a defence to any charge that a young person consented to or "
        "suggested any conduct of the accused. Gap: young person (not "
        "defined for this Part).",
        [],
        "In proceedings in respect of an offence under sections 280 to 283, "
        "it is not a defence to any charge that a young person consented to "
        "or suggested any conduct of the accused.",
    ),
]


DATA = D1 + D2

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-279-1.2", "an earlier offence", "deeming"),
    ("CC-279.1-2.1", "an earlier offence", "deeming"),
    ("CC-279.04-4", "279.04(1)", "forGreaterCertainty"),
    ("CC-284", "281", "exception"),
    ("CC-285", "280(1)", "exception"),
    ("CC-285", "283(1)", "exception"),
]


# Pre-drafting golden cases fixed from the provision text before the draft
# was run (13 Dec 2026). See notes golden.md and claim #963.
GOLDEN = [
    (
        "golden_279_kidnapping_tiers_and_minimums",
        '(rule_CC_279_1_1_a.amounts.map (·.2) = [⟨5, 1⟩, ⟨7, 1⟩] && '
        'rule_CC_279_1_1_a_1.amounts.map (·.2) = [⟨4, 1⟩] && '
        'rule_CC_279_1_1_a_2.amounts.map (·.2) = [⟨5, 1⟩] && '
        'rule_CC_279_1_1_b.amounts.isEmpty && '
        '[rule_CC_279_1_1_a, rule_CC_279_1_1_a_1, rule_CC_279_1_1_a_2, '
        'rule_CC_279_1_1_b].all (·.kind == .penalty)) = true',
    ),
    (
        "golden_trafficking_minimums_adult_and_minor",
        '(rule_CC_279_01_1_a.amounts.map (·.2) = [⟨5, 1⟩] && '
        'rule_CC_279_01_1_b.amounts.map (·.2) = [⟨4, 1⟩] && '
        'rule_CC_279_011_1_a.amounts.map (·.2) = [⟨6, 1⟩] && '
        'rule_CC_279_011_1_b.amounts.map (·.2) = [⟨5, 1⟩] && '
        '[rule_CC_279_01_1_a, rule_CC_279_01_1_b, rule_CC_279_011_1_a, '
        'rule_CC_279_011_1_b].all (·.kind == .prohibition)) = true',
    ),
    (
        "golden_earlier_offences_are_deemed_not_encoded",
        '(edgeExists rules "CC-279-1.2" "an earlier offence" .deeming && '
        'edgeExists rules "CC-279.1-2.1" "an earlier offence" .deeming && '
        'rule_CC_279_1_2.overrides.all (fun o => !o.targetEncoded) && '
        'rule_CC_279_1_2_1.overrides.all (fun o => !o.targetEncoded) && '
        'rule_CC_279_1_1_a.defLinks == ["CC-279-1.2", "CC-279-1.3"] && '
        '(["CC-279.1-2.1", "CC-279.1-2.2"].all (fun i => '
        'rule_CC_279_1_2_a.defLinks.contains i))) = true',
    ),
    (
        "golden_exploitation_defined_once_for_trafficking",
        '([rule_CC_279_04_1, rule_CC_279_04_3, rule_CC_279_04_4].all '
        '(·.kind == .definition) && '
        '[rule_CC_279_01_1_a, rule_CC_279_01_1_b, rule_CC_279_011_1_a, '
        'rule_CC_279_011_1_b, rule_CC_279_01_3].all (fun r => '
        'r.defLinks == ["CC-279.04-1", "CC-279.04-3"]) && '
        'edgeExists rules "CC-279.04-4" "279.04(1)" .forGreaterCertainty && '
        'rule_CC_279_04_4.overrides.all (·.targetEncoded)) = true',
    ),
    (
        "golden_abduction_defences_reach_every_tier",
        '(rule_CC_284.kind == .exemption && rule_CC_285.kind == .exemption && '
        '["281", "282(1)", "283(1)"].all (fun t => '
        'edgeExists rules "CC-284" t .exception && '
        'edgeExists rules "CC-285" t .exception) && '
        'edgeExists rules "CC-285" "280(1)" .exception && '
        '!(edgeExists rules "CC-284" "280(1)" .exception) && '
        'rule_CC_284.overrides.length == 3 && '
        'rule_CC_285.overrides.length == 4 && '
        'rule_CC_284.overrides.all (·.targetEncoded) && '
        'rule_CC_285.overrides.all (·.targetEncoded) && '
        'rule_CC_286.kind == .definition) = true',
    ),
    (
        "golden_guardian_reaches_280_to_283",
        '(rule_CC_280_2.kind == .definition && '
        '[rule_CC_280_1, rule_CC_281, rule_CC_282_1, rule_CC_283_1].all '
        '(fun r => r.defLinks == ["CC-280-2"])) = true',
    ),
]


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {1: "one", 2: "two", 4: "four", 5: "five", 6: "six", 7: "seven", 10: "ten", 14: "fourteen"}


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


CC_KTA_CONDS = {
    'CC-279-1': '.and (.fact .kidnapsPerson) (.or (.fact .intentToConfineOrImprisonAgainstWill) (.or (.fact .intentToUnlawfullySendOrTransportOutOfCanadaAgainstWill) (.fact .intentToHoldForRansomOrServiceAgainstWill)))',
    'CC-279-1.1-a': '.and (.fact .committedS279_1Kidnapping) (.or (.fact .restrictedOrProhibitedFirearmUsed) (.and (.fact .anyFirearmUsed) (.fact .committedForBenefitDirectionOrAssociationWithCriminalOrg)))',
    'CC-279-1.1-a.1': '.and (.fact .committedS279_1Kidnapping) (.and (.fact .anyFirearmUsed) (.and (.not (.fact .restrictedOrProhibitedFirearmUsed)) (.not (.fact .committedForBenefitDirectionOrAssociationWithCriminalOrg))))',
    'CC-279-1.1-a.2': '.and (.fact .committedS279_1Kidnapping) (.and (.victimAgeUnder 16) (.not (.fact .offenderIsParentGuardianOrLawfulCaregiverForS279)))',
    'CC-279-1.1-b': '.and (.fact .committedS279_1Kidnapping) (.and (.not (.fact .anyFirearmUsed)) (.and (.not (.fact .restrictedOrProhibitedFirearmUsed)) (.not (.victimAgeUnder 16))))',
    'CC-279-1.2': '.and (.or (.fact .earlierConvictionUnderS279_1) (.or (.fact .earlierConvictionUnderS85_1_2_Or_S244_Or_S244_2) (.and (.fact .earlierConvictionUnderS220_236_239_272_273_279pt1_344_Or_346) (.fact .firearmUsedInEarlierPredicateOffence)))) (.yearsElapsedNonCustodyUnder 10)',
    'CC-279-1.21': '.fact .courtImposingSentenceUnderS279_1_1_a_2',
    'CC-279-2': '.and (.fact .confinesImprisonsOrForciblySeizesAnotherPerson) (.not (.fact .actsWithLawfulAuthority))',
    'CC-279.01-1-a': '.and (.and (.fact .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements) (.fact .actsForPurposeOfExploitingOrFacilitatingExploitation)) (.or (.fact .kidnapsVictimDuringOffence) (.or (.fact .commitsAggravatedAssaultAgainstVictimDuringOffence) (.or (.fact .commitsAggravatedSexualAssaultAgainstVictimDuringOffence) (.fact .causesDeathToVictimDuringOffence))))',
    'CC-279.01-1-b': '.and (.and (.fact .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements) (.fact .actsForPurposeOfExploitingOrFacilitatingExploitation)) (.not (.or (.fact .kidnapsVictimDuringOffence) (.or (.fact .commitsAggravatedAssaultAgainstVictimDuringOffence) (.or (.fact .commitsAggravatedSexualAssaultAgainstVictimDuringOffence) (.fact .causesDeathToVictimDuringOffence)))))',
    'CC-279.01-3': '.and (.fact .evidenceNonExploitedPersonLivesWithOrHabituallyInCompanyOfExploitedPerson) (.not (.fact .evidenceToTheContraryPresent))',
    'CC-279.011-1-a': '.and (.and (.fact .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements) (.fact .actsForPurposeOfExploitingOrFacilitatingExploitation)) (.and (.victimAgeUnder 18) (.or (.fact .kidnapsVictimDuringOffence) (.or (.fact .commitsAggravatedAssaultAgainstVictimDuringOffence) (.or (.fact .commitsAggravatedSexualAssaultAgainstVictimDuringOffence) (.fact .causesDeathToVictimDuringOffence)))))',
    'CC-279.011-1-b': '.and (.and (.fact .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements) (.fact .actsForPurposeOfExploitingOrFacilitatingExploitation)) (.and (.victimAgeUnder 18) (.not (.or (.fact .kidnapsVictimDuringOffence) (.or (.fact .commitsAggravatedAssaultAgainstVictimDuringOffence) (.or (.fact .commitsAggravatedSexualAssaultAgainstVictimDuringOffence) (.fact .causesDeathToVictimDuringOffence))))))',
    'CC-279.02-1': '.and (.fact .receivesFinancialOrOtherMaterialBenefit) (.fact .knowsBenefitDerivedFromS279_01_1Offence)',
    'CC-279.02-2': '.and (.fact .receivesFinancialOrOtherMaterialBenefit) (.fact .knowsBenefitDerivedFromS279_011_1Offence)',
    'CC-279.03-1': '.and (.fact .concealsRemovesWithholdsOrDestroysAnotherPersonsTravelOrIdentityDocument) (.fact .actsForPurposeOfCommittingOrFacilitatingS279_01_1Offence)',
    'CC-279.03-2': '.and (.fact .concealsRemovesWithholdsOrDestroysAnotherPersonsTravelOrIdentityDocument) (.fact .actsForPurposeOfCommittingOrFacilitatingS279_011_1Offence)',
    'CC-279.04-1': '.and (.fact .causesOtherPersonToProvideOrOfferLabourOrService) (.fact .conductCouldReasonablyCauseBeliefSafetyOfPersonOrKnownPersonThreatened)',
    'CC-279.04-2': '.fact .courtDeterminingWhetherAccusedExploitsComplainantUnderS279_04_1',
    'CC-279.04-3': '.and (.fact .causesOtherPersonToHaveOrganOrTissueRemoved) (.or (.fact .byDeception) (.fact .byUseOrThreatOfForceOrOtherCoercion))',
    'CC-279.1-1': '.and (.fact .confinesImprisonsForciblySeizesOrDetainsAnotherPerson) (.and (.or (.fact .threatensDeathOrBodilyHarmToHostage) (.fact .threatensContinuedConfinementImprisonmentOrDetentionOfHostage)) (.fact .intentToInduceThirdPartyGroupStateOrIntlOrgActOrOmissionAsReleaseCondition))',
    'CC-279.1-2-a': '.and (.fact .takesPersonHostage) (.or (.fact .restrictedOrProhibitedFirearmUsed) (.and (.fact .anyFirearmUsed) (.fact .committedForBenefitDirectionOrAssociationWithCriminalOrg)))',
    'CC-279.1-2-a.1': '.and (.fact .takesPersonHostage) (.and (.fact .anyFirearmUsed) (.and (.not (.fact .restrictedOrProhibitedFirearmUsed)) (.not (.fact .committedForBenefitDirectionOrAssociationWithCriminalOrg))))',
    'CC-279.1-2-b': '.and (.fact .takesPersonHostage) (.and (.not (.fact .anyFirearmUsed)) (.not (.fact .restrictedOrProhibitedFirearmUsed)))',
    'CC-279.1-2.1': '.and (.or (.fact .earlierConvictionUnderS279pt1) (.or (.fact .earlierConvictionUnderS85_1_2_Or_S244_Or_S244_2) (.and (.fact .earlierConvictionUnderS220_236_239_272_273_279_1_344_Or_346) (.fact .firearmUsedInEarlierPredicateOffence)))) (.yearsElapsedNonCustodyUnder 10)',
    'CC-280-1': '.and (.victimAgeUnder 16) (.and (.fact .takesOrCausesTakenOutOfPossessionOfParentGuardianOrCaregiver) (.and (.fact .takingIsAgainstWillOfParentGuardianOrCaregiver) (.not (.fact .actsWithLawfulAuthority))))',
    'CC-281': '.and (.not (.fact .offenderIsParentGuardianOrLawfulCaregiverS281To283)) (.and (.victimAgeUnder 14) (.and (.fact .unlawfullyTakesEnticesConcealsDetainsReceivesOrHarboursChild) (.fact .intentToDepriveParentGuardianOrCaregiverOfPossession)))',
    'CC-282-1': '.and (.fact .offenderIsParentGuardianOrLawfulCaregiverS281To283) (.and (.victimAgeUnder 14) (.and (.fact .takesEnticesConcealsDetainsReceivesOrHarboursChild) (.and (.fact .contravenesCanadianCustodyOrParentingOrder) (.fact .intentToDepriveParentGuardianOrCaregiverOfPossession))))',
    'CC-282-2': '.and (.fact .countChargesS282_1Offence) (.and (.fact .s282_1NotProvenOnlyBecauseAccusedDidNotBelieveValidOrder) (.fact .evidenceProvesS283Offence))',
    'CC-283-1': '.and (.fact .offenderIsParentGuardianOrLawfulCaregiverS281To283) (.and (.victimAgeUnder 14) (.and (.fact .takesEnticesConcealsDetainsReceivesOrHarboursChild) (.fact .intentToDepriveParentGuardianOrCaregiverOfPossession)))',
    'CC-283-2': '.and (.fact .proceedingsToBeCommencedUnderS283_1) (.not (.fact .attorneyGeneralOrInstructedCounselConsented))',
    'CC-284': '.and (.or (.fact .chargedUnderS281) (.or (.fact .chargedUnderS282) (.fact .chargedUnderS283))) (.fact .accusedEstablishesConsentOfParentGuardianOrLawfulCaregiver)',
    'CC-285': '.and (.or (.fact .chargedUnderS280) (.or (.fact .chargedUnderS281) (.or (.fact .chargedUnderS282) (.fact .chargedUnderS283)))) (.or (.fact .courtSatisfiedNecessaryToProtectYoungPersonFromImminentHarm) (.fact .accusedEscapingFromDangerOfImminentHarm))',
}

LIFT_WITNESSES = [
    ('lift_CC_279_1_pos_1', 'rule_CC_279_1', '{ facts := [.intentToConfineOrImprisonAgainstWill, .kidnapsPerson] }', 'true'),
    ('lift_CC_279_1_neg_2', 'rule_CC_279_1', '{ facts := [.intentToConfineOrImprisonAgainstWill] }', 'false'),
    ('lift_CC_279_1_pos_3', 'rule_CC_279_1', '{ facts := [.intentToUnlawfullySendOrTransportOutOfCanadaAgainstWill, .kidnapsPerson] }', 'true'),
    ('lift_CC_279_1_pos_4', 'rule_CC_279_1', '{ facts := [.intentToHoldForRansomOrServiceAgainstWill, .kidnapsPerson] }', 'true'),
    ('lift_CC_279_1_neg_5', 'rule_CC_279_1', '{ facts := [.kidnapsPerson] }', 'false'),
    ('lift_CC_279_1_1_a_pos_1', 'rule_CC_279_1_1_a', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .committedS279_1Kidnapping, .restrictedOrProhibitedFirearmUsed] }', 'true'),
    ('lift_CC_279_1_1_a_neg_2', 'rule_CC_279_1_1_a', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .restrictedOrProhibitedFirearmUsed] }', 'false'),
    ('lift_CC_279_1_1_a_neg_3', 'rule_CC_279_1_1_a', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .committedS279_1Kidnapping] }', 'false'),
    ('lift_CC_279_1_1_a_pos_4', 'rule_CC_279_1_1_a', '{ facts := [.anyFirearmUsed, .committedForBenefitDirectionOrAssociationWithCriminalOrg, .committedS279_1Kidnapping] }', 'true'),
    ('lift_CC_279_1_1_a_neg_5', 'rule_CC_279_1_1_a', '{ facts := [.anyFirearmUsed, .committedS279_1Kidnapping] }', 'false'),
    ('lift_CC_279_1_1_a_1_pos_1', 'rule_CC_279_1_1_a_1', '{ facts := [.anyFirearmUsed, .committedS279_1Kidnapping] }', 'true'),
    ('lift_CC_279_1_1_a_1_neg_2', 'rule_CC_279_1_1_a_1', '{ facts := [.anyFirearmUsed] }', 'false'),
    ('lift_CC_279_1_1_a_1_neg_3', 'rule_CC_279_1_1_a_1', '{ facts := [.anyFirearmUsed, .committedS279_1Kidnapping, .restrictedOrProhibitedFirearmUsed] }', 'false'),
    ('lift_CC_279_1_1_a_1_neg_4', 'rule_CC_279_1_1_a_1', '{ facts := [.committedS279_1Kidnapping] }', 'false'),
    ('lift_CC_279_1_1_a_1_neg_5', 'rule_CC_279_1_1_a_1', '{ facts := [.anyFirearmUsed, .committedForBenefitDirectionOrAssociationWithCriminalOrg, .committedS279_1Kidnapping] }', 'false'),
    ('lift_CC_279_1_1_a_2_pos_1', 'rule_CC_279_1_1_a_2', '{ facts := [.committedS279_1Kidnapping], victimAgeYears := 15 }', 'true'),
    ('lift_CC_279_1_1_a_2_neg_2', 'rule_CC_279_1_1_a_2', '{ facts := [], victimAgeYears := 15 }', 'false'),
    ('lift_CC_279_1_1_a_2_neg_3', 'rule_CC_279_1_1_a_2', '{ facts := [.committedS279_1Kidnapping], victimAgeYears := 16 }', 'false'),
    ('lift_CC_279_1_1_a_2_neg_4', 'rule_CC_279_1_1_a_2', '{ facts := [.committedS279_1Kidnapping, .offenderIsParentGuardianOrLawfulCaregiverForS279], victimAgeYears := 15 }', 'false'),
    ('lift_CC_279_1_1_b_pos_1', 'rule_CC_279_1_1_b', '{ facts := [.committedS279_1Kidnapping], victimAgeYears := 16 }', 'true'),
    ('lift_CC_279_1_1_b_neg_2', 'rule_CC_279_1_1_b', '{ facts := [], victimAgeYears := 16 }', 'false'),
    ('lift_CC_279_1_1_b_neg_3', 'rule_CC_279_1_1_b', '{ facts := [.committedS279_1Kidnapping], victimAgeYears := 15 }', 'false'),
    ('lift_CC_279_1_1_b_neg_4', 'rule_CC_279_1_1_b', '{ facts := [.anyFirearmUsed, .committedS279_1Kidnapping], victimAgeYears := 16 }', 'false'),
    ('lift_CC_279_1_1_b_neg_5', 'rule_CC_279_1_1_b', '{ facts := [.committedS279_1Kidnapping, .restrictedOrProhibitedFirearmUsed], victimAgeYears := 16 }', 'false'),
    ('lift_CC_279_1_1_b_neg_6', 'rule_CC_279_1_1_b', '{ facts := [.committedS279_1Kidnapping, .offenderIsParentGuardianOrLawfulCaregiverForS279], victimAgeYears := 15 }', 'false'),
    ('lift_CC_279_1_2_pos_1', 'rule_CC_279_1_2', '{ facts := [.earlierConvictionUnderS279_1, .firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_279_1_2_neg_2', 'rule_CC_279_1_2', '{ facts := [.firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 9 }', 'false'),
    ('lift_CC_279_1_2_pos_3', 'rule_CC_279_1_2', '{ facts := [.earlierConvictionUnderS220_236_239_272_273_279pt1_344_Or_346, .firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_279_1_2_neg_4', 'rule_CC_279_1_2', '{ facts := [.earlierConvictionUnderS279_1, .firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 10 }', 'false'),
    ('lift_CC_279_1_2_pos_5', 'rule_CC_279_1_2', '{ facts := [.earlierConvictionUnderS85_1_2_Or_S244_Or_S244_2, .firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_279_1_2_neg_6', 'rule_CC_279_1_2', '{ facts := [.earlierConvictionUnderS220_236_239_272_273_279pt1_344_Or_346], yearsElapsedNonCustody := 9 }', 'false'),
    ('lift_CC_279_1_2_pos_7', 'rule_CC_279_1_2', '{ facts := [.earlierConvictionUnderS279_1], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_279_1_2_pos_8', 'rule_CC_279_1_2', '{ facts := [.earlierConvictionUnderS85_1_2_Or_S244_Or_S244_2], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_279_1_21_pos_1', 'rule_CC_279_1_21', '{ facts := [.courtImposingSentenceUnderS279_1_1_a_2] }', 'true'),
    ('lift_CC_279_1_21_neg_2', 'rule_CC_279_1_21', '{ facts := [] }', 'false'),
    ('lift_CC_279_2_pos_1', 'rule_CC_279_2', '{ facts := [.confinesImprisonsOrForciblySeizesAnotherPerson] }', 'true'),
    ('lift_CC_279_2_neg_2', 'rule_CC_279_2', '{ facts := [] }', 'false'),
    ('lift_CC_279_2_neg_3', 'rule_CC_279_2', '{ facts := [.actsWithLawfulAuthority, .confinesImprisonsOrForciblySeizesAnotherPerson] }', 'false'),
    ('lift_CC_279_01_1_a_pos_1', 'rule_CC_279_01_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .kidnapsVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'true'),
    ('lift_CC_279_01_1_a_neg_2', 'rule_CC_279_01_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .kidnapsVictimDuringOffence] }', 'false'),
    ('lift_CC_279_01_1_a_pos_3', 'rule_CC_279_01_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .commitsAggravatedSexualAssaultAgainstVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'true'),
    ('lift_CC_279_01_1_a_neg_4', 'rule_CC_279_01_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'false'),
    ('lift_CC_279_01_1_a_pos_5', 'rule_CC_279_01_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .commitsAggravatedAssaultAgainstVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'true'),
    ('lift_CC_279_01_1_a_pos_6', 'rule_CC_279_01_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .causesDeathToVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'true'),
    ('lift_CC_279_01_1_a_neg_7', 'rule_CC_279_01_1_a', '{ facts := [.kidnapsVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'false'),
    ('lift_CC_279_01_1_b_pos_1', 'rule_CC_279_01_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'true'),
    ('lift_CC_279_01_1_b_neg_2', 'rule_CC_279_01_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation] }', 'false'),
    ('lift_CC_279_01_1_b_neg_3', 'rule_CC_279_01_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .commitsAggravatedSexualAssaultAgainstVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'false'),
    ('lift_CC_279_01_1_b_neg_4', 'rule_CC_279_01_1_b', '{ facts := [.recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'false'),
    ('lift_CC_279_01_1_b_neg_5', 'rule_CC_279_01_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .kidnapsVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'false'),
    ('lift_CC_279_01_1_b_neg_6', 'rule_CC_279_01_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .commitsAggravatedAssaultAgainstVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'false'),
    ('lift_CC_279_01_1_b_neg_7', 'rule_CC_279_01_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .causesDeathToVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements] }', 'false'),
    ('lift_CC_279_01_3_pos_1', 'rule_CC_279_01_3', '{ facts := [.evidenceNonExploitedPersonLivesWithOrHabituallyInCompanyOfExploitedPerson] }', 'true'),
    ('lift_CC_279_01_3_neg_2', 'rule_CC_279_01_3', '{ facts := [] }', 'false'),
    ('lift_CC_279_01_3_neg_3', 'rule_CC_279_01_3', '{ facts := [.evidenceNonExploitedPersonLivesWithOrHabituallyInCompanyOfExploitedPerson, .evidenceToTheContraryPresent] }', 'false'),
    ('lift_CC_279_011_1_a_pos_1', 'rule_CC_279_011_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .kidnapsVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'true'),
    ('lift_CC_279_011_1_a_neg_2', 'rule_CC_279_011_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .kidnapsVictimDuringOffence], victimAgeYears := 17 }', 'false'),
    ('lift_CC_279_011_1_a_pos_3', 'rule_CC_279_011_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .commitsAggravatedSexualAssaultAgainstVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'true'),
    ('lift_CC_279_011_1_a_neg_4', 'rule_CC_279_011_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'false'),
    ('lift_CC_279_011_1_a_neg_5', 'rule_CC_279_011_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .kidnapsVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 18 }', 'false'),
    ('lift_CC_279_011_1_a_pos_6', 'rule_CC_279_011_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .commitsAggravatedAssaultAgainstVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'true'),
    ('lift_CC_279_011_1_a_pos_7', 'rule_CC_279_011_1_a', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .causesDeathToVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'true'),
    ('lift_CC_279_011_1_a_neg_8', 'rule_CC_279_011_1_a', '{ facts := [.kidnapsVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'false'),
    ('lift_CC_279_011_1_b_pos_1', 'rule_CC_279_011_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'true'),
    ('lift_CC_279_011_1_b_neg_2', 'rule_CC_279_011_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation], victimAgeYears := 17 }', 'false'),
    ('lift_CC_279_011_1_b_neg_3', 'rule_CC_279_011_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .commitsAggravatedSexualAssaultAgainstVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'false'),
    ('lift_CC_279_011_1_b_neg_4', 'rule_CC_279_011_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 18 }', 'false'),
    ('lift_CC_279_011_1_b_neg_5', 'rule_CC_279_011_1_b', '{ facts := [.recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'false'),
    ('lift_CC_279_011_1_b_neg_6', 'rule_CC_279_011_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .kidnapsVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'false'),
    ('lift_CC_279_011_1_b_neg_7', 'rule_CC_279_011_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .commitsAggravatedAssaultAgainstVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'false'),
    ('lift_CC_279_011_1_b_neg_8', 'rule_CC_279_011_1_b', '{ facts := [.actsForPurposeOfExploitingOrFacilitatingExploitation, .causesDeathToVictimDuringOffence, .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements], victimAgeYears := 17 }', 'false'),
    ('lift_CC_279_02_1_pos_1', 'rule_CC_279_02_1', '{ facts := [.knowsBenefitDerivedFromS279_01_1Offence, .receivesFinancialOrOtherMaterialBenefit] }', 'true'),
    ('lift_CC_279_02_1_neg_2', 'rule_CC_279_02_1', '{ facts := [.knowsBenefitDerivedFromS279_01_1Offence] }', 'false'),
    ('lift_CC_279_02_1_neg_3', 'rule_CC_279_02_1', '{ facts := [.receivesFinancialOrOtherMaterialBenefit] }', 'false'),
    ('lift_CC_279_02_2_pos_1', 'rule_CC_279_02_2', '{ facts := [.knowsBenefitDerivedFromS279_011_1Offence, .receivesFinancialOrOtherMaterialBenefit] }', 'true'),
    ('lift_CC_279_02_2_neg_2', 'rule_CC_279_02_2', '{ facts := [.knowsBenefitDerivedFromS279_011_1Offence] }', 'false'),
    ('lift_CC_279_02_2_neg_3', 'rule_CC_279_02_2', '{ facts := [.receivesFinancialOrOtherMaterialBenefit] }', 'false'),
    ('lift_CC_279_03_1_pos_1', 'rule_CC_279_03_1', '{ facts := [.actsForPurposeOfCommittingOrFacilitatingS279_01_1Offence, .concealsRemovesWithholdsOrDestroysAnotherPersonsTravelOrIdentityDocument] }', 'true'),
    ('lift_CC_279_03_1_neg_2', 'rule_CC_279_03_1', '{ facts := [.actsForPurposeOfCommittingOrFacilitatingS279_01_1Offence] }', 'false'),
    ('lift_CC_279_03_1_neg_3', 'rule_CC_279_03_1', '{ facts := [.concealsRemovesWithholdsOrDestroysAnotherPersonsTravelOrIdentityDocument] }', 'false'),
    ('lift_CC_279_03_2_pos_1', 'rule_CC_279_03_2', '{ facts := [.actsForPurposeOfCommittingOrFacilitatingS279_011_1Offence, .concealsRemovesWithholdsOrDestroysAnotherPersonsTravelOrIdentityDocument] }', 'true'),
    ('lift_CC_279_03_2_neg_2', 'rule_CC_279_03_2', '{ facts := [.actsForPurposeOfCommittingOrFacilitatingS279_011_1Offence] }', 'false'),
    ('lift_CC_279_03_2_neg_3', 'rule_CC_279_03_2', '{ facts := [.concealsRemovesWithholdsOrDestroysAnotherPersonsTravelOrIdentityDocument] }', 'false'),
    ('lift_CC_279_04_1_pos_1', 'rule_CC_279_04_1', '{ facts := [.causesOtherPersonToProvideOrOfferLabourOrService, .conductCouldReasonablyCauseBeliefSafetyOfPersonOrKnownPersonThreatened] }', 'true'),
    ('lift_CC_279_04_1_neg_2', 'rule_CC_279_04_1', '{ facts := [.conductCouldReasonablyCauseBeliefSafetyOfPersonOrKnownPersonThreatened] }', 'false'),
    ('lift_CC_279_04_1_neg_3', 'rule_CC_279_04_1', '{ facts := [.causesOtherPersonToProvideOrOfferLabourOrService] }', 'false'),
    ('lift_CC_279_04_2_pos_1', 'rule_CC_279_04_2', '{ facts := [.courtDeterminingWhetherAccusedExploitsComplainantUnderS279_04_1] }', 'true'),
    ('lift_CC_279_04_2_neg_2', 'rule_CC_279_04_2', '{ facts := [] }', 'false'),
    ('lift_CC_279_04_3_pos_1', 'rule_CC_279_04_3', '{ facts := [.byDeception, .causesOtherPersonToHaveOrganOrTissueRemoved] }', 'true'),
    ('lift_CC_279_04_3_neg_2', 'rule_CC_279_04_3', '{ facts := [.byDeception] }', 'false'),
    ('lift_CC_279_04_3_pos_3', 'rule_CC_279_04_3', '{ facts := [.byUseOrThreatOfForceOrOtherCoercion, .causesOtherPersonToHaveOrganOrTissueRemoved] }', 'true'),
    ('lift_CC_279_04_3_neg_4', 'rule_CC_279_04_3', '{ facts := [.causesOtherPersonToHaveOrganOrTissueRemoved] }', 'false'),
    ('lift_CC_279_1_1_pos_1', 'rule_CC_279_1_1', '{ facts := [.confinesImprisonsForciblySeizesOrDetainsAnotherPerson, .intentToInduceThirdPartyGroupStateOrIntlOrgActOrOmissionAsReleaseCondition, .threatensDeathOrBodilyHarmToHostage] }', 'true'),
    ('lift_CC_279_1_1_neg_2', 'rule_CC_279_1_1', '{ facts := [.intentToInduceThirdPartyGroupStateOrIntlOrgActOrOmissionAsReleaseCondition, .threatensDeathOrBodilyHarmToHostage] }', 'false'),
    ('lift_CC_279_1_1_neg_3', 'rule_CC_279_1_1', '{ facts := [.confinesImprisonsForciblySeizesOrDetainsAnotherPerson, .intentToInduceThirdPartyGroupStateOrIntlOrgActOrOmissionAsReleaseCondition] }', 'false'),
    ('lift_CC_279_1_1_pos_4', 'rule_CC_279_1_1', '{ facts := [.confinesImprisonsForciblySeizesOrDetainsAnotherPerson, .intentToInduceThirdPartyGroupStateOrIntlOrgActOrOmissionAsReleaseCondition, .threatensContinuedConfinementImprisonmentOrDetentionOfHostage] }', 'true'),
    ('lift_CC_279_1_1_neg_5', 'rule_CC_279_1_1', '{ facts := [.confinesImprisonsForciblySeizesOrDetainsAnotherPerson, .threatensDeathOrBodilyHarmToHostage] }', 'false'),
    ('lift_CC_279_1_2_a_pos_1', 'rule_CC_279_1_2_a', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .restrictedOrProhibitedFirearmUsed, .takesPersonHostage] }', 'true'),
    ('lift_CC_279_1_2_a_neg_2', 'rule_CC_279_1_2_a', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .restrictedOrProhibitedFirearmUsed] }', 'false'),
    ('lift_CC_279_1_2_a_neg_3', 'rule_CC_279_1_2_a', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .takesPersonHostage] }', 'false'),
    ('lift_CC_279_1_2_a_pos_4', 'rule_CC_279_1_2_a', '{ facts := [.anyFirearmUsed, .committedForBenefitDirectionOrAssociationWithCriminalOrg, .takesPersonHostage] }', 'true'),
    ('lift_CC_279_1_2_a_neg_5', 'rule_CC_279_1_2_a', '{ facts := [.anyFirearmUsed, .takesPersonHostage] }', 'false'),
    ('lift_CC_279_1_2_a_1_pos_1', 'rule_CC_279_1_2_a_1', '{ facts := [.anyFirearmUsed, .takesPersonHostage] }', 'true'),
    ('lift_CC_279_1_2_a_1_neg_2', 'rule_CC_279_1_2_a_1', '{ facts := [.anyFirearmUsed] }', 'false'),
    ('lift_CC_279_1_2_a_1_neg_3', 'rule_CC_279_1_2_a_1', '{ facts := [.anyFirearmUsed, .restrictedOrProhibitedFirearmUsed, .takesPersonHostage] }', 'false'),
    ('lift_CC_279_1_2_a_1_neg_4', 'rule_CC_279_1_2_a_1', '{ facts := [.takesPersonHostage] }', 'false'),
    ('lift_CC_279_1_2_a_1_neg_5', 'rule_CC_279_1_2_a_1', '{ facts := [.anyFirearmUsed, .committedForBenefitDirectionOrAssociationWithCriminalOrg, .takesPersonHostage] }', 'false'),
    ('lift_CC_279_1_2_b_pos_1', 'rule_CC_279_1_2_b', '{ facts := [.takesPersonHostage] }', 'true'),
    ('lift_CC_279_1_2_b_neg_2', 'rule_CC_279_1_2_b', '{ facts := [] }', 'false'),
    ('lift_CC_279_1_2_b_neg_3', 'rule_CC_279_1_2_b', '{ facts := [.anyFirearmUsed, .takesPersonHostage] }', 'false'),
    ('lift_CC_279_1_2_b_neg_4', 'rule_CC_279_1_2_b', '{ facts := [.restrictedOrProhibitedFirearmUsed, .takesPersonHostage] }', 'false'),
    ('lift_CC_279_1_2_1_pos_1', 'rule_CC_279_1_2_1', '{ facts := [.earlierConvictionUnderS279pt1, .firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_279_1_2_1_neg_2', 'rule_CC_279_1_2_1', '{ facts := [.firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 9 }', 'false'),
    ('lift_CC_279_1_2_1_pos_3', 'rule_CC_279_1_2_1', '{ facts := [.earlierConvictionUnderS220_236_239_272_273_279_1_344_Or_346, .firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_279_1_2_1_neg_4', 'rule_CC_279_1_2_1', '{ facts := [.earlierConvictionUnderS279pt1, .firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 10 }', 'false'),
    ('lift_CC_279_1_2_1_pos_5', 'rule_CC_279_1_2_1', '{ facts := [.earlierConvictionUnderS85_1_2_Or_S244_Or_S244_2, .firearmUsedInEarlierPredicateOffence], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_279_1_2_1_neg_6', 'rule_CC_279_1_2_1', '{ facts := [.earlierConvictionUnderS220_236_239_272_273_279_1_344_Or_346], yearsElapsedNonCustody := 9 }', 'false'),
    ('lift_CC_279_1_2_1_pos_7', 'rule_CC_279_1_2_1', '{ facts := [.earlierConvictionUnderS279pt1], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_279_1_2_1_pos_8', 'rule_CC_279_1_2_1', '{ facts := [.earlierConvictionUnderS85_1_2_Or_S244_Or_S244_2], yearsElapsedNonCustody := 9 }', 'true'),
    ('lift_CC_280_1_pos_1', 'rule_CC_280_1', '{ facts := [.takesOrCausesTakenOutOfPossessionOfParentGuardianOrCaregiver, .takingIsAgainstWillOfParentGuardianOrCaregiver], victimAgeYears := 15 }', 'true'),
    ('lift_CC_280_1_neg_2', 'rule_CC_280_1', '{ facts := [.takesOrCausesTakenOutOfPossessionOfParentGuardianOrCaregiver, .takingIsAgainstWillOfParentGuardianOrCaregiver], victimAgeYears := 16 }', 'false'),
    ('lift_CC_280_1_neg_3', 'rule_CC_280_1', '{ facts := [.takesOrCausesTakenOutOfPossessionOfParentGuardianOrCaregiver], victimAgeYears := 15 }', 'false'),
    ('lift_CC_280_1_neg_4', 'rule_CC_280_1', '{ facts := [.takingIsAgainstWillOfParentGuardianOrCaregiver], victimAgeYears := 15 }', 'false'),
    ('lift_CC_280_1_neg_5', 'rule_CC_280_1', '{ facts := [.actsWithLawfulAuthority, .takesOrCausesTakenOutOfPossessionOfParentGuardianOrCaregiver, .takingIsAgainstWillOfParentGuardianOrCaregiver], victimAgeYears := 15 }', 'false'),
    ('lift_CC_281_pos_1', 'rule_CC_281', '{ facts := [.intentToDepriveParentGuardianOrCaregiverOfPossession, .unlawfullyTakesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'true'),
    ('lift_CC_281_neg_2', 'rule_CC_281', '{ facts := [.intentToDepriveParentGuardianOrCaregiverOfPossession, .offenderIsParentGuardianOrLawfulCaregiverS281To283, .unlawfullyTakesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'false'),
    ('lift_CC_281_neg_3', 'rule_CC_281', '{ facts := [.intentToDepriveParentGuardianOrCaregiverOfPossession], victimAgeYears := 13 }', 'false'),
    ('lift_CC_281_neg_4', 'rule_CC_281', '{ facts := [.intentToDepriveParentGuardianOrCaregiverOfPossession, .unlawfullyTakesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 14 }', 'false'),
    ('lift_CC_281_neg_5', 'rule_CC_281', '{ facts := [.unlawfullyTakesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'false'),
    ('lift_CC_282_1_pos_1', 'rule_CC_282_1', '{ facts := [.contravenesCanadianCustodyOrParentingOrder, .intentToDepriveParentGuardianOrCaregiverOfPossession, .offenderIsParentGuardianOrLawfulCaregiverS281To283, .takesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'true'),
    ('lift_CC_282_1_neg_2', 'rule_CC_282_1', '{ facts := [.contravenesCanadianCustodyOrParentingOrder, .intentToDepriveParentGuardianOrCaregiverOfPossession, .takesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'false'),
    ('lift_CC_282_1_neg_3', 'rule_CC_282_1', '{ facts := [.intentToDepriveParentGuardianOrCaregiverOfPossession, .offenderIsParentGuardianOrLawfulCaregiverS281To283, .takesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'false'),
    ('lift_CC_282_1_neg_4', 'rule_CC_282_1', '{ facts := [.contravenesCanadianCustodyOrParentingOrder, .intentToDepriveParentGuardianOrCaregiverOfPossession, .offenderIsParentGuardianOrLawfulCaregiverS281To283, .takesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 14 }', 'false'),
    ('lift_CC_282_1_neg_5', 'rule_CC_282_1', '{ facts := [.contravenesCanadianCustodyOrParentingOrder, .intentToDepriveParentGuardianOrCaregiverOfPossession, .offenderIsParentGuardianOrLawfulCaregiverS281To283], victimAgeYears := 13 }', 'false'),
    ('lift_CC_282_1_neg_6', 'rule_CC_282_1', '{ facts := [.contravenesCanadianCustodyOrParentingOrder, .offenderIsParentGuardianOrLawfulCaregiverS281To283, .takesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'false'),
    ('lift_CC_282_2_pos_1', 'rule_CC_282_2', '{ facts := [.countChargesS282_1Offence, .evidenceProvesS283Offence, .s282_1NotProvenOnlyBecauseAccusedDidNotBelieveValidOrder] }', 'true'),
    ('lift_CC_282_2_neg_2', 'rule_CC_282_2', '{ facts := [.evidenceProvesS283Offence, .s282_1NotProvenOnlyBecauseAccusedDidNotBelieveValidOrder] }', 'false'),
    ('lift_CC_282_2_neg_3', 'rule_CC_282_2', '{ facts := [.countChargesS282_1Offence, .evidenceProvesS283Offence] }', 'false'),
    ('lift_CC_282_2_neg_4', 'rule_CC_282_2', '{ facts := [.countChargesS282_1Offence, .s282_1NotProvenOnlyBecauseAccusedDidNotBelieveValidOrder] }', 'false'),
    ('lift_CC_283_1_pos_1', 'rule_CC_283_1', '{ facts := [.intentToDepriveParentGuardianOrCaregiverOfPossession, .offenderIsParentGuardianOrLawfulCaregiverS281To283, .takesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'true'),
    ('lift_CC_283_1_neg_2', 'rule_CC_283_1', '{ facts := [.intentToDepriveParentGuardianOrCaregiverOfPossession, .takesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'false'),
    ('lift_CC_283_1_neg_3', 'rule_CC_283_1', '{ facts := [.intentToDepriveParentGuardianOrCaregiverOfPossession, .offenderIsParentGuardianOrLawfulCaregiverS281To283], victimAgeYears := 13 }', 'false'),
    ('lift_CC_283_1_neg_4', 'rule_CC_283_1', '{ facts := [.intentToDepriveParentGuardianOrCaregiverOfPossession, .offenderIsParentGuardianOrLawfulCaregiverS281To283, .takesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 14 }', 'false'),
    ('lift_CC_283_1_neg_5', 'rule_CC_283_1', '{ facts := [.offenderIsParentGuardianOrLawfulCaregiverS281To283, .takesEnticesConcealsDetainsReceivesOrHarboursChild], victimAgeYears := 13 }', 'false'),
    ('lift_CC_283_2_pos_1', 'rule_CC_283_2', '{ facts := [.proceedingsToBeCommencedUnderS283_1] }', 'true'),
    ('lift_CC_283_2_neg_2', 'rule_CC_283_2', '{ facts := [] }', 'false'),
    ('lift_CC_283_2_neg_3', 'rule_CC_283_2', '{ facts := [.attorneyGeneralOrInstructedCounselConsented, .proceedingsToBeCommencedUnderS283_1] }', 'false'),
    ('lift_CC_284_pos_1', 'rule_CC_284', '{ facts := [.accusedEstablishesConsentOfParentGuardianOrLawfulCaregiver, .chargedUnderS281] }', 'true'),
    ('lift_CC_284_neg_2', 'rule_CC_284', '{ facts := [.accusedEstablishesConsentOfParentGuardianOrLawfulCaregiver] }', 'false'),
    ('lift_CC_284_pos_3', 'rule_CC_284', '{ facts := [.accusedEstablishesConsentOfParentGuardianOrLawfulCaregiver, .chargedUnderS282] }', 'true'),
    ('lift_CC_284_pos_4', 'rule_CC_284', '{ facts := [.accusedEstablishesConsentOfParentGuardianOrLawfulCaregiver, .chargedUnderS283] }', 'true'),
    ('lift_CC_284_neg_5', 'rule_CC_284', '{ facts := [.chargedUnderS281] }', 'false'),
    ('lift_CC_285_pos_1', 'rule_CC_285', '{ facts := [.chargedUnderS280, .courtSatisfiedNecessaryToProtectYoungPersonFromImminentHarm] }', 'true'),
    ('lift_CC_285_neg_2', 'rule_CC_285', '{ facts := [.courtSatisfiedNecessaryToProtectYoungPersonFromImminentHarm] }', 'false'),
    ('lift_CC_285_pos_3', 'rule_CC_285', '{ facts := [.accusedEscapingFromDangerOfImminentHarm, .chargedUnderS282] }', 'true'),
    ('lift_CC_285_pos_4', 'rule_CC_285', '{ facts := [.chargedUnderS281, .courtSatisfiedNecessaryToProtectYoungPersonFromImminentHarm] }', 'true'),
    ('lift_CC_285_pos_5', 'rule_CC_285', '{ facts := [.chargedUnderS283, .courtSatisfiedNecessaryToProtectYoungPersonFromImminentHarm] }', 'true'),
    ('lift_CC_285_neg_6', 'rule_CC_285', '{ facts := [.chargedUnderS280] }', 'false'),
]

STRUCTURAL_THEOREMS = [
    (
        "all_conditional_rules_lifted",
        "(rules.filter (fun r => !r.conditions.isEmpty && r.ccKtaCond.isNone)).isEmpty = true",
        "by decide",
    ),
    (
        "s279_1_1_kidnapping_tiers_disjointness_and_coverage",
        "∀ c : CcKtaCase, c.facts.contains .committedS279_1Kidnapping = true → !(evalRuleCcKtaCond rule_CC_279_1_1_a c && evalRuleCcKtaCond rule_CC_279_1_1_a_1 c) ∧ !(evalRuleCcKtaCond rule_CC_279_1_1_a c && evalRuleCcKtaCond rule_CC_279_1_1_b c) ∧ !(evalRuleCcKtaCond rule_CC_279_1_1_a_1 c && evalRuleCcKtaCond rule_CC_279_1_1_b c) ∧ !(evalRuleCcKtaCond rule_CC_279_1_1_a_2 c && evalRuleCcKtaCond rule_CC_279_1_1_b c) ∧ ((evalRuleCcKtaCond rule_CC_279_1_1_a c || evalRuleCcKtaCond rule_CC_279_1_1_a_1 c || evalRuleCcKtaCond rule_CC_279_1_1_a_2 c || evalRuleCcKtaCond rule_CC_279_1_1_b c) = true ∨ (c.facts.contains .anyFirearmUsed = false ∧ c.facts.contains .restrictedOrProhibitedFirearmUsed = false ∧ decide (c.victimAgeYears < 16) = true ∧ c.facts.contains .offenderIsParentGuardianOrLawfulCaregiverForS279 = true))",
        "by intro c hk; dsimp only [evalRuleCcKtaCond, rule_CC_279_1_1_a, rule_CC_279_1_1_a_1, rule_CC_279_1_1_a_2, rule_CC_279_1_1_b, evalCcKtaCond]; rw [hk]; cases c.facts.contains .restrictedOrProhibitedFirearmUsed <;> cases c.facts.contains .anyFirearmUsed <;> cases c.facts.contains .committedForBenefitDirectionOrAssociationWithCriminalOrg <;> cases c.facts.contains .offenderIsParentGuardianOrLawfulCaregiverForS279 <;> cases decide (c.victimAgeYears < 16) <;> decide",
    ),
    (
        "s279_1_hostage_three_tiers_exact_partition",
        "∀ c : CcKtaCase, c.facts.contains .takesPersonHostage = true → !(evalRuleCcKtaCond rule_CC_279_1_2_a c && evalRuleCcKtaCond rule_CC_279_1_2_a_1 c) ∧ !(evalRuleCcKtaCond rule_CC_279_1_2_a c && evalRuleCcKtaCond rule_CC_279_1_2_b c) ∧ !(evalRuleCcKtaCond rule_CC_279_1_2_a_1 c && evalRuleCcKtaCond rule_CC_279_1_2_b c) ∧ (evalRuleCcKtaCond rule_CC_279_1_2_a c || evalRuleCcKtaCond rule_CC_279_1_2_a_1 c || evalRuleCcKtaCond rule_CC_279_1_2_b c) = true",
        "by intro c hh; dsimp only [evalRuleCcKtaCond, rule_CC_279_1_2_a, rule_CC_279_1_2_a_1, rule_CC_279_1_2_b, evalCcKtaCond]; rw [hh]; cases c.facts.contains .restrictedOrProhibitedFirearmUsed <;> cases c.facts.contains .anyFirearmUsed <;> cases c.facts.contains .committedForBenefitDirectionOrAssociationWithCriminalOrg <;> decide",
    ),
    (
        "s279_01_and_s279_011_trafficking_a_b_disjoint",
        "∀ c : CcKtaCase, !(evalRuleCcKtaCond rule_CC_279_01_1_a c && evalRuleCcKtaCond rule_CC_279_01_1_b c) ∧ !(evalRuleCcKtaCond rule_CC_279_011_1_a c && evalRuleCcKtaCond rule_CC_279_011_1_b c)",
        "by intro c; dsimp only [evalRuleCcKtaCond, rule_CC_279_01_1_a, rule_CC_279_01_1_b, rule_CC_279_011_1_a, rule_CC_279_011_1_b, evalCcKtaCond]; cases c.facts.contains .recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements <;> cases c.facts.contains .actsForPurposeOfExploitingOrFacilitatingExploitation <;> cases c.facts.contains .kidnapsVictimDuringOffence <;> cases c.facts.contains .commitsAggravatedAssaultAgainstVictimDuringOffence <;> cases c.facts.contains .commitsAggravatedSexualAssaultAgainstVictimDuringOffence <;> cases c.facts.contains .causesDeathToVictimDuringOffence <;> cases decide (c.victimAgeYears < 18) <;> decide",
    ),
    (
        "s279_1_2_and_s279_1_2_1_ten_year_lapse_exact_boundaries",
        "evalRuleCcKtaCond rule_CC_279_1_2 { facts := [.earlierConvictionUnderS279_1], yearsElapsedNonCustody := 9 } = true ∧ evalRuleCcKtaCond rule_CC_279_1_2 { facts := [.earlierConvictionUnderS279_1], yearsElapsedNonCustody := 10 } = false ∧ evalRuleCcKtaCond rule_CC_279_1_2_1 { facts := [.earlierConvictionUnderS279pt1], yearsElapsedNonCustody := 9 } = true ∧ evalRuleCcKtaCond rule_CC_279_1_2_1 { facts := [.earlierConvictionUnderS279pt1], yearsElapsedNonCustody := 10 } = false",
        "by decide",
    ),
    (
        "age_boundaries_14_16_18_strict_less_than",
        "evalRuleCcKtaCond rule_CC_281 { facts := [.unlawfullyTakesEnticesConcealsDetainsReceivesOrHarboursChild, .intentToDepriveParentGuardianOrCaregiverOfPossession], victimAgeYears := 13 } = true ∧ evalRuleCcKtaCond rule_CC_281 { facts := [.unlawfullyTakesEnticesConcealsDetainsReceivesOrHarboursChild, .intentToDepriveParentGuardianOrCaregiverOfPossession], victimAgeYears := 14 } = false ∧ evalRuleCcKtaCond rule_CC_280_1 { facts := [.takesOrCausesTakenOutOfPossessionOfParentGuardianOrCaregiver, .takingIsAgainstWillOfParentGuardianOrCaregiver], victimAgeYears := 15 } = true ∧ evalRuleCcKtaCond rule_CC_280_1 { facts := [.takesOrCausesTakenOutOfPossessionOfParentGuardianOrCaregiver, .takingIsAgainstWillOfParentGuardianOrCaregiver], victimAgeYears := 16 } = false ∧ evalRuleCcKtaCond rule_CC_279_011_1_b { facts := [.recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements, .actsForPurposeOfExploitingOrFacilitatingExploitation], victimAgeYears := 17 } = true ∧ evalRuleCcKtaCond rule_CC_279_011_1_b { facts := [.recruitsTransportsTransfersReceivesHoldsConcealsHarboursOrControlsMovements, .actsForPurposeOfExploitingOrFacilitatingExploitation], victimAgeYears := 18 } = false",
        "by decide",
    ),
    (
        "s281_disjoint_from_parental_abduction_s282_s283",
        "∀ c : CcKtaCase, !(evalRuleCcKtaCond rule_CC_281 c && evalRuleCcKtaCond rule_CC_282_1 c) ∧ !(evalRuleCcKtaCond rule_CC_281 c && evalRuleCcKtaCond rule_CC_283_1 c)",
        "by intro c; dsimp only [evalRuleCcKtaCond, rule_CC_281, rule_CC_282_1, rule_CC_283_1, evalCcKtaCond]; cases c.facts.contains .offenderIsParentGuardianOrLawfulCaregiverS281To283 <;> simp",
    ),
    (
        "s282_1_implies_s283_1",
        "∀ c : CcKtaCase, evalRuleCcKtaCond rule_CC_282_1 c = true → evalRuleCcKtaCond rule_CC_283_1 c = true",
        "by intro c; dsimp only [evalRuleCcKtaCond, rule_CC_282_1, rule_CC_283_1, evalCcKtaCond]; cases c.facts.contains .offenderIsParentGuardianOrLawfulCaregiverS281To283 <;> cases decide (c.victimAgeYears < 14) <;> cases c.facts.contains .takesEnticesConcealsDetainsReceivesOrHarboursChild <;> cases c.facts.contains .contravenesCanadianCustodyOrParentingOrder <;> cases c.facts.contains .intentToDepriveParentGuardianOrCaregiverOfPossession <;> decide",
    ),
]


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-kidnapping-trafficking-abduction.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-kidnapping-trafficking-abduction "
        "(ss. 279 to 286)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.KidnappingTraffickingAbduction")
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
        if r["id"] in CC_KTA_CONDS:
            lines.append(f"    defLinks := [{links}],")
            lines.append(f"    ccKtaCond := some ({CC_KTA_CONDS[r['id']]}) }}")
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
    for tname, rname, case_lean, exp_lean in LIFT_WITNESSES:
        lines.append(
            f"theorem {tname} : evalRuleCcKtaCond {rname} {case_lean} = {exp_lean} := by decide"
        )
    lines.append("")
    for tname, stmt, proof in STRUCTURAL_THEOREMS:
        lines.append(f"theorem {tname} : {stmt} := {proof}")
    lines.append("")
    lines.append("end CaLaw.Rules.KidnappingTraffickingAbduction")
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
        f"{CHAPTER} cc-kidnapping-trafficking-abduction: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered KidnappingTraffickingAbduction.lean"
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
