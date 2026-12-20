#!/usr/bin/env python3
# Drafter: Anthropic Claude, Muse Spark
# Reader: Anthropic Claude, Muse Spark (separate pass, second
# reading of every encoded rule against the statute in both languages,
# filed openly as a second reading; same family as the drafter, so the
# reading earns no cross-family credit)
"""Rules block cc-sentencing-principles: Criminal Code (C-46),
sentencing principles: ss. 718.01 to 718.07, 718.1, 718.2, 718.201,
718.21 and 718.3. First sub-block of the split approved on claim
issue #975 (Claim: cc-procedure-sentencing).

Statement hash: stmt-59db87ce.
Claim issue: #975.

Pilot reliance: pilot-cc already encodes s. 718 (the fundamental
purpose of sentencing, CC-718 line of rules) and the s. 235 penalty;
neither is duplicated here. This slice encodes every provision in
the scope: the seven primary-consideration objectives sections
(ss. 718.01 to 718.07), the fundamental proportionality principle
(s. 718.1), the other sentencing principles (s. 718.2, including
the twelve deemed aggravating circumstances in paragraph (a)),
the intimate-partner vulnerability consideration (s. 718.201),
the organization factors (s. 718.21, chapeau plus factors (a) to
(j)), and degrees of punishment (s. 718.3(1) to (7); s. 718.3(8)
is repealed and carries no rule).

No provision in this sub-block computes a numeric amount; no rule
carries a typed formula and no fact patterns are owed. All prose
conditions are recorded as marked debt under Design Plan v2 (a
fresh block does not carry a typed-conditions lift).

Definition closure = 8 terms: 2 encoded in-block, 6 named gaps:
  - Encoded in-block (2): organization (s. 2), criminal
    organization (s. 467.1(1)).
  - Named gaps (6): intimate partner (used in ss. 718.2(a)(ii) and
    718.201; no s. 2 definition is encoded in this slice), peace
    officer (s. 2; consumed by s. 718.3(4)(b)(iii), encoded for
    other blocks), offence and every one (no s. 2 definition;
    ordinary meaning), victim (no s. 2 definition in the terms
    s. 718.2 turns on), Aboriginal offender circumstances case law
    (the Gladue weighing under s. 718.2(e) is case law and is not
    encoded), and serious offence (s. 467.1(1); part of the
    criminal organization definition's text, not separately
    encoded here).

This tool is the checker and renderer. It checks sections,
verbatim quotes, override words, definition links, and renders
CaLaw/Rules/SentencingPrinciples.lean and
results/cc-sentencing-principles-rules.json.

Run: python3 tools/rules_cc-sentencing-principles.py
Then: lake env lean CaLaw/Rules/SentencingPrinciples.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "SentencingPrinciples.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-sentencing-principles-rules.json")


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


DEEM_NOTE = (
    "A deeming: the evidence is treated as an aggravating "
    "circumstance. The target is a subject matter, not a "
    "provision, so the edge is never marked encoded "
    "(docs/rule-shape.md)."
)

DATA = [
    # ---------------- definitions consumed by this slice -------------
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
        "CC-467.1-CO",
        "467.1(1)",
        "467.1",
        "definition",
        "the Act",
        "In the Criminal Code, “criminal organization” means a group, "
        "however organized, that is composed of three or more persons "
        "in or outside Canada and has as one of its main purposes or "
        "main activities the facilitation or commission of one or more "
        "serious offences that, if committed, would likely result in "
        "the direct or indirect receipt of a material benefit, "
        "including a financial benefit, by the group or by any of the "
        "persons who constitute the group. It does not include a group "
        "of persons that forms randomly for the immediate commission "
        "of a single offence. External gap: 'serious offence' "
        "(s. 467.1(1)) is named in the definition's text and is not "
        "separately encoded in this slice.",
        [],
        "criminal organization means a group, however organized, that "
        "(a) is composed of three or more persons in or outside Canada; "
        "and (b) has as one of its main purposes or main activities the "
        "facilitation or commission of one or more serious offences "
        "that, if committed, would likely result in the direct or "
        "indirect receipt of a material benefit, including a financial "
        "benefit, by the group or by any of the persons who constitute "
        "the group. It does not include a group of persons that forms "
        "randomly for the immediate commission of a single offence.",
    ),
    # ---------------- ss. 718.01 to 718.07: primary consideration -----
    R(
        "CC-718.01",
        "718.01",
        "718.01",
        "duty",
        "the court",
        "When a court imposes a sentence for an offence that involved "
        "the abuse of a person under the age of eighteen years, it "
        "shall give primary consideration to the objectives of "
        "denunciation and deterrence of such conduct. Prose "
        "conditions marked debt (Design Plan v2).",
        ["the offence involved the abuse of a person under the age "
         "of eighteen years"],
        "When a court imposes a sentence for an offence that involved "
        "the abuse of a person under the age of eighteen years, it "
        "shall give primary consideration to the objectives of "
        "denunciation and deterrence of such conduct.",
    ),
    R(
        "CC-718.02",
        "718.02",
        "718.02",
        "duty",
        "the court",
        "When a court imposes a sentence for an offence under "
        "subsection 270(1), section 270.01 or 270.02 or paragraph "
        "423.1(1)(b) (offences against a peace officer or other "
        "justice system participant), the court shall give primary "
        "consideration to the objectives of denunciation and "
        "deterrence of the conduct that forms the basis of the "
        "offence. Prose conditions marked debt (Design Plan v2).",
        ["the sentence is for an offence under subsection 270(1), "
         "section 270.01 or 270.02 or paragraph 423.1(1)(b)"],
        "When a court imposes a sentence for an offence under "
        "subsection 270(1), section 270.01 or 270.02 or paragraph "
        "423.1(1)(b), the court shall give primary consideration to "
        "the objectives of denunciation and deterrence of the conduct "
        "that forms the basis of the offence.",
    ),
    R(
        "CC-718.03",
        "718.03",
        "718.03",
        "duty",
        "the court",
        "When a court imposes a sentence for an offence under "
        "subsection 445.01(1) (killing or injuring certain animals), "
        "the court shall give primary consideration to the objectives "
        "of denunciation and deterrence of the conduct that forms "
        "the basis of the offence. Prose conditions marked debt "
        "(Design Plan v2).",
        ["the sentence is for an offence under subsection 445.01(1)"],
        "When a court imposes a sentence for an offence under "
        "subsection 445.01(1), the court shall give primary "
        "consideration to the objectives of denunciation and "
        "deterrence of the conduct that forms the basis of the offence.",
    ),
    R(
        "CC-718.04",
        "718.04",
        "718.04",
        "duty",
        "the court",
        "When a court imposes a sentence for an offence that involved "
        "the abuse of a person who is vulnerable because of personal "
        "circumstances, including because the person is Aboriginal "
        "and female, the court shall give primary consideration to "
        "the objectives of denunciation and deterrence of the conduct "
        "that forms the basis of the offence. Prose conditions "
        "marked debt (Design Plan v2).",
        ["the offence involved the abuse of a person who is "
         "vulnerable because of personal circumstances"],
        "When a court imposes a sentence for an offence that involved "
        "the abuse of a person who is vulnerable because of personal "
        "circumstances — including because the person is Aboriginal "
        "and female — the court shall give primary consideration to "
        "the objectives of denunciation and deterrence of the conduct "
        "that forms the basis of the offence.",
    ),
    R(
        "CC-718.05",
        "718.05",
        "718.05",
        "duty",
        "the court",
        "If a court imposes a sentence for a second or subsequent "
        "offence under subsection 333.1(3) (motor vehicle theft when "
        "violence is used), it shall give primary consideration to "
        "the objectives of denunciation and deterrence of the conduct "
        "that forms the basis of the offence. Prose conditions "
        "marked debt (Design Plan v2).",
        ["the sentence is for a second or subsequent offence under "
         "subsection 333.1(3)"],
        "If a court imposes a sentence for a second or subsequent "
        "offence under subsection 333.1(3), it shall give primary "
        "consideration to the objectives of denunciation and "
        "deterrence of the conduct that forms the basis of the offence.",
    ),
    R(
        "CC-718.06",
        "718.06",
        "718.06",
        "duty",
        "the court",
        "If a court imposes a sentence for a second or subsequent "
        "offence under section 348 (breaking and entering), it shall "
        "give primary consideration to the objectives of denunciation "
        "and deterrence of the conduct that forms the basis of the "
        "offence. Prose conditions marked debt (Design Plan v2).",
        ["the sentence is for a second or subsequent offence under "
         "section 348"],
        "If a court imposes a sentence for a second or subsequent "
        "offence under section 348, it shall give primary "
        "consideration to the objectives of denunciation and "
        "deterrence of the conduct that forms the basis of the offence.",
    ),
    R(
        "CC-718.07",
        "718.07",
        "718.07",
        "duty",
        "the court",
        "If a court imposes a sentence for an offence that is "
        "committed for the benefit of, at the direction of or in "
        "association with a criminal organization, it shall give "
        "primary consideration to the objectives of denunciation and "
        "deterrence of the conduct that forms the basis of the "
        "offence. Prose conditions marked debt (Design Plan v2).",
        ["the offence is committed for the benefit of, at the "
         "direction of or in association with a criminal organization"],
        "If a court imposes a sentence for an offence that is "
        "committed for the benefit of, at the direction of or in "
        "association with a criminal organization, it shall give "
        "primary consideration to the objectives of denunciation and "
        "deterrence of the conduct that forms the basis of the offence.",
        defLinks=["CC-467.1-CO"],
    ),
    # ---------------- s. 718.1: fundamental principle -----------------
    R(
        "CC-718.1",
        "718.1",
        "718.1",
        "duty",
        "the court",
        "The fundamental principle of sentencing: a sentence must be "
        "proportionate to the gravity of the offence and the degree "
        "of responsibility of the offender. The duty is carried on "
        "the court that imposes the sentence.",
        [],
        "A sentence must be proportionate to the gravity of the "
        "offence and the degree of responsibility of the offender.",
    ),
    # ---------------- s. 718.2: other sentencing principles ----------
    R(
        "CC-718.2-A",
        "718.2(a)",
        "718.2",
        "duty",
        "the court",
        "A court that imposes a sentence shall also take into "
        "consideration the principle that a sentence should be "
        "increased or reduced to account for any relevant aggravating "
        "or mitigating circumstances relating to the offence or the "
        "offender. Paragraphs (a)(i) to (viii) deem listed evidence "
        "to be aggravating circumstances, without limiting the "
        "generality of the principle; those deemings are encoded as "
        "the twelve subparagraph rules CC-718.2-A-I through "
        "CC-718.2-A-VIII (including CC-718.2-A-II1, CC-718.2-A-II2, "
        "CC-718.2-A-III1 and CC-718.2-A-III2).",
        [],
        "a sentence should be increased or reduced to account for "
        "any relevant aggravating or mitigating circumstances "
        "relating to the offence or the offender, and, without "
        "limiting the generality of the foregoing",
        defLinks=["CC-467.1-CO"],
    ),
    R(
        "CC-718.2-A-I",
        "718.2(a)(i)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offence was motivated by bias, prejudice "
        "or hate based on race, national or ethnic origin, language, "
        "colour, religion, sex, age, mental or physical disability, "
        "sexual orientation, or gender identity or expression, or on "
        "any other similar factor, shall be deemed to be an "
        "aggravating circumstance for the s. 718.2(a) principle.",
        [],
        "evidence that the offence was motivated by bias, prejudice "
        "or hate based on race, national or ethnic origin, language, "
        "colour, religion, sex, age, mental or physical disability, "
        "sexual orientation, or gender identity or expression, or on "
        "any other similar factor",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-II",
        "718.2(a)(ii)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offender, in committing the offence, "
        "abused the offender's intimate partner or a member of the "
        "victim or the offender's family shall be deemed to be an "
        "aggravating circumstance for the s. 718.2(a) principle. "
        "External gap: 'intimate partner' is not encoded in this "
        "slice.",
        [],
        "evidence that the offender, in committing the offence, "
        "abused the offender’s intimate partner or a member of the "
        "victim or the offender’s family",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-II1",
        "718.2(a)(ii.1)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offender, in committing the offence, "
        "abused a person under the age of eighteen years shall be "
        "deemed to be an aggravating circumstance for the "
        "s. 718.2(a) principle.",
        [],
        "evidence that the offender, in committing the offence, "
        "abused a person under the age of eighteen years",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-II2",
        "718.2(a)(ii.2)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offender counselled or otherwise involved "
        "a person under the age of 18 years in the commission of the "
        "offence shall be deemed to be an aggravating circumstance "
        "for the s. 718.2(a) principle.",
        [],
        "evidence that the offender counselled or otherwise involved "
        "a person under the age of 18 years in the commission of the "
        "offence",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-III",
        "718.2(a)(iii)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offender, in committing the offence, "
        "abused a position of trust or authority in relation to the "
        "victim shall be deemed to be an aggravating circumstance "
        "for the s. 718.2(a) principle.",
        [],
        "evidence that the offender, in committing the offence, "
        "abused a position of trust or authority in relation to the "
        "victim",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-III1",
        "718.2(a)(iii.1)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offence had a significant impact on the "
        "victim, considering their age and other personal "
        "circumstances, including their health and financial "
        "situation, shall be deemed to be an aggravating "
        "circumstance for the s. 718.2(a) principle.",
        [],
        "evidence that the offence had a significant impact on the "
        "victim, considering their age and other personal "
        "circumstances, including their health and financial situation",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-III2",
        "718.2(a)(iii.2)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offence was committed against a person "
        "who, in the performance of their duties and functions, was "
        "providing health services, including personal care services, "
        "or was providing services as a first responder shall be "
        "deemed to be an aggravating circumstance for the "
        "s. 718.2(a) principle.",
        [],
        "evidence that the offence was committed against a person "
        "who, in the performance of their duties and functions, was "
        "providing health services, including personal care services, "
        "or was providing services as a first responder",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-IV",
        "718.2(a)(iv)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offence was committed for the benefit of, "
        "at the direction of or in association with a criminal "
        "organization shall be deemed to be an aggravating "
        "circumstance for the s. 718.2(a) principle.",
        [],
        "evidence that the offence was committed for the benefit of, "
        "at the direction of or in association with a criminal "
        "organization",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
        defLinks=["CC-467.1-CO"],
    ),
    R(
        "CC-718.2-A-V",
        "718.2(a)(v)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offence was a terrorism offence shall be "
        "deemed to be an aggravating circumstance for the "
        "s. 718.2(a) principle.",
        [],
        "evidence that the offence was a terrorism offence",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-VI",
        "718.2(a)(vi)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offence was committed while the offender "
        "was subject to a conditional sentence order made under "
        "section 742.1 or released on parole, statutory release or "
        "unescorted temporary absence under the Corrections and "
        "Conditional Release Act shall be deemed to be an aggravating "
        "circumstance for the s. 718.2(a) principle.",
        [],
        "evidence that the offence was committed while the offender "
        "was subject to a conditional sentence order made under "
        "section 742.1 or released on parole, statutory release or "
        "unescorted temporary absence under the Corrections and "
        "Conditional Release Act",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-VII",
        "718.2(a)(vii)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the commission of the offence had the effect "
        "of impeding another person from obtaining health services, "
        "including personal care services, shall be deemed to be an "
        "aggravating circumstance for the s. 718.2(a) principle.",
        [],
        "evidence that the commission of the offence had the effect "
        "of impeding another person from obtaining health services, "
        "including personal care services",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-A-VIII",
        "718.2(a)(viii)",
        "718.2",
        "definition",
        "the Act",
        "Evidence that the offence was committed with the use of "
        "violence, threats or attempts of violence against another "
        "person and that the offender has been convicted, within "
        "the previous five years, of one or more such offences shall "
        "be deemed to be an aggravating circumstance for the "
        "s. 718.2(a) principle. The five-year window is carried in "
        "this statement and in the quote; no amount is computed.",
        [],
        "evidence that the offence was committed with the use of "
        "violence, threats or attempts of violence against another "
        "person and that the offender has been convicted, within the "
        "previous five years, of one or more such offences",
        overrides=[E("deeming", "an aggravating circumstance",
                     "shall be deemed to be aggravating circumstances",
                     DEEM_NOTE)],
    ),
    R(
        "CC-718.2-B",
        "718.2(b)",
        "718.2",
        "duty",
        "the court",
        "A court that imposes a sentence shall also take into "
        "consideration the principle that a sentence should be "
        "similar to sentences imposed on similar offenders for "
        "similar offences committed in similar circumstances (the "
        "parity principle).",
        [],
        "a sentence should be similar to sentences imposed on "
        "similar offenders for similar offences committed in similar "
        "circumstances",
    ),
    R(
        "CC-718.2-C",
        "718.2(c)",
        "718.2",
        "duty",
        "the court",
        "A court that imposes a sentence shall also take into "
        "consideration the principle that, where consecutive "
        "sentences are imposed, the combined sentence should not be "
        "unduly long or harsh (the totality principle). Prose "
        "conditions marked debt (Design Plan v2).",
        ["consecutive sentences are imposed"],
        "where consecutive sentences are imposed, the combined "
        "sentence should not be unduly long or harsh",
    ),
    R(
        "CC-718.2-D",
        "718.2(d)",
        "718.2",
        "duty",
        "the court",
        "A court that imposes a sentence shall also take into "
        "consideration the principle that an offender should not be "
        "deprived of liberty, if less restrictive sanctions may be "
        "appropriate in the circumstances (restraint in the use of "
        "imprisonment). Prose conditions marked debt (Design Plan v2).",
        ["less restrictive sanctions may be appropriate in the "
         "circumstances"],
        "an offender should not be deprived of liberty, if less "
        "restrictive sanctions may be appropriate in the circumstances",
    ),
    R(
        "CC-718.2-E",
        "718.2(e)",
        "718.2",
        "duty",
        "the court",
        "A court that imposes a sentence shall also take into "
        "consideration the principle that all available sanctions, "
        "other than imprisonment, that are reasonable in the "
        "circumstances and consistent with the harm done to victims "
        "or to the community should be considered for all offenders, "
        "with particular attention to the circumstances of "
        "Aboriginal offenders. How the circumstances of Aboriginal "
        "offenders weigh is settled by case law (the Gladue line) "
        "and is not encoded. Prose conditions marked debt "
        "(Design Plan v2).",
        ["the sanction is available, other than imprisonment, "
         "reasonable in the circumstances and consistent with the "
         "harm done to victims or to the community"],
        "all available sanctions, other than imprisonment, that are "
        "reasonable in the circumstances and consistent with the harm "
        "done to victims or to the community should be considered "
        "for all offenders, with particular attention to the "
        "circumstances of Aboriginal offenders",
    ),
    # ---------------- s. 718.201: intimate partner --------------------
    R(
        "CC-718.201",
        "718.201",
        "718.201",
        "duty",
        "the court",
        "A court that imposes a sentence in respect of an offence "
        "that involved the abuse of an intimate partner shall "
        "consider the increased vulnerability of female persons who "
        "are victims, giving particular attention to the "
        "circumstances of Aboriginal female victims. External gap: "
        "'intimate partner' is not encoded in this slice. Prose "
        "conditions marked debt (Design Plan v2).",
        ["the offence involved the abuse of an intimate partner"],
        "A court that imposes a sentence in respect of an offence "
        "that involved the abuse of an intimate partner shall "
        "consider the increased vulnerability of female persons who "
        "are victims, giving particular attention to the "
        "circumstances of Aboriginal female victims.",
    ),
    # ---------------- s. 718.21: organization factors -----------------
    R(
        "CC-718.21",
        "718.21",
        "718.21",
        "duty",
        "the court",
        "A court that imposes a sentence on an organization shall "
        "also take into consideration the factors in paragraphs "
        "718.21(a) to (j), encoded as CC-718.21-A to CC-718.21-J. "
        "Prose conditions marked debt (Design Plan v2).",
        ["the sentence is imposed on an organization"],
        "A court that imposes a sentence on an organization shall "
        "also take into consideration the following factors:",
        defLinks=["CC-2-ORG"],
    ),
]

# s. 718.21 factors (a) to (j), generated from the provision text.
FACTORS_718_21 = [
    ("A", "a", "any advantage realized by the organization as a "
     "result of the offence"),
    ("B", "b", "the degree of planning involved in carrying out the "
     "offence and the duration and complexity of the offence"),
    ("C", "c", "whether the organization has attempted to conceal "
     "its assets, or convert them, in order to show that it is not "
     "able to pay a fine or make restitution"),
    ("D", "d", "the impact that the sentence would have on the "
     "economic viability of the organization and the continued "
     "employment of its employees"),
    ("E", "e", "the cost to public authorities of the investigation "
     "and prosecution of the offence"),
    ("F", "f", "any regulatory penalty imposed on the organization "
     "or one of its representatives in respect of the conduct that "
     "formed the basis of the offence"),
    ("G", "g", "whether the organization was — or any of its "
     "representatives who were involved in the commission of the "
     "offence were — convicted of a similar offence or sanctioned "
     "by a regulatory body for similar conduct"),
    ("H", "h", "any penalty imposed by the organization on a "
     "representative for their role in the commission of the offence"),
    ("I", "i", "any restitution that the organization is ordered to "
     "make or any amount that the organization has paid to a victim "
     "of the offence"),
    ("J", "j", "any measures that the organization has taken to "
     "reduce the likelihood of it committing a subsequent offence"),
]
for _suffix, _para, _text in FACTORS_718_21:
    DATA.append(R(
        f"CC-718.21-{_suffix}",
        f"718.21({_para})",
        "718.21",
        "duty",
        "the court",
        "In imposing a sentence on an organization, the court shall "
        f"also take into consideration the factor in paragraph "
        f"718.21({_para}): {_text}.",
        ["the sentence is imposed on an organization"],
        _text,
        defLinks=["CC-2-ORG"],
    ))

DATA += [
    # ---------------- s. 718.3: degrees of punishment -----------------
    R(
        "CC-718.3-1",
        "718.3(1)",
        "718.3",
        "power",
        "the court",
        "Where an enactment prescribes different degrees or kinds "
        "of punishment in respect of an offence, the punishment to "
        "be imposed is, subject to the limitations prescribed in "
        "the enactment, in the discretion of the court that convicts "
        "a person who commits the offence. Prose conditions marked debt (Design Plan v2).",
        ["An enactment prescribes different degrees or kinds of punishment for the offence"],
        "Where an enactment prescribes different degrees or kinds "
        "of punishment in respect of an offence, the punishment to "
        "be imposed is, subject to the limitations prescribed in the "
        "enactment, in the discretion of the court that convicts a "
        "person who commits the offence.",
        overrides=[E(
            "subjectTo",
            "the limitations prescribed in the enactment",
            "subject to the limitations prescribed in the enactment",
            "The discretion is bounded by the enactment's own "
            "limitations; the target is a subject matter, not an "
            "encoded provision, so the edge is not marked encoded.",
        )],
    ),
    R(
        "CC-718.3-2",
        "718.3(2)",
        "718.3",
        "power",
        "the court",
        "Where an enactment prescribes a punishment in respect of "
        "an offence, the punishment to be imposed is, subject to "
        "the limitations prescribed in the enactment, in the "
        "discretion of the court that convicts a person who commits "
        "the offence, but no punishment is a minimum punishment "
        "unless it is declared to be a minimum punishment. Prose conditions marked debt (Design Plan v2).",
        ["An enactment prescribes a punishment for the offence"],
        "Where an enactment prescribes a punishment in respect of "
        "an offence, the punishment to be imposed is, subject to "
        "the limitations prescribed in the enactment, in the "
        "discretion of the court that convicts a person who commits "
        "the offence, but no punishment is a minimum punishment "
        "unless it is declared to be a minimum punishment.",
        overrides=[E(
            "subjectTo",
            "the limitations prescribed in the enactment",
            "subject to the limitations prescribed in the enactment",
            "The discretion is bounded by the enactment's own "
            "limitations; the target is a subject matter, not an "
            "encoded provision, so the edge is not marked encoded.",
        )],
    ),
    R(
        "CC-718.3-3",
        "718.3(3)",
        "718.3",
        "prohibition",
        "the court",
        "Where an accused is convicted of an offence punishable "
        "with both fine and imprisonment and a term of imprisonment "
        "in default of payment of the fine is not specified in the "
        "enactment that prescribes the punishment, the imprisonment "
        "that may be imposed in default of payment shall not exceed "
        "the term of imprisonment that is prescribed in respect of "
        "the offence. Prose conditions marked debt (Design Plan v2).",
        ["the accused is convicted of an offence punishable with "
         "both fine and imprisonment",
         "a term of imprisonment in default of payment of the fine "
         "is not specified in the enactment that prescribes the "
         "punishment to be imposed"],
        "Where an accused is convicted of an offence punishable "
        "with both fine and imprisonment and a term of imprisonment "
        "in default of payment of the fine is not specified in the "
        "enactment that prescribes the punishment to be imposed, the "
        "imprisonment that may be imposed in default of payment "
        "shall not exceed the term of imprisonment that is "
        "prescribed in respect of the offence.",
    ),
    R(
        "CC-718.3-4",
        "718.3(4)",
        "718.3",
        "duty",
        "the court",
        "The court that sentences an accused shall consider "
        "directing that the term of imprisonment that it imposes be "
        "served consecutively to a sentence of imprisonment to "
        "which the accused is subject at the time of sentencing, "
        "and that the terms of imprisonment that it imposes at the "
        "same time for more than one offence be served "
        "consecutively, including when the offences do not arise "
        "out of the same event or series of events, one of the "
        "offences was committed while the accused was on judicial "
        "interim release (including pending the determination of an "
        "appeal), one of the offences was committed while the "
        "accused was fleeing from a peace officer, or one of the "
        "offences was committed with the use of violence, threats "
        "or attempts of violence against another person and the "
        "accused has been convicted, within the previous five "
        "years, of one or more such offences. External gap: 'peace "
        "officer' (s. 2) is not encoded in this slice. Prose conditions marked debt (Design Plan v2).",
        ["Either (a) the court imposes a term of imprisonment and the accused is already subject to an imprisonment sentence at sentencing, or (b) the court imposes terms of imprisonment at the same time for more than one offence"],
        "The court that sentences an accused shall consider "
        "directing (a) that the term of imprisonment that it imposes "
        "be served consecutively to a sentence of imprisonment to "
        "which the accused is subject at the time of sentencing; "
        "and (b) that the terms of imprisonment that it imposes at "
        "the same time for more than one offence be served "
        "consecutively, including when (i) the offences do not "
        "arise out of the same event or series of events, (ii) one "
        "of the offences was committed while the accused was on "
        "judicial interim release, including pending the "
        "determination of an appeal, (iii) one of the offences was "
        "committed while the accused was fleeing from a peace "
        "officer, or (iv) one of the offences was committed with "
        "the use of violence, threats or attempts of violence "
        "against another person and the accused has been convicted, "
        "within the previous five years, of one or more such "
        "offences.",
        defLinks=["CC-718.3-5", "CC-718.3-6"],
    ),
    R(
        "CC-718.3-5",
        "718.3(5)",
        "718.3",
        "definition",
        "the Act",
        "For the purposes of subsection 718.3(4), a term of "
        "imprisonment includes imprisonment that results from the "
        "operation of subsection 734(4).",
        [],
        "For the purposes of subsection (4), a term of imprisonment "
        "includes imprisonment that results from the operation of "
        "subsection 734(4).",
    ),
    R(
        "CC-718.3-6",
        "718.3(6)",
        "718.3",
        "definition",
        "the Act",
        "For the purposes of subsection 718.3(4), a sentence of "
        "imprisonment includes a disposition made under paragraph "
        "20(1)(k) or (k.1) of the Young Offenders Act, a youth "
        "sentence imposed under paragraph 42(2)(n), (o), (q) or (r) "
        "of the Youth Criminal Justice Act, and a sentence that "
        "results from the operation of subsection 743.5(1) or (2).",
        [],
        "For the purposes of subsection (4), a sentence of "
        "imprisonment includes (a) a disposition made under "
        "paragraph 20(1)(k) or (k.1) of the Young Offenders Act , "
        "chapter Y-1 of the Revised Statutes of Canada, 1985; "
        "(b) a youth sentence imposed under paragraph 42(2)(n), "
        "(o), (q) or (r) of the Youth Criminal Justice Act ; and "
        "(c) a sentence that results from the operation of "
        "subsection 743.5(1) or (2).",
    ),
    R(
        "CC-718.3-7",
        "718.3(7)",
        "718.3",
        "duty",
        "the court",
        "When a court sentences an accused at the same time for "
        "more than one sexual offence committed against a child, "
        "the court shall direct that a sentence of imprisonment it "
        "imposes for an offence under section 163.1 be served "
        "consecutively to a sentence of imprisonment it imposes for "
        "a sexual offence under another section of the Criminal "
        "Code committed against a child, and that a sentence of "
        "imprisonment it imposes for a sexual offence committed "
        "against a child, other than an offence under section "
        "163.1, be served consecutively to a sentence of "
        "imprisonment it imposes for a sexual offence committed "
        "against another child other than an offence under section "
        "163.1. Subsection 718.3(8) is repealed and carries no "
        "rule. Prose conditions marked debt (Design Plan v2).",
        ["the court sentences an accused at the same time for more "
         "than one sexual offence committed against a child"],
        "When a court sentences an accused at the same time for "
        "more than one sexual offence committed against a child, "
        "the court shall direct (a) that a sentence of imprisonment "
        "it imposes for an offence under section 163.1 be served "
        "consecutively to a sentence of imprisonment it imposes "
        "for a sexual offence under another section of this Act "
        "committed against a child; and (b) that a sentence of "
        "imprisonment it imposes for a sexual offence committed "
        "against a child, other than an offence under section "
        "163.1, be served consecutively to a sentence of "
        "imprisonment it imposes for a sexual offence committed "
        "against another child other than an offence under section "
        "163.1.",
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
    ("CC-718.2-A-I", "an aggravating circumstance", "deeming"),
    ("CC-718.2-A-IV", "an aggravating circumstance", "deeming"),
    ("CC-718.2-A-VIII", "an aggravating circumstance", "deeming"),
    ("CC-718.3-1", "the limitations prescribed in the enactment",
     "subjectTo"),
    ("CC-718.3-2", "the limitations prescribed in the enactment",
     "subjectTo"),
]

# Pre-drafting golden cases fixed from the provision text (no typed
# formulas and no amounts in ss. 718.01 to 718.3; the golden cases
# pin the block's load-bearing structure).
GOLDEN = [
    (
        "golden_718_2_deemed_aggravating_circumstances",
        '(rule_CC_718_2_A_I.kind == .definition && '
        'edgeExists rules "CC-718.2-A-I" "an aggravating '
        'circumstance" .deeming && '
        'edgeExists rules "CC-718.2-A-VIII" "an aggravating '
        'circumstance" .deeming) = true',
    ),
    (
        "golden_718_07_criminal_organization_defined_and_linked",
        '(rule_CC_718_07.defLinks.contains "CC-467.1-CO" && '
        'rule_CC_467_1_CO.kind == .definition && '
        'rule_CC_718_2_A_IV.defLinks.contains "CC-467.1-CO") = true',
    ),
    (
        "golden_718_21_organization_factors_close_on_definition",
        '(rule_CC_718_21.defLinks.contains "CC-2-ORG" && '
        'rule_CC_718_21_A.defLinks.contains "CC-2-ORG" && '
        'rule_CC_718_21_J.defLinks.contains "CC-2-ORG" && '
        'rule_CC_2_ORG.kind == .definition) = true',
    ),
    (
        "golden_718_3_discretion_subject_to_enactment_limits",
        '(rule_CC_718_3_1.kind == .power && '
        'edgeExists rules "CC-718.3-1" "the limitations prescribed '
        'in the enactment" .subjectTo && '
        'edgeExists rules "CC-718.3-2" "the limitations prescribed '
        'in the enactment" .subjectTo) = true',
    ),
    (
        "golden_718_3_distinct_applicability",
        '(rule_CC_718_3_1.conditions == '
        '["An enactment prescribes different degrees or kinds of punishment for the offence"] && '
        'rule_CC_718_3_2.conditions == ["An enactment prescribes a punishment for the offence"] && '
        'rule_CC_718_3_4.conditions == ["Either (a) the court imposes a term of imprisonment '
        'and the accused is already subject to an imprisonment sentence at sentencing, '
        'or (b) the court imposes terms of imprisonment at the same time for more than one offence"] && '
        'rule_CC_718_3_4.defLinks == ["CC-718.3-5", "CC-718.3-6"]) = true',
    ),
    (
        "golden_718_3_7_mandatory_consecutive_child_sexual_offences",
        '(rule_CC_718_3_7.kind == .duty && '
        'rule_CC_718_1.kind == .duty && '
        'rule_CC_718_3_3.kind == .prohibition) = true',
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
        "-- Generated by tools/rules_cc-sentencing-principles.py from "
        "its encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block "
        "cc-sentencing-principles (ss. 718.01 to 718.07, 718.1, "
        "718.2, 718.201, 718.21 and 718.3, extending pilot-cc)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.SentencingPrinciples")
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
    lines.append("end CaLaw.Rules.SentencingPrinciples")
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
        f"{CHAPTER} cc-sentencing-principles: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"0 typed formulas, "
        f"rendered SentencingPrinciples.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, defLink checks pass"
    )


if __name__ == "__main__":
    main()
