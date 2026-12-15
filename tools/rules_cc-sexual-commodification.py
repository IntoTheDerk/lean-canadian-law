#!/usr/bin/env python3
# Drafter: Anthropic Claude, Muse Spark
# Reader: Anthropic Claude, Muse Spark (same-family second reading
# of the lifted fields; same family as the drafter, so the reading
# stands as a second reading and earns no cross-family credit)
"""Rules block cc-sexual-commodification: Criminal Code (C-46), Part
VIII, ss. 286.1 to 286.5: obtaining sexual services for consideration,
its minimum-fine tiers, the under-18 offence and subsequent offences
(s. 286.1), receiving a material benefit, its presumption, exceptions,
the no-exception rule and the aggravating factor (s. 286.2), procuring
(s. 286.3), advertising (s. 286.4) and the immunities for one's own
sexual services (s. 286.5). Split from cc-offences-person per Steward's
decision on claim issue #180.

Statement hash: stmt-fc509f1b (the cc-offences-person brief hash, from
claim issue #180; this sub-block has no brief page of its own yet).
Claim issue: #921.

No provision computes an amount from inputs; no rule carries a typed
formula. The fixed fines of s. 286.1(1) are recorded in `amounts` as
whole dollars, and the tool checks that each is printed in the rule's
quote. Prose conditions in `conditions` are recorded as marked debt
under Design Plan v2.

Marked gaps (definition closure): encoded in-block: place and public
place by reference (s. 286.1(5)), earlier offence and sequence of
convictions (s. 286.1(3), (4)). Named gaps: the s. 197(1) definitions,
sexual services, consideration, material benefit, legitimate living
arrangement, legal or moral obligation, commercial enterprise,
procures (no statutory definition; case law), the former s. 212(4),
conspiracy (s. 465) and the s. 787(1) summary conviction penalty.
Relied on by reference: parties, counselling, accessory after the fact
and attempt (ss. 21 to 24, pilot-cc and cc-parties-defences).

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/SexualCommodification.lean and
results/cc-sexual-commodification-rules.json.

Run: python3 tools/rules_cc-sexual-commodification.py
Then: lake env lean CaLaw/Rules/SexualCommodification.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "SexualCommodification.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-sexual-commodification-rules.json")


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




S_EXCEPTIONS = ("286.2(4)(a)", "286.2(4)(b)", "286.2(4)(c)", "286.2(4)(d)")


def exception_edges(targets, words, note):
    return [
        E("exception", t, words, note if i == 0 else "")
        for i, t in enumerate(targets)
    ]


def subject_to_5():
    return [
        E(
            "subjectTo",
            "286.2(5)",
            "Subject to subsection (5)",
            "Each exception in s. 286.2(4) yields to the no-exception rule in "
            "s. 286.2(5).",
        )
    ]


EXC_4 = exception_edges(
    ("286.2(1)", "286.2(2)"),
    "subsections (1) and (2) do not apply to a person who receives the benefit",
    "The exception takes the benefit out of both material-benefit offences.",
)

SUBSEQ = ["CC-286.1-3", "CC-286.1-4"]
# s. 286.1(3) applies only for the purpose of s. 286.1(2); the fine tiers of
# s. 286.1(1) rely on s. 286.1(4) alone.
TIER_SUBSEQ = ["CC-286.1-4"]
PLACE = ["CC-286.1-5"]

DATA = [
    # ---------------- s. 286.1(1): Obtaining sexual services ----------------
    R(
        "CC-286.1-1",
        "286.1(1)",
        "286.1",
        "prohibition",
        "everyone",
        "Everyone who, in any place, obtains for consideration, or "
        "communicates with anyone for the purpose of obtaining for "
        "consideration, the sexual services of a person commits an offence; "
        "the punishment tiers are in paragraphs 286.1(1)(a) and (b), encoded "
        "separately: on indictment, up to five years with minimum fines of "
        "$2,000 and $4,000 (in a public place, or a place open to public view, that is or is next to a park, school or similar place) or $1,000 "
        "and $2,000 (any other case); on summary conviction, a fine of up to "
        "$5,000 or up to two years less a day or both, with minimum fines of "
        "$1,000 and $2,000 or $500 and $1,000. Gaps: sexual services and consideration (no statutory "
        "definition). Prose conditions marked debt (Design Plan v2).",
        [
            "the person, in any place, obtains for consideration, or "
            "communicates with anyone for the purpose of obtaining for "
            "consideration, the sexual services of a person",
        ],
        "Everyone who, in any place, obtains for consideration, or "
        "communicates with anyone for the purpose of obtaining for "
        "consideration, the sexual services of a person is guilty of",
        defLinks=PLACE,
    ),
    R(
        "CC-286.1-1-a-i",
        "286.1(1)(a)(i)",
        "286.1",
        "penalty",
        "a court sentencing a person convicted on indictment under s. 286.1(1)",
        "On indictment, the offender is liable to imprisonment for not more "
        "than five years, with a minimum fine of $2,000 for a first offence "
        "and $4,000 for each subsequent offence where the offence is committed "
        "in a public place, or a place open to public view, that is or is next "
        "to a park, the grounds of a school or religious institution, or any "
        "other place where persons under 18 can reasonably be expected to be "
        "present. Prose conditions marked debt (Design Plan v2).",
        [
            "the offence is prosecuted by indictment",
            "the offence is committed in a public place, or in any place open "
            "to public view, that is or is next to a park or the grounds of a "
            "school or religious institution, or that is or is next to any "
            "other place where persons under the age of 18 can reasonably be "
            "expected to be present",
        ],
        "(a) an indictable offence and liable to imprisonment for a term of "
        "not more than five years and a minimum punishment of, (i) in the "
        "case where the offence is committed in a public place, or in any "
        "place open to public view, that is or is next to a park or the "
        "grounds of a school or religious institution or that is or is next "
        "to any other place where persons under the age of 18 can reasonably "
        "be expected to be present, (A) for a first offence, a fine of $2,000, "
        "and (B) for each subsequent offence, a fine of $4,000",
        amounts=[
            ("minimum fine, first offence, indictment, near a park, school or "
             "similar place, dollars", 2000, 1),
            ("minimum fine, each subsequent offence, indictment, near a park, "
             "school or similar place, dollars", 4000, 1),
        ],
        defLinks=TIER_SUBSEQ + PLACE,
    ),
    R(
        "CC-286.1-1-a-ii",
        "286.1(1)(a)(ii)",
        "286.1",
        "penalty",
        "a court sentencing a person convicted on indictment under s. 286.1(1)",
        "On indictment, in any other case, the minimum fine is $1,000 for a "
        "first offence and $2,000 for each subsequent offence (the five-year "
        "maximum in paragraph (a) applies). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the offence is prosecuted by indictment",
            "the case does not fall under subparagraph 286.1(1)(a)(i)",
        ],
        "(ii) in any other case, (A) for a first offence, a fine of $1,000, "
        "and (B) for each subsequent offence, a fine of $2,000; or",
        amounts=[
            ("minimum fine, first offence, indictment, any other case, dollars", 1000, 1),
            ("minimum fine, each subsequent offence, indictment, any other "
             "case, dollars", 2000, 1),
        ],
        defLinks=TIER_SUBSEQ,
    ),
    R(
        "CC-286.1-1-b-i",
        "286.1(1)(b)(i)",
        "286.1",
        "penalty",
        "a court sentencing a person convicted on summary conviction under "
        "s. 286.1(1)",
        "On summary conviction, the offender is liable to a fine of not more "
        "than $5,000, or imprisonment for not more than two years less a day, "
        "or both, with a minimum fine, in the case referred to in "
        "s. 286.1(1)(a)(i), of $1,000 for a first offence and $2,000 for each "
        "subsequent offence. Prose conditions marked debt (Design Plan v2).",
        [
            "the offence is prosecuted by summary conviction",
            "the case is the one referred to in subparagraph 286.1(1)(a)(i)",
        ],
        "(b) an offence punishable on summary conviction and liable to a fine "
        "of not more than $5,000 or to imprisonment for a term of not more "
        "than two years less a day, or to both, and to a minimum punishment "
        "of, (i) in the case referred to in subparagraph (a)(i), (A) for a "
        "first offence, a fine of $1,000, and (B) for each subsequent "
        "offence, a fine of $2,000",
        amounts=[
            ("maximum fine on summary conviction, dollars", 5000, 1),
            ("minimum fine, first offence, summary conviction, case in "
             "(a)(i), dollars", 1000, 1),
            ("minimum fine, each subsequent offence, summary conviction, case "
             "in (a)(i), dollars", 2000, 1),
        ],
        defLinks=TIER_SUBSEQ + PLACE,
    ),
    R(
        "CC-286.1-1-b-ii",
        "286.1(1)(b)(ii)",
        "286.1",
        "penalty",
        "a court sentencing a person convicted on summary conviction under "
        "s. 286.1(1)",
        "On summary conviction, in any other case, the minimum fine is $500 "
        "for a first offence and $1,000 for each subsequent offence (the "
        "paragraph (b) maximum applies: a fine of not more than $5,000 or "
        "imprisonment for not more than two years less a day, or both). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the offence is prosecuted by summary conviction",
            "the case is not the one referred to in subparagraph "
            "286.1(1)(a)(i)",
        ],
        "(ii) in any other case, (A) for a first offence, a fine of $500, and "
        "(B) for each subsequent offence, a fine of $1,000.",
        amounts=[
            ("minimum fine, first offence, summary conviction, any other "
             "case, dollars", 500, 1),
            ("minimum fine, each subsequent offence, summary conviction, any "
             "other case, dollars", 1000, 1),
        ],
        defLinks=TIER_SUBSEQ,
    ),
    # ---------------- s. 286.1(2) to (5) ----------------
    R(
        "CC-286.1-2",
        "286.1(2)",
        "286.1",
        "prohibition",
        "everyone",
        "Everyone who, in any place, obtains for consideration, or "
        "communicates with anyone for the purpose of obtaining for "
        "consideration, the sexual services of a person under the age of 18 "
        "years is guilty of an indictable offence and liable to imprisonment "
        "for not more than 14 years, with a minimum punishment of "
        "imprisonment for six months for a first offence and one year for "
        "each subsequent offence. Prose conditions marked debt (Design Plan "
        "v2).",
        [
            "the person, in any place, obtains for consideration, or "
            "communicates with anyone for the purpose of obtaining for "
            "consideration, the sexual services of a person",
            "the person whose sexual services are obtained is under the age of "
            "18 years",
        ],
        "Everyone who, in any place, obtains for consideration, or "
        "communicates with anyone for the purpose of obtaining for "
        "consideration, the sexual services of a person under the age of 18 "
        "years is guilty of an indictable offence and liable to imprisonment "
        "for a term of not more than 14 years and to a minimum punishment of "
        "imprisonment for a term of (a) for a first offence, six months; and "
        "(b) for each subsequent offence, one year.",
        defLinks=SUBSEQ + PLACE,
    ),
    R(
        "CC-286.1-3",
        "286.1(3)",
        "286.1",
        "definition",
        "the Act",
        "For s. 286.1(2), in deciding whether a convicted person has committed "
        "a subsequent offence, an earlier conviction for (a) an offence under "
        "s. 286.1(2), or (b) an offence under the former s. 212(4) as it read "
        "before s. 286.1(3) came into force, counts as an earlier offence. "
        "External gap: the former s. 212(4) (repealed text). Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the person was earlier convicted of an offence under s. 286.1(2), "
            "or under s. 212(4) as it read before s. 286.1(3) came into force",
        ],
        "In determining, for the purpose of subsection (2), whether a "
        "convicted person has committed a subsequent offence, if the person "
        "was earlier convicted of any of the following offences, that offence "
        "is to be considered as an earlier offence: (a) an offence under that "
        "subsection; or (b) an offence under subsection 212(4) of this Act, "
        "as it read from time to time before the day on which this subsection "
        "comes into force.",
        overrides=[
            E(
                "deeming",
                "an earlier offence",
                "that offence is to be considered as an earlier offence",
                "An earlier conviction of a listed kind is treated as an "
                "earlier offence for s. 286.1(2). The target is a subject "
                "matter, not a provision, so the edge is never marked encoded "
                "(docs/rule-shape.md).",
            )
        ],
    ),
    R(
        "CC-286.1-4",
        "286.1(4)",
        "286.1",
        "definition",
        "the Act",
        "For s. 286.1, in deciding whether a convicted person has committed a "
        "subsequent offence, the only question is the sequence of "
        "convictions; no consideration is given to the sequence in which the "
        "offences were committed, whether any offence occurred before or "
        "after any conviction, or whether the offences were prosecuted by "
        "indictment or summary conviction.",
        [],
        "In determining, for the purposes of this section, whether a "
        "convicted person has committed a subsequent offence, the only "
        "question to be considered is the sequence of convictions and no "
        "consideration shall be given to the sequence of commission of "
        "offences, whether any offence occurred before or after any "
        "conviction or whether offences were prosecuted by indictment or by "
        "way of summary conviction proceedings.",
        defLinks=["CC-286.1-3"],
    ),
    R(
        "CC-286.1-5",
        "286.1(5)",
        "286.1",
        "definition",
        "the Act",
        "For s. 286.1, 'place' and 'public place' have the same meaning as in "
        "s. 197(1). External gap: the s. 197(1) definitions (outside this "
        "block).",
        [],
        "For the purposes of this section, place and public place have the "
        "same meaning as in subsection 197(1).",
    ),
    # ---------------- s. 286.2: Material benefit ----------------
    R(
        "CC-286.2-1",
        "286.2(1)",
        "286.2",
        "prohibition",
        "every person",
        "Every person who receives a financial or other material benefit, "
        "knowing that it is obtained by or derived directly or indirectly "
        "from the commission of an offence under s. 286.1(1), is guilty of "
        "(a) an indictable offence and liable to imprisonment for not more "
        "than 10 years, or (b) an offence punishable on summary conviction. "
        "External gap: the general summary conviction penalty (s. 787(1)). "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the person receives a financial or other material benefit",
            "the person knows that it is obtained by or derived directly or "
            "indirectly from the commission of an offence under s. 286.1(1)",
        ],
        "Every person who receives a financial or other material benefit, "
        "knowing that it is obtained by or derived directly or indirectly "
        "from the commission of an offence under subsection 286.1(1), is "
        "guilty of (a) an indictable offence and liable to imprisonment for a "
        "term of not more than 10 years; or (b) an offence punishable on "
        "summary conviction.",
    ),
    R(
        "CC-286.2-2",
        "286.2(2)",
        "286.2",
        "prohibition",
        "everyone",
        "Everyone who receives a financial or other material benefit, knowing "
        "that it is obtained by or derived directly or indirectly from the "
        "commission of an offence under s. 286.1(2), is guilty of an "
        "indictable offence and liable to imprisonment for not more than 14 "
        "years, with a minimum punishment of imprisonment for two years. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the person receives a financial or other material benefit",
            "the person knows that it is obtained by or derived directly or "
            "indirectly from the commission of an offence under s. 286.1(2)",
        ],
        "Everyone who receives a financial or other material benefit, knowing "
        "that it is obtained by or derived directly or indirectly from the "
        "commission of an offence under subsection 286.1(2), is guilty of an "
        "indictable offence and liable to imprisonment for a term of not more "
        "than 14 years and to a minimum punishment of imprisonment for a term "
        "of two years.",
    ),
    R(
        "CC-286.2-3",
        "286.2(3)",
        "286.2",
        "definition",
        "the Act",
        "For ss. 286.2(1) and (2), evidence that a person lives with or is "
        "habitually in the company of a person who offers or provides sexual "
        "services for consideration is, absent evidence to the contrary, "
        "proof that the person received a financial or other material benefit "
        "from those services (a rebuttable presumption, carried as a "
        "definition by convention, as the core has no presumption kind). "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "there is evidence that the person lives with or is habitually in "
            "the company of a person who offers or provides sexual services "
            "for consideration",
            "there is no evidence to the contrary",
        ],
        "For the purposes of subsections (1) and (2), evidence that a person "
        "lives with or is habitually in the company of a person who offers or "
        "provides sexual services for consideration is, in the absence of "
        "evidence to the contrary, proof that the person received a financial "
        "or other material benefit from those services.",
    ),
    R(
        "CC-286.2-4-a",
        "286.2(4)(a)",
        "286.2",
        "exemption",
        "a person who receives a benefit derived from another's sexual "
        "services",
        "Subject to s. 286.2(5), ss. 286.2(1) and (2) do not apply to a person "
        "who receives the benefit in the context of a legitimate living "
        "arrangement with the person from whose sexual services the benefit "
        "is derived. Case-law gap: 'legitimate living arrangement'. Prose "
        "conditions marked debt (Design Plan v2).",
        [
            "the person receives the benefit in the context of a legitimate "
            "living arrangement with the person from whose sexual services the "
            "benefit is derived",
        ],
        "(a) in the context of a legitimate living arrangement with the "
        "person from whose sexual services the benefit is derived",
        overrides=EXC_4 + subject_to_5(),
    ),
    R(
        "CC-286.2-4-b",
        "286.2(4)(b)",
        "286.2",
        "exemption",
        "a person who receives a benefit derived from another's sexual "
        "services",
        "Subject to s. 286.2(5), ss. 286.2(1) and (2) do not apply to a person "
        "who receives the benefit as a result of a legal or moral obligation "
        "of the person from whose sexual services the benefit is derived. "
        "Case-law gap: 'legal or moral obligation'. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "the person receives the benefit as a result of a legal or moral "
            "obligation of the person from whose sexual services the benefit "
            "is derived",
        ],
        "(b) as a result of a legal or moral obligation of the person from "
        "whose sexual services the benefit is derived",
        overrides=EXC_4 + subject_to_5(),
    ),
    R(
        "CC-286.2-4-c",
        "286.2(4)(c)",
        "286.2",
        "exemption",
        "a person who receives a benefit derived from another's sexual "
        "services",
        "Subject to s. 286.2(5), ss. 286.2(1) and (2) do not apply to a person "
        "who receives the benefit in consideration for a service or good "
        "they offer, on the same terms and conditions, to the general public. "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the person receives the benefit in consideration for a service or "
            "good that they offer, on the same terms and conditions, to the "
            "general public",
        ],
        "(c) in consideration for a service or good that they offer, on the "
        "same terms and conditions, to the general public",
        overrides=EXC_4 + subject_to_5(),
    ),
    R(
        "CC-286.2-4-d",
        "286.2(4)(d)",
        "286.2",
        "exemption",
        "a person who receives a benefit derived from another's sexual "
        "services",
        "Subject to s. 286.2(5), ss. 286.2(1) and (2) do not apply to a person "
        "who receives the benefit in consideration for a service or good "
        "they do not offer to the general public but offered or provided to "
        "the person from whose sexual services the benefit is derived, if "
        "they did not counsel or encourage that person to provide sexual "
        "services and the benefit is proportionate to the value of the "
        "service or good. Prose conditions marked debt (Design Plan v2).",
        [
            "the person receives the benefit in consideration for a service or "
            "good that they do not offer to the general public but that they "
            "offered or provided to the person from whose sexual services the "
            "benefit is derived",
            "they did not counsel or encourage that person to provide sexual "
            "services",
            "the benefit is proportionate to the value of the service or good",
        ],
        "(d) in consideration for a service or good that they do not offer to "
        "the general public but that they offered or provided to the person "
        "from whose sexual services the benefit is derived, if they did not "
        "counsel or encourage that person to provide sexual services and the "
        "benefit is proportionate to the value of the service or good.",
        overrides=EXC_4 + subject_to_5(),
    ),
    R(
        "CC-286.2-5",
        "286.2(5)",
        "286.2",
        "definition",
        "the Act",
        "The s. 286.2(4) exceptions do not apply to a person who commits an "
        "offence under s. 286.2(1) or (2) if the person (a) used, threatened "
        "to use or attempted to use violence, intimidation or coercion in "
        "relation to the person from whose sexual services the benefit is "
        "derived; (b) abused a position of trust, power or authority in "
        "relation to that person; (c) provided a drug, alcohol or other "
        "intoxicating substance to that person to aid or abet them to offer "
        "or provide sexual services for consideration; (d) engaged in conduct, "
        "in relation to any person, that would be an offence under s. 286.3; "
        "or (e) received the benefit in the context of a commercial "
        "enterprise that offers sexual services for consideration. Carried as "
        "a definition of the exceptions' reach, with exception edges to each "
        "of them. Prose conditions marked debt (Design Plan v2).",
        [
            "the person commits an offence under s. 286.2(1) or (2)",
            "the person (a) used, threatened to use or attempted to use "
            "violence, intimidation or coercion in relation to the person "
            "from whose sexual services the benefit is derived; (b) abused a "
            "position of trust, power or authority in relation to that "
            "person; (c) provided a drug, alcohol or any other intoxicating "
            "substance to that person for the purpose of aiding or abetting "
            "that person to offer or provide sexual services for "
            "consideration; (d) engaged in conduct, in relation to any person, "
            "that would constitute an offence under s. 286.3; or (e) received "
            "the benefit in the context of a commercial enterprise that offers "
            "sexual services for consideration",
        ],
        "Subsection (4) does not apply to a person who commits an offence "
        "under subsection (1) or (2) if that person (a) used, threatened to "
        "use or attempted to use violence, intimidation or coercion in "
        "relation to the person from whose sexual services the benefit is "
        "derived; (b) abused a position of trust, power or authority in "
        "relation to the person from whose sexual services the benefit is "
        "derived; (c) provided a drug, alcohol or any other intoxicating "
        "substance to the person from whose sexual services the benefit is "
        "derived for the purpose of aiding or abetting that person to offer "
        "or provide sexual services for consideration; (d) engaged in "
        "conduct, in relation to any person, that would constitute an offence "
        "under section 286.3; or (e) received the benefit in the context of a "
        "commercial enterprise that offers sexual services for consideration.",
        overrides=exception_edges(
            S_EXCEPTIONS,
            "Subsection (4) does not apply to a person who commits an offence "
            "under subsection (1) or (2) if",
            "The no-exception rule takes away each s. 286.2(4) exception in "
            "the listed circumstances.",
        ),
    ),
    R(
        "CC-286.2-6",
        "286.2(6)",
        "286.2",
        "duty",
        "the court that imposes a sentence for an offence under s. 286.2",
        "The court sentencing a person convicted under s. 286.2 must consider "
        "as an aggravating factor that the person received the benefit in the "
        "context of a commercial enterprise that offers sexual services for "
        "consideration. Prose conditions marked debt (Design Plan v2).",
        [
            "the person is convicted of an offence under s. 286.2",
            "the person received the benefit in the context of a commercial "
            "enterprise that offers sexual services for consideration",
        ],
        "If a person is convicted of an offence under this section, the court "
        "that imposes the sentence shall consider as an aggravating factor "
        "the fact that that person received the benefit in the context of a "
        "commercial enterprise that offers sexual services for consideration.",
    ),
    # ---------------- s. 286.3: Procuring ----------------
    R(
        "CC-286.3-1",
        "286.3(1)",
        "286.3",
        "prohibition",
        "everyone",
        "Everyone who procures a person to offer or provide sexual services "
        "for consideration, or who, to facilitate an offence under "
        "s. 286.1(1), recruits, holds, conceals or harbours a person who "
        "offers or provides sexual services for consideration, or exercises "
        "control, direction or influence over that person's movements, is "
        "guilty of an indictable offence and liable to imprisonment for not "
        "more than 14 years. Gap: 'procures' (case law). Prose conditions "
        "marked debt (Design Plan v2).",
        [
            "the person procures a person to offer or provide sexual services "
            "for consideration; or, for the purpose of facilitating an offence "
            "under s. 286.1(1), recruits, holds, conceals or harbours a person "
            "who offers or provides sexual services for consideration, or "
            "exercises control, direction or influence over the movements of "
            "that person",
        ],
        "Everyone who procures a person to offer or provide sexual services "
        "for consideration or, for the purpose of facilitating an offence "
        "under subsection 286.1(1), recruits, holds, conceals or harbours a "
        "person who offers or provides sexual services for consideration, or "
        "exercises control, direction or influence over the movements of that "
        "person, is guilty of an indictable offence and liable to "
        "imprisonment for a term of not more than 14 years.",
    ),
    R(
        "CC-286.3-2",
        "286.3(2)",
        "286.3",
        "prohibition",
        "everyone",
        "Everyone who procures a person under the age of 18 years to offer or "
        "provide sexual services for consideration, or who, to facilitate an "
        "offence under s. 286.1(2), recruits, holds, conceals or harbours a "
        "person under 18 who offers or provides sexual services for "
        "consideration, or exercises control, direction or influence over "
        "that person's movements, is guilty of an indictable offence and "
        "liable to imprisonment for not more than 14 years, with a minimum "
        "punishment of imprisonment for five years. Prose conditions marked "
        "debt (Design Plan v2).",
        [
            "the person procures a person under the age of 18 years to offer "
            "or provide sexual services for consideration; or, for the purpose "
            "of facilitating an offence under s. 286.1(2), recruits, holds, "
            "conceals or harbours a person under the age of 18 who offers or "
            "provides sexual services for consideration, or exercises "
            "control, direction or influence over the movements of that "
            "person",
        ],
        "Everyone who procures a person under the age of 18 years to offer or "
        "provide sexual services for consideration or, for the purpose of "
        "facilitating an offence under subsection 286.1(2), recruits, holds, "
        "conceals or harbours a person under the age of 18 who offers or "
        "provides sexual services for consideration, or exercises control, "
        "direction or influence over the movements of that person, is guilty "
        "of an indictable offence and liable to imprisonment for a term of "
        "not more than 14 years and to a minimum punishment of imprisonment "
        "for a term of five years.",
    ),
    # ---------------- s. 286.4: Advertising ----------------
    R(
        "CC-286.4",
        "286.4",
        "286.4",
        "prohibition",
        "everyone",
        "Everyone who knowingly advertises an offer to provide sexual "
        "services for consideration is guilty of (a) an indictable offence "
        "and liable to imprisonment for not more than five years, or (b) an "
        "offence punishable on summary conviction. External gap: the general "
        "summary conviction penalty (s. 787(1)). Prose conditions marked debt "
        "(Design Plan v2).",
        [
            "the person knowingly advertises an offer to provide sexual "
            "services for consideration",
        ],
        "Everyone who knowingly advertises an offer to provide sexual "
        "services for consideration is guilty of (a) an indictable offence "
        "and liable to imprisonment for a term of not more than five years; "
        "or (b) an offence punishable on summary conviction.",
    ),
    # ---------------- s. 286.5: Immunity ----------------
    R(
        "CC-286.5-1-a",
        "286.5(1)(a)",
        "286.5",
        "exemption",
        "a person whose own sexual services are the source of the benefit",
        "No person may be prosecuted for an offence under s. 286.2 if the "
        "benefit is derived from the provision of their own sexual services. "
        "Prose conditions marked debt (Design Plan v2).",
        ["the benefit is derived from the provision of the person's own "
         "sexual services"],
        "No person shall be prosecuted for (a) an offence under section 286.2 "
        "if the benefit is derived from the provision of their own sexual "
        "services",
        overrides=exception_edges(
            ("286.2(1)", "286.2(2)"),
            "No person shall be prosecuted for",
            "An immunity from prosecution under s. 286.2 for a person whose "
            "own sexual services are the source of the benefit.",
        ),
    ),
    R(
        "CC-286.5-1-b",
        "286.5(1)(b)",
        "286.5",
        "exemption",
        "a person advertising their own sexual services",
        "No person may be prosecuted for an offence under s. 286.4 in "
        "relation to the advertisement of their own sexual services. Prose "
        "conditions marked debt (Design Plan v2).",
        ["the advertisement relates to the person's own sexual services"],
        "(b) an offence under section 286.4 in relation to the advertisement "
        "of their own sexual services.",
        overrides=[
            E(
                "exception",
                "286.4",
                "No person shall be prosecuted for",
                "An immunity from prosecution under s. 286.4 for advertising "
                "one's own sexual services.",
            )
        ],
    ),
    R(
        "CC-286.5-2",
        "286.5(2)",
        "286.5",
        "exemption",
        "a person whose own sexual services the offence relates to",
        "No person may be prosecuted for aiding, abetting, conspiring or "
        "attempting to commit an offence under any of ss. 286.1 to 286.4, or "
        "for being an accessory after the fact or counselling a person to be "
        "a party to such an offence, if the offence relates to the offering "
        "or provision of their own sexual services. The immunity does not reach "
        "liability as principal; for that, see s. 286.5(1), which covers only "
        "ss. 286.2 and 286.4. Relied on by "
        "reference: "
        "aiding, abetting and counselling (ss. 21 and 22, pilot-cc and "
        "cc-parties-defences), attempt and accessory after the fact (ss. 24 "
        "and 23, cc-parties-defences); external gap: conspiracy (s. 465). "
        "Prose conditions marked debt (Design Plan v2).",
        [
            "the person is prosecuted for aiding, abetting, conspiring or "
            "attempting to commit an offence under any of ss. 286.1 to 286.4, "
            "or for being an accessory after the fact or counselling a person "
            "to be a party to such an offence (not for committing the offence "
            "as principal)",
            "the offence relates to the offering or provision of the person's "
            "own sexual services",
        ],
        "No person shall be prosecuted for aiding, abetting, conspiring or "
        "attempting to commit an offence under any of sections 286.1 to 286.4 "
        "or being an accessory after the fact or counselling a person to be a "
        "party to such an offence, if the offence relates to the offering or "
        "provision of their own sexual services.",
        overrides=exception_edges(
            ("286.1(1)", "286.1(2)", "286.2(1)", "286.2(2)", "286.3(1)",
             "286.3(2)", "286.4"),
            "No person shall be prosecuted for aiding, abetting, conspiring or "
            "attempting to commit an offence under any of sections 286.1 to "
            "286.4",
            "An immunity from prosecution for the secondary forms of "
            "liability (aiding, abetting, conspiring, attempting, accessory, "
            "counselling) attached to each offence in ss. 286.1 to 286.4, "
            "where the offence relates to the person's own sexual services.",
        ),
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
    ("CC-286.2-4-a", "286.2(1)", "exception"),
    ("CC-286.2-4-d", "286.2(2)", "exception"),
    ("CC-286.2-4-c", "286.2(5)", "subjectTo"),
    ("CC-286.2-5", "286.2(4)(a)", "exception"),
    ("CC-286.2-5", "286.2(4)(d)", "exception"),
    ("CC-286.5-1-a", "286.2(1)", "exception"),
    ("CC-286.5-1-b", "286.4", "exception"),
    ("CC-286.5-2", "286.3(2)", "exception"),
    ("CC-286.1-3", "an earlier offence", "deeming"),
]

# Pre-drafting golden cases fixed from the provision text before the draft
# was run (12 Dec 2026). See claim #921.
GOLDEN = [
    (
        "golden_286_1_1_minimum_fines",
        '(rule_CC_286_1_1_a_i.amounts.map (·.2) = '
        '[⟨2000, 1⟩, ⟨4000, 1⟩] && '
        'rule_CC_286_1_1_a_ii.amounts.map (·.2) = [⟨1000, 1⟩, ⟨2000, 1⟩] && '
        'rule_CC_286_1_1_b_i.amounts.map (·.2) = '
        '[⟨5000, 1⟩, ⟨1000, 1⟩, ⟨2000, 1⟩] && '
        'rule_CC_286_1_1_b_ii.amounts.map (·.2) = [⟨500, 1⟩, ⟨1000, 1⟩]) '
        '= true',
    ),
    (
        "golden_286_1_1_fines_double_for_subsequent_offences",
        '(rule_CC_286_1_1_a_i.amounts.map (·.2.num) = [2000, 2 * 2000] && '
        'rule_CC_286_1_1_b_ii.amounts.map (·.2.num) = [500, 2 * 500]) = true',
    ),
    (
        "golden_286_2_4_exceptions_yield_to_5",
        '(edgeExists rules "CC-286.2-4-a" "286.2(5)" .subjectTo && '
        'edgeExists rules "CC-286.2-5" "286.2(4)(b)" .exception && '
        'edgeExists rules "CC-286.2-5" "286.2(4)(c)" .exception) = true',
    ),
    (
        "golden_286_5_own_services_immunity",
        '(edgeExists rules "CC-286.5-1-a" "286.2(2)" .exception && '
        'edgeExists rules "CC-286.5-2" "286.1(1)" .exception && '
        'edgeExists rules "CC-286.5-2" "286.4" .exception && '
        'rule_CC_286_5_2.kind == .exemption) = true',
    ),
    (
        "golden_286_1_subsequent_offences_count_convictions",
        '(rule_CC_286_1_2.defLinks.contains "CC-286.1-3" && '
        'rule_CC_286_1_2.defLinks.contains "CC-286.1-4" && '
        'rule_CC_286_1_4.defLinks.contains "CC-286.1-3") = true',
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


CCSC_FACTS = {
    "obtainsSexualServicesForConsideration",
    "communicatesToObtainSexualServicesForConsideration",
    "prosecutedByIndictment",
    "prosecutedBySummaryConviction",
    "inPublicPlaceOrOpenToPublicView",
    "placeIsOrNextToProtectedPlace",
    "caseUnder286_1_1_a_i",
    "earlierConviction286_1_2",
    "earlierConvictionFormer212_4",
    "receivesMaterialBenefit",
    "knowsBenefitDerivedFrom286_1_1",
    "knowsBenefitDerivedFrom286_1_2",
    "evidenceLivesWithOrHabituallyInCompanyOfProvider",
    "evidenceToTheContrary",
    "benefitInLegitimateLivingArrangement",
    "benefitFromLegalOrMoralObligation",
    "benefitForServiceOrGoodOfferedToGeneralPublicOnSameTerms",
    "benefitForServiceOrGoodNotOfferedToGeneralPublic",
    "counselledOrEncouragedProvider",
    "benefitProportionateToValue",
    "commitsOffence286_2_1Or2",
    "usedOrThreatenedViolenceIntimidationCoercion",
    "abusedPositionOfTrustPowerAuthority",
    "providedIntoxicatingSubstanceToAidProvider",
    "engagedInConduct286_3Offence",
    "benefitInCommercialEnterprise",
    "convictedOf286_2Offence",
    "procuresPersonToOfferSexualServices",
    "facilitates286_1_1ByRecruitingHoldingOrControl",
    "facilitates286_1_2ByRecruitingHoldingOrControl",
    "knowinglyAdvertisesSexualServicesOffer",
    "benefitDerivedFromOwnSexualServices",
    "advertisementRelatesToOwnSexualServices",
    "prosecutedAsPartyNotPrincipal",
    "offenceRelatesToOwnSexualServices",
}


def sf(x):
    return {"hasFact": x}


def sand(a, b):
    return {"and": [a, b]}


def sor(a, b):
    return {"or": [a, b]}


def snot(a):
    return {"not": a}


def sall(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = sand(res, x)
    return res


def sany(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = sor(res, x)
    return res


OBTAINS = sor(
    sf("obtainsSexualServicesForConsideration"),
    sf("communicatesToObtainSexualServicesForConsideration"),
)

# Stage 4a typed CcScCond predicates for all 22 conditional rules
# (Lift claim #1047; 0 string atoms). The prose conditions stay in
# `conditions` alongside, unchanged.
CCSC_CONDS = {
    "CC-286.1-1": OBTAINS,
    "CC-286.1-1-a-i": sall(
        sf("prosecutedByIndictment"),
        sf("inPublicPlaceOrOpenToPublicView"),
        sf("placeIsOrNextToProtectedPlace"),
    ),
    "CC-286.1-1-a-ii": sand(
        sf("prosecutedByIndictment"), snot(sf("caseUnder286_1_1_a_i"))
    ),
    "CC-286.1-1-b-i": sand(
        sf("prosecutedBySummaryConviction"), sf("caseUnder286_1_1_a_i")
    ),
    "CC-286.1-1-b-ii": sand(
        sf("prosecutedBySummaryConviction"),
        snot(sf("caseUnder286_1_1_a_i")),
    ),
    "CC-286.1-2": sand(OBTAINS, {"providerAgeBelow": 18}),
    "CC-286.1-3": sor(
        sf("earlierConviction286_1_2"), sf("earlierConvictionFormer212_4")
    ),
    "CC-286.2-1": sand(
        sf("receivesMaterialBenefit"), sf("knowsBenefitDerivedFrom286_1_1")
    ),
    "CC-286.2-2": sand(
        sf("receivesMaterialBenefit"), sf("knowsBenefitDerivedFrom286_1_2")
    ),
    "CC-286.2-3": sand(
        sf("evidenceLivesWithOrHabituallyInCompanyOfProvider"),
        snot(sf("evidenceToTheContrary")),
    ),
    "CC-286.2-4-a": sf("benefitInLegitimateLivingArrangement"),
    "CC-286.2-4-b": sf("benefitFromLegalOrMoralObligation"),
    "CC-286.2-4-c": sf(
        "benefitForServiceOrGoodOfferedToGeneralPublicOnSameTerms"
    ),
    "CC-286.2-4-d": sall(
        sf("benefitForServiceOrGoodNotOfferedToGeneralPublic"),
        snot(sf("counselledOrEncouragedProvider")),
        sf("benefitProportionateToValue"),
    ),
    "CC-286.2-5": sand(
        sf("commitsOffence286_2_1Or2"),
        sany(
            sf("usedOrThreatenedViolenceIntimidationCoercion"),
            sf("abusedPositionOfTrustPowerAuthority"),
            sf("providedIntoxicatingSubstanceToAidProvider"),
            sf("engagedInConduct286_3Offence"),
            sf("benefitInCommercialEnterprise"),
        ),
    ),
    "CC-286.2-6": sand(
        sf("convictedOf286_2Offence"), sf("benefitInCommercialEnterprise")
    ),
    "CC-286.3-1": sor(
        sf("procuresPersonToOfferSexualServices"),
        sf("facilitates286_1_1ByRecruitingHoldingOrControl"),
    ),
    "CC-286.3-2": sand(
        sor(
            sf("procuresPersonToOfferSexualServices"),
            sf("facilitates286_1_2ByRecruitingHoldingOrControl"),
        ),
        {"providerAgeBelow": 18},
    ),
    "CC-286.4": sf("knowinglyAdvertisesSexualServicesOffer"),
    "CC-286.5-1-a": sf("benefitDerivedFromOwnSexualServices"),
    "CC-286.5-1-b": sf("advertisementRelatesToOwnSexualServices"),
    "CC-286.5-2": sand(
        sf("prosecutedAsPartyNotPrincipal"),
        sf("offenceRelatesToOwnSexualServices"),
    ),
}

COND_CASES = [
    # s. 286.1(1) obtaining offence: either limb, neither limb fails
    ("cond_ccsc_286_1_1_obtains_true", "evalRuleCcScCond rule_CC_286_1_1 { facts := [.obtainsSexualServicesForConsideration] } = true"),
    ("cond_ccsc_286_1_1_communicates_true", "evalRuleCcScCond rule_CC_286_1_1 { facts := [.communicatesToObtainSexualServicesForConsideration] } = true"),
    ("cond_ccsc_286_1_1_neither_false", "evalRuleCcScCond rule_CC_286_1_1 {} = false"),
    # s. 286.1(1)(a)(i) indictable tier next to a protected place
    ("cond_ccsc_286_1_1_a_i_true", "evalRuleCcScCond rule_CC_286_1_1_a_i { facts := [.prosecutedByIndictment, .inPublicPlaceOrOpenToPublicView, .placeIsOrNextToProtectedPlace] } = true"),
    ("cond_ccsc_286_1_1_a_i_summary_false", "evalRuleCcScCond rule_CC_286_1_1_a_i { facts := [.prosecutedBySummaryConviction, .inPublicPlaceOrOpenToPublicView, .placeIsOrNextToProtectedPlace] } = false"),
    ("cond_ccsc_286_1_1_a_i_not_protected_false", "evalRuleCcScCond rule_CC_286_1_1_a_i { facts := [.prosecutedByIndictment, .inPublicPlaceOrOpenToPublicView] } = false"),
    # s. 286.1(1)(a)(ii) indictable residual tier
    ("cond_ccsc_286_1_1_a_ii_true", "evalRuleCcScCond rule_CC_286_1_1_a_ii { facts := [.prosecutedByIndictment] } = true"),
    ("cond_ccsc_286_1_1_a_ii_a_i_case_false", "evalRuleCcScCond rule_CC_286_1_1_a_ii { facts := [.prosecutedByIndictment, .caseUnder286_1_1_a_i] } = false"),
    # s. 286.1(1)(b)(i) summary tier for the (a)(i) case
    ("cond_ccsc_286_1_1_b_i_true", "evalRuleCcScCond rule_CC_286_1_1_b_i { facts := [.prosecutedBySummaryConviction, .caseUnder286_1_1_a_i] } = true"),
    ("cond_ccsc_286_1_1_b_i_indictment_false", "evalRuleCcScCond rule_CC_286_1_1_b_i { facts := [.prosecutedByIndictment, .caseUnder286_1_1_a_i] } = false"),
    # s. 286.1(1)(b)(ii) summary residual tier
    ("cond_ccsc_286_1_1_b_ii_true", "evalRuleCcScCond rule_CC_286_1_1_b_ii { facts := [.prosecutedBySummaryConviction] } = true"),
    ("cond_ccsc_286_1_1_b_ii_a_i_case_false", "evalRuleCcScCond rule_CC_286_1_1_b_ii { facts := [.prosecutedBySummaryConviction, .caseUnder286_1_1_a_i] } = false"),
    # s. 286.1(2) under-18 offence: age boundary 17/18
    ("cond_ccsc_286_1_2_age17_true", "evalRuleCcScCond rule_CC_286_1_2 { providerAge := 17, facts := [.obtainsSexualServicesForConsideration] } = true"),
    ("cond_ccsc_286_1_2_age18_false", "evalRuleCcScCond rule_CC_286_1_2 { providerAge := 18, facts := [.obtainsSexualServicesForConsideration] } = false"),
    ("cond_ccsc_286_1_2_age17_no_obtaining_false", "evalRuleCcScCond rule_CC_286_1_2 { providerAge := 17 } = false"),
    # s. 286.1(3) earlier offence: either earlier conviction, neither fails
    ("cond_ccsc_286_1_3_286_1_2_true", "evalRuleCcScCond rule_CC_286_1_3 { facts := [.earlierConviction286_1_2] } = true"),
    ("cond_ccsc_286_1_3_former212_4_true", "evalRuleCcScCond rule_CC_286_1_3 { facts := [.earlierConvictionFormer212_4] } = true"),
    ("cond_ccsc_286_1_3_neither_false", "evalRuleCcScCond rule_CC_286_1_3 {} = false"),
    # s. 286.2(1), (2) material benefit offences
    ("cond_ccsc_286_2_1_true", "evalRuleCcScCond rule_CC_286_2_1 { facts := [.receivesMaterialBenefit, .knowsBenefitDerivedFrom286_1_1] } = true"),
    ("cond_ccsc_286_2_1_no_knowledge_false", "evalRuleCcScCond rule_CC_286_2_1 { facts := [.receivesMaterialBenefit] } = false"),
    ("cond_ccsc_286_2_2_true", "evalRuleCcScCond rule_CC_286_2_2 { facts := [.receivesMaterialBenefit, .knowsBenefitDerivedFrom286_1_2] } = true"),
    ("cond_ccsc_286_2_2_no_benefit_false", "evalRuleCcScCond rule_CC_286_2_2 { facts := [.knowsBenefitDerivedFrom286_1_2] } = false"),
    # s. 286.2(3) presumption
    ("cond_ccsc_286_2_3_true", "evalRuleCcScCond rule_CC_286_2_3 { facts := [.evidenceLivesWithOrHabituallyInCompanyOfProvider] } = true"),
    ("cond_ccsc_286_2_3_contrary_false", "evalRuleCcScCond rule_CC_286_2_3 { facts := [.evidenceLivesWithOrHabituallyInCompanyOfProvider, .evidenceToTheContrary] } = false"),
    ("cond_ccsc_286_2_3_no_evidence_false", "evalRuleCcScCond rule_CC_286_2_3 {} = false"),
    # s. 286.2(4)(a)-(c) exceptions
    ("cond_ccsc_286_2_4_a_true", "evalRuleCcScCond rule_CC_286_2_4_a { facts := [.benefitInLegitimateLivingArrangement] } = true"),
    ("cond_ccsc_286_2_4_a_false", "evalRuleCcScCond rule_CC_286_2_4_a {} = false"),
    ("cond_ccsc_286_2_4_b_true", "evalRuleCcScCond rule_CC_286_2_4_b { facts := [.benefitFromLegalOrMoralObligation] } = true"),
    ("cond_ccsc_286_2_4_b_false", "evalRuleCcScCond rule_CC_286_2_4_b {} = false"),
    ("cond_ccsc_286_2_4_c_true", "evalRuleCcScCond rule_CC_286_2_4_c { facts := [.benefitForServiceOrGoodOfferedToGeneralPublicOnSameTerms] } = true"),
    ("cond_ccsc_286_2_4_c_false", "evalRuleCcScCond rule_CC_286_2_4_c {} = false"),
    # s. 286.2(4)(d) exception: no counselling, proportionate benefit
    ("cond_ccsc_286_2_4_d_true", "evalRuleCcScCond rule_CC_286_2_4_d { facts := [.benefitForServiceOrGoodNotOfferedToGeneralPublic, .benefitProportionateToValue] } = true"),
    ("cond_ccsc_286_2_4_d_counselled_false", "evalRuleCcScCond rule_CC_286_2_4_d { facts := [.benefitForServiceOrGoodNotOfferedToGeneralPublic, .counselledOrEncouragedProvider, .benefitProportionateToValue] } = false"),
    ("cond_ccsc_286_2_4_d_disproportionate_false", "evalRuleCcScCond rule_CC_286_2_4_d { facts := [.benefitForServiceOrGoodNotOfferedToGeneralPublic] } = false"),
    # s. 286.2(5) no-exception rule: offence plus any disqualifying conduct
    ("cond_ccsc_286_2_5_violence_true", "evalRuleCcScCond rule_CC_286_2_5 { facts := [.commitsOffence286_2_1Or2, .usedOrThreatenedViolenceIntimidationCoercion] } = true"),
    ("cond_ccsc_286_2_5_commercial_true", "evalRuleCcScCond rule_CC_286_2_5 { facts := [.commitsOffence286_2_1Or2, .benefitInCommercialEnterprise] } = true"),
    ("cond_ccsc_286_2_5_no_conduct_false", "evalRuleCcScCond rule_CC_286_2_5 { facts := [.commitsOffence286_2_1Or2] } = false"),
    ("cond_ccsc_286_2_5_no_offence_false", "evalRuleCcScCond rule_CC_286_2_5 { facts := [.usedOrThreatenedViolenceIntimidationCoercion] } = false"),
    # s. 286.2(6) aggravating factor
    ("cond_ccsc_286_2_6_true", "evalRuleCcScCond rule_CC_286_2_6 { facts := [.convictedOf286_2Offence, .benefitInCommercialEnterprise] } = true"),
    ("cond_ccsc_286_2_6_no_commercial_false", "evalRuleCcScCond rule_CC_286_2_6 { facts := [.convictedOf286_2Offence] } = false"),
    # s. 286.3(1) procuring: either limb, neither fails
    ("cond_ccsc_286_3_1_procures_true", "evalRuleCcScCond rule_CC_286_3_1 { facts := [.procuresPersonToOfferSexualServices] } = true"),
    ("cond_ccsc_286_3_1_facilitates_true", "evalRuleCcScCond rule_CC_286_3_1 { facts := [.facilitates286_1_1ByRecruitingHoldingOrControl] } = true"),
    ("cond_ccsc_286_3_1_neither_false", "evalRuleCcScCond rule_CC_286_3_1 {} = false"),
    # s. 286.3(2) procuring under 18: age boundary 17/18
    ("cond_ccsc_286_3_2_age17_true", "evalRuleCcScCond rule_CC_286_3_2 { providerAge := 17, facts := [.procuresPersonToOfferSexualServices] } = true"),
    ("cond_ccsc_286_3_2_age18_false", "evalRuleCcScCond rule_CC_286_3_2 { providerAge := 18, facts := [.procuresPersonToOfferSexualServices] } = false"),
    ("cond_ccsc_286_3_2_age17_facilitates_true", "evalRuleCcScCond rule_CC_286_3_2 { providerAge := 17, facts := [.facilitates286_1_2ByRecruitingHoldingOrControl] } = true"),
    # s. 286.4 advertising
    ("cond_ccsc_286_4_true", "evalRuleCcScCond rule_CC_286_4 { facts := [.knowinglyAdvertisesSexualServicesOffer] } = true"),
    ("cond_ccsc_286_4_false", "evalRuleCcScCond rule_CC_286_4 {} = false"),
    # s. 286.5(1) immunities for one's own sexual services
    ("cond_ccsc_286_5_1_a_true", "evalRuleCcScCond rule_CC_286_5_1_a { facts := [.benefitDerivedFromOwnSexualServices] } = true"),
    ("cond_ccsc_286_5_1_a_false", "evalRuleCcScCond rule_CC_286_5_1_a {} = false"),
    ("cond_ccsc_286_5_1_b_true", "evalRuleCcScCond rule_CC_286_5_1_b { facts := [.advertisementRelatesToOwnSexualServices] } = true"),
    ("cond_ccsc_286_5_1_b_false", "evalRuleCcScCond rule_CC_286_5_1_b {} = false"),
    # s. 286.5(2) party-liability immunity for one's own services
    ("cond_ccsc_286_5_2_true", "evalRuleCcScCond rule_CC_286_5_2 { facts := [.prosecutedAsPartyNotPrincipal, .offenceRelatesToOwnSexualServices] } = true"),
    ("cond_ccsc_286_5_2_principal_false", "evalRuleCcScCond rule_CC_286_5_2 { facts := [.offenceRelatesToOwnSexualServices] } = false"),
]


def render_ccsc_cond(c):
    (k, v), = c.items()
    if k == "hasFact":
        return f"CcScCond.hasFact .{v}"
    if k == "providerAgeBelow":
        return f"CcScCond.{k} {v}"
    if k == "not":
        return f"CcScCond.not ({render_ccsc_cond(v)})"
    a, b = v
    return f"CcScCond.{k} ({render_ccsc_cond(a)}) ({render_ccsc_cond(b)})"


def check_ccsc_cond(c, rid, failures):
    if not isinstance(c, dict) or len(c) != 1:
        failures.append(f"{rid}: malformed ccScCond node {c!r}")
        return
    (k, v), = c.items()
    if k == "hasFact":
        if v not in CCSC_FACTS:
            failures.append(f"{rid}: unknown CcScFact {v!r}")
    elif k == "providerAgeBelow":
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            failures.append(f"{rid}: bad numeric bound for {k}: {v!r}")
    elif k == "not":
        check_ccsc_cond(v, rid, failures)
    elif k in ("and", "or"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_ccsc_cond(v[0], rid, failures)
        check_ccsc_cond(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown ccScCond node {k!r}")


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-sexual-commodification.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-sexual-commodification "
        "(ss. 286.1 to 286.5)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.SexualCommodification")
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
        if r.get("ccScCond") is not None:
            lines.append(f"    defLinks := [{links}],")
            lines.append(
                f"    ccScCond := some ({render_ccsc_cond(r['ccScCond'])}) }}"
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
        "rules.all (fun r => r.conditions.isEmpty || r.ccScCond.isSome) = true := by decide"
    )
    for name, stmt in COND_CASES:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.SexualCommodification")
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
            # Every recorded amount is a whole dollar figure that must appear
            # verbatim, as printed in the statute, in the rule's quote.
            if a[2] != 1 or f"${a[1]:,}" not in r["quote"]:
                failures.append(
                    f"{r['id']}: amount {a[0]!r} ({a[1]}/{a[2]}) is not "
                    f"printed in the quote"
                )
        sc = CCSC_CONDS.get(r["id"])
        r["ccScCond"] = sc
        if sc is not None:
            check_ccsc_cond(sc, r["id"], failures)
        elif r["conditions"]:
            failures.append(
                f"{r['id']}: conditional rule missing ccScCond"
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
    lifted = sum(1 for r in rules if r.get("ccScCond") is not None)
    print(
        f"{CHAPTER} cc-sexual-commodification: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{lifted} lifted conditions ({len(COND_CASES)} cond cases + coverage theorem), "
        f"rendered SexualCommodification.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, defLink, and ccScCond checks pass"
    )


if __name__ == "__main__":
    main()
