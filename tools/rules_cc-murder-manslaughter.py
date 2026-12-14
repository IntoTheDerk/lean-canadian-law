#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
# Drafting family: Google Gemini 4 Neon (via Antigravity; Lift claim #1030)
# Reading family: Anthropic Claude Fable 5.2 (via Claude Code CLI; cross-family second reading of lift)
"""Rules block cc-murder-manslaughter: Criminal Code (C-46), Part VIII,
ss. 229 to 240: murder (s. 229), classification of murder (s. 231),
provocation (s. 232), infanticide (s. 233), manslaughter (s. 234), the
minimum punishment rule in s. 235(2), punishment for manslaughter
(s. 236) and infanticide (s. 237), killing an unborn child in the act
of birth (s. 238), attempted murder (s. 239) and accessory after the
fact to murder (s. 240). Split from cc-offences-person per Steward's
decision on claim issue #180.

Statement hash: stmt-fc509f1b (the cc-offences-person brief hash, from
claim issue #180; this sub-block has no brief page of its own yet).
Claim issue: #903.

Pilot reliance: pilot-cc already encodes s. 235(1) (CC-235-1). It is
not duplicated here; this slice encodes s. 235(2) only. Sections 230
and 231(3.1) are repealed and carry no rule.

No provision in ss. 229 to 240 computes a numeric amount (the minimum
and maximum terms are fixed sentences, recorded in statements and
conditions); no rule carries a typed formula and no worked fact
patterns are owed. Prose conditions in `conditions` are recorded as
marked debt under Design Plan v2.

Marked gaps (definition closure): encoded in-block: murder
(s. 229(a)(i), (a)(ii), (b), (c)), first and second degree murder
(s. 231), provocation (s. 232(2)), infanticide (s. 233), manslaughter
(s. 234), earlier offence (s. 239(2) and (3)). Relied on from other
blocks by reference, not duplicated: culpable homicide and human being
(ss. 222(5) and 223(1), cc-homicide-causation), counsel (s. 22(3),
pilot-cc), attempt and accessory after the fact (ss. 24 and 23(1),
cc-parties-defences), criminal harassment (s. 264(1), pilot-cc),
s. 235(1) (pilot-cc). Named external gaps: bodily harm, prison,
firearm, intimate partner and newly-born child (s. 2); restricted and
prohibited firearm (s. 84); terrorist activity (s. 83.01); criminal
organization (s. 467.1); exploitation (s. 279.04); the offences
cross-referenced by number in ss. 231(5), (6.2) and 239(2); Part XXIII.
Case-law gaps: subjective intent and recklessness (s. 229), planned and
deliberate (s. 231(2)), heat of passion and the ordinary person
(s. 232), unlawful object (s. 229(c)), good faith (s. 238(2)). Mental
elements that live in case law are marked as gaps, never as satisfied
rules.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links, and renders
CaLaw/Rules/MurderManslaughter.lean and
results/cc-murder-manslaughter-rules.json.

Run: python3 tools/rules_cc-murder-manslaughter.py
Then: lake env lean CaLaw/Rules/MurderManslaughter.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "MurderManslaughter.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-murder-manslaughter-rules.json")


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




MURDER_DEFS = ["CC-229-a-i", "CC-229-a-ii", "CC-229-b", "CC-229-c"]

DATA = [
    # ---------------- s. 229: Murder ----------------
    R(
        "CC-229-a-i",
        "229(a)(i)",
        "229",
        "definition",
        "the Act",
        "Culpable homicide is murder where the person who causes the death "
        "of a human being means to cause that death. Relied on from "
        "cc-homicide-causation: culpable homicide and human being "
        "(ss. 222(5) and 223(1)). Case-law gap: the content of 'means to "
        "cause' (subjective intent). Prose conditions marked debt (Design "
        "Plan v2).",
        [
            "the homicide is culpable homicide",
            "the person who causes the death of a human being means to cause "
            "that death",
        ],
        "Culpable homicide is murder (a) where the person who causes the "
        "death of a human being (i) means to cause his death",
    ),
    R(
        "CC-229-a-ii",
        "229(a)(ii)",
        "229",
        "definition",
        "the Act",
        "Culpable homicide is murder where the person who causes the death "
        "of a human being means to cause that human being bodily harm that "
        "the person knows is likely to cause death, and is reckless whether "
        "death ensues or not. External gap: bodily harm (s. 2). Case-law "
        "gaps: knowledge of likelihood and recklessness. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the homicide is culpable homicide",
            "the person who causes the death means to cause the human being "
            "bodily harm",
            "the person knows the bodily harm is likely to cause death",
            "the person is reckless whether death ensues or not",
        ],
        "means to cause him bodily harm that he knows is likely to cause "
        "his death, and is reckless whether death ensues or not",
    ),
    R(
        "CC-229-b",
        "229(b)",
        "229",
        "definition",
        "the Act",
        "Culpable homicide is murder where a person who means to cause death "
        "to one human being, or means to cause that human being bodily harm "
        "the person knows is likely to cause death and is reckless whether "
        "death ensues, by accident or mistake causes the death of another "
        "human being, even though the person does not mean to cause death or "
        "bodily harm to that other human being (transferred intent). "
        "External gap: bodily harm (s. 2). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the homicide is culpable homicide",
            "the person means to cause death to a human being, or means to "
            "cause that human being bodily harm the person knows is likely "
            "to cause death and is reckless whether death ensues or not",
            "by accident or mistake the person causes the death of another "
            "human being",
        ],
        "where a person, meaning to cause death to a human being or meaning "
        "to cause him bodily harm that he knows is likely to cause his death, "
        "and being reckless whether death ensues or not, by accident or "
        "mistake causes death to another human being, notwithstanding that "
        "he does not mean to cause death or bodily harm to that human being",
    ),
    R(
        "CC-229-c",
        "229(c)",
        "229",
        "definition",
        "the Act",
        "Culpable homicide is murder where a person, for an unlawful object, "
        "does anything that the person knows is likely to cause death, and by "
        "doing so causes the death of a human being, even if the person "
        "desires to effect the object without causing death or bodily harm "
        "to anyone. Case-law gap: the reach of 'unlawful object' and the "
        "subjective knowledge standard. Prose conditions marked debt (Design "
        "Plan v2).",
        [
            "the homicide is culpable homicide",
            "the person acts for an unlawful object",
            "the person does anything that they know is likely to cause death",
            "by doing so the person causes the death of a human being",
        ],
        "if a person, for an unlawful object, does anything that they know is "
        "likely to cause death, and by doing so causes the death of a human "
        "being, even if they desire to effect their object without causing "
        "death or bodily harm to any human being",
    ),
    # ---------------- s. 231: Classification of murder ----------------
    R(
        "CC-231-1",
        "231(1)",
        "231",
        "definition",
        "the Act",
        "Murder is classified as either first degree murder or second degree "
        "murder.",
        [],
        "Murder is first degree murder or second degree murder.",
        defLinks=MURDER_DEFS,
    ),
    R(
        "CC-231-2",
        "231(2)",
        "231",
        "definition",
        "the Act",
        "Murder is first degree murder when it is planned and deliberate. "
        "Case-law gap: the meaning of 'planned and deliberate'. Prose "
        "conditions marked debt (Design Plan v2).",
        ["the murder is planned and deliberate"],
        "Murder is first degree murder when it is planned and deliberate.",
        defLinks=["CC-231-1"] + MURDER_DEFS,
    ),
    R(
        "CC-231-3",
        "231(3)",
        "231",
        "definition",
        "the Act",
        "Without limiting s. 231(2), murder is planned and deliberate when it "
        "is committed under an arrangement by which money or anything of "
        "value passes, is intended to pass, or is promised from one person to "
        "another as consideration for the other's causing or assisting in "
        "causing the death of anyone, or counselling another person to do any "
        "act causing or assisting in causing that death (contracted murder). "
        "Relied on from pilot-cc: counsel (s. 22(3)). French version: the "
        "French text deems such a murder first degree murder directly, and "
        "only as to the parties to the arrangement (\"est assimilé au "
        "meurtre au premier degré quant aux parties intéressées\"), where "
        "the English makes it planned and deliberate; the English text is "
        "encoded. Prose conditions marked debt (Design Plan v2).",
        [
            "the murder is committed pursuant to an arrangement under which "
            "money or anything of value passes, is intended to pass, or is "
            "promised from one person to another",
            "the money or thing of value is consideration for the other "
            "person's causing or assisting in causing the death of anyone, "
            "or counselling another person to do any act causing or "
            "assisting in causing that death",
        ],
        "murder is planned and deliberate when it is committed pursuant to an "
        "arrangement under which money or anything of value passes or is "
        "intended to pass from one person to another, or is promised by one "
        "person to another, as consideration for that other’s causing or "
        "assisting in causing the death of anyone or counselling another "
        "person to do any act causing or assisting in causing that death.",
        overrides=[
            E(
                "forGreaterCertainty",
                "231(2)",
                "Without limiting the generality of subsection (2)",
                "Subsection (3) names one case that is planned and deliberate "
                "without narrowing the general rule in subsection (2).",
            )
        ],
        defLinks=["CC-231-2"],
    ),
    R(
        "CC-231-4",
        "231(4)",
        "231",
        "definition",
        "the Act",
        "Whether or not the murder is planned and deliberate, murder is first "
        "degree murder when the victim is (a) a police officer, police "
        "constable, constable, sheriff, deputy sheriff, sheriff's officer or "
        "other person employed for the preservation and maintenance of the "
        "public peace, acting in the course of duties; (b) a warden, deputy "
        "warden, instructor, keeper, jailer, guard or other officer or "
        "permanent employee of a prison, acting in the course of duties; or "
        "(c) a person working in a prison with the permission of the prison "
        "authorities and acting in the course of that work. External gap: "
        "prison (s. 2). Case-law gap: whether the accused must know the "
        "victim's status. Prose conditions marked debt (Design Plan v2).",
        [
            "the victim is one of: (a) a police officer, police constable, "
            "constable, sheriff, deputy sheriff, sheriff's officer or other "
            "person employed for the preservation and maintenance of the "
            "public peace; (b) a warden, deputy warden, instructor, keeper, "
            "jailer, guard or other officer or a permanent employee of a "
            "prison; or (c) a person working in a prison with the permission "
            "of the prison authorities",
            "the victim is acting in the course of their duties, or for "
            "(c) in the course of their work in the prison",
        ],
        "Irrespective of whether a murder is planned and deliberate on the "
        "part of any person, murder is first degree murder when the victim is "
        "(a) a police officer, police constable, constable, sheriff, deputy "
        "sheriff, sheriff’s officer or other person employed for the "
        "preservation and maintenance of the public peace, acting in the "
        "course of his duties; (b) a warden, deputy warden, instructor, "
        "keeper, jailer, guard or other officer or a permanent employee of a "
        "prison, acting in the course of his duties; or (c) a person working "
        "in a prison with the permission of the prison authorities and acting "
        "in the course of his work therein.",
        defLinks=["CC-231-1"] + MURDER_DEFS,
    ),
    R(
        "CC-231-5",
        "231(5)",
        "231",
        "definition",
        "the Act",
        "Whether or not the murder is planned and deliberate, murder is first "
        "degree murder in respect of a person when that person causes the "
        "death while committing or attempting to commit an offence under "
        "s. 76 (hijacking an aircraft), s. 271 (sexual assault), s. 272 "
        "(sexual assault with a weapon, threats to a third party or causing "
        "bodily harm), s. 273 (aggravated sexual assault), s. 279 (kidnapping "
        "and forcible confinement) or s. 279.1 (hostage taking). The listed "
        "offences are cross-references outside this block. Relied on from "
        "cc-parties-defences: attempt (s. 24). Case-law gaps: the accused "
        "must be a substantial and integral cause of the death, and "
        "'while committing' is read as one continuous transaction. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the death is caused by the person while committing or attempting "
            "to commit an offence under s. 76, 271, 272, 273, 279 or 279.1",
        ],
        "Irrespective of whether a murder is planned and deliberate on the "
        "part of any person, murder is first degree murder in respect of a "
        "person when the death is caused by that person while committing or "
        "attempting to commit an offence under one of the following sections: "
        "(a) section 76 (hijacking an aircraft); (b) section 271 (sexual "
        "assault); (c) section 272 (sexual assault with a weapon, threats to "
        "a third party or causing bodily harm); (d) section 273 (aggravated "
        "sexual assault); (e) section 279 (kidnapping and forcible "
        "confinement); or (f) section 279.1 (hostage taking).",
        defLinks=["CC-231-1"] + MURDER_DEFS,
    ),
    R(
        "CC-231-5.1",
        "231(5.1)",
        "231",
        "definition",
        "the Act",
        "Whether or not the murder is planned and deliberate, murder is first "
        "degree murder when the person causes the death (a) while engaging "
        "in, or after having engaged in, a pattern of coercive or controlling "
        "conduct with intent to cause the victim to believe their physical "
        "or psychological safety is threatened, where the victim is the "
        "person's intimate partner; (b) while exercising control, direction "
        "or influence over the victim's movements with intent to exploit the "
        "victim within the meaning of s. 279.04; (c) while committing or "
        "attempting to commit an offence of a sexual nature or for a sexual "
        "purpose; or (d) while motivated by hate based on colour, race, "
        "religion, national or ethnic origin, age, sex, sexual orientation, "
        "gender identity or expression, or mental or physical disability. "
        "External gaps: intimate partner (s. 2), exploitation (s. 279.04). "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the death is caused by the person in one of these "
            "circumstances: (a) while engaging in, or after having engaged "
            "in, a pattern of coercive or controlling conduct with intent to "
            "cause the victim to believe that the victim's physical or "
            "psychological safety is threatened, where the victim is the "
            "person's intimate partner; (b) while exercising control, "
            "direction or influence over the movements of the victim with "
            "intent to exploit the victim, within the meaning of s. 279.04; "
            "(c) while committing or attempting to commit an offence of a "
            "sexual nature or an offence for a sexual purpose; or (d) while "
            "motivated by hate based on colour, race, religion, national or "
            "ethnic origin, age, sex, sexual orientation, gender identity or "
            "expression, or mental or physical disability",
        ],
        "Irrespective of whether a murder is planned and deliberate on the "
        "part of any person, murder is first degree murder when the death is "
        "caused by that person (a) while engaging in, or after having engaged "
        "in, a pattern of coercive or controlling conduct with intent to "
        "cause the victim to believe that the victim’s physical or "
        "psychological safety is threatened, in the case where the victim is "
        "that person’s intimate partner; (b) while exercising control, "
        "direction or influence over the movements of the victim with intent "
        "to exploit the victim, within the meaning of section 279.04; (c) "
        "while committing or attempting to commit an offence of a sexual "
        "nature or an offence for a sexual purpose; or (d) while motivated by "
        "hate based on colour, race, religion, national or ethnic origin, "
        "age, sex, sexual orientation, gender identity or expression, or "
        "mental or physical disability.",
        defLinks=["CC-231-1"] + MURDER_DEFS,
    ),
    R(
        "CC-231-6",
        "231(6)",
        "231",
        "definition",
        "the Act",
        "Whether or not the murder is planned and deliberate, murder is first "
        "degree murder when the person causes the death while committing or "
        "attempting to commit criminal harassment under s. 264 with intent to "
        "cause the victim to believe that the victim's physical or "
        "psychological safety, or that of anyone known to the victim, is "
        "threatened. Relied on from pilot-cc: criminal harassment "
        "(CC-264-1). Prose conditions marked debt (Design Plan v2).",
        [
            "the death is caused by the person while committing or attempting "
            "to commit an offence under s. 264 (criminal harassment)",
            "with intent to cause the victim to believe that the physical or "
            "psychological safety of the victim, or of anyone known to the "
            "victim, is threatened",
        ],
        "Irrespective of whether a murder is planned and deliberate on the "
        "part of any person, murder is first degree murder when the death is "
        "caused by that person while committing or attempting to commit an "
        "offence under section 264 (criminal harassment) with intent to cause "
        "the victim to believe that the victim’s physical or psychological "
        "safety, or the physical or psychological safety of anyone known to "
        "the victim, is threatened.",
        defLinks=["CC-231-1"] + MURDER_DEFS,
    ),
    R(
        "CC-231-6.01",
        "231(6.01)",
        "231",
        "definition",
        "the Act",
        "Whether or not the murder is planned and deliberate, murder is first "
        "degree murder when the person causes the death while committing or "
        "attempting to commit an indictable offence under the Criminal Code "
        "or any other Act of Parliament, where the act or omission "
        "constituting the offence also constitutes a terrorist activity. "
        "External gap: terrorist activity (s. 83.01). Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the death is caused by the person while committing or attempting "
            "to commit an indictable offence under the Criminal Code or any "
            "other Act of Parliament",
            "the act or omission constituting the offence also constitutes a "
            "terrorist activity",
        ],
        "Irrespective of whether a murder is planned and deliberate on the "
        "part of a person, murder is first degree murder when the death is "
        "caused by that person while committing or attempting to commit an "
        "indictable offence under this or any other Act of Parliament if the "
        "act or omission constituting the offence also constitutes a "
        "terrorist activity.",
        defLinks=["CC-231-1"] + MURDER_DEFS,
    ),
    R(
        "CC-231-6.1",
        "231(6.1)",
        "231",
        "definition",
        "the Act",
        "Whether or not the murder is planned and deliberate, murder is first "
        "degree murder when (a) the person causes the death for the benefit "
        "of, at the direction of or in association with a criminal "
        "organization, or (b) the person causes the death while committing or "
        "attempting to commit an indictable offence under the Criminal Code "
        "or any other Act of Parliament for the benefit of, at the direction "
        "of or in association with a criminal organization. External gap: "
        "criminal organization (s. 467.1). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "either (a) the death is caused by the person for the benefit of, "
            "at the direction of or in association with a criminal "
            "organization; or (b) the death is caused by the person while "
            "committing or attempting to commit an indictable offence under "
            "the Criminal Code or any other Act of Parliament for the benefit "
            "of, at the direction of or in association with a criminal "
            "organization",
        ],
        "Irrespective of whether a murder is planned and deliberate on the "
        "part of a person, murder is first degree murder when (a) the death "
        "is caused by that person for the benefit of, at the direction of or "
        "in association with a criminal organization; or (b) the death is "
        "caused by that person while committing or attempting to commit an "
        "indictable offence under this or any other Act of Parliament for the "
        "benefit of, at the direction of or in association with a criminal "
        "organization.",
        defLinks=["CC-231-1"] + MURDER_DEFS,
    ),
    R(
        "CC-231-6.2",
        "231(6.2)",
        "231",
        "definition",
        "the Act",
        "Whether or not the murder is planned and deliberate, murder is first "
        "degree murder when the person causes the death while committing or "
        "attempting to commit an offence under s. 423.1 (intimidation of a "
        "justice system participant or a journalist). The offence is a "
        "cross-reference outside this block. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the death is caused by the person while committing or attempting "
            "to commit an offence under s. 423.1",
        ],
        "Irrespective of whether a murder is planned and deliberate on the "
        "part of a person, murder is first degree murder when the death is "
        "caused by that person while committing or attempting to commit an "
        "offence under section 423.1.",
        defLinks=["CC-231-1"] + MURDER_DEFS,
    ),
    R(
        "CC-231-7",
        "231(7)",
        "231",
        "definition",
        "the Act",
        "All murder that is not first degree murder (ss. 231(2) to (6.2)) is "
        "second degree murder.",
        ["the murder is not first degree murder"],
        "All murder that is not first degree murder is second degree murder.",
        defLinks=[
            "CC-231-1",
            "CC-231-2",
            "CC-231-3",
            "CC-231-4",
            "CC-231-5",
            "CC-231-5.1",
            "CC-231-6",
            "CC-231-6.01",
            "CC-231-6.1",
            "CC-231-6.2",
        ],
    ),
    # ---------------- s. 232: Provocation ----------------
    R(
        "CC-232-1",
        "232(1)",
        "232",
        "definition",
        "the Act",
        "Culpable homicide that would otherwise be murder may be reduced to "
        "manslaughter if the person who committed it did so in the heat of "
        "passion caused by sudden provocation (provocation is defined in "
        "s. 232(2)). Case-law gap: 'heat of passion'. French version: "
        "\"a ainsi agi dans un accès de colère causé par une provocation "
        "soudaine\" (a fit of anger) is narrower on its face than 'heat of "
        "passion'; the English text is encoded. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the culpable homicide would otherwise be murder",
            "the person who committed it did so in the heat of passion "
            "caused by sudden provocation",
        ],
        "Culpable homicide that otherwise would be murder may be reduced to "
        "manslaughter if the person who committed it did so in the heat of "
        "passion caused by sudden provocation.",
        overrides=[
            E(
                "exception",
                t,
                "Culpable homicide that otherwise would be murder may be "
                "reduced to manslaughter",
                "A partial defence: culpable homicide that meets s. 229 may "
                "be reduced to manslaughter. Section 229 is encoded "
                "paragraph by paragraph, so the edge targets each paragraph."
                if t == "229(a)(i)" else "",
            )
            for t in ("229(a)(i)", "229(a)(ii)", "229(b)", "229(c)")
        ],
        defLinks=["CC-232-2", "CC-234"] + MURDER_DEFS,
    ),
    R(
        "CC-232-2",
        "232(2)",
        "232",
        "definition",
        "the Act",
        "For s. 232, provocation is conduct of the victim that would "
        "constitute an indictable offence under the Criminal Code punishable "
        "by five or more years of imprisonment and that is of such a nature "
        "as to be sufficient to deprive an ordinary person of the power of "
        "self-control, if the accused acted on it on the sudden and before "
        "there was time for their passion to cool. Case-law gap: the "
        "ordinary person standard. Prose conditions marked debt (Design Plan "
        "v2).",
        [
            "the conduct of the victim would constitute an indictable offence "
            "under the Criminal Code that is punishable by five or more years "
            "of imprisonment",
            "the conduct is of such a nature as to be sufficient to deprive "
            "an ordinary person of the power of self-control",
            "the accused acted on it on the sudden and before there was time "
            "for their passion to cool",
        ],
        "Conduct of the victim that would constitute an indictable offence "
        "under this Act that is punishable by five or more years of "
        "imprisonment and that is of such a nature as to be sufficient to "
        "deprive an ordinary person of the power of self-control is "
        "provocation for the purposes of this section, if the accused acted "
        "on it on the sudden and before there was time for their passion to "
        "cool.",
    ),
    R(
        "CC-232-3",
        "232(3)",
        "232",
        "definition",
        "the Act",
        "For s. 232, whether the victim's conduct amounted to provocation "
        "under s. 232(2), and whether the accused was deprived of the power "
        "of self-control by the provocation alleged, are questions of fact.",
        [],
        "For the purposes of this section, the questions (a) whether the "
        "conduct of the victim amounted to provocation under subsection (2), "
        "and (b) whether the accused was deprived of the power of "
        "self-control by the provocation that he alleges he received, are "
        "questions of fact",
        defLinks=["CC-232-2"],
    ),
    R(
        "CC-232-3-NOPROV",
        "232(3)",
        "232",
        "definition",
        "the Act",
        "For s. 232, no one is deemed to have given provocation to another by "
        "doing anything they had a legal right to do, or by doing anything "
        "the accused incited them to do in order to provide the accused with "
        "an excuse for causing death or bodily harm to any human being. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the act relied on as provocation was something the person had a "
            "legal right to do, or something the accused incited the person "
            "to do in order to provide the accused with an excuse for causing "
            "death or bodily harm to any human being",
        ],
        "no one shall be deemed to have given provocation to another by doing "
        "anything that he had a legal right to do, or by doing anything that "
        "the accused incited him to do in order to provide the accused with "
        "an excuse for causing death or bodily harm to any human being",
        overrides=[
            E(
                "exception",
                "232(2)",
                "no one shall be deemed to have given provocation to another",
                "Conduct of these two kinds is never provocation under "
                "subsection (2). The text is worded as a negative deeming "
                "('no one shall be deemed'); it is carried as an exception "
                "to the definition in subsection (2).",
            )
        ],
        defLinks=["CC-232-2"],
    ),
    R(
        "CC-232-4",
        "232(4)",
        "232",
        "definition",
        "the Act",
        "Culpable homicide that would otherwise be murder is not necessarily "
        "manslaughter only because it was committed by a person who was being "
        "arrested illegally, but the accused's knowledge that the arrest was "
        "illegal may be evidence of provocation for s. 232. Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the culpable homicide would otherwise be murder",
            "it was committed by a person who was being arrested illegally",
        ],
        "Culpable homicide that otherwise would be murder is not necessarily "
        "manslaughter by reason only that it was committed by a person who "
        "was being arrested illegally, but the fact that the illegality of the "
        "arrest was known to the accused may be evidence of provocation for "
        "the purpose of this section.",
        defLinks=["CC-232-1", "CC-232-2", "CC-234"],
    ),
    # ---------------- ss. 233 and 234: Infanticide and manslaughter ----------------
    R(
        "CC-233",
        "233",
        "233",
        "definition",
        "the Act",
        "A female person commits infanticide when, by a wilful act or "
        "omission, she causes the death of her newly-born child, if at the "
        "time she is not fully recovered from the effects of giving birth "
        "and, by reason of that or of the effect of lactation consequent on "
        "the birth, her mind is then disturbed. External gap: newly-born "
        "child (s. 2). Prose conditions marked debt (Design Plan v2).",
        [
            "a female person, by a wilful act or omission, causes the death "
            "of her newly-born child",
            "at the time of the act or omission she is not fully recovered "
            "from the effects of giving birth to the child",
            "by reason of that, or of the effect of lactation consequent on "
            "the birth, her mind is then disturbed",
        ],
        "A female person commits infanticide when by a wilful act or omission "
        "she causes the death of her newly-born child, if at the time of the "
        "act or omission she is not fully recovered from the effects of "
        "giving birth to the child and by reason thereof or of the effect of "
        "lactation consequent on the birth of the child her mind is then "
        "disturbed.",
    ),
    R(
        "CC-234",
        "234",
        "234",
        "definition",
        "the Act",
        "Culpable homicide that is not murder or infanticide is "
        "manslaughter. Relied on from cc-homicide-causation: culpable "
        "homicide (s. 222(5)).",
        ["the culpable homicide is not murder or infanticide"],
        "Culpable homicide that is not murder or infanticide is manslaughter.",
        defLinks=["CC-233"] + MURDER_DEFS,
    ),
    # ---------------- s. 235(2): Minimum punishment ----------------
    R(
        "CC-235-2",
        "235(2)",
        "235",
        "definition",
        "the Act",
        "For Part XXIII (sentencing), the sentence of imprisonment for life "
        "prescribed by s. 235 for first or second degree murder is a minimum "
        "punishment. Section 235(1) itself is encoded in pilot-cc (CC-235-1) "
        "and is not duplicated here.",
        [],
        "For the purposes of Part XXIII, the sentence of imprisonment for "
        "life prescribed by this section is a minimum punishment.",
        overrides=[
            E(
                "deeming",
                "a minimum punishment",
                "the sentence of imprisonment for life prescribed by this "
                "section is a minimum punishment",
                "The life sentence under s. 235(1) (pilot-cc, CC-235-1) is "
                "treated as a minimum punishment for Part XXIII. The target "
                "is a subject matter, not a provision, so the edge is never "
                "marked encoded (docs/rule-shape.md).",
            )
        ],
        defLinks=["CC-231-1"],
    ),
    # ---------------- s. 236: Manslaughter punishment ----------------
    R(
        "CC-236-1",
        "236(1)",
        "236",
        "prohibition",
        "every person",
        "Every person who commits manslaughter is guilty of an indictable "
        "offence; the penalty tiers are in paragraphs 236(1)(a) and (b), "
        "encoded separately.",
        [],
        "Every person who commits manslaughter is guilty of an indictable "
        "offence",
        defLinks=["CC-234"],
    ),
    R(
        "CC-236-1-a",
        "236(1)(a)",
        "236",
        "penalty",
        "a court sentencing a person who commits manslaughter",
        "A person who commits manslaughter using a firearm in the commission "
        "of the offence is guilty of an indictable offence and liable to "
        "imprisonment for life, with a minimum punishment of imprisonment for "
        "four years. External gap: firearm (s. 2).",
        ["a firearm is used in the commission of the offence"],
        "Every person who commits manslaughter is guilty of an indictable "
        "offence and liable (a) where a firearm is used in the commission of "
        "the offence, to imprisonment for life and to a minimum punishment of "
        "imprisonment for a term of four years",
        defLinks=["CC-234"],
    ),
    R(
        "CC-236-1-b",
        "236(1)(b)",
        "236",
        "penalty",
        "a court sentencing a person who commits manslaughter",
        "In any other case (no firearm used), a person who commits "
        "manslaughter is guilty of an indictable offence and liable to "
        "imprisonment for life.",
        ["no firearm is used in the commission of the offence"],
        "(b) in any other case, to imprisonment for life.",
        defLinks=["CC-234"],
    ),
    R(
        "CC-236-2",
        "236(2)",
        "236",
        "duty",
        "the court that imposes a sentence for manslaughter",
        "The court sentencing for manslaughter must consider imposing "
        "imprisonment for life if the person committed the manslaughter "
        "(a) while engaging in, or after having engaged in, a pattern of "
        "coercive or controlling conduct toward an intimate partner victim "
        "with intent to cause the victim to believe their safety is "
        "threatened; (b) while exercising control over the victim's movements "
        "with intent to exploit the victim within the meaning of s. 279.04; "
        "(c) while committing or attempting an offence of a sexual nature or "
        "for a sexual purpose; or (d) while motivated by hate on a listed "
        "ground. The duty is to consider, not to impose. External gaps: "
        "intimate partner (s. 2), exploitation (s. 279.04). Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the person committed the manslaughter in one of these "
            "circumstances: (a) while engaging in, or after having engaged "
            "in, a pattern of coercive or controlling conduct with intent to "
            "cause the victim to believe that the victim's physical or "
            "psychological safety is threatened, where the victim is the "
            "person's intimate partner; (b) while exercising control, "
            "direction or influence over the movements of the victim with "
            "intent to exploit the victim, within the meaning of s. 279.04; "
            "(c) while committing or attempting to commit an offence of a "
            "sexual nature or an offence for a sexual purpose; or (d) while "
            "motivated by hate based on colour, race, religion, national or "
            "ethnic origin, age, sex, sexual orientation, gender identity or "
            "expression, or mental or physical disability",
        ],
        "The court that imposes a sentence for manslaughter shall consider "
        "imposing a sentence of imprisonment for life if the person committed "
        "the manslaughter (a) while engaging in, or after having engaged in, "
        "a pattern of coercive or controlling conduct with intent to cause "
        "the victim to believe that the victim’s physical or psychological "
        "safety is threatened, in the case where the victim is that person’s "
        "intimate partner; (b) while exercising control, direction or "
        "influence over the movements of the victim with intent to exploit "
        "the victim, within the meaning of section 279.04; (c) while "
        "committing or attempting to commit an offence of a sexual nature or "
        "an offence for a sexual purpose; or (d) while motivated by hate "
        "based on colour, race, religion, national or ethnic origin, age, "
        "sex, sexual orientation, gender identity or expression, or mental or "
        "physical disability.",
        defLinks=["CC-234"],
    ),
    # ---------------- s. 237: Infanticide punishment ----------------
    R(
        "CC-237",
        "237",
        "237",
        "penalty",
        "a court sentencing a person who commits infanticide",
        "Every female person who commits infanticide is (a) guilty of an "
        "indictable offence and liable to imprisonment for not more than five "
        "years, or (b) guilty of an offence punishable on summary "
        "conviction. External gap: the general summary conviction penalty "
        "(s. 787(1)).",
        [],
        "Every female person who commits infanticide is guilty of (a) an "
        "indictable offence and liable to imprisonment for a term of not more "
        "than five years; or (b) an offence punishable on summary conviction.",
        defLinks=["CC-233"],
    ),
    # ---------------- s. 238: Killing unborn child in act of birth ----------------
    R(
        "CC-238-1",
        "238(1)",
        "238",
        "prohibition",
        "every one",
        "Every one who, in the act of birth, causes the death of a child that "
        "has not become a human being, in such a manner that the person would "
        "be guilty of murder if the child were a human being, is guilty of an "
        "indictable offence and liable to imprisonment for life. Relied on "
        "from cc-homicide-causation: human being (s. 223(1)). Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the person causes the death, in the act of birth, of a child "
            "that has not become a human being",
            "the manner is such that, if the child were a human being, the "
            "person would be guilty of murder",
        ],
        "Every one who causes the death, in the act of birth, of any child "
        "that has not become a human being, in such a manner that, if the "
        "child were a human being, he would be guilty of murder, is guilty of "
        "an indictable offence and liable to imprisonment for life.",
        defLinks=MURDER_DEFS,
    ),
    R(
        "CC-238-2",
        "238(2)",
        "238",
        "exemption",
        "a person who causes the death of a child in the act of birth",
        "Section 238 does not apply to a person who causes the death of the "
        "child by means that, in good faith, the person considers necessary "
        "to preserve the life of the child's mother. Case-law gap: 'good "
        "faith'. Prose conditions marked debt (Design Plan v2).",
        [
            "the person causes the death of the child by means that, in good "
            "faith, the person considers necessary to preserve the life of "
            "the mother of the child",
        ],
        "This section does not apply to a person who, by means that, in good "
        "faith, he considers necessary to preserve the life of the mother of "
        "a child, causes the death of that child.",
        overrides=[
            E(
                "exception",
                "238(1)",
                "This section does not apply to a person who",
                "Carried as an exemption with an exception edge, not as a "
                "saving, although the marginal note reads 'Saving': the "
                "subsection takes a class of persons out of the offence in "
                "subsection (1) rather than preserving a right or power.",
            )
        ],
    ),
    # ---------------- s. 239: Attempted murder ----------------
    R(
        "CC-239-1",
        "239(1)",
        "239",
        "prohibition",
        "every person",
        "Every person who attempts by any means to commit murder is guilty of "
        "an indictable offence; the penalty tiers are in paragraphs "
        "239(1)(a), (a.1) and (b), encoded separately. Relied on from "
        "cc-parties-defences: attempt (s. 24). Case-law gap: the mental "
        "element of attempted murder is the intent to kill; the states of "
        "mind in s. 229(a)(ii), (b) and (c) are not encoded as sufficient "
        "for an attempt.",
        [],
        "Every person who attempts by any means to commit murder is guilty of "
        "an indictable offence",
        defLinks=["CC-229-a-i"],
    ),
    R(
        "CC-239-1-a-i",
        "239(1)(a)(i)",
        "239",
        "penalty",
        "a court sentencing a person convicted of attempted murder",
        "Where a restricted or prohibited firearm is used, or any firearm is "
        "used and the offence is committed for the benefit of, at the "
        "direction of, or in association with a criminal organization, the "
        "offender is liable to imprisonment for life with a minimum "
        "punishment of five years for a first offence. External gaps: "
        "firearm, restricted firearm and prohibited firearm (ss. 2 and 84), "
        "criminal organization (s. 467.1). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "a restricted firearm or prohibited firearm is used in the "
            "commission of the offence, or any firearm is used and the "
            "offence is committed for the benefit of, at the direction of, or "
            "in association with, a criminal organization",
            "it is a first offence",
        ],
        "(a) if a restricted firearm or prohibited firearm is used in the "
        "commission of the offence or if any firearm is used in the "
        "commission of the offence and the offence is committed for the "
        "benefit of, at the direction of, or in association with, a criminal "
        "organization, to imprisonment for life and to a minimum punishment "
        "of imprisonment for a term of (i) in the case of a first offence, "
        "five years",
        defLinks=["CC-239-2", "CC-239-2-LAPSE", "CC-239-3"],
    ),
    R(
        "CC-239-1-a-ii",
        "239(1)(a)(ii)",
        "239",
        "penalty",
        "a court sentencing a person convicted of attempted murder",
        "In the same firearm or criminal organization case, the minimum "
        "punishment is seven years for a second or subsequent offence "
        "(counted under ss. 239(2) and (3)). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "a restricted firearm or prohibited firearm is used in the "
            "commission of the offence, or any firearm is used and the "
            "offence is committed for the benefit of, at the direction of, or "
            "in association with, a criminal organization",
            "it is a second or subsequent offence, determined under "
            "ss. 239(2) and (3)",
        ],
        "(ii) in the case of a second or subsequent offence, seven years",
        defLinks=["CC-239-2", "CC-239-2-LAPSE", "CC-239-3"],
    ),
    R(
        "CC-239-1-a.1",
        "239(1)(a.1)",
        "239",
        "penalty",
        "a court sentencing a person convicted of attempted murder",
        "In any other case where a firearm is used in the commission of the "
        "offence, the offender is liable to imprisonment for life with a "
        "minimum punishment of four years. Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "a firearm is used in the commission of the offence",
            "the case does not fall under paragraph 239(1)(a)",
        ],
        "(a.1) in any other case where a firearm is used in the commission of "
        "the offence, to imprisonment for life and to a minimum punishment of "
        "imprisonment for a term of four years",
    ),
    R(
        "CC-239-1-b",
        "239(1)(b)",
        "239",
        "penalty",
        "a court sentencing a person convicted of attempted murder",
        "In any other case (no firearm used), the offender is liable to "
        "imprisonment for life.",
        ["no firearm is used in the commission of the offence"],
        "(b) in any other case, to imprisonment for life.",
    ),
    R(
        "CC-239-2",
        "239(2)",
        "239",
        "definition",
        "the Act",
        "For paragraph 239(1)(a), in deciding whether a convicted person has "
        "committed a second or subsequent offence, an earlier conviction for "
        "any of these counts as an earlier offence: (a) an offence under "
        "s. 239; (b) an offence under s. 85(1) or (2), s. 244 or s. 244.2; or "
        "(c) an offence under s. 220, 236, 272 or 273, s. 279(1), or s. 279.1, "
        "344 or 346, if a firearm was used in its commission. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the person was earlier convicted of (a) an offence under s. 239; "
            "(b) an offence under s. 85(1) or (2) or s. 244 or 244.2; or "
            "(c) an offence under s. 220, 236, 272 or 273, s. 279(1) or "
            "s. 279.1, 344 or 346 if a firearm was used in the commission of "
            "that offence",
        ],
        "In determining, for the purpose of paragraph (1)(a), whether a "
        "convicted person has committed a second or subsequent offence, if "
        "the person was earlier convicted of any of the following offences, "
        "that offence is to be considered as an earlier offence: (a) an "
        "offence under this section; (b) an offence under subsection 85(1) or "
        "(2) or section 244 or 244.2; or (c) an offence under section 220, "
        "236, 272 or 273, subsection 279(1) or section 279.1, 344 or 346 if a "
        "firearm was used in the commission of the offence.",
        overrides=[
            E(
                "deeming",
                "an earlier offence",
                "that offence is to be considered as an earlier offence",
                "An earlier conviction of a listed kind is treated as an "
                "earlier offence for paragraph 239(1)(a). The target is a "
                "subject matter, not a provision, so the edge is never marked "
                "encoded (docs/rule-shape.md).",
            )
        ],
    ),
    R(
        "CC-239-2-LAPSE",
        "239(2)",
        "239",
        "definition",
        "the Act",
        "An earlier offence is not taken into account if 10 years have "
        "elapsed between the day of conviction for the earlier offence and "
        "the day of conviction for the offence being sentenced, not counting "
        "any time in custody. French version: the French excludes only "
        "convictions more than ten years old (\"plus de dix ans\"), so the "
        "two texts differ at exactly ten years; the English text is "
        "encoded. Prose conditions marked debt (Design Plan v2).",
        [
            "10 years have elapsed between the day on which the person was "
            "convicted of the earlier offence and the day on which the person "
            "was convicted of the offence for which sentence is being imposed",
            "time in custody is not taken into account in counting the 10 "
            "years",
        ],
        "However, an earlier offence shall not be taken into account if 10 "
        "years have elapsed between the day on which the person was convicted "
        "of the earlier offence and the day on which the person was convicted "
        "of the offence for which sentence is being imposed, not taking into "
        "account any time in custody.",
        overrides=[
            E(
                "exception",
                "239(2)",
                "However, an earlier offence shall not be taken into account",
                "The 10-year lapse removes an otherwise listed earlier "
                "offence from the count in the first part of subsection (2), "
                "encoded as CC-239-2.",
            )
        ],
        defLinks=["CC-239-2"],
    ),
    R(
        "CC-239-3",
        "239(3)",
        "239",
        "definition",
        "the Act",
        "For s. 239(2), the only question is the sequence of convictions; no "
        "consideration is given to the sequence in which the offences were "
        "committed, or to whether any offence occurred before or after any "
        "conviction.",
        [],
        "For the purposes of subsection (2), the only question to be "
        "considered is the sequence of convictions and no consideration shall "
        "be given to the sequence of commission of offences or whether any "
        "offence occurred before or after any conviction.",
        defLinks=["CC-239-2"],
    ),
    # ---------------- s. 240: Accessory after the fact to murder ----------------
    R(
        "CC-240",
        "240",
        "240",
        "penalty",
        "a court sentencing an accessory after the fact to murder",
        "Every one who is an accessory after the fact to murder is guilty of "
        "an indictable offence and liable to imprisonment for life. Relied on "
        "from cc-parties-defences: accessory after the fact (s. 23(1)).",
        [],
        "Every one who is an accessory after the fact to murder is guilty of "
        "an indictable offence and liable to imprisonment for life.",
        defLinks=MURDER_DEFS,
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
    ("CC-231-3", "231(2)", "forGreaterCertainty"),
    ("CC-232-1", "229(a)(i)", "exception"),
    ("CC-232-1", "229(c)", "exception"),
    ("CC-232-3-NOPROV", "232(2)", "exception"),
    ("CC-235-2", "a minimum punishment", "deeming"),
    ("CC-238-2", "238(1)", "exception"),
    ("CC-239-2", "an earlier offence", "deeming"),
    ("CC-239-2-LAPSE", "239(2)", "exception"),
]

# Pre-drafting golden cases fixed from the provision text (no typed
# formulas and no amounts in ss. 229 to 240; the golden cases pin the
# block's load-bearing structure). See the claim issue #903.
GOLDEN = [
    (
        "golden_231_7_second_degree_is_the_residue",
        '(rule_CC_231_7.kind == .definition && '
        'rule_CC_231_7.defLinks.contains "CC-231-1" && '
        'rule_CC_231_7.defLinks.contains "CC-231-2") = true',
    ),
    (
        "golden_234_manslaughter_is_the_residue",
        '(rule_CC_234.kind == .definition && '
        'rule_CC_234.defLinks.contains "CC-233" && '
        'rule_CC_234.defLinks.contains "CC-229-a-i" && '
        'rule_CC_234.defLinks.contains "CC-229-c") = true',
    ),
    (
        "golden_238_2_good_faith_excepts_238_1",
        '(rule_CC_238_2.kind == .exemption && '
        'edgeExists rules "CC-238-2" "238(1)" .exception) = true',
    ),
    (
        "golden_231_3_contracted_murder_extends_231_2",
        'edgeExists rules "CC-231-3" "231(2)" .forGreaterCertainty = true',
    ),
    (
        "golden_239_2_ten_year_lapse_excepts_earlier_offences",
        '(edgeExists rules "CC-239-2-LAPSE" "239(2)" .exception && '
        'rule_CC_239_1_a_ii.defLinks.contains "CC-239-2-LAPSE") = true',
    ),
    (
        "golden_235_2_life_is_a_minimum_punishment",
        '(rule_CC_235_2.kind == .definition && '
        'edgeExists rules "CC-235-2" "a minimum punishment" .deeming) = true',
    ),
    (
        "golden_232_1_provocation_reduces_murder",
        '(rule_CC_232_1.defLinks.contains "CC-232-2" && '
        'rule_CC_232_1.defLinks.contains "CC-234" && '
        'edgeExists rules "CC-232-1" "229(a)(ii)" .exception && '
        'edgeExists rules "CC-232-1" "229(b)" .exception) = true',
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


CC_MURDER_CONDS = {
    'CC-229-a-i': '.and (.fact .isCulpableHomicide) (.fact .meansToCauseDeath)',
    'CC-229-a-ii': '.and (.fact .isCulpableHomicide) (.and (.fact .meansToCauseBodilyHarm) (.and (.fact .knowsBodilyHarmLikelyToCauseDeath) (.fact .recklessWhetherDeathEnsues)))',
    'CC-229-b': '.and (.fact .isCulpableHomicide) (.and (.or (.fact .meansToCauseDeath) (.and (.fact .meansToCauseBodilyHarm) (.and (.fact .knowsBodilyHarmLikelyToCauseDeath) (.fact .recklessWhetherDeathEnsues)))) (.fact .causesDeathOfAnotherHumanBeingByAccidentOrMistake))',
    'CC-229-c': '.and (.fact .isCulpableHomicide) (.and (.fact .actsForUnlawfulObject) (.and (.fact .doesAnythingKnownLikelyToCauseDeath) (.fact .therebyCausesDeathOfHumanBeing)))',
    'CC-231-2': '.and (.fact .isMurder) (.fact .isPlannedAndDeliberate)',
    'CC-231-3': '.and (.fact .isMurder) (.and (.fact .committedUnderArrangementForMoneyOrValueToPassOrPromised) (.or (.fact .considerationForCausingOrAssistingDeath) (.fact .considerationForCounsellingActCausingOrAssistingDeath)))',
    'CC-231-4': '.and (.fact .isMurder) (.or (.and (.fact .victimIsPeaceOrPublicPeaceOfficer) (.fact .victimActingInCourseOfDuties)) (.or (.and (.fact .victimIsPrisonOfficerOrPermanentEmployee) (.fact .victimActingInCourseOfDuties)) (.and (.fact .victimWorkingInPrisonWithAuthorityPermission) (.fact .victimActingInCourseOfPrisonWork))))',
    'CC-231-5': '.and (.fact .isMurder) (.or (.fact .whileCommittingOrAttemptingS76Hijacking) (.or (.fact .whileCommittingOrAttemptingS271SexualAssault) (.or (.fact .whileCommittingOrAttemptingS272WeaponOrHarmSexualAssault) (.or (.fact .whileCommittingOrAttemptingS273AggravatedSexualAssault) (.or (.fact .whileCommittingOrAttemptingS279KidnappingConfinement) (.fact .whileCommittingOrAttemptingS279_1HostageTaking))))))',
    'CC-231-5.1': '.and (.fact .isMurder) (.or (.and (.fact .victimIsIntimatePartner) (.fact .coerciveOrControllingConductPatternWithSafetyThreatIntent)) (.or (.fact .controlsDirectsOrInfluencesMovementsWithIntentToExploitS279_04) (.or (.fact .whileCommittingOrAttemptingSexualOffenceOrForSexualPurpose) (.fact .motivatedByHateOnListedGround))))',
    'CC-231-6': '.and (.fact .isMurder) (.and (.fact .whileCommittingOrAttemptingS264CriminalHarassment) (.fact .intentToCauseFearForVictimOrKnownPersonsSafety))',
    'CC-231-6.01': '.and (.fact .isMurder) (.and (.fact .whileCommittingOrAttemptingFederalIndictableOffence) (.fact .offenceActOrOmissionConstitutesTerroristActivity))',
    'CC-231-6.1': '.and (.fact .isMurder) (.or (.fact .deathCausedForBenefitDirectionOrAssociationWithCriminalOrg) (.and (.fact .whileCommittingOrAttemptingFederalIndictableOffence) (.fact .committedForBenefitDirectionOrAssociationWithCriminalOrg)))',
    'CC-231-6.2': '.and (.fact .isMurder) (.fact .whileCommittingOrAttemptingS423_1Intimidation)',
    'CC-231-7': '.and (.fact .isMurder) (.not (.fact .isFirstDegreeMurder))',
    'CC-232-1': '.and (.fact .culpableHomicideWouldOtherwiseBeMurder) (.fact .committedInHeatOfPassionCausedBySuddenProvocation)',
    'CC-232-2': '.and (.fact .victimConductConstitutesCriminalCodeIndictableOffence) (.and (.victimOffenceMaxYearsAtLeast 5) (.and (.fact .sufficientToDepriveOrdinaryPersonOfSelfControl) (.fact .accusedActedOnSuddenBeforePassionCooled)))',
    'CC-232-3-NOPROV': '.or (.fact .victimHadLegalRightToDoAct) (.fact .accusedIncitedVictimToProvideExcuseForDeathOrBodilyHarm)',
    'CC-232-4': '.and (.fact .culpableHomicideWouldOtherwiseBeMurder) (.fact .committedByPersonBeingArrestedIllegally)',
    'CC-233': '.and (.fact .femaleCausesDeathOfNewlyBornChildByWilfulActOrOmission) (.and (.fact .notFullyRecoveredFromEffectsOfGivingBirth) (.or (.fact .mindDisturbedByReasonOfBirthEffects) (.fact .mindDisturbedByReasonOfLactationConsequentOnBirth)))',
    'CC-234': '.and (.fact .isCulpableHomicide) (.and (.not (.fact .isMurder)) (.not (.fact .isInfanticide)))',
    'CC-236-1-a': '.fact .anyFirearmUsed',
    'CC-236-1-b': '.not (.fact .anyFirearmUsed)',
    'CC-236-2': '.and (.fact .committedManslaughter) (.or (.and (.fact .victimIsIntimatePartner) (.fact .coerciveOrControllingConductPatternWithSafetyThreatIntent)) (.or (.fact .controlsDirectsOrInfluencesMovementsWithIntentToExploitS279_04) (.or (.fact .whileCommittingOrAttemptingSexualOffenceOrForSexualPurpose) (.fact .motivatedByHateOnListedGround))))',
    'CC-238-1': '.and (.fact .causesDeathInActOfBirthOfChildNotYetHumanBeing) (.fact .mannerWouldBeMurderIfChildWereHumanBeing)',
    'CC-238-2': '.fact .causesDeathByMeansInGoodFaithConsideredNecessaryToPreserveMotherLife',
    'CC-239-1-a-i': '.and (.or (.fact .restrictedOrProhibitedFirearmUsed) (.and (.fact .anyFirearmUsed) (.fact .committedForBenefitDirectionOrAssociationWithCriminalOrg))) (.not (.fact .isSecondOrSubsequentOffenceUnderS239_2))',
    'CC-239-1-a-ii': '.and (.or (.fact .restrictedOrProhibitedFirearmUsed) (.and (.fact .anyFirearmUsed) (.fact .committedForBenefitDirectionOrAssociationWithCriminalOrg))) (.fact .isSecondOrSubsequentOffenceUnderS239_2)',
    'CC-239-1-a.1': '.and (.fact .anyFirearmUsed) (.and (.not (.fact .restrictedOrProhibitedFirearmUsed)) (.not (.fact .committedForBenefitDirectionOrAssociationWithCriminalOrg)))',
    'CC-239-1-b': '.and (.not (.fact .anyFirearmUsed)) (.not (.fact .restrictedOrProhibitedFirearmUsed))',
    'CC-239-2': '.or (.fact .earlierConvictionUnderS239) (.or (.fact .earlierConvictionUnderS85_1_2_Or_S244_Or_S244_2) (.and (.fact .earlierConvictionUnderS220_236_272_273_279_1_Or_279pt1_344_Or_346) (.fact .firearmUsedInEarlierPredicateOffence)))',
    'CC-239-2-LAPSE': '.yearsElapsedNonCustodyAtLeast 10',
}

LIFT_WITNESSES = [
    ('lift_CC_229_a_i_pos_1', 'rule_CC_229_a_i', '{ facts := [.isCulpableHomicide, .meansToCauseDeath] }', 'true'),
    ('lift_CC_229_a_i_neg_2', 'rule_CC_229_a_i', '{ facts := [.meansToCauseDeath] }', 'false'),
    ('lift_CC_229_a_i_neg_3', 'rule_CC_229_a_i', '{ facts := [.isCulpableHomicide] }', 'false'),
    ('lift_CC_229_a_ii_pos_1', 'rule_CC_229_a_ii', '{ facts := [.isCulpableHomicide, .knowsBodilyHarmLikelyToCauseDeath, .meansToCauseBodilyHarm, .recklessWhetherDeathEnsues] }', 'true'),
    ('lift_CC_229_a_ii_neg_2', 'rule_CC_229_a_ii', '{ facts := [.knowsBodilyHarmLikelyToCauseDeath, .meansToCauseBodilyHarm, .recklessWhetherDeathEnsues] }', 'false'),
    ('lift_CC_229_a_ii_neg_3', 'rule_CC_229_a_ii', '{ facts := [.isCulpableHomicide, .meansToCauseBodilyHarm, .recklessWhetherDeathEnsues] }', 'false'),
    ('lift_CC_229_a_ii_neg_4', 'rule_CC_229_a_ii', '{ facts := [.isCulpableHomicide, .knowsBodilyHarmLikelyToCauseDeath, .recklessWhetherDeathEnsues] }', 'false'),
    ('lift_CC_229_a_ii_neg_5', 'rule_CC_229_a_ii', '{ facts := [.isCulpableHomicide, .knowsBodilyHarmLikelyToCauseDeath, .meansToCauseBodilyHarm] }', 'false'),
    ('lift_CC_229_b_pos_1', 'rule_CC_229_b', '{ facts := [.causesDeathOfAnotherHumanBeingByAccidentOrMistake, .isCulpableHomicide, .knowsBodilyHarmLikelyToCauseDeath, .meansToCauseDeath, .recklessWhetherDeathEnsues] }', 'true'),
    ('lift_CC_229_b_neg_2', 'rule_CC_229_b', '{ facts := [.causesDeathOfAnotherHumanBeingByAccidentOrMistake, .knowsBodilyHarmLikelyToCauseDeath, .meansToCauseDeath, .recklessWhetherDeathEnsues] }', 'false'),
    ('lift_CC_229_b_neg_3', 'rule_CC_229_b', '{ facts := [.causesDeathOfAnotherHumanBeingByAccidentOrMistake, .isCulpableHomicide, .meansToCauseBodilyHarm, .recklessWhetherDeathEnsues] }', 'false'),
    ('lift_CC_229_b_pos_4', 'rule_CC_229_b', '{ facts := [.causesDeathOfAnotherHumanBeingByAccidentOrMistake, .isCulpableHomicide, .knowsBodilyHarmLikelyToCauseDeath, .meansToCauseBodilyHarm, .recklessWhetherDeathEnsues] }', 'true'),
    ('lift_CC_229_b_neg_5', 'rule_CC_229_b', '{ facts := [.causesDeathOfAnotherHumanBeingByAccidentOrMistake, .isCulpableHomicide, .knowsBodilyHarmLikelyToCauseDeath, .recklessWhetherDeathEnsues] }', 'false'),
    ('lift_CC_229_b_neg_6', 'rule_CC_229_b', '{ facts := [.causesDeathOfAnotherHumanBeingByAccidentOrMistake, .isCulpableHomicide, .knowsBodilyHarmLikelyToCauseDeath, .meansToCauseBodilyHarm] }', 'false'),
    ('lift_CC_229_b_neg_7', 'rule_CC_229_b', '{ facts := [.isCulpableHomicide, .knowsBodilyHarmLikelyToCauseDeath, .meansToCauseDeath, .recklessWhetherDeathEnsues] }', 'false'),
    ('lift_CC_229_b_pos_8', 'rule_CC_229_b', '{ facts := [.causesDeathOfAnotherHumanBeingByAccidentOrMistake, .isCulpableHomicide, .meansToCauseDeath] }', 'true'),
    ('lift_CC_229_c_pos_1', 'rule_CC_229_c', '{ facts := [.actsForUnlawfulObject, .doesAnythingKnownLikelyToCauseDeath, .isCulpableHomicide, .therebyCausesDeathOfHumanBeing] }', 'true'),
    ('lift_CC_229_c_neg_2', 'rule_CC_229_c', '{ facts := [.actsForUnlawfulObject, .doesAnythingKnownLikelyToCauseDeath, .therebyCausesDeathOfHumanBeing] }', 'false'),
    ('lift_CC_229_c_neg_3', 'rule_CC_229_c', '{ facts := [.actsForUnlawfulObject, .isCulpableHomicide, .therebyCausesDeathOfHumanBeing] }', 'false'),
    ('lift_CC_229_c_neg_4', 'rule_CC_229_c', '{ facts := [.doesAnythingKnownLikelyToCauseDeath, .isCulpableHomicide, .therebyCausesDeathOfHumanBeing] }', 'false'),
    ('lift_CC_229_c_neg_5', 'rule_CC_229_c', '{ facts := [.actsForUnlawfulObject, .doesAnythingKnownLikelyToCauseDeath, .isCulpableHomicide] }', 'false'),
    ('lift_CC_231_2_pos_1', 'rule_CC_231_2', '{ facts := [.isMurder, .isPlannedAndDeliberate] }', 'true'),
    ('lift_CC_231_2_neg_2', 'rule_CC_231_2', '{ facts := [.isPlannedAndDeliberate] }', 'false'),
    ('lift_CC_231_2_neg_3', 'rule_CC_231_2', '{ facts := [.isMurder] }', 'false'),
    ('lift_CC_231_3_pos_1', 'rule_CC_231_3', '{ facts := [.committedUnderArrangementForMoneyOrValueToPassOrPromised, .considerationForCausingOrAssistingDeath, .isMurder] }', 'true'),
    ('lift_CC_231_3_neg_2', 'rule_CC_231_3', '{ facts := [.committedUnderArrangementForMoneyOrValueToPassOrPromised, .considerationForCausingOrAssistingDeath] }', 'false'),
    ('lift_CC_231_3_neg_3', 'rule_CC_231_3', '{ facts := [.committedUnderArrangementForMoneyOrValueToPassOrPromised, .isMurder] }', 'false'),
    ('lift_CC_231_3_pos_4', 'rule_CC_231_3', '{ facts := [.committedUnderArrangementForMoneyOrValueToPassOrPromised, .considerationForCounsellingActCausingOrAssistingDeath, .isMurder] }', 'true'),
    ('lift_CC_231_3_neg_5', 'rule_CC_231_3', '{ facts := [.considerationForCausingOrAssistingDeath, .isMurder] }', 'false'),
    ('lift_CC_231_4_pos_1', 'rule_CC_231_4', '{ facts := [.isMurder, .victimActingInCourseOfDuties, .victimActingInCourseOfPrisonWork, .victimIsPeaceOrPublicPeaceOfficer] }', 'true'),
    ('lift_CC_231_4_neg_2', 'rule_CC_231_4', '{ facts := [.victimActingInCourseOfDuties, .victimActingInCourseOfPrisonWork, .victimIsPeaceOrPublicPeaceOfficer] }', 'false'),
    ('lift_CC_231_4_neg_3', 'rule_CC_231_4', '{ facts := [.isMurder, .victimActingInCourseOfDuties, .victimActingInCourseOfPrisonWork] }', 'false'),
    ('lift_CC_231_4_neg_4', 'rule_CC_231_4', '{ facts := [.isMurder, .victimIsPeaceOrPublicPeaceOfficer, .victimIsPrisonOfficerOrPermanentEmployee, .victimWorkingInPrisonWithAuthorityPermission] }', 'false'),
    ('lift_CC_231_4_pos_5', 'rule_CC_231_4', '{ facts := [.isMurder, .victimActingInCourseOfDuties, .victimActingInCourseOfPrisonWork, .victimIsPrisonOfficerOrPermanentEmployee] }', 'true'),
    ('lift_CC_231_4_pos_6', 'rule_CC_231_4', '{ facts := [.isMurder, .victimActingInCourseOfDuties, .victimActingInCourseOfPrisonWork, .victimWorkingInPrisonWithAuthorityPermission] }', 'true'),
    ('lift_CC_231_4_neg_7', 'rule_CC_231_4', '{ facts := [.isMurder, .victimActingInCourseOfDuties, .victimWorkingInPrisonWithAuthorityPermission] }', 'false'),
    ('lift_CC_231_4_neg_8', 'rule_CC_231_4', '{ facts := [.isMurder, .victimActingInCourseOfPrisonWork, .victimIsPeaceOrPublicPeaceOfficer] }', 'false'),
    ('lift_CC_231_5_pos_1', 'rule_CC_231_5', '{ facts := [.isMurder, .whileCommittingOrAttemptingS76Hijacking] }', 'true'),
    ('lift_CC_231_5_neg_2', 'rule_CC_231_5', '{ facts := [.whileCommittingOrAttemptingS76Hijacking] }', 'false'),
    ('lift_CC_231_5_pos_3', 'rule_CC_231_5', '{ facts := [.isMurder, .whileCommittingOrAttemptingS279KidnappingConfinement] }', 'true'),
    ('lift_CC_231_5_neg_4', 'rule_CC_231_5', '{ facts := [.isMurder] }', 'false'),
    ('lift_CC_231_5_pos_5', 'rule_CC_231_5', '{ facts := [.isMurder, .whileCommittingOrAttemptingS271SexualAssault] }', 'true'),
    ('lift_CC_231_5_pos_6', 'rule_CC_231_5', '{ facts := [.isMurder, .whileCommittingOrAttemptingS272WeaponOrHarmSexualAssault] }', 'true'),
    ('lift_CC_231_5_pos_7', 'rule_CC_231_5', '{ facts := [.isMurder, .whileCommittingOrAttemptingS273AggravatedSexualAssault] }', 'true'),
    ('lift_CC_231_5_pos_8', 'rule_CC_231_5', '{ facts := [.isMurder, .whileCommittingOrAttemptingS279_1HostageTaking] }', 'true'),
    ('lift_CC_231_5_1_pos_1', 'rule_CC_231_5_1', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .isMurder, .victimIsIntimatePartner] }', 'true'),
    ('lift_CC_231_5_1_neg_2', 'rule_CC_231_5_1', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .victimIsIntimatePartner] }', 'false'),
    ('lift_CC_231_5_1_pos_3', 'rule_CC_231_5_1', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .isMurder, .whileCommittingOrAttemptingSexualOffenceOrForSexualPurpose] }', 'true'),
    ('lift_CC_231_5_1_neg_4', 'rule_CC_231_5_1', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .isMurder] }', 'false'),
    ('lift_CC_231_5_1_pos_5', 'rule_CC_231_5_1', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .controlsDirectsOrInfluencesMovementsWithIntentToExploitS279_04, .isMurder] }', 'true'),
    ('lift_CC_231_5_1_pos_6', 'rule_CC_231_5_1', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .isMurder, .motivatedByHateOnListedGround] }', 'true'),
    ('lift_CC_231_5_1_neg_7', 'rule_CC_231_5_1', '{ facts := [.isMurder, .victimIsIntimatePartner] }', 'false'),
    ('lift_CC_231_6_pos_1', 'rule_CC_231_6', '{ facts := [.intentToCauseFearForVictimOrKnownPersonsSafety, .isMurder, .whileCommittingOrAttemptingS264CriminalHarassment] }', 'true'),
    ('lift_CC_231_6_neg_2', 'rule_CC_231_6', '{ facts := [.intentToCauseFearForVictimOrKnownPersonsSafety, .whileCommittingOrAttemptingS264CriminalHarassment] }', 'false'),
    ('lift_CC_231_6_neg_3', 'rule_CC_231_6', '{ facts := [.intentToCauseFearForVictimOrKnownPersonsSafety, .isMurder] }', 'false'),
    ('lift_CC_231_6_neg_4', 'rule_CC_231_6', '{ facts := [.isMurder, .whileCommittingOrAttemptingS264CriminalHarassment] }', 'false'),
    ('lift_CC_231_6_01_pos_1', 'rule_CC_231_6_01', '{ facts := [.isMurder, .offenceActOrOmissionConstitutesTerroristActivity, .whileCommittingOrAttemptingFederalIndictableOffence] }', 'true'),
    ('lift_CC_231_6_01_neg_2', 'rule_CC_231_6_01', '{ facts := [.offenceActOrOmissionConstitutesTerroristActivity, .whileCommittingOrAttemptingFederalIndictableOffence] }', 'false'),
    ('lift_CC_231_6_01_neg_3', 'rule_CC_231_6_01', '{ facts := [.isMurder, .offenceActOrOmissionConstitutesTerroristActivity] }', 'false'),
    ('lift_CC_231_6_01_neg_4', 'rule_CC_231_6_01', '{ facts := [.isMurder, .whileCommittingOrAttemptingFederalIndictableOffence] }', 'false'),
    ('lift_CC_231_6_1_pos_1', 'rule_CC_231_6_1', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .deathCausedForBenefitDirectionOrAssociationWithCriminalOrg, .isMurder] }', 'true'),
    ('lift_CC_231_6_1_neg_2', 'rule_CC_231_6_1', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .deathCausedForBenefitDirectionOrAssociationWithCriminalOrg] }', 'false'),
    ('lift_CC_231_6_1_neg_3', 'rule_CC_231_6_1', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .isMurder] }', 'false'),
    ('lift_CC_231_6_1_pos_4', 'rule_CC_231_6_1', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .isMurder, .whileCommittingOrAttemptingFederalIndictableOffence] }', 'true'),
    ('lift_CC_231_6_1_neg_5', 'rule_CC_231_6_1', '{ facts := [.isMurder, .whileCommittingOrAttemptingFederalIndictableOffence] }', 'false'),
    ('lift_CC_231_6_2_pos_1', 'rule_CC_231_6_2', '{ facts := [.isMurder, .whileCommittingOrAttemptingS423_1Intimidation] }', 'true'),
    ('lift_CC_231_6_2_neg_2', 'rule_CC_231_6_2', '{ facts := [.whileCommittingOrAttemptingS423_1Intimidation] }', 'false'),
    ('lift_CC_231_6_2_neg_3', 'rule_CC_231_6_2', '{ facts := [.isMurder] }', 'false'),
    ('lift_CC_231_7_pos_1', 'rule_CC_231_7', '{ facts := [.isMurder] }', 'true'),
    ('lift_CC_231_7_neg_2', 'rule_CC_231_7', '{ facts := [] }', 'false'),
    ('lift_CC_231_7_neg_3', 'rule_CC_231_7', '{ facts := [.isFirstDegreeMurder, .isMurder] }', 'false'),
    ('lift_CC_232_1_pos_1', 'rule_CC_232_1', '{ facts := [.committedInHeatOfPassionCausedBySuddenProvocation, .culpableHomicideWouldOtherwiseBeMurder] }', 'true'),
    ('lift_CC_232_1_neg_2', 'rule_CC_232_1', '{ facts := [.committedInHeatOfPassionCausedBySuddenProvocation] }', 'false'),
    ('lift_CC_232_1_neg_3', 'rule_CC_232_1', '{ facts := [.culpableHomicideWouldOtherwiseBeMurder] }', 'false'),
    ('lift_CC_232_2_pos_1', 'rule_CC_232_2', '{ facts := [.accusedActedOnSuddenBeforePassionCooled, .sufficientToDepriveOrdinaryPersonOfSelfControl, .victimConductConstitutesCriminalCodeIndictableOffence], victimOffenceMaxYears := 5 }', 'true'),
    ('lift_CC_232_2_neg_2', 'rule_CC_232_2', '{ facts := [.accusedActedOnSuddenBeforePassionCooled, .sufficientToDepriveOrdinaryPersonOfSelfControl], victimOffenceMaxYears := 5 }', 'false'),
    ('lift_CC_232_2_neg_3', 'rule_CC_232_2', '{ facts := [.sufficientToDepriveOrdinaryPersonOfSelfControl, .victimConductConstitutesCriminalCodeIndictableOffence], victimOffenceMaxYears := 5 }', 'false'),
    ('lift_CC_232_2_neg_4', 'rule_CC_232_2', '{ facts := [.accusedActedOnSuddenBeforePassionCooled, .sufficientToDepriveOrdinaryPersonOfSelfControl, .victimConductConstitutesCriminalCodeIndictableOffence], victimOffenceMaxYears := 4 }', 'false'),
    ('lift_CC_232_2_neg_5', 'rule_CC_232_2', '{ facts := [.accusedActedOnSuddenBeforePassionCooled, .victimConductConstitutesCriminalCodeIndictableOffence], victimOffenceMaxYears := 5 }', 'false'),
    ('lift_CC_232_3_NOPROV_pos_1', 'rule_CC_232_3_NOPROV', '{ facts := [.victimHadLegalRightToDoAct] }', 'true'),
    ('lift_CC_232_3_NOPROV_neg_2', 'rule_CC_232_3_NOPROV', '{ facts := [] }', 'false'),
    ('lift_CC_232_3_NOPROV_pos_3', 'rule_CC_232_3_NOPROV', '{ facts := [.accusedIncitedVictimToProvideExcuseForDeathOrBodilyHarm] }', 'true'),
    ('lift_CC_232_4_pos_1', 'rule_CC_232_4', '{ facts := [.committedByPersonBeingArrestedIllegally, .culpableHomicideWouldOtherwiseBeMurder] }', 'true'),
    ('lift_CC_232_4_neg_2', 'rule_CC_232_4', '{ facts := [.committedByPersonBeingArrestedIllegally] }', 'false'),
    ('lift_CC_232_4_neg_3', 'rule_CC_232_4', '{ facts := [.culpableHomicideWouldOtherwiseBeMurder] }', 'false'),
    ('lift_CC_233_pos_1', 'rule_CC_233', '{ facts := [.femaleCausesDeathOfNewlyBornChildByWilfulActOrOmission, .mindDisturbedByReasonOfBirthEffects, .notFullyRecoveredFromEffectsOfGivingBirth] }', 'true'),
    ('lift_CC_233_neg_2', 'rule_CC_233', '{ facts := [.mindDisturbedByReasonOfBirthEffects, .notFullyRecoveredFromEffectsOfGivingBirth] }', 'false'),
    ('lift_CC_233_neg_3', 'rule_CC_233', '{ facts := [.femaleCausesDeathOfNewlyBornChildByWilfulActOrOmission, .notFullyRecoveredFromEffectsOfGivingBirth] }', 'false'),
    ('lift_CC_233_pos_4', 'rule_CC_233', '{ facts := [.femaleCausesDeathOfNewlyBornChildByWilfulActOrOmission, .mindDisturbedByReasonOfLactationConsequentOnBirth, .notFullyRecoveredFromEffectsOfGivingBirth] }', 'true'),
    ('lift_CC_233_neg_5', 'rule_CC_233', '{ facts := [.femaleCausesDeathOfNewlyBornChildByWilfulActOrOmission, .mindDisturbedByReasonOfBirthEffects] }', 'false'),
    ('lift_CC_234_pos_1', 'rule_CC_234', '{ facts := [.isCulpableHomicide] }', 'true'),
    ('lift_CC_234_neg_2', 'rule_CC_234', '{ facts := [] }', 'false'),
    ('lift_CC_234_neg_3', 'rule_CC_234', '{ facts := [.isCulpableHomicide, .isMurder] }', 'false'),
    ('lift_CC_234_neg_4', 'rule_CC_234', '{ facts := [.isCulpableHomicide, .isInfanticide] }', 'false'),
    ('lift_CC_236_1_a_pos_1', 'rule_CC_236_1_a', '{ facts := [.anyFirearmUsed] }', 'true'),
    ('lift_CC_236_1_a_neg_2', 'rule_CC_236_1_a', '{ facts := [] }', 'false'),
    ('lift_CC_236_1_b_pos_1', 'rule_CC_236_1_b', '{ facts := [] }', 'true'),
    ('lift_CC_236_1_b_neg_2', 'rule_CC_236_1_b', '{ facts := [.anyFirearmUsed] }', 'false'),
    ('lift_CC_236_2_pos_1', 'rule_CC_236_2', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .committedManslaughter, .victimIsIntimatePartner] }', 'true'),
    ('lift_CC_236_2_neg_2', 'rule_CC_236_2', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .victimIsIntimatePartner] }', 'false'),
    ('lift_CC_236_2_pos_3', 'rule_CC_236_2', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .committedManslaughter, .whileCommittingOrAttemptingSexualOffenceOrForSexualPurpose] }', 'true'),
    ('lift_CC_236_2_neg_4', 'rule_CC_236_2', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .committedManslaughter] }', 'false'),
    ('lift_CC_236_2_pos_5', 'rule_CC_236_2', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .committedManslaughter, .controlsDirectsOrInfluencesMovementsWithIntentToExploitS279_04] }', 'true'),
    ('lift_CC_236_2_pos_6', 'rule_CC_236_2', '{ facts := [.coerciveOrControllingConductPatternWithSafetyThreatIntent, .committedManslaughter, .motivatedByHateOnListedGround] }', 'true'),
    ('lift_CC_236_2_neg_7', 'rule_CC_236_2', '{ facts := [.committedManslaughter, .victimIsIntimatePartner] }', 'false'),
    ('lift_CC_238_1_pos_1', 'rule_CC_238_1', '{ facts := [.causesDeathInActOfBirthOfChildNotYetHumanBeing, .mannerWouldBeMurderIfChildWereHumanBeing] }', 'true'),
    ('lift_CC_238_1_neg_2', 'rule_CC_238_1', '{ facts := [.mannerWouldBeMurderIfChildWereHumanBeing] }', 'false'),
    ('lift_CC_238_1_neg_3', 'rule_CC_238_1', '{ facts := [.causesDeathInActOfBirthOfChildNotYetHumanBeing] }', 'false'),
    ('lift_CC_238_2_pos_1', 'rule_CC_238_2', '{ facts := [.causesDeathByMeansInGoodFaithConsideredNecessaryToPreserveMotherLife] }', 'true'),
    ('lift_CC_238_2_neg_2', 'rule_CC_238_2', '{ facts := [] }', 'false'),
    ('lift_CC_239_1_a_i_pos_1', 'rule_CC_239_1_a_i', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .restrictedOrProhibitedFirearmUsed] }', 'true'),
    ('lift_CC_239_1_a_i_neg_2', 'rule_CC_239_1_a_i', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg] }', 'false'),
    ('lift_CC_239_1_a_i_pos_3', 'rule_CC_239_1_a_i', '{ facts := [.anyFirearmUsed, .committedForBenefitDirectionOrAssociationWithCriminalOrg] }', 'true'),
    ('lift_CC_239_1_a_i_neg_4', 'rule_CC_239_1_a_i', '{ facts := [.anyFirearmUsed] }', 'false'),
    ('lift_CC_239_1_a_i_neg_5', 'rule_CC_239_1_a_i', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .isSecondOrSubsequentOffenceUnderS239_2, .restrictedOrProhibitedFirearmUsed] }', 'false'),
    ('lift_CC_239_1_a_ii_pos_1', 'rule_CC_239_1_a_ii', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .isSecondOrSubsequentOffenceUnderS239_2, .restrictedOrProhibitedFirearmUsed] }', 'true'),
    ('lift_CC_239_1_a_ii_neg_2', 'rule_CC_239_1_a_ii', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .isSecondOrSubsequentOffenceUnderS239_2] }', 'false'),
    ('lift_CC_239_1_a_ii_pos_3', 'rule_CC_239_1_a_ii', '{ facts := [.anyFirearmUsed, .committedForBenefitDirectionOrAssociationWithCriminalOrg, .isSecondOrSubsequentOffenceUnderS239_2] }', 'true'),
    ('lift_CC_239_1_a_ii_neg_4', 'rule_CC_239_1_a_ii', '{ facts := [.anyFirearmUsed, .isSecondOrSubsequentOffenceUnderS239_2] }', 'false'),
    ('lift_CC_239_1_a_ii_neg_5', 'rule_CC_239_1_a_ii', '{ facts := [.committedForBenefitDirectionOrAssociationWithCriminalOrg, .restrictedOrProhibitedFirearmUsed] }', 'false'),
    ('lift_CC_239_1_a_1_pos_1', 'rule_CC_239_1_a_1', '{ facts := [.anyFirearmUsed] }', 'true'),
    ('lift_CC_239_1_a_1_neg_2', 'rule_CC_239_1_a_1', '{ facts := [] }', 'false'),
    ('lift_CC_239_1_a_1_neg_3', 'rule_CC_239_1_a_1', '{ facts := [.anyFirearmUsed, .restrictedOrProhibitedFirearmUsed] }', 'false'),
    ('lift_CC_239_1_a_1_neg_4', 'rule_CC_239_1_a_1', '{ facts := [.anyFirearmUsed, .committedForBenefitDirectionOrAssociationWithCriminalOrg] }', 'false'),
    ('lift_CC_239_1_b_pos_1', 'rule_CC_239_1_b', '{ facts := [] }', 'true'),
    ('lift_CC_239_1_b_neg_2', 'rule_CC_239_1_b', '{ facts := [.anyFirearmUsed] }', 'false'),
    ('lift_CC_239_1_b_neg_3', 'rule_CC_239_1_b', '{ facts := [.restrictedOrProhibitedFirearmUsed] }', 'false'),
    ('lift_CC_239_2_pos_1', 'rule_CC_239_2', '{ facts := [.earlierConvictionUnderS239, .firearmUsedInEarlierPredicateOffence] }', 'true'),
    ('lift_CC_239_2_neg_2', 'rule_CC_239_2', '{ facts := [.firearmUsedInEarlierPredicateOffence] }', 'false'),
    ('lift_CC_239_2_pos_3', 'rule_CC_239_2', '{ facts := [.earlierConvictionUnderS220_236_272_273_279_1_Or_279pt1_344_Or_346, .firearmUsedInEarlierPredicateOffence] }', 'true'),
    ('lift_CC_239_2_pos_4', 'rule_CC_239_2', '{ facts := [.earlierConvictionUnderS85_1_2_Or_S244_Or_S244_2, .firearmUsedInEarlierPredicateOffence] }', 'true'),
    ('lift_CC_239_2_neg_5', 'rule_CC_239_2', '{ facts := [.earlierConvictionUnderS220_236_272_273_279_1_Or_279pt1_344_Or_346] }', 'false'),
    ('lift_CC_239_2_pos_6', 'rule_CC_239_2', '{ facts := [.earlierConvictionUnderS239] }', 'true'),
    ('lift_CC_239_2_pos_7', 'rule_CC_239_2', '{ facts := [.earlierConvictionUnderS85_1_2_Or_S244_Or_S244_2] }', 'true'),
    ('lift_CC_239_2_LAPSE_pos_1', 'rule_CC_239_2_LAPSE', '{ facts := [], yearsElapsedNonCustody := 10 }', 'true'),
    ('lift_CC_239_2_LAPSE_neg_2', 'rule_CC_239_2_LAPSE', '{ facts := [], yearsElapsedNonCustody := 9 }', 'false'),
]

STRUCTURAL_THEOREMS = [
    (
        "all_conditional_rules_lifted",
        "(rules.filter (fun r => !r.conditions.isEmpty && r.ccMurderCond.isNone)).isEmpty = true",
        "by decide",
    ),
    (
        "s231_7_second_degree_disjoint_from_first_degree",
        "∀ c : CcMurderCase, c.facts.contains .isFirstDegreeMurder = true → evalRuleCcMurderCond rule_CC_231_7 c = false",
        "by intro c h; dsimp only [evalRuleCcMurderCond, rule_CC_231_7, evalCcMurderCond]; rw [h]; simp",
    ),
    (
        "s232_2_provocation_five_year_exact_boundary",
        "evalRuleCcMurderCond rule_CC_232_2 { facts := [.victimConductConstitutesCriminalCodeIndictableOffence, .sufficientToDepriveOrdinaryPersonOfSelfControl, .accusedActedOnSuddenBeforePassionCooled], victimOffenceMaxYears := 4 } = false ∧ evalRuleCcMurderCond rule_CC_232_2 { facts := [.victimConductConstitutesCriminalCodeIndictableOffence, .sufficientToDepriveOrdinaryPersonOfSelfControl, .accusedActedOnSuddenBeforePassionCooled], victimOffenceMaxYears := 5 } = true",
        "by decide",
    ),
    (
        "s234_manslaughter_excludes_murder_and_infanticide",
        "∀ c : CcMurderCase, (c.facts.contains .isMurder = true ∨ c.facts.contains .isInfanticide = true) → evalRuleCcMurderCond rule_CC_234 c = false",
        "by intro c h; dsimp only [evalRuleCcMurderCond, rule_CC_234, evalCcMurderCond]; rcases h with h | h <;> rw [h] <;> simp",
    ),
    (
        "s236_1_manslaughter_firearm_tiers_partition",
        "∀ c : CcMurderCase, evalRuleCcMurderCond rule_CC_236_1_a c ≠ evalRuleCcMurderCond rule_CC_236_1_b c",
        "by intro c; dsimp only [evalRuleCcMurderCond, rule_CC_236_1_a, rule_CC_236_1_b, evalCcMurderCond]; cases c.facts.contains .anyFirearmUsed <;> decide",
    ),
    (
        "s239_1_four_attempted_murder_tiers_partition",
        "∀ c : CcMurderCase, !(evalRuleCcMurderCond rule_CC_239_1_a_i c && evalRuleCcMurderCond rule_CC_239_1_a_ii c) ∧ !(evalRuleCcMurderCond rule_CC_239_1_a_i c && evalRuleCcMurderCond rule_CC_239_1_a_1 c) ∧ !(evalRuleCcMurderCond rule_CC_239_1_a_ii c && evalRuleCcMurderCond rule_CC_239_1_a_1 c) ∧ !(evalRuleCcMurderCond rule_CC_239_1_a_i c && evalRuleCcMurderCond rule_CC_239_1_b c) ∧ !(evalRuleCcMurderCond rule_CC_239_1_a_ii c && evalRuleCcMurderCond rule_CC_239_1_b c) ∧ !(evalRuleCcMurderCond rule_CC_239_1_a_1 c && evalRuleCcMurderCond rule_CC_239_1_b c) ∧ (evalRuleCcMurderCond rule_CC_239_1_a_i c || evalRuleCcMurderCond rule_CC_239_1_a_ii c || evalRuleCcMurderCond rule_CC_239_1_a_1 c || evalRuleCcMurderCond rule_CC_239_1_b c) = true",
        "by intro c; dsimp only [evalRuleCcMurderCond, rule_CC_239_1_a_i, rule_CC_239_1_a_ii, rule_CC_239_1_a_1, rule_CC_239_1_b, evalCcMurderCond]; cases c.facts.contains .restrictedOrProhibitedFirearmUsed <;> cases c.facts.contains .anyFirearmUsed <;> cases c.facts.contains .committedForBenefitDirectionOrAssociationWithCriminalOrg <;> cases c.facts.contains .isSecondOrSubsequentOffenceUnderS239_2 <;> decide",
    ),
    (
        "s239_2_ten_year_lapse_exact_boundary",
        "evalRuleCcMurderCond rule_CC_239_2_LAPSE { yearsElapsedNonCustody := 9 } = false ∧ evalRuleCcMurderCond rule_CC_239_2_LAPSE { yearsElapsedNonCustody := 10 } = true",
        "by decide",
    ),
]


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-murder-manslaughter.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-murder-manslaughter "
        "(ss. 229 to 240, extending pilot-cc's s. 235(1))."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.MurderManslaughter")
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
        if r["id"] in CC_MURDER_CONDS:
            lines.append(f"    defLinks := [{links}],")
            lines.append(f"    ccMurderCond := some ({CC_MURDER_CONDS[r['id']]}) }}")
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
            f"theorem {tname} : evalRuleCcMurderCond {rname} {case_lean} = {exp_lean} := by decide"
        )
    lines.append("")
    for tname, stmt, proof in STRUCTURAL_THEOREMS:
        lines.append(f"theorem {tname} : {stmt} := {proof}")
    lines.append("")
    lines.append("end CaLaw.Rules.MurderManslaughter")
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
        f"{CHAPTER} cc-murder-manslaughter: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered MurderManslaughter.lean"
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
