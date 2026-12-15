#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
"""Rules block cc-duties-negligence: Criminal Code (C-46), Part VIII,
ss. 214 to 221: the Part VIII definitions (s. 214), the duty to provide
necessaries of life with its offence, punishment and presumptions
(s. 215), the duties of persons undertaking acts dangerous to life,
undertaking acts, and directing work (ss. 216, 217 and 217.1),
abandoning a child (s. 218), criminal negligence (s. 219), and causing
death or bodily harm by criminal negligence (ss. 220 and 221). Split
from cc-offences-person per Steward's decision on claim issue #180.

Statement hash: stmt-fc509f1b (the cc-offences-person brief hash, from
claim issue #180; this sub-block has no brief page of its own yet).
Claim issue: #909.

Repealed text carries no rule: the s. 214 definitions of aircraft,
child, operate and vessel, and s. 215(4)(a).

No provision in ss. 214 to 221 computes a numeric amount; no rule
carries a typed formula and no worked fact patterns are owed. Prose
conditions in `conditions` are recorded as marked debt under Design
Plan v2.

Marked gaps (definition closure): encoded in-block: abandon or expose,
form of marriage and guardian (s. 214), criminally negligent (s. 219(1))
and duty (s. 219(2)). Relied on by reference: causing death and
culpable homicide by criminal negligence (s. 222(5)(b),
cc-homicide-causation). Named external gaps: child (the s. 214
definition is repealed), common-law partner, mental disorder, bodily
harm and firearm (s. 2), the s. 787(1) summary conviction penalty.
Case-law gaps: necessaries of life, lawful excuse, under his charge,
reasonable knowledge, skill and care, cases of necessity, undertaking,
reasonable steps, and wanton or reckless disregard. These are marked as
gaps, never as satisfied rules.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links, and renders
CaLaw/Rules/DutiesNegligence.lean and
results/cc-duties-negligence-rules.json.

Run: python3 tools/rules_cc-duties-negligence.py
Then: lake env lean CaLaw/Rules/DutiesNegligence.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "DutiesNegligence.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-duties-negligence-rules.json")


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
    # ---------------- s. 214: Part VIII definitions ----------------
    R(
        "CC-214-AOE",
        "214",
        "214",
        "definition",
        "the Act",
        "In Part VIII, 'abandon or expose' includes (a) a wilful omission to "
        "take charge of a child by a person under a legal duty to do so, and "
        "(b) dealing with a child in a manner likely to leave the child "
        "exposed to risk without protection. The definition is inclusive "
        "('includes'), not exhaustive. External gap: child (the s. 214 "
        "definition is repealed). French version: \"prendre soin d’un "
        "enfant\" (take care of) for 'take charge of', and \"pouvant "
        "l’exposer\" (capable of exposing), arguably a lower threshold than "
        "'likely to'; the English text is encoded.",
        [],
        "abandon or expose includes (a) a wilful omission to take charge of a "
        "child by a person who is under a legal duty to do so, and (b) "
        "dealing with a child in a manner that is likely to leave that child "
        "exposed to risk without protection;",
    ),
    R(
        "CC-214-FOM",
        "214",
        "214",
        "definition",
        "the Act",
        "In Part VIII, 'form of marriage' includes a ceremony of marriage "
        "recognized as valid (a) by the law of the place where it was "
        "celebrated, or (b) by the law of the place where an accused is "
        "tried, even if it is not recognized as valid by the law of the "
        "place where it was celebrated. The definition is inclusive. It is "
        "used by Part VIII provisions outside this block (ss. 290 to 295, "
        "cc-conjugal-marriage).",
        [],
        "form of marriage includes a ceremony of marriage that is recognized "
        "as valid (a) by the law of the place where it was celebrated, or "
        "(b) by the law of the place where an accused is tried, "
        "notwithstanding that it is not recognized as valid by the law of "
        "the place where it was celebrated;",
    ),
    R(
        "CC-214-GUARD",
        "214",
        "214",
        "definition",
        "the Act",
        "In Part VIII, 'guardian' includes a person who has in law or in fact "
        "the custody or control of a child. The definition is inclusive. "
        "External gap: child (the s. 214 definition is repealed).",
        [],
        "guardian includes a person who has in law or in fact the custody or "
        "control of a child.",
    ),
    # ---------------- s. 215: Duty to provide necessaries ----------------
    R(
        "CC-215-1-a",
        "215(1)(a)",
        "215",
        "duty",
        "every one who is a parent, foster parent, guardian or head of a "
        "family",
        "Every one, as a parent, foster parent, guardian or head of a family, "
        "is under a legal duty to provide necessaries of life for a child "
        "under the age of sixteen years. Case-law gap: what counts as "
        "necessaries of life. Prose conditions marked debt (Design Plan v2).",
        ["the child is under the age of sixteen years"],
        "Every one is under a legal duty (a) as a parent, foster parent, "
        "guardian or head of a family, to provide necessaries of life for a "
        "child under the age of sixteen years",
        defLinks=["CC-214-GUARD"],
    ),
    R(
        "CC-215-1-b",
        "215(1)(b)",
        "215",
        "duty",
        "every one who has a spouse or common-law partner",
        "Every one is under a legal duty to provide necessaries of life to "
        "their spouse or common-law partner. External gap: common-law "
        "partner (s. 2). Case-law gap: what counts as necessaries of life.",
        [],
        "(b) to provide necessaries of life to their spouse or common-law "
        "partner",
    ),
    R(
        "CC-215-1-c",
        "215(1)(c)",
        "215",
        "duty",
        "every one who has a person under their charge",
        "Every one is under a legal duty to provide necessaries of life to a "
        "person under their charge if that person (i) is unable, by reason of "
        "detention, age, illness, mental disorder or other cause, to "
        "withdraw from that charge, and (ii) is unable to provide themself "
        "with necessaries of life. External gap: mental disorder (s. 2). "
        "Case-law gaps: 'under his charge' and what counts as necessaries of "
        "life. Prose conditions marked debt (Design Plan v2).",
        [
            "the person is under the charge of the one owing the duty",
            "the person is unable, by reason of detention, age, illness, "
            "mental disorder or other cause, to withdraw from that charge",
            "the person is unable to provide themself with necessaries of life",
        ],
        "(c) to provide necessaries of life to a person under his charge if "
        "that person (i) is unable, by reason of detention, age, illness, "
        "mental disorder or other cause, to withdraw himself from that "
        "charge, and (ii) is unable to provide himself with necessaries of "
        "life.",
    ),
    R(
        "CC-215-2-a",
        "215(2)(a)",
        "215",
        "prohibition",
        "every person under a legal duty within the meaning of s. 215(1)(a) "
        "or (b)",
        "A person under a legal duty imposed by s. 215(1)(a) or (b) commits "
        "an offence if they fail without lawful excuse to perform it, and "
        "either (i) the person owed the duty is in destitute or necessitous "
        "circumstances, or (ii) the failure endangers that person's life, or "
        "causes or is likely to cause that person's health to be endangered "
        "permanently. Case-law gap: 'lawful excuse'. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "the person is under a legal duty imposed by s. 215(1)(a) or (b)",
            "the person fails without lawful excuse to perform that duty",
            "either the person to whom the duty is owed is in destitute or "
            "necessitous circumstances, or the failure endangers that "
            "person's life, or causes or is likely to cause that person's "
            "health to be endangered permanently",
        ],
        "Every person commits an offence who, being under a legal duty within "
        "the meaning of subsection (1), fails without lawful excuse to "
        "perform that duty, if (a) with respect to a duty imposed by "
        "paragraph (1)(a) or (b), (i) the person to whom the duty is owed is "
        "in destitute or necessitous circumstances, or (ii) the failure to "
        "perform the duty endangers the life of the person to whom the duty "
        "is owed, or causes or is likely to cause the health of that person "
        "to be endangered permanently",
    ),
    R(
        "CC-215-2-b",
        "215(2)(b)",
        "215",
        "prohibition",
        "every person under a legal duty within the meaning of s. 215(1)(c)",
        "A person under a legal duty imposed by s. 215(1)(c) commits an "
        "offence if they fail without lawful excuse to perform it, and the "
        "failure endangers the life of the person owed the duty, or causes "
        "or is likely to cause that person's health to be injured "
        "permanently. Case-law gap: 'lawful excuse'. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "the person is under a legal duty imposed by s. 215(1)(c)",
            "the person fails without lawful excuse to perform that duty",
            "the failure endangers the life of the person to whom the duty is "
            "owed, or causes or is likely to cause that person's health to be "
            "injured permanently",
        ],
        "(b) with respect to a duty imposed by paragraph (1)(c), the failure "
        "to perform the duty endangers the life of the person to whom the "
        "duty is owed or causes or is likely to cause the health of that "
        "person to be injured permanently.",
    ),
    R(
        "CC-215-3",
        "215(3)",
        "215",
        "penalty",
        "a court sentencing a person who commits an offence under s. 215(2)",
        "Every one who commits an offence under s. 215(2) is (a) guilty of an "
        "indictable offence and liable to imprisonment for a term not "
        "exceeding five years, or (b) guilty of an offence punishable on "
        "summary conviction. External gap: the general summary conviction "
        "penalty (s. 787(1)).",
        [],
        "Every one who commits an offence under subsection (2) (a) is guilty "
        "of an indictable offence and liable to imprisonment for a term not "
        "exceeding five years; or (b) is guilty of an offence punishable on "
        "summary conviction.",
    ),
    R(
        "CC-215-4-b",
        "215(4)(b)",
        "215",
        "definition",
        "the Act",
        "In proceedings under s. 215, evidence that a person has in any way "
        "recognized a child as being their child is, absent evidence to the "
        "contrary, proof that the child is their child (a rebuttable "
        "presumption, carried as a definition "
        "by convention, as the core has no presumption kind). Prose conditions marked debt (Design Plan v2).",
        [
            "the proceedings are under s. 215",
            "there is evidence that the person has in any way recognized the "
            "child as being their child",
            "there is no evidence to the contrary",
        ],
        "(b) evidence that a person has in any way recognized a child as "
        "being his child is, in the absence of any evidence to the contrary, "
        "proof that the child is his child",
    ),
    R(
        "CC-215-4-c",
        "215(4)(c)",
        "215",
        "definition",
        "the Act",
        "In proceedings under s. 215, evidence that a person has failed for "
        "one month to make provision for the maintenance of any child of "
        "theirs under sixteen is, absent evidence to the contrary, proof "
        "that the person has failed without lawful excuse to provide "
        "necessaries of life for the child (a rebuttable presumption, carried as a "
        "definition by convention, as the core has no presumption kind). Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the proceedings are under s. 215",
            "there is evidence that the person has failed for a period of one "
            "month to make provision for the maintenance of a child of theirs "
            "under the age of sixteen years",
            "there is no evidence to the contrary",
        ],
        "(c) evidence that a person has failed for a period of one month to "
        "make provision for the maintenance of any child of theirs under the "
        "age of sixteen years is, in the absence of any evidence to the "
        "contrary, proof that the person has failed without lawful excuse to "
        "provide necessaries of life for the child",
    ),
    R(
        "CC-215-4-d",
        "215(4)(d)",
        "215",
        "definition",
        "the Act",
        "In proceedings under s. 215, it is not a defence that a spouse, "
        "common-law partner or child is receiving or has received "
        "necessaries of life from another person who is not under a legal "
        "duty to provide them. Carried as a definition by convention, as the "
        "core has no kind for excluding a defence. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "the proceedings are under s. 215",
            "the spouse, common-law partner or child is receiving or has "
            "received necessaries of life from another person who is not "
            "under a legal duty to provide them",
        ],
        "(d) the fact that a spouse or common-law partner or child is "
        "receiving or has received necessaries of life from another person "
        "who is not under a legal duty to provide them is not a defence.",
    ),
    # ---------------- ss. 216 to 217.1: Duties ----------------
    R(
        "CC-216",
        "216",
        "216",
        "duty",
        "every one who undertakes to administer surgical or medical treatment "
        "to another person or to do any other lawful act that may endanger "
        "the life of another person",
        "Every one who undertakes to administer surgical or medical treatment "
        "to another person, or to do any other lawful act that may endanger "
        "another person's life, is under a legal duty to have and to use "
        "reasonable knowledge, skill and care in doing so, except in cases "
        "of necessity. Case-law gaps: 'reasonable knowledge, skill and care' "
        "and 'cases of necessity'. Prose conditions marked debt (Design Plan "
        "v2).",
        [
            "the person undertakes to administer surgical or medical "
            "treatment to another person, or to do any other lawful act that "
            "may endanger the life of another person",
            "it is not a case of necessity",
        ],
        "Every one who undertakes to administer surgical or medical treatment "
        "to another person or to do any other lawful act that may endanger "
        "the life of another person is, except in cases of necessity, under "
        "a legal duty to have and to use reasonable knowledge, skill and care "
        "in so doing.",
    ),
    R(
        "CC-217",
        "217",
        "217",
        "duty",
        "every one who undertakes to do an act",
        "Every one who undertakes to do an act is under a legal duty to do it "
        "if an omission to do the act is or may be dangerous to life. "
        "Case-law gap: what counts as an undertaking. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the person undertakes to do an act",
            "an omission to do the act is or may be dangerous to life",
        ],
        "Every one who undertakes to do an act is under a legal duty to do it "
        "if an omission to do the act is or may be dangerous to life.",
    ),
    R(
        "CC-217.1",
        "217.1",
        "217.1",
        "duty",
        "every one who undertakes, or has the authority, to direct how "
        "another person does work or performs a task",
        "Every one who undertakes, or has the authority, to direct how "
        "another person does work or performs a task is under a legal duty to "
        "take reasonable steps to prevent bodily harm to that person, or any "
        "other person, arising from that work or task. External gap: bodily "
        "harm (s. 2). Case-law gap: 'reasonable steps'. French version: "
        "\"mesures voulues\" for 'reasonable steps', and \"blessure "
        "corporelle\" rather than the s. 2 defined term \"lésions "
        "corporelles\"; the English text is encoded. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the person undertakes, or has the authority, to direct how "
            "another person does work or performs a task",
        ],
        "Every one who undertakes, or has the authority, to direct how "
        "another person does work or performs a task is under a legal duty "
        "to take reasonable steps to prevent bodily harm to that person, or "
        "any other person, arising from that work or task.",
    ),
    # ---------------- s. 218: Abandoning child ----------------
    R(
        "CC-218",
        "218",
        "218",
        "prohibition",
        "every one",
        "Every one who unlawfully abandons or exposes a child under the age "
        "of ten years, so that its life is or is likely to be endangered or "
        "its health is or is likely to be permanently injured, is (a) guilty "
        "of an indictable offence and liable to imprisonment for a term not "
        "exceeding five years, or (b) guilty of an offence punishable on "
        "summary conviction. External gaps: child (the s. 214 definition is "
        "repealed) and the general summary conviction penalty (s. 787(1)). "
        "Case-law gap: 'unlawfully'. Prose conditions marked debt (Design "
        "Plan v2).",
        [
            "the person unlawfully abandons or exposes a child",
            "the child is under the age of ten years",
            "as a result, the child's life is or is likely to be endangered, "
            "or its health is or is likely to be permanently injured",
        ],
        "Every one who unlawfully abandons or exposes a child who is under "
        "the age of ten years, so that its life is or is likely to be "
        "endangered or its health is or is likely to be permanently injured, "
        "(a) is guilty of an indictable offence and liable to imprisonment "
        "for a term not exceeding five years; or (b) is guilty of an offence "
        "punishable on summary conviction.",
        defLinks=["CC-214-AOE"],
    ),
    # ---------------- s. 219: Criminal negligence ----------------
    R(
        "CC-219-1",
        "219(1)",
        "219",
        "definition",
        "the Act",
        "Every one is criminally negligent who, (a) in doing anything, or "
        "(b) in omitting to do anything that it is their duty to do, shows "
        "wanton or reckless disregard for the lives or safety of other "
        "persons. Case-law gap: the standard of 'wanton or reckless "
        "disregard' (a marked and substantial departure). Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the person does anything, or omits to do anything that it is "
            "their duty to do",
            "in so doing, the person shows wanton or reckless disregard for "
            "the lives or safety of other persons",
        ],
        "Every one is criminally negligent who (a) in doing anything, or (b) "
        "in omitting to do anything that it is his duty to do, shows wanton "
        "or reckless disregard for the lives or safety of other persons.",
        defLinks=["CC-219-2"],
    ),
    R(
        "CC-219-2",
        "219(2)",
        "219",
        "definition",
        "the Act",
        "For s. 219, 'duty' means a duty imposed by law.",
        [],
        "For the purposes of this section, duty means a duty imposed by law.",
    ),
    # ---------------- s. 220: Causing death by criminal negligence ----------------
    R(
        "CC-220",
        "220",
        "220",
        "prohibition",
        "every person",
        "Every person who by criminal negligence causes death to another "
        "person is guilty of an indictable offence; the penalty tiers are in "
        "paragraphs 220(a) and (b), encoded separately. Relied on from "
        "cc-homicide-causation: causing death and culpable homicide by "
        "criminal negligence (s. 222(5)(b)).",
        ["the person by criminal negligence causes death to another person"],
        "Every person who by criminal negligence causes death to another "
        "person is guilty of an indictable offence",
        defLinks=["CC-219-1"],
    ),
    R(
        "CC-220-a",
        "220(a)",
        "220",
        "penalty",
        "a court sentencing a person who causes death by criminal negligence",
        "Where a firearm is used in the commission of the offence, the "
        "offender is liable to imprisonment for life and to a minimum "
        "punishment of imprisonment for four years. External gap: firearm "
        "(s. 2).",
        ["a firearm is used in the commission of the offence"],
        "(a) where a firearm is used in the commission of the offence, to "
        "imprisonment for life and to a minimum punishment of imprisonment "
        "for a term of four years",
        defLinks=["CC-219-1"],
    ),
    R(
        "CC-220-b",
        "220(b)",
        "220",
        "penalty",
        "a court sentencing a person who causes death by criminal negligence",
        "In any other case (no firearm used), the offender is liable to "
        "imprisonment for life.",
        ["no firearm is used in the commission of the offence"],
        "(b) in any other case, to imprisonment for life.",
        defLinks=["CC-219-1"],
    ),
    # ---------------- s. 221: Causing bodily harm by criminal negligence ----------------
    R(
        "CC-221",
        "221",
        "221",
        "prohibition",
        "every person",
        "Every person who by criminal negligence causes bodily harm to "
        "another person is (a) guilty of an indictable offence and liable to "
        "imprisonment for not more than 10 years, or (b) guilty of an "
        "offence punishable on summary conviction. External gaps: bodily "
        "harm (s. 2) and the general summary conviction penalty (s. 787(1)).",
        ["the person by criminal negligence causes bodily harm to another "
         "person"],
        "Every person who by criminal negligence causes bodily harm to "
        "another person is guilty of (a) an indictable offence and liable to "
        "imprisonment for a term of not more than 10 years; or (b) an "
        "offence punishable on summary conviction.",
        defLinks=["CC-219-1"],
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


# Edge-existence combination theorems (rule id, target, kind): none,
# since no provision in ss. 214 to 221 overrides another.
COMBOS = []

# Pre-drafting golden cases fixed from the provision text (no typed
# formulas and no amounts in ss. 214 to 221). See notes in claim #909.
GOLDEN = [
    (
        "golden_220_death_by_criminal_negligence_rests_on_219",
        '(rule_CC_220.defLinks.contains "CC-219-1" && '
        'rule_CC_220_a.kind == .penalty && '
        'rule_CC_220_b.kind == .penalty) = true',
    ),
    (
        "golden_219_duty_is_a_duty_imposed_by_law",
        '(rule_CC_219_1.defLinks.contains "CC-219-2" && '
        'rule_CC_219_2.kind == .definition) = true',
    ),
    (
        "golden_218_abandoning_a_child_uses_214",
        '(rule_CC_218.defLinks.contains "CC-214-AOE" && '
        'rule_CC_218.kind == .prohibition) = true',
    ),
    (
        "golden_215_three_duties_two_offences",
        '(rule_CC_215_1_a.kind == .duty && rule_CC_215_1_b.kind == .duty && '
        'rule_CC_215_1_c.kind == .duty && '
        'rule_CC_215_2_a.kind == .prohibition && '
        'rule_CC_215_2_b.kind == .prohibition && '
        'rule_CC_215_1_a.defLinks.contains "CC-214-GUARD") = true',
    ),
    (
        "golden_221_bodily_harm_by_criminal_negligence_rests_on_219",
        'rule_CC_221.defLinks.contains "CC-219-1" = true',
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


CCDN_FACTS = {
    "personUnderCharge",
    "unableToWithdrawFromCharge",
    "unableToProvideSelfNecessaries",
    "dutyUnder215_1aOr1b",
    "dutyUnder215_1c",
    "failsToPerformDuty",
    "hasLawfulExcuse",
    "inDestituteOrNecessitousCircumstances",
    "endangersLife",
    "causesOrLikelyPermanentHealthEndangerment",
    "causesOrLikelyPermanentHealthInjury",
    "proceedingsUnderS215",
    "evidenceRecognizedChild",
    "evidenceToTheContrary",
    "receivedNecessariesFromPersonWithoutLegalDuty",
    "undertakesMedicalOrLifeEndangeringAct",
    "isCaseOfNecessity",
    "undertakesToDoAct",
    "omissionMayBeDangerousToLife",
    "undertakesOrHasAuthorityToDirectWork",
    "unlawfullyAbandonsOrExposesChild",
    "actsOrOmitsLegalDuty",
    "showsWantonOrRecklessDisregardForLifeOrSafety",
    "causesDeathByCriminalNegligence",
    "firearmUsedInOffence",
    "causesBodilyHarmByCriminalNegligence",
}


def df(x):
    return {"hasFact": x}


def dand(a, b):
    return {"and": [a, b]}


def dor(a, b):
    return {"or": [a, b]}


def dnot(a):
    return {"not": a}


def dall(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = dand(res, x)
    return res


def dany(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = dor(res, x)
    return res


# Stage 4a typed CcDnCond predicates for all 16 conditional rules (0 string atoms).
CCDN_CONDS = {
    "CC-215-1-a": {"childAgeBelow": 16},
    "CC-215-1-c": dall(
        df("personUnderCharge"),
        df("unableToWithdrawFromCharge"),
        df("unableToProvideSelfNecessaries"),
    ),
    "CC-215-2-a": dall(
        df("dutyUnder215_1aOr1b"),
        df("failsToPerformDuty"),
        dnot(df("hasLawfulExcuse")),
        dany(
            df("inDestituteOrNecessitousCircumstances"),
            df("endangersLife"),
            df("causesOrLikelyPermanentHealthEndangerment"),
        ),
    ),
    "CC-215-2-b": dall(
        df("dutyUnder215_1c"),
        df("failsToPerformDuty"),
        dnot(df("hasLawfulExcuse")),
        dor(df("endangersLife"), df("causesOrLikelyPermanentHealthInjury")),
    ),
    "CC-215-4-b": dall(
        df("proceedingsUnderS215"),
        df("evidenceRecognizedChild"),
        dnot(df("evidenceToTheContrary")),
    ),
    "CC-215-4-c": dall(
        df("proceedingsUnderS215"),
        {"maintenanceFailureMonthsAtLeast": 1},
        {"childAgeBelow": 16},
        dnot(df("evidenceToTheContrary")),
    ),
    "CC-215-4-d": dand(
        df("proceedingsUnderS215"),
        df("receivedNecessariesFromPersonWithoutLegalDuty"),
    ),
    "CC-216": dand(df("undertakesMedicalOrLifeEndangeringAct"), dnot(df("isCaseOfNecessity"))),
    "CC-217": dand(df("undertakesToDoAct"), df("omissionMayBeDangerousToLife")),
    "CC-217.1": df("undertakesOrHasAuthorityToDirectWork"),
    "CC-218": dall(
        df("unlawfullyAbandonsOrExposesChild"),
        {"childAgeBelow": 10},
        dor(df("endangersLife"), df("causesOrLikelyPermanentHealthInjury")),
    ),
    "CC-219-1": dand(df("actsOrOmitsLegalDuty"), df("showsWantonOrRecklessDisregardForLifeOrSafety")),
    "CC-220": df("causesDeathByCriminalNegligence"),
    "CC-220-a": df("firearmUsedInOffence"),
    "CC-220-b": dnot(df("firearmUsedInOffence")),
    "CC-221": df("causesBodilyHarmByCriminalNegligence"),
}

COND_CASES = [
    # s. 215(1)(a), (c) duties
    ("cond_ccdn_215_1a_age15_true", "evalRuleCcDnCond rule_CC_215_1_a { childAge := 15 } = true"),
    ("cond_ccdn_215_1a_age16_false", "evalRuleCcDnCond rule_CC_215_1_a { childAge := 16 } = false"),
    ("cond_ccdn_215_1c_true", "evalRuleCcDnCond rule_CC_215_1_c { facts := [.personUnderCharge, .unableToWithdrawFromCharge, .unableToProvideSelfNecessaries] } = true"),
    ("cond_ccdn_215_1c_able_to_withdraw_false", "evalRuleCcDnCond rule_CC_215_1_c { facts := [.personUnderCharge, .unableToProvideSelfNecessaries] } = false"),
    # s. 215(2)(a), (b) offences
    ("cond_ccdn_215_2a_destitute_true", "evalRuleCcDnCond rule_CC_215_2_a { facts := [.dutyUnder215_1aOr1b, .failsToPerformDuty, .inDestituteOrNecessitousCircumstances] } = true"),
    ("cond_ccdn_215_2a_endangers_life_true", "evalRuleCcDnCond rule_CC_215_2_a { facts := [.dutyUnder215_1aOr1b, .failsToPerformDuty, .endangersLife] } = true"),
    ("cond_ccdn_215_2a_perm_health_true", "evalRuleCcDnCond rule_CC_215_2_a { facts := [.dutyUnder215_1aOr1b, .failsToPerformDuty, .causesOrLikelyPermanentHealthEndangerment] } = true"),
    ("cond_ccdn_215_2a_lawful_excuse_false", "evalRuleCcDnCond rule_CC_215_2_a { facts := [.dutyUnder215_1aOr1b, .failsToPerformDuty, .hasLawfulExcuse, .endangersLife] } = false"),
    ("cond_ccdn_215_2b_endangers_life_true", "evalRuleCcDnCond rule_CC_215_2_b { facts := [.dutyUnder215_1c, .failsToPerformDuty, .endangersLife] } = true"),
    ("cond_ccdn_215_2b_perm_injury_true", "evalRuleCcDnCond rule_CC_215_2_b { facts := [.dutyUnder215_1c, .failsToPerformDuty, .causesOrLikelyPermanentHealthInjury] } = true"),
    ("cond_ccdn_215_2b_lawful_excuse_false", "evalRuleCcDnCond rule_CC_215_2_b { facts := [.dutyUnder215_1c, .failsToPerformDuty, .hasLawfulExcuse, .endangersLife] } = false"),
    # s. 215(4)(b), (c), (d) presumptions
    ("cond_ccdn_215_4b_true", "evalRuleCcDnCond rule_CC_215_4_b { facts := [.proceedingsUnderS215, .evidenceRecognizedChild] } = true"),
    ("cond_ccdn_215_4b_contrary_false", "evalRuleCcDnCond rule_CC_215_4_b { facts := [.proceedingsUnderS215, .evidenceRecognizedChild, .evidenceToTheContrary] } = false"),
    ("cond_ccdn_215_4c_1m_age15_true", "evalRuleCcDnCond rule_CC_215_4_c { childAge := 15, maintenanceFailureMonths := 1, facts := [.proceedingsUnderS215] } = true"),
    ("cond_ccdn_215_4c_0m_false", "evalRuleCcDnCond rule_CC_215_4_c { childAge := 15, maintenanceFailureMonths := 0, facts := [.proceedingsUnderS215] } = false"),
    ("cond_ccdn_215_4c_age16_false", "evalRuleCcDnCond rule_CC_215_4_c { childAge := 16, maintenanceFailureMonths := 1, facts := [.proceedingsUnderS215] } = false"),
    ("cond_ccdn_215_4c_contrary_false", "evalRuleCcDnCond rule_CC_215_4_c { childAge := 10, maintenanceFailureMonths := 2, facts := [.proceedingsUnderS215, .evidenceToTheContrary] } = false"),
    ("cond_ccdn_215_4d_true", "evalRuleCcDnCond rule_CC_215_4_d { facts := [.proceedingsUnderS215, .receivedNecessariesFromPersonWithoutLegalDuty] } = true"),
    ("cond_ccdn_215_4d_false", "evalRuleCcDnCond rule_CC_215_4_d { facts := [.proceedingsUnderS215] } = false"),
    # ss. 216, 217, 217.1 duties of care
    ("cond_ccdn_216_true", "evalRuleCcDnCond rule_CC_216 { facts := [.undertakesMedicalOrLifeEndangeringAct] } = true"),
    ("cond_ccdn_216_necessity_false", "evalRuleCcDnCond rule_CC_216 { facts := [.undertakesMedicalOrLifeEndangeringAct, .isCaseOfNecessity] } = false"),
    ("cond_ccdn_217_true", "evalRuleCcDnCond rule_CC_217 { facts := [.undertakesToDoAct, .omissionMayBeDangerousToLife] } = true"),
    ("cond_ccdn_217_not_dangerous_false", "evalRuleCcDnCond rule_CC_217 { facts := [.undertakesToDoAct] } = false"),
    ("cond_ccdn_217_1_true", "evalRuleCcDnCond rule_CC_217_1 { facts := [.undertakesOrHasAuthorityToDirectWork] } = true"),
    ("cond_ccdn_217_1_false", "evalRuleCcDnCond rule_CC_217_1 {} = false"),
    # s. 218 abandoning child under 10
    ("cond_ccdn_218_age9_true", "evalRuleCcDnCond rule_CC_218 { childAge := 9, facts := [.unlawfullyAbandonsOrExposesChild, .endangersLife] } = true"),
    ("cond_ccdn_218_age9_perm_injury_true", "evalRuleCcDnCond rule_CC_218 { childAge := 9, facts := [.unlawfullyAbandonsOrExposesChild, .causesOrLikelyPermanentHealthInjury] } = true"),
    ("cond_ccdn_218_age10_false", "evalRuleCcDnCond rule_CC_218 { childAge := 10, facts := [.unlawfullyAbandonsOrExposesChild, .endangersLife] } = false"),
    ("cond_ccdn_218_no_danger_false", "evalRuleCcDnCond rule_CC_218 { childAge := 5, facts := [.unlawfullyAbandonsOrExposesChild] } = false"),
    # ss. 219-221 criminal negligence
    ("cond_ccdn_219_1_true", "evalRuleCcDnCond rule_CC_219_1 { facts := [.actsOrOmitsLegalDuty, .showsWantonOrRecklessDisregardForLifeOrSafety] } = true"),
    ("cond_ccdn_219_1_no_disregard_false", "evalRuleCcDnCond rule_CC_219_1 { facts := [.actsOrOmitsLegalDuty] } = false"),
    ("cond_ccdn_220_true", "evalRuleCcDnCond rule_CC_220 { facts := [.causesDeathByCriminalNegligence] } = true"),
    ("cond_ccdn_220_false", "evalRuleCcDnCond rule_CC_220 {} = false"),
    ("cond_ccdn_220_a_firearm_true", "evalRuleCcDnCond rule_CC_220_a { facts := [.firearmUsedInOffence] } = true"),
    ("cond_ccdn_220_a_no_firearm_false", "evalRuleCcDnCond rule_CC_220_a {} = false"),
    ("cond_ccdn_220_b_no_firearm_true", "evalRuleCcDnCond rule_CC_220_b {} = true"),
    ("cond_ccdn_220_b_firearm_false", "evalRuleCcDnCond rule_CC_220_b { facts := [.firearmUsedInOffence] } = false"),
    ("cond_ccdn_220_ab_mutual_exclusion", "(evalRuleCcDnCond rule_CC_220_a { facts := [.firearmUsedInOffence] } && !evalRuleCcDnCond rule_CC_220_b { facts := [.firearmUsedInOffence] }) = true"),
    ("cond_ccdn_221_true", "evalRuleCcDnCond rule_CC_221 { facts := [.causesBodilyHarmByCriminalNegligence] } = true"),
    ("cond_ccdn_221_false", "evalRuleCcDnCond rule_CC_221 {} = false"),
]


def render_ccdn_cond(c):
    (k, v), = c.items()
    if k == "hasFact":
        return f"CcDnCond.hasFact .{v}"
    if k in ("childAgeBelow", "maintenanceFailureMonthsAtLeast"):
        return f"CcDnCond.{k} {v}"
    if k == "not":
        return f"CcDnCond.not ({render_ccdn_cond(v)})"
    a, b = v
    return f"CcDnCond.{k} ({render_ccdn_cond(a)}) ({render_ccdn_cond(b)})"


def check_ccdn_cond(c, rid, failures):
    if not isinstance(c, dict) or len(c) != 1:
        failures.append(f"{rid}: malformed ccDnCond node {c!r}")
        return
    (k, v), = c.items()
    if k == "hasFact":
        if v not in CCDN_FACTS:
            failures.append(f"{rid}: unknown CcDnFact {v!r}")
    elif k in ("childAgeBelow", "maintenanceFailureMonthsAtLeast"):
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            failures.append(f"{rid}: bad numeric bound for {k}: {v!r}")
    elif k == "not":
        check_ccdn_cond(v, rid, failures)
    elif k in ("and", "or"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_ccdn_cond(v[0], rid, failures)
        check_ccdn_cond(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown ccDnCond node {k!r}")


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-duties-negligence.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-duties-negligence "
        "(ss. 214 to 221)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.DutiesNegligence")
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
        if r.get("ccDnCond") is not None:
            lines.append(f"    defLinks := [{links}],")
            lines.append(
                f"    ccDnCond := some ({render_ccdn_cond(r['ccDnCond'])}) }}"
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
        "rules.all (fun r => r.conditions.isEmpty || r.ccDnCond.isSome) = true := by decide"
    )
    for name, stmt in COND_CASES:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.DutiesNegligence")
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
        dc = CCDN_CONDS.get(r["id"])
        r["ccDnCond"] = dc
        if dc is not None:
            check_ccdn_cond(dc, r["id"], failures)
        elif r["conditions"]:
            failures.append(
                f"{r['id']}: conditional rule missing ccDnCond"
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
    lifted = sum(1 for r in rules if r.get("ccDnCond") is not None)
    print(
        f"{CHAPTER} cc-duties-negligence: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{lifted} lifted conditions ({len(COND_CASES)} cond cases + coverage theorem), "
        f"rendered DutiesNegligence.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, defLink, and ccDnCond checks pass"
    )


if __name__ == "__main__":
    main()
