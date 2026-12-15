#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
# Drafting family: Google Gemini 4 Neon (via Antigravity; Lift claim #988)
# Reading family: Anthropic Claude Fable 5.2 (via Claude Code CLI; cross-family second reading of lift)
"""Rules block cc-maid-suicide-organs: Criminal Code (C-46), Part VIII,
ss. 240.1 to 243: trafficking in human organs (s. 240.1), counselling or
aiding suicide and its medical assistance in dying exemptions (s. 241),
the medical assistance in dying definitions (s. 241.1), eligibility,
the two safeguard lists, final and advance consent, witnesses,
independence, care and the pharmacist (s. 241.2), the safeguard offence
(s. 241.3), filing information and regulations (s. 241.31), forgery and
destruction of documents (s. 241.4), neglect to obtain assistance in
childbirth (s. 242) and concealing the body of a child (s. 243). Split
from cc-offences-person per Steward's decision on claim issue #180;
approved whole by Steward on claim issue #942 (sizing).

Statement hash: stmt-fc509f1b (the cc-offences-person brief hash, from
claim issue #180; this sub-block has no brief page of its own yet).
Claim issue: #942.

No provision computes an amount from inputs; no rule carries a typed
formula. The 90-clear-day period of s. 241.2(3.1)(i) is recorded in
`amounts`, and the tool checks that the number and its unit are printed
in the rule's quote. Prose conditions in `conditions` are recorded as
marked debt under Design Plan v2.

Marked gaps (definition closure): encoded in-block: medical assistance
in dying, medical practitioner, nurse practitioner and pharmacist
(s. 241.1, and s. 241(7) for s. 241), grievous and irremediable medical
condition and its mental illness exclusion (s. 241.2(2), (2.1)),
independent witness (s. 241.2(5), (5.1)), independence of practitioners
(s. 241.2(6)) and document by reference (s. 241.4(4)). Named gaps:
organ, informed consent, consideration, recklessness, counsel and abet,
capacity, express consent, natural death reasonably foreseeable, mental
illness, palliative care, health services funded by a government, the
provincial laws and standards (s. 241.2(7)) and licensing laws, clear
days (Interpretation Act s. 27(1)), disability (Accessible Canada Act
s. 2), the s. 241.31 regulations and the s. 787(1) summary conviction
penalty. Relied on by reference: party and counsel (ss. 21 and 22,
pilot-cc), when a child becomes a human being and the s. 227
exemptions (cc-homicide-causation), the s. 245(2) exemption, document
(s. 321) and forgery (s. 366).

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/MaidSuicideOrgans.lean and
results/cc-maid-suicide-organs-rules.json.

Run: python3 tools/rules_cc-maid-suicide-organs.py
Then: lake env lean CaLaw/Rules/MaidSuicideOrgans.lean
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
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "MaidSuicideOrgans.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-maid-suicide-organs-rules.json")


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
SUMMARY_GAP = "the general summary conviction penalty (s. 787(1))"

# s. 241.1 definitions (apply in ss. 241.1 to 241.4).
MAID = "CC-241.1-MAID"
MP = "CC-241.1-MP"
NP = "CC-241.1-NP"
PH = "CC-241.1-PHARM"
PRAC = [MAID, MP, NP]
# s. 241(7) gives the same terms the same meanings in s. 241.
S241_PRAC = ["CC-241-7-MAID", "CC-241-7-MP", "CC-241-7-NP"]
GIMC = "CC-241.2-2"
MI = "CC-241.2-2.1"
WITNESS = ["CC-241.2-5", "CC-241.2-5.1"]
INDEP = "CC-241.2-6"
DOC = "CC-241.4-4"

NOT_INFORMED = (
    "knowing that the person from whom it was removed or a person lawfully "
    "authorized to consent on behalf of the person from whom it was removed "
    "did not give informed consent to the removal, or being reckless as to "
    "whether or not such consent was given"
)
ORGAN_GAPS = (
    " Gaps: organ, informed consent and recklessness (no statutory "
    "definition; case law)."
)

D1 = [
    # ---------------- s. 240.1: trafficking in human organs ----------------
    R(
        "CC-240.1-1-a",
        "240.1(1)(a)",
        "240.1",
        "prohibition",
        "everyone",
        "Everyone who obtains an organ to be transplanted into their own body "
        "or another person's body, knowing that neither the person it was "
        "removed from nor a person lawfully authorized to consent for them "
        "gave informed consent to the removal, or reckless as to whether such "
        "consent was given, commits an offence; the punishment is in "
        "s. 240.1(3)." + ORGAN_GAPS + DEBT,
        [
            "the person obtains an organ to be transplanted into their body "
            "or into the body of another person",
            "the person knows that neither the person from whom the organ was "
            "removed nor a person lawfully authorized to consent on their "
            "behalf gave informed consent to the removal, or is reckless as "
            "to whether such consent was given",
        ],
        "Everyone commits an offence who (a) obtains an organ to be "
        "transplanted into their body or into the body of another person, "
        + NOT_INFORMED + ";",
    ),
    R(
        "CC-240.1-1-b",
        "240.1(1)(b)",
        "240.1",
        "prohibition",
        "everyone",
        "Everyone who carries out, participates in or facilitates the removal "
        "of an organ from another person's body, with the same knowledge or "
        "recklessness as to the absence of informed consent to the removal, "
        "commits an offence; the punishment is in s. 240.1(3)."
        + ORGAN_GAPS + DEBT,
        [
            "the person carries out, participates in or facilitates the "
            "removal of an organ from the body of another person",
            "the person knows that neither the person from whom the organ was "
            "removed nor a person lawfully authorized to consent on their "
            "behalf gave informed consent to the removal, or is reckless as "
            "to whether such consent was given",
        ],
        "(b) carries out, participates in or facilitates the removal of an "
        "organ from the body of another person, " + NOT_INFORMED + ";",
    ),
    R(
        "CC-240.1-1-c",
        "240.1(1)(c)",
        "240.1",
        "prohibition",
        "everyone",
        "Everyone who does anything in connection with the removal of an "
        "organ from another person's body on behalf of, at the direction of "
        "or in association with the person who removes it, with the same "
        "knowledge or recklessness as to the absence of informed consent to "
        "the removal, commits an offence; the punishment is in s. 240.1(3)."
        + ORGAN_GAPS + DEBT,
        [
            "the person does anything in connection with the removal of an "
            "organ from the body of another person",
            "the person acts on behalf of, at the direction of or in "
            "association with the person who removes the organ",
            "the person knows that neither the person from whom the organ was "
            "removed nor a person lawfully authorized to consent on their "
            "behalf gave informed consent to the removal, or is reckless as "
            "to whether such consent was given",
        ],
        "(c) does anything in connection with the removal of an organ from "
        "the body of another person on behalf of, at the direction of or in "
        "association with the person who removes the organ, "
        + NOT_INFORMED + ".",
    ),
    R(
        "CC-240.1-2",
        "240.1(2)",
        "240.1",
        "prohibition",
        "everyone",
        "Everyone who obtains, or participates in or facilitates the "
        "obtaining of, an organ from another person's body to have it "
        "transplanted into their own body or another person's body, knowing "
        "that it was obtained for consideration or reckless as to whether it "
        "was, commits an offence; the punishment is in s. 240.1(3). Gaps: "
        "organ, consideration and recklessness (no statutory definition; "
        "case law)." + DEBT,
        [
            "the person obtains, or participates in or facilitates the "
            "obtaining of, an organ from the body of another person",
            "the purpose is to have the organ transplanted into the person's "
            "own body or the body of another person",
            "the person knows that the organ was obtained for consideration, "
            "or is reckless as to whether it was",
        ],
        "Everyone commits an offence who obtains or participates in or "
        "facilitates the obtaining of an organ from the body of another "
        "person for the purposes of having that organ transplanted into "
        "their body or the body of another person, knowing that it was "
        "obtained for consideration or being reckless as to whether or not "
        "it was obtained for consideration.",
    ),
    R(
        "CC-240.1-3",
        "240.1(3)",
        "240.1",
        "penalty",
        "a court sentencing a person who commits an offence under s. 240.1(1) "
        "or (2)",
        "Everyone who commits an offence under s. 240.1(1) or (2) is guilty "
        "of an indictable offence and liable to imprisonment for a term of "
        "not more than 14 years." + DEBT,
        ["the person has committed an offence under s. 240.1(1) or (2)"],
        "Everyone who commits an offence under subsection (1) or (2) is "
        "guilty of an indictable offence and liable to imprisonment for a "
        "term of not more than 14 years.",
    ),
    # ---------------- s. 241: counselling or aiding suicide ----------------
    R(
        "CC-241-1-a",
        "241(1)(a)",
        "241",
        "prohibition",
        "everyone",
        "Everyone who counsels a person to die by suicide, or abets a person "
        "in dying by suicide, whether suicide ensues or not, is guilty of an "
        "indictable offence and liable to imprisonment for a term of not "
        "more than 14 years. None of the exemptions in s. 241(2) to (5) "
        "reaches this paragraph; s. 241(5.1) confirms, for greater "
        "certainty, that a health care professional who gives information "
        "on the lawful provision of medical assistance in dying commits no "
        "offence (CC-241-5.1). Relied on by reference: counsel (s. 22(3), "
        "outside this block, defines counsel for the whole Act). Gaps: abet "
        "and suicide (no statutory definition; case law) and the mental "
        "element (not stated in the text; case law)." + DEBT,
        [
            "the person counsels a person to die by suicide or abets a "
            "person in dying by suicide",
            "whether suicide ensues or not",
        ],
        "Everyone is guilty of an indictable offence and liable to "
        "imprisonment for a term of not more than 14 years who, whether "
        "suicide ensues or not, (a) counsels a person to die by suicide or "
        "abets a person in dying by suicide;",
    ),
    R(
        "CC-241-1-b",
        "241(1)(b)",
        "241",
        "prohibition",
        "everyone",
        "Everyone who aids a person to die by suicide, whether suicide "
        "ensues or not, is guilty of an indictable offence and liable to "
        "imprisonment for a term of not more than 14 years. The exemptions "
        "in s. 241(2) to (5) take medical assistance in dying given in "
        "accordance with s. 241.2 out of this paragraph. Gaps: aid and "
        "suicide (no statutory definition; case law) and the mental element "
        "(not stated in the text; case law)." + DEBT,
        [
            "the person aids a person to die by suicide",
            "whether suicide ensues or not",
        ],
        "(b) aids a person to die by suicide.",
    ),
    R(
        "CC-241-2",
        "241(2)",
        "241",
        "exemption",
        "a medical practitioner or nurse practitioner",
        "No medical practitioner or nurse practitioner commits an offence "
        "under s. 241(1)(b) if they provide a person with medical assistance "
        "in dying in accordance with s. 241.2 (eligibility and safeguards, "
        "encoded in this block as CC-241.2-*)." + DEBT,
        [
            "the practitioner provides a person with medical assistance in "
            "dying",
            "the medical assistance in dying is provided in accordance with "
            "s. 241.2",
        ],
        "No medical practitioner or nurse practitioner commits an offence "
        "under paragraph (1)(b) if they provide a person with medical "
        "assistance in dying in accordance with section 241.2.",
        overrides=[
            E(
                "exception",
                "241(1)(b)",
                "No medical practitioner or nurse practitioner commits an "
                "offence under paragraph (1)(b)",
                "Takes medical assistance in dying given in accordance with "
                "s. 241.2 out of the aiding offence only; s. 241(1)(a) is "
                "not reached.",
            )
        ],
        defLinks=S241_PRAC,
    ),
    R(
        "CC-241-3",
        "241(3)",
        "241",
        "exemption",
        "a person aiding a medical practitioner or nurse practitioner",
        "No person is a party to an offence under s. 241(1)(b) if they do "
        "anything for the purpose of aiding a medical practitioner or nurse "
        "practitioner to provide a person with medical assistance in dying "
        "in accordance with s. 241.2. Uses 'party to' (s. 21, relied on by "
        "reference from pilot-cc)." + DEBT,
        [
            "the person does anything for the purpose of aiding a medical "
            "practitioner or nurse practitioner to provide a person with "
            "medical assistance in dying",
            "the medical assistance in dying is provided in accordance with "
            "s. 241.2",
        ],
        "No person is a party to an offence under paragraph (1)(b) if they "
        "do anything for the purpose of aiding a medical practitioner or "
        "nurse practitioner to provide a person with medical assistance in "
        "dying in accordance with section 241.2.",
        overrides=[
            E(
                "exception",
                "241(1)(b)",
                "No person is a party to an offence under paragraph (1)(b)",
                "Takes those who aid the practitioner out of party liability "
                "for the aiding offence.",
            )
        ],
        defLinks=S241_PRAC,
    ),
    R(
        "CC-241-4",
        "241(4)",
        "241",
        "exemption",
        "a pharmacist who dispenses a substance to a person other than a "
        "medical practitioner or nurse practitioner",
        "No pharmacist who dispenses a substance to a person other than a "
        "medical practitioner or nurse practitioner commits an offence under "
        "s. 241(1)(b) if they dispense it further to a prescription written "
        "by such a practitioner in providing medical assistance in dying in "
        "accordance with s. 241.2." + DEBT,
        [
            "the pharmacist dispenses a substance to a person other than a "
            "medical practitioner or nurse practitioner",
            "the substance is dispensed further to a prescription written by "
            "a medical practitioner or nurse practitioner in providing "
            "medical assistance in dying in accordance with s. 241.2",
        ],
        "No pharmacist who dispenses a substance to a person other than a "
        "medical practitioner or nurse practitioner commits an offence under "
        "paragraph (1)(b) if the pharmacist dispenses the substance further "
        "to a prescription that is written by such a practitioner in "
        "providing medical assistance in dying in accordance with section "
        "241.2.",
        overrides=[
            E(
                "exception",
                "241(1)(b)",
                "No pharmacist who dispenses a substance to a person other "
                "than a medical practitioner or nurse practitioner commits "
                "an offence under paragraph (1)(b)",
                "Takes the dispensing pharmacist out of the aiding offence.",
            )
        ],
        defLinks=S241_PRAC + ["CC-241-7-PHARM"],
    ),
    R(
        "CC-241-5",
        "241(5)",
        "241",
        "exemption",
        "a person aiding another person to self-administer a prescribed "
        "substance",
        "No person commits an offence under s. 241(1)(b) if they do "
        "anything, at another person's explicit request, for the purpose of "
        "aiding that person to self-administer a substance prescribed for "
        "them as part of the provision of medical assistance in dying in "
        "accordance with s. 241.2. Gap: explicit request (no statutory "
        "definition)." + DEBT,
        [
            "the person acts at another person's explicit request",
            "the purpose is to aid that other person to self-administer a "
            "substance prescribed for them as part of the provision of "
            "medical assistance in dying",
            "the medical assistance in dying is provided in accordance with "
            "s. 241.2",
        ],
        "No person commits an offence under paragraph (1)(b) if they do "
        "anything, at another person’s explicit request, for the purpose of "
        "aiding that other person to self-administer a substance that has "
        "been prescribed for that other person as part of the provision of "
        "medical assist\u00adance in dying in accordance with section 241.2.",
        overrides=[
            E(
                "exception",
                "241(1)(b)",
                "No person commits an offence under paragraph (1)(b) if they "
                "do anything, at another person’s explicit request",
                "Takes those who help the patient self-administer out of "
                "the aiding offence.",
            )
        ],
        defLinks=["CC-241-7-MAID"],
    ),
    R(
        "CC-241-5.1",
        "241(5.1)",
        "241",
        "exemption",
        "a social worker, psychologist, psychiatrist, therapist, medical "
        "practitioner, nurse practitioner or other health care professional",
        "For greater certainty, no social worker, psychologist, "
        "psychiatrist, therapist, medical practitioner, nurse practitioner "
        "or other health care professional commits an offence by providing "
        "information to a person on the lawful provision of medical "
        "assistance in dying. The subsection names no paragraph; the edges "
        "point to both offences in s. 241(1). Gap: health care professional "
        "(no statutory definition)." + DEBT,
        [
            "the professional provides information to a person on the "
            "lawful provision of medical assistance in dying",
        ],
        "For greater certainty, no social worker, psychologist, "
        "psychiatrist, therapist, medical practitioner, nurse practitioner "
        "or other health care professional commits an offence if they "
        "provide information to a person on the lawful provision of medical "
        "assistance in dying.",
        overrides=[
            E(
                "forGreaterCertainty",
                "241(1)(a)",
                "For greater certainty, no social worker, psychologist, "
                "psychiatrist, therapist, medical practitioner, nurse "
                "practitioner or other health care professional commits an "
                "offence",
                "The clarification names no offence; providing information "
                "on the lawful provision of medical assistance in dying is "
                "confirmed to fall outside both the counselling and "
                "abetting offence and the aiding offence.",
            ),
            E(
                "forGreaterCertainty",
                "241(1)(b)",
                "For greater certainty, no social worker, psychologist, "
                "psychiatrist, therapist, medical practitioner, nurse "
                "practitioner or other health care professional commits an "
                "offence",
            ),
        ],
        defLinks=S241_PRAC,
    ),
    R(
        "CC-241-6",
        "241(6)",
        "241",
        "definition",
        "the Act",
        "For greater certainty, each exemption in s. 241(2) to (5) applies "
        "even if the person invoking it has a reasonable but mistaken belief "
        "about any fact that is an element of the exemption (carried as a "
        "definition by convention, as in CC-227-3). Gap: the case-law "
        "standard for a reasonable but mistaken belief." + DEBT,
        [
            "the person invokes an exemption in any of s. 241(2) to (5)",
            "the person has a reasonable but mistaken belief about a fact "
            "that is an element of the exemption",
        ],
        "For greater certainty, the exemption set out in any of subsections "
        "(2) to (5) applies even if the person invoking the exemption has a "
        "reasonable but mistaken belief about any fact that is an element of "
        "the exemption.",
        overrides=[
            E(
                "forGreaterCertainty",
                t,
                "For greater certainty, the exemption set out in any of "
                "subsections (2) to (5) applies",
                "Confirms that each exemption in s. 241(2) to (5) applies "
                "under a reasonable but mistaken belief of fact."
                if i == 0
                else "",
            )
            for i, t in enumerate(("241(2)", "241(3)", "241(4)", "241(5)"))
        ],
    ),
    R(
        "CC-241-7-MAID",
        "241(7)",
        "241",
        "definition",
        "the Act",
        "In s. 241, 'medical assistance in dying' has the same meaning as in "
        "s. 241.1.",
        [],
        "In this section, medical assistance in dying , medical practitioner "
        ", nurse practitioner and pharmacist have the same meanings as in "
        "section 241.1.",
        defLinks=[MAID],
    ),
    R(
        "CC-241-7-MP",
        "241(7)",
        "241",
        "definition",
        "the Act",
        "In s. 241, 'medical practitioner' has the same meaning as in "
        "s. 241.1.",
        [],
        "In this section, medical assistance in dying , medical practitioner "
        ", nurse practitioner and pharmacist have the same meanings as in "
        "section 241.1.",
        defLinks=[MP],
    ),
    R(
        "CC-241-7-NP",
        "241(7)",
        "241",
        "definition",
        "the Act",
        "In s. 241, 'nurse practitioner' has the same meaning as in "
        "s. 241.1.",
        [],
        "In this section, medical assistance in dying , medical practitioner "
        ", nurse practitioner and pharmacist have the same meanings as in "
        "section 241.1.",
        defLinks=[NP],
    ),
    R(
        "CC-241-7-PHARM",
        "241(7)",
        "241",
        "definition",
        "the Act",
        "In s. 241, 'pharmacist' has the same meaning as in s. 241.1.",
        [],
        "In this section, medical assistance in dying , medical practitioner "
        ", nurse practitioner and pharmacist have the same meanings as in "
        "section 241.1.",
        defLinks=[PH],
    ),
    # ---------------- s. 241.1: definitions ----------------
    R(
        MAID,
        "241.1",
        "241.1",
        "definition",
        "the Act",
        "In ss. 241.1 to 241.4, 'medical assistance in dying' means (a) a "
        "medical practitioner or nurse practitioner administering to a "
        "person, at their request, a substance that causes their death, or "
        "(b) a medical practitioner or nurse practitioner prescribing or "
        "providing a substance to a person, at their request, so that they "
        "may self-administer it and so cause their own death." + DEBT,
        [
            "(a) a medical practitioner or nurse practitioner administers a "
            "substance to a person, at their request, that causes their "
            "death; or (b) a medical practitioner or nurse practitioner "
            "prescribes or provides a substance to a person, at their "
            "request, so that they may self-administer it and in doing so "
            "cause their own death",
        ],
        "medical assistance in dying means (a) the administering by a "
        "medical practitioner or nurse practitioner of a substance to a "
        "person, at their request, that causes their death; or (b) the "
        "prescribing or providing by a medical practitioner or nurse "
        "practitioner of a substance to a person, at their request, so that "
        "they may self-administer the substance and in doing so cause their "
        "own death.",
        defLinks=[MP, NP],
    ),
    R(
        MP,
        "241.1",
        "241.1",
        "definition",
        "the Act",
        "In ss. 241.1 to 241.4, 'medical practitioner' means a person "
        "entitled to practise medicine under the laws of a province. Gap: "
        "the provincial licensing laws.",
        [],
        "medical practitioner means a person who is entitled to practise "
        "medicine under the laws of a province.",
    ),
    R(
        NP,
        "241.1",
        "241.1",
        "definition",
        "the Act",
        "In ss. 241.1 to 241.4, 'nurse practitioner' means a registered "
        "nurse who, under the laws of a province, is entitled to practise as "
        "a nurse practitioner, or under an equivalent designation, and to "
        "autonomously make diagnoses, order and interpret diagnostic tests, "
        "prescribe substances and treat patients. Gap: the provincial "
        "licensing laws." + DEBT,
        [
            "the person is a registered nurse",
            "under the laws of a province, the person is entitled to practise "
            "as a nurse practitioner, or under an equivalent designation",
            "the person is entitled to autonomously make diagnoses, order "
            "and interpret diagnostic tests, prescribe substances and treat "
            "patients",
        ],
        "nurse practitioner means a registered nurse who, under the laws of "
        "a province, is entitled to practise as a nurse practitioner — or "
        "under an equivalent designation — and to autonomously make "
        "diagnoses, order and interpret diagnostic tests, prescribe "
        "substances and treat patients.",
    ),
    R(
        PH,
        "241.1",
        "241.1",
        "definition",
        "the Act",
        "In ss. 241.1 to 241.4, 'pharmacist' means a person entitled to "
        "practise pharmacy under the laws of a province. Gap: the provincial "
        "licensing laws.",
        [],
        "pharmacist means a person who is entitled to practise pharmacy "
        "under the laws of a province.",
    ),
]


FORESEEABLE = (
    "the person's natural death is reasonably foreseeable, taking into "
    "account all of their medical circumstances, without a prognosis "
    "necessarily having been made as to the specific length of time that "
    "they have remaining"
)
NOT_FORESEEABLE = (
    "the person's natural death is not reasonably foreseeable, taking into "
    "account all of their medical circumstances"
)
BEFORE = "the duty is met before the practitioner provides medical assistance in dying"
ACT3 = (
    "a medical practitioner or nurse practitioner who provides medical "
    "assistance in dying to a person whose natural death is reasonably "
    "foreseeable"
)
ACT31 = (
    "a medical practitioner or nurse practitioner who provides medical "
    "assistance in dying to a person whose natural death is not reasonably "
    "foreseeable"
)
FORE_GAP = (
    " Gap: natural death reasonably foreseeable (no statutory definition; "
    "case law)."
)


def S3(letter, stmt, conds, quote, links=(), overrides=(), amounts=()):
    return R(
        f"CC-241.2-3-{letter}",
        f"241.2(3)({letter})",
        "241.2",
        "duty",
        ACT3,
        "Before providing medical assistance in dying to a person whose "
        "natural death is reasonably foreseeable, the medical practitioner "
        "or nurse practitioner must " + stmt + FORE_GAP + DEBT,
        [FORESEEABLE, BEFORE] + list(conds),
        quote,
        overrides=overrides,
        amounts=amounts,
        defLinks=PRAC + list(links),
    )


def S31(letter, stmt, conds, quote, links=(), overrides=(), amounts=()):
    return R(
        f"CC-241.2-3.1-{letter}",
        f"241.2(3.1)({letter})",
        "241.2",
        "duty",
        ACT31,
        "Before providing medical assistance in dying to a person whose "
        "natural death is not reasonably foreseeable, the medical "
        "practitioner or nurse practitioner must " + stmt + FORE_GAP + DEBT,
        [NOT_FORESEEABLE, BEFORE] + list(conds),
        quote,
        overrides=overrides,
        amounts=amounts,
        defLinks=PRAC + list(links),
    )


OPINION = (
    "be of the opinion that the person meets all of the criteria set out "
    "in subsection (1);"
)
WRITING = (
    "ensure that the person’s request for medical assistance in dying was "
    "(i) made in writing and signed and dated by the person or by another "
    "person under subsection (4), and (ii) signed and dated after the "
    "person was informed by a medical practitioner or nurse practitioner "
    "that the person has a grievous and irremediable medical condition;"
)
WRITING_3 = WRITING.replace("medical assistance", "medical assist\u00adance", 1)
WITNESSED = (
    "be satisfied that the request was signed and dated by the person — or "
    "by another person under subsection (4) — before an independent witness "
    "who then also signed and dated the request;"
)
SECOND = (
    "ensure that another medical practitioner or nurse practitioner has "
    "provided a written opinion confirming that the person meets all of the "
    "criteria set out in subsection (1);"
)
COMMUNICATE = (
    "if the person has difficulty communicating, take all necessary "
    "measures to provide a reliable means by which the person may "
    "understand the information that is provided to them and communicate "
    "their decision; and"
)
FINAL = (
    "immediately before providing the medical assistance in dying, give the "
    "person an opportunity to withdraw their request and ensure that the "
    "person gives express consent to receive medical assistance in dying."
)
FINAL_3 = FINAL.replace("medical assistance", "medical assist\u00adance", 1)
BENEFICIARY = (
    "know or believe that they are a beneficiary under the will of the "
    "person making the request, or a recipient, in any other way, of a "
    "financial or other material benefit resulting from that person’s death"
)

D2 = [
    # ---------------- s. 241.2(1), (2), (2.1): eligibility ----------------
    R(
        "CC-241.2-1",
        "241.2(1)",
        "241.2",
        "applicationGate",
        "the Act",
        "A person may receive medical assistance in dying only if they meet "
        "all five criteria: (a) they are eligible, or but for a minimum "
        "period of residence or waiting period would be eligible, for health "
        "services funded by a government in Canada; (b) they are at least 18 "
        "and capable of making decisions about their health; (c) they have a "
        "grievous and irremediable medical condition; (d) they have made a "
        "voluntary request, in particular one not made as a result of "
        "external pressure; and (e) they give informed consent after being "
        "informed of the means available to relieve their suffering, "
        "including palliative care. The criteria fix when medical assistance "
        "in dying may be provided at all, and so when the exemptions in "
        "s. 241(2) to (5) and s. 227(1) and (2) can apply. Gaps: health "
        "services funded by a government, capacity, voluntary request, "
        "informed consent and palliative care (no statutory definition; "
        "case law and provincial law)." + DEBT,
        [
            "(a) the person is eligible, or but for any applicable minimum "
            "period of residence or waiting period would be eligible, for "
            "health services funded by a government in Canada",
            "(b) the person is at least 18 years of age and capable of making "
            "decisions with respect to their health",
            "(c) the person has a grievous and irremediable medical condition",
            "(d) the person has made a voluntary request for medical "
            "assistance in dying that, in particular, was not made as a "
            "result of external pressure",
            "(e) the person gives informed consent to receive medical "
            "assistance in dying after having been informed of the means "
            "that are available to relieve their suffering, including "
            "palliative care",
        ],
        "A person may receive medical assistance in dying only if they meet "
        "all of the following criteria:",
        defLinks=[MAID, GIMC],
    ),
    R(
        GIMC,
        "241.2(2)",
        "241.2",
        "definition",
        "the Act",
        "A person has a grievous and irremediable medical condition only if "
        "(a) they have a serious and incurable illness, disease or "
        "disability, (b) they are in an advanced state of irreversible "
        "decline in capability, and (c) that illness, disease or disability "
        "or that state of decline causes them enduring physical or "
        "psychological suffering that is intolerable to them and cannot be "
        "relieved under conditions they consider acceptable. Paragraph (d) "
        "is repealed. Gaps: serious and incurable illness, disease or "
        "disability, and advanced state of irreversible decline (no "
        "statutory definition; case law)." + DEBT,
        [
            "(a) the person has a serious and incurable illness, disease or "
            "disability",
            "(b) the person is in an advanced state of irreversible decline "
            "in capability",
            "(c) that illness, disease or disability or that state of "
            "decline causes them enduring physical or psychological "
            "suffering that is intolerable to them and that cannot be "
            "relieved under conditions that they consider acceptable",
        ],
        "A person has a grievous and irremediable medical condition only if "
        "they meet all of the following criteria: (a) they have a serious "
        "and incurable illness, disease or disability; (b) they are in an "
        "advanced state of irreversible decline in capability; and (c) that "
        "illness, disease or disability or that state of decline causes them "
        "enduring physical or psychological suffering that is intolerable to "
        "them and that cannot be relieved under conditions that they "
        "consider acceptable.",
        defLinks=[MI],
    ),
    R(
        MI,
        "241.2(2.1)",
        "241.2",
        "definition",
        "the Act",
        "For the purposes of s. 241.2(2)(a), a mental illness is not "
        "considered to be an illness, disease or disability. Gap: mental "
        "illness (no statutory definition).",
        [],
        "For the purposes of paragraph (2)(a), a mental illness is not "
        "considered to be an illness, disease or disability.",
        overrides=[
            E(
                "deeming",
                "241.2(2)(a)",
                "a mental illness is not considered to be an illness, "
                "disease or disability",
                "A negative deeming: a mental illness is treated as not being "
                "an illness, disease or disability for paragraph (2)(a), so "
                "it alone cannot found a grievous and irremediable medical "
                "condition.",
            )
        ],
    ),
    # ---------------- s. 241.2(3): natural death foreseeable ----------------
    S3(
        "a",
        "be of the opinion that the person meets all of the criteria in "
        "s. 241.2(1).",
        [],
        OPINION,
    ),
    S3(
        "b",
        "ensure that the person's request was (i) made in writing and signed "
        "and dated by the person, or by another person under s. 241.2(4), "
        "and (ii) signed and dated after a medical practitioner or nurse "
        "practitioner informed the person that they have a grievous and "
        "irremediable medical condition.",
        [
            "the practitioner ensures that (i) the request was made in "
            "writing and signed and dated by the person or by another person "
            "under s. 241.2(4)",
            "the practitioner ensures that (ii) the request was signed and "
            "dated after the person was "
            "informed by a medical practitioner or nurse practitioner that "
            "they have a grievous and irremediable medical condition",
        ],
        WRITING_3,
        links=[GIMC],
    ),
    S3(
        "c",
        "be satisfied that the request was signed and dated by the person, "
        "or by another person under s. 241.2(4), before an independent "
        "witness who then also signed and dated it.",
        [],
        WITNESSED,
        links=WITNESS,
    ),
    S3(
        "d",
        "ensure that the person has been informed that they may withdraw "
        "their request at any time and in any manner.",
        [],
        "ensure that the person has been informed that they may, at any time "
        "and in any manner, withdraw their request;",
    ),
    S3(
        "e",
        "ensure that another medical practitioner or nurse practitioner has "
        "given a written opinion confirming that the person meets all of the "
        "criteria in s. 241.2(1).",
        [],
        SECOND,
    ),
    S3(
        "f",
        "be satisfied that they and the other practitioner referred to in "
        "s. 241.2(3)(e) are independent (s. 241.2(6)).",
        [],
        "be satisfied that they and the other medical practitioner or nurse "
        "practitioner referred to in paragraph (e) are independent;",
        links=[INDEP],
    ),
    S3(
        "g",
        "if the person has difficulty communicating, take all necessary "
        "measures to provide a reliable means by which the person may "
        "understand the information given to them and communicate their "
        "decision.",
        ["the person has difficulty communicating"],
        COMMUNICATE,
    ),
    S3(
        "h",
        "immediately before providing it, give the person an opportunity to "
        "withdraw their request and ensure that the person gives express "
        "consent to receive medical assistance in dying. The chapeau of "
        "s. 241.2(3) is subject to s. 241.2(3.2), which waives this "
        "paragraph alone; the edge is carried here. Paragraph (i) is "
        "repealed. Gap: express consent (no statutory definition).",
        [],
        FINAL_3,
        overrides=[
            E(
                "subjectTo",
                "241.2(3.2)",
                "Subject to subsection (3.2)",
                "The chapeau of s. 241.2(3) is subject to s. 241.2(3.2), "
                "the final consent waiver, which lifts only the requirement "
                "in paragraph (h); the edge is carried on that paragraph.",
            )
        ],
    ),
    # ---------------- s. 241.2(3.1): natural death not foreseeable ----------------
    S31(
        "a",
        "be of the opinion that the person meets all of the criteria in "
        "s. 241.2(1).",
        [],
        OPINION,
    ),
    S31(
        "b",
        "ensure that the person's request was (i) made in writing and signed "
        "and dated by the person, or by another person under s. 241.2(4), "
        "and (ii) signed and dated after a medical practitioner or nurse "
        "practitioner informed the person that they have a grievous and "
        "irremediable medical condition.",
        [
            "the practitioner ensures that (i) the request was made in "
            "writing and signed and dated by the person or by another person "
            "under s. 241.2(4)",
            "the practitioner ensures that (ii) the request was signed and "
            "dated after the person was "
            "informed by a medical practitioner or nurse practitioner that "
            "they have a grievous and irremediable medical condition",
        ],
        WRITING,
        links=[GIMC],
    ),
    S31(
        "c",
        "be satisfied that the request was signed and dated by the person, "
        "or by another person under s. 241.2(4), before an independent "
        "witness who then also signed and dated it.",
        [],
        WITNESSED,
        links=WITNESS,
    ),
    S31(
        "d",
        "ensure that the person has been informed that they may withdraw "
        "their request at any time and in any manner.",
        [],
        "ensure that the person has been informed that the person may, at "
        "any time and in any manner, withdraw their request;",
    ),
    S31(
        "e",
        "ensure that another medical practitioner or nurse practitioner has "
        "given a written opinion confirming that the person meets all of the "
        "criteria in s. 241.2(1).",
        [],
        SECOND,
    ),
    S31(
        "e.1",
        "if neither they nor the other practitioner referred to in "
        "s. 241.2(3.1)(e) has expertise in the condition causing the "
        "person's suffering, ensure that one of them consults a medical "
        "practitioner or nurse practitioner who has that expertise and "
        "shares the results of that consultation with the other "
        "practitioner. Gap: expertise in the condition (no statutory "
        "definition).",
        [
            "neither practitioner has expertise in the condition that is "
            "causing the person's suffering",
        ],
        "if neither they nor the other medical practitioner or nurse "
        "practitioner referred to in paragraph (e) has expertise in the "
        "condition that is causing the person’s suffering, ensure that they "
        "or the medical practitioner or nurse practitioner referred to in "
        "paragraph (e) consult with a medical practitioner or nurse "
        "practitioner who has that expertise and share the results of that "
        "consultation with the other practitioner;",
    ),
    S31(
        "f",
        "be satisfied that they and the practitioner referred to in "
        "s. 241.2(3.1)(e) are independent (s. 241.2(6)).",
        [],
        "be satisfied that they and the medical practitioner or nurse "
        "practitioner referred to in paragraph (e) are independent;",
        links=[INDEP],
    ),
    S31(
        "g",
        "ensure that the person has been informed of the means available to "
        "relieve their suffering, including, where appropriate, counselling "
        "services, mental health and disability support services, community "
        "services and palliative care, and has been offered consultations "
        "with relevant professionals who provide those services or that "
        "care. Gap: palliative care and the listed services (no statutory "
        "definition).",
        [],
        "ensure that the person has been informed of the means available to "
        "relieve their suffering, including, where appropriate, counselling "
        "services, mental health and disability support services, community "
        "services and palliative care and has been offered consultations "
        "with relevant professionals who provide those services or that "
        "care;",
    ),
    S31(
        "h",
        "ensure that they and the practitioner referred to in "
        "s. 241.2(3.1)(e) have discussed with the person the reasonable and "
        "available means to relieve the person's suffering, and that both "
        "agree with the person that the person has given serious "
        "consideration to those means.",
        [],
        "ensure that they and the medical practitioner or nurse practitioner "
        "referred to in paragraph (e) have discussed with the person the "
        "reasonable and available means to relieve the person’s suffering "
        "and they and the medical practitioner or nurse practitioner "
        "referred to in paragraph (e) agree with the person that the person "
        "has given serious consideration to those means;",
    ),
    S31(
        "i",
        "ensure that at least 90 clear days pass between the day the first "
        "assessment under s. 241.2(3.1) of whether the person meets the "
        "criteria in s. 241.2(1) begins and the day medical assistance in "
        "dying is provided; or, if the assessments have been completed and "
        "both practitioners are of the opinion that the person's loss of "
        "capacity to consent is imminent, any shorter period that the first "
        "practitioner considers appropriate in the circumstances. The "
        "90-day period is recorded in amounts. Gap: clear days are counted "
        "under the Interpretation Act (s. 27(1)), outside this block.",
        [
            "at least 90 clear days separate the day the first assessment "
            "begins and the day medical assistance in dying is provided, "
            "or, if the assessments have been completed and both "
            "practitioners are of the opinion that the loss of the person's "
            "capacity to consent is imminent, any shorter period that the "
            "first practitioner considers appropriate in the circumstances",
        ],
        "ensure that there are at least 90 clear days between the day on "
        "which the first assessment under this subsection of whether the "
        "person meets the criteria set out in subsection (1) begins and the "
        "day on which medical assistance in dying is provided to them or — "
        "if the assessments have been completed and they and the medical "
        "practitioner or nurse practitioner referred to in paragraph (e) are "
        "both of the opinion that the loss of the person’s capacity to "
        "provide consent to receive medical assistance in dying is imminent "
        "— any shorter period that the first medical practitioner or nurse "
        "practitioner considers appropriate in the circumstances;",
        amounts=[
            (
                "minimum period between the start of the first assessment "
                "and the provision of medical assistance in dying, clear "
                "days",
                90,
                1,
            )
        ],
    ),
    S31(
        "j",
        "if the person has difficulty communicating, take all necessary "
        "measures to provide a reliable means by which the person may "
        "understand the information given to them and communicate their "
        "decision.",
        ["the person has difficulty communicating"],
        COMMUNICATE,
    ),
    S31(
        "k",
        "immediately before providing it, give the person an opportunity to "
        "withdraw their request and ensure that the person gives express "
        "consent to receive medical assistance in dying. The final consent "
        "waiver in s. 241.2(3.2) does not reach this paragraph. Gap: express "
        "consent (no statutory definition).",
        [],
        FINAL,
    ),
    # ---------------- s. 241.2(3.2) to (3.5): waiver and advance consent ----------------
    R(
        "CC-241.2-3.2",
        "241.2(3.2)",
        "241.2",
        "permission",
        "a medical practitioner or nurse practitioner providing medical "
        "assistance in dying to a person whose natural death is reasonably "
        "foreseeable",
        "For the purposes of s. 241.2(3), the medical practitioner or nurse "
        "practitioner may administer a substance to cause the person's "
        "death without meeting the express-consent requirement in "
        "s. 241.2(3)(h) if (a) before the person lost capacity to consent, "
        "they met all the criteria in s. 241.2(1) and all other safeguards "
        "in s. 241.2(3) were met, they entered into a written arrangement "
        "with the practitioner to administer a substance on a specified "
        "day, they were informed of the risk of losing capacity before that "
        "day, and in the arrangement they consented to administration on or "
        "before that day if they lost capacity before it; (b) the person "
        "has lost capacity to consent; (c) the person does not demonstrate "
        "refusal or resistance by words, sounds or gestures; and (d) the "
        "substance is administered in accordance with the arrangement. "
        "Gaps: capacity to consent (no statutory definition; case law)."
        + DEBT,
        [
            "(a)(i) before the person lost the capacity to consent, they met "
            "all of the criteria in s. 241.2(1) and all other safeguards in "
            "s. 241.2(3) were met",
            "(a)(ii) before the person lost the capacity to consent, they "
            "entered into an arrangement in writing with the practitioner "
            "that the practitioner would administer a substance to cause "
            "their death on a specified day",
            "(a)(iii) before the person lost the capacity to consent, they "
            "were informed by the practitioner of the risk of losing the "
            "capacity to consent before the specified day",
            "(a)(iv) before the person lost the capacity to consent, in the "
            "written arrangement they consented to the administration of a "
            "substance to cause their death on or before the specified day "
            "if they lost the capacity to consent before that day",
            "(b) the person has lost the capacity to consent to receiving "
            "medical assistance in dying",
            "(c) the person does not demonstrate, by words, sounds or "
            "gestures, refusal to have the substance administered or "
            "resistance to its administration",
            "(d) the substance is administered in accordance with the terms "
            "of the arrangement",
        ],
        "For the purposes of subsection (3), the medical practitioner or "
        "nurse practitioner may administer a substance to a person to cause "
        "their death without meeting the requirement set out in paragraph "
        "(3)(h) if",
        overrides=[
            E(
                "exception",
                "241.2(3)(h)",
                "without meeting the requirement set out in paragraph (3)(h)",
                "Waives only the final express consent in s. 241.2(3)(h), "
                "and only for a foreseeable natural death; s. 241.2(3.1)(k) "
                "is not waived.",
            )
        ],
        defLinks=PRAC,
    ),
    R(
        "CC-241.2-3.3",
        "241.2(3.3)",
        "241.2",
        "definition",
        "the Act",
        "For greater certainty, involuntary words, sounds or gestures made "
        "in response to contact do not demonstrate refusal or resistance "
        "for the purposes of s. 241.2(3.2)(c) (carried as a definition by "
        "convention). Gap: involuntary (no statutory definition)." + DEBT,
        [
            "the words, sounds or gestures are involuntary and made in "
            "response to contact",
        ],
        "For greater certainty, involuntary words, sounds or gestures made "
        "in response to contact do not constitute a demonstration of refusal "
        "or resistance for the purposes of paragraph (3.2)(c).",
        overrides=[
            E(
                "forGreaterCertainty",
                "241.2(3.2)",
                "For greater certainty, involuntary words, sounds or gestures "
                "made in response to contact do not constitute a "
                "demonstration of refusal or resistance",
                "Clarifies paragraph (3.2)(c): involuntary reactions to "
                "contact are not a demonstration of refusal or resistance.",
            )
        ],
    ),
    R(
        "CC-241.2-3.4",
        "241.2(3.4)",
        "241.2",
        "prohibition",
        "a medical practitioner or nurse practitioner",
        "Once a person demonstrates, by words, sounds or gestures, in "
        "accordance with s. 241.2(3.2), refusal to have the substance "
        "administered or resistance to its administration, medical "
        "assistance in dying can no longer be provided to them on the basis "
        "of the advance consent given under s. 241.2(3.2)(a)(iv)." + DEBT,
        [
            "the person has demonstrated, by words, sounds or gestures, "
            "refusal to have the substance administered or resistance to its "
            "administration",
            "the demonstration is in accordance with s. 241.2(3.2) "
            "(involuntary words, sounds or gestures in response to contact "
            "do not count, s. 241.2(3.3))",
            "medical assistance in dying would be provided on the basis of "
            "the consent given under s. 241.2(3.2)(a)(iv)",
        ],
        "Once a person demonstrates, by words, sounds or gestures, in "
        "accordance with subsection (3.2), refusal to have the substance "
        "administered or resistance to its administration, medical "
        "assistance in dying can no longer be provided to them on the basis "
        "of the consent given by them under subparagraph (3.2)(a)(iv).",
        overrides=[
            E(
                "exception",
                "241.2(3.2)",
                "medical assistance in dying can no longer be provided to "
                "them on the basis of the consent given by them under "
                "subparagraph (3.2)(a)(iv)",
                "Ends the advance consent that the waiver in s. 241.2(3.2) "
                "rests on, once refusal or resistance is demonstrated.",
            )
        ],
        defLinks=[MAID, "CC-241.2-3.3"],
    ),
    R(
        "CC-241.2-3.5",
        "241.2(3.5)",
        "241.2",
        "permission",
        "a medical practitioner or nurse practitioner",
        "Where a person loses the capacity to consent after self-"
        "administering a substance provided under s. 241.2 so as to cause "
        "their own death, a medical practitioner or nurse practitioner may "
        "administer a substance to cause that person's death if (a) before "
        "the loss of capacity, they entered into a written arrangement that "
        "the practitioner would be present when the person self-"
        "administered the first substance and would administer a second "
        "substance if, after self-administering the first, the person lost "
        "capacity and did not die within a specified period; (b) the person "
        "self-administers the first substance, does not die within that "
        "period and loses capacity; and (c) the second substance is "
        "administered in accordance with the arrangement. Gap: capacity to "
        "consent (no statutory definition; case law)." + DEBT,
        [
            "the person loses the capacity to consent to receiving medical "
            "assistance in dying after self-administering a substance "
            "provided to them under s. 241.2 so as to cause their own death",
            "(a) before the loss of capacity, the person and the practitioner "
            "entered into a written arrangement that the practitioner would "
            "(i) be present when the person self-administered the first "
            "substance and (ii) administer a second substance to cause the "
            "person's death if, after self-administering the first, the "
            "person lost the capacity to consent and did not die within a "
            "specified period",
            "(b) the person self-administers the first substance, does not "
            "die within the period specified in the arrangement and loses "
            "the capacity to consent",
            "(c) the second substance is administered in accordance with the "
            "terms of the arrangement",
        ],
        "In the case of a person who loses the capacity to consent to "
        "receiving medical assistance in dying after self-administering a "
        "substance, provided to them under this section, so as to cause "
        "their own death, a medical practitioner or nurse practitioner may "
        "administer a substance to cause the death of that person if",
        defLinks=PRAC,
    ),
    # ---------------- s. 241.2(4) to (6): signing, witnesses, independence ----------------
    R(
        "CC-241.2-4",
        "241.2(4)",
        "241.2",
        "permission",
        "another person signing a request for medical assistance in dying "
        "for a person unable to sign",
        "If the person requesting medical assistance in dying is unable to "
        "sign and date the request, another person may do so in the "
        "person's presence, on their behalf and under their express "
        "direction, if that other person is at least 18, understands the "
        "nature of the request, and does not know or believe that they are "
        "a beneficiary under the requester's will or a recipient in any "
        "other way of a financial or other material benefit resulting from "
        "the requester's death." + DEBT,
        [
            "the person requesting medical assistance in dying is unable to "
            "sign and date the request",
            "the other person is at least 18 years of age",
            "the other person understands the nature of the request for "
            "medical assistance in dying",
            "the other person does not know or believe that they are a "
            "beneficiary under the will of the person making the request, or "
            "a recipient, in any other way, of a financial or other material "
            "benefit resulting from that person's death",
            "the other person signs and dates in the person's presence, on "
            "the person's behalf and under the person's express direction",
        ],
        "If the person requesting medical assistance in dying is unable to "
        "sign and date the request, another person — who is at least 18 "
        "years of age, who understands the nature of the request for "
        "medical assistance in dying and who does not " + BENEFICIARY
        + " — may do so in the person’s presence, on the person’s behalf "
        "and under the person’s express direction.",
        defLinks=[MAID],
    ),
    R(
        "CC-241.2-5",
        "241.2(5)",
        "241.2",
        "definition",
        "the Act",
        "Any person who is at least 18 and understands the nature of the "
        "request for medical assistance in dying may act as an independent "
        "witness, except a person who (a) knows or believes that they are a "
        "beneficiary under the requester's will, or a recipient in any "
        "other way of a financial or other material benefit resulting from "
        "the requester's death; (b) is an owner or operator of a health care "
        "facility at which the requester is being treated or a facility in "
        "which they reside; (c) is directly involved in providing health "
        "care services to the requester; or (d) directly provides personal "
        "care to the requester. Carried as a definition: it fixes who is an "
        "independent witness for s. 241.2(3)(c) and (3.1)(c)." + DEBT,
        [
            "the person is at least 18 years of age",
            "the person understands the nature of the request for medical "
            "assistance in dying",
            "the person does not (a) know or believe that they are a "
            "beneficiary under the will of the person making the request, or "
            "a recipient, in any other way, of a financial or other material "
            "benefit resulting from that person's death",
            "the person is not (b) an owner or operator of any health care "
            "facility at which the person making the request is being "
            "treated or any facility in which that person resides",
            "the person is not (c) directly involved in providing health "
            "care services to the person making the request",
            "the person does not (d) directly provide personal care to the "
            "person making the request",
        ],
        "Any person who is at least 18 years of age and who understands the "
        "nature of the request for medical assist\u00adance in dying may act as an "
        "independent witness, except if they",
        defLinks=[MAID],
    ),
    R(
        "CC-241.2-5.1",
        "241.2(5.1)",
        "241.2",
        "definition",
        "the Act",
        "Despite s. 241.2(5)(c) and (d), a person who provides health care "
        "services or personal care as their primary occupation and is paid "
        "to provide that care to the requester may act as an independent "
        "witness, except (a) the medical practitioner or nurse practitioner "
        "who will provide medical assistance in dying to the person, and "
        "(b) the practitioner who gave the opinion under s. 241.2(3)(e) or "
        "(3.1)(e). Carried as a definition with s. 241.2(5)." + DEBT,
        [
            "the person otherwise meets s. 241.2(5): at least 18 years of "
            "age, understands the nature of the request, and is not excluded "
            "by s. 241.2(5)(a) or (b)",
            "the person provides health care services or personal care as "
            "their primary occupation",
            "the person is paid to provide that care to the person "
            "requesting medical assistance in dying",
            "the person is not (a) the medical practitioner or nurse "
            "practitioner who will provide medical assistance in dying to "
            "the person",
            "the person is not (b) the medical practitioner or nurse "
            "practitioner who provided an opinion under s. 241.2(3)(e) or "
            "(3.1)(e) in respect of the person",
        ],
        "Despite paragraphs (5)(c) and (d), a person who provides health "
        "care services or personal care as their primary occupation and who "
        "is paid to provide that care to the person requesting medical "
        "assistance in dying is permitted to act as an independent witness, "
        "except for",
        overrides=[
            E(
                "notwithstanding",
                "241.2(5)",
                "Despite paragraphs (5)(c) and (d)",
                "Paid professional caregivers may witness despite the "
                "exclusions in paragraphs (5)(c) and (d), unless they are "
                "one of the two practitioners.",
            )
        ],
        defLinks=PRAC + ["CC-241.2-5"],
    ),
    R(
        INDEP,
        "241.2(6)",
        "241.2",
        "definition",
        "the Act",
        "The practitioner providing medical assistance in dying and the "
        "practitioner giving the opinion under s. 241.2(3)(e) or (3.1)(e) "
        "are independent if they (a) are not a mentor to the other "
        "practitioner or responsible for supervising their work; (b) do not "
        "know or believe that they are a beneficiary under the requester's "
        "will, or a recipient in any other way of a financial or other "
        "material benefit resulting from the requester's death, other than "
        "standard compensation for their services relating to the request; "
        "and (c) do not know or believe that they are connected to the "
        "other practitioner or to the requester in any other way that would "
        "affect their objectivity. Gap: standard compensation and "
        "objectivity (no statutory definition)." + DEBT,
        [
            "(a) neither is a mentor to the other practitioner or responsible "
            "for supervising their work",
            "(b) neither knows or believes that they are a beneficiary under "
            "the will of the person making the request, or a recipient, in "
            "any other way, of a financial or other material benefit "
            "resulting from that person's death, other than standard "
            "compensation for their services relating to the request",
            "(c) neither knows or believes that they are connected to the "
            "other practitioner or to the person making the request in any "
            "other way that would affect their objectivity",
        ],
        "The medical practitioner or nurse practitioner providing medical "
        "assistance in dying and the medical practitioner or nurse "
        "practitioner who provides the opinion referred to in paragraph "
        "(3)(e) or (3.1)(e) are independent if they",
        defLinks=PRAC,
    ),
    # ---------------- s. 241.2(7) to (9) ----------------
    R(
        "CC-241.2-7",
        "241.2(7)",
        "241.2",
        "duty",
        "a medical practitioner or nurse practitioner providing medical "
        "assistance in dying",
        "Medical assistance in dying must be provided with reasonable "
        "knowledge, care and skill and in accordance with any applicable "
        "provincial laws, rules or standards. Gap: the provincial laws, "
        "rules and standards, and the standard of reasonable knowledge, "
        "care and skill (case law)." + DEBT,
        ["the practitioner is providing medical assistance in dying"],
        "Medical assistance in dying must be provided with reasonable "
        "knowledge, care and skill and in accordance with any applicable "
        "provincial laws, rules or standards.",
        defLinks=[MAID],
    ),
    R(
        "CC-241.2-8",
        "241.2(8)",
        "241.2",
        "duty",
        "a medical practitioner or nurse practitioner who, in providing "
        "medical assistance in dying, prescribes or obtains a substance for "
        "that purpose",
        "A medical practitioner or nurse practitioner who, in providing "
        "medical assistance in dying, prescribes or obtains a substance for "
        "that purpose must inform the pharmacist, before any pharmacist "
        "dispenses the substance, that it is intended for that purpose."
        + DEBT,
        [
            "the practitioner prescribes or obtains a substance for the "
            "purpose of providing medical assistance in dying",
            "the duty is met before any pharmacist dispenses the substance",
        ],
        "The medical practitioner or nurse practitioner who, in providing "
        "medical assistance in dying, prescribes or obtains a substance for "
        "that purpose must, before any pharmacist dispenses the substance, "
        "inform the pharmacist that the substance is intended for that "
        "purpose.",
        defLinks=PRAC + [PH],
    ),
    R(
        "CC-241.2-9",
        "241.2(9)",
        "241.2",
        "exemption",
        "an individual",
        "For greater certainty, nothing in s. 241.2 compels an individual to "
        "provide or assist in providing medical assistance in dying.",
        [],
        "For greater certainty, nothing in this section compels an "
        "individual to provide or assist in providing medical assistance in "
        "dying.",
        overrides=[
            E(
                "forGreaterCertainty",
                "241.2",
                "For greater certainty, nothing in this section compels an "
                "individual to provide or assist in providing medical "
                "assistance in dying.",
                "Clarifies that the whole of s. 241.2 (a section, not one "
                "provision, so the target is not an encoded rule) imposes no "
                "duty on anyone to provide or assist in providing medical "
                "assistance in dying.",
            )
        ],
        defLinks=[MAID],
    ),
]


HYBRID = (
    "(a) guilty of an indictable offence and liable to imprisonment for a "
    "term of not more than {term}, or (b) guilty of an offence punishable on "
    "summary conviction"
)
UNLESS_EXEMPT = "Unless they are exempted under regulations made under subsection (3)"
REGS_GAP = " Gap: the regulations made under s. 241.31(3) (outside the statute)."

D3 = [
    # ---------------- s. 241.3: failure to comply with safeguards ----------------
    R(
        "CC-241.3-SAFE",
        "241.3",
        "241.3",
        "prohibition",
        "a medical practitioner or nurse practitioner providing medical "
        "assistance in dying",
        "A medical practitioner or nurse practitioner who, in providing "
        "medical assistance in dying, knowingly fails to comply, subject to "
        "s. 241.2(3.2), with all of the requirements in s. 241.2(3)(b) to "
        "(h) or s. 241.2(3.1)(b) to (k), as the case may be, and with "
        "s. 241.2(8), is " + HYBRID.format(term="five years") + ". The "
        "opinion requirements in s. 241.2(3)(a) and (3.1)(a) are outside "
        "the offence. Read here as met by a knowing failure to comply with "
        "any one listed requirement ('fails to comply ... with all of the "
        "requirements'); gap: that reading (case law). External gap: "
        + SUMMARY_GAP + "." + DEBT,
        [
            "the practitioner is providing medical assistance in dying",
            "the practitioner knowingly fails to comply with the "
            "requirements in s. 241.2(3)(b) to (h) or s. 241.2(3.1)(b) to "
            "(k), as the case may be, or with s. 241.2(8)",
        ],
        "A medical practitioner or nurse practitioner who, in providing "
        "medical assistance in dying, knowingly fails to comply, subject to "
        "subsection 241.2(3.2), with all of the requirements set out in "
        "paragraphs 241.2(3)(b) to (h) or paragraphs 241.2(3.1)(b) to (k), "
        "as the case may be, and with subsection 241.2(8) is guilty of (a) "
        "an indictable offence and liable to imprisonment for a term of not "
        "more than five years; or (b) an offence punishable on summary "
        "conviction.",
        overrides=[
            E(
                "subjectTo",
                "241.2(3.2)",
                "subject to subsection 241.2(3.2)",
                "A practitioner acting under the final consent waiver does "
                "not commit the offence by not meeting s. 241.2(3)(h).",
            )
        ],
        defLinks=PRAC,
    ),
    # ---------------- s. 241.31: filing information ----------------
    R(
        "CC-241.31-1",
        "241.31(1)",
        "241.31",
        "duty",
        "a medical practitioner or nurse practitioner who assesses "
        "eligibility or receives a written request for medical assistance "
        "in dying",
        "Unless exempted under the s. 241.31(3) regulations, a medical "
        "practitioner or nurse practitioner who carries out an assessment of "
        "whether a person meets the criteria in s. 241.2(1), or who receives "
        "a written request for medical assistance in dying, must provide the "
        "information those regulations require to the recipient they "
        "designate, in accordance with them." + REGS_GAP + DEBT,
        [
            "the practitioner carries out an assessment of whether a person "
            "meets the criteria in s. 241.2(1), or receives a written request "
            "for medical assistance in dying",
            "the practitioner is not exempted under the s. 241.31(3) "
            "regulations",
        ],
        "a medical practitioner or nurse practitioner who carries out an "
        "assessment of whether a person meets the criteria set out in "
        "subsection 241.2(1) or who receives a written request for medical "
        "assistance in dying must, in accordance with those regulations, "
        "provide the information required by those regulations to the "
        "recipient designated in those regulations.",
        overrides=[
            E(
                "exception",
                "241.31(3)",
                UNLESS_EXEMPT,
                "Each filing duty in s. 241.31(1), (1.1) and (2) yields to "
                "an exemption made by regulation under paragraph (3)(d).",
            )
        ],
        defLinks=PRAC,
    ),
    R(
        "CC-241.31-1.1",
        "241.31(1.1)",
        "241.31",
        "duty",
        "a person responsible for preliminary assessments of eligibility",
        "Unless exempted under the s. 241.31(3) regulations, any person who "
        "has the responsibility to carry out preliminary assessments of "
        "whether a person meets the criteria in s. 241.2(1) must provide "
        "the information those regulations require to the recipient they "
        "designate, in accordance with them. Gap: preliminary assessment "
        "(no statutory definition)." + REGS_GAP + DEBT,
        [
            "the person has the responsibility to carry out preliminary "
            "assessments of whether a person meets the criteria in "
            "s. 241.2(1)",
            "the person is not exempted under the s. 241.31(3) regulations",
        ],
        "any person who has the responsibility to carry out preliminary "
        "assessments of whether a person meets the criteria set out in "
        "subsection 241.2(1) must, in accordance with those regulations, "
        "provide the information required by those regulations to the "
        "recipient designated in those regulations.",
        overrides=[E("exception", "241.31(3)", UNLESS_EXEMPT)],
    ),
    R(
        "CC-241.31-2",
        "241.31(2)",
        "241.31",
        "duty",
        "a pharmacist, or a person permitted to act as a pharmacy "
        "technician, who dispenses a substance for medical assistance in "
        "dying",
        "Unless exempted under the s. 241.31(3) regulations, a pharmacist "
        "who dispenses a substance in connection with the provision of "
        "medical assistance in dying, or a person permitted under provincial "
        "law to act as a pharmacy technician who dispenses a substance to "
        "aid a medical practitioner or nurse practitioner in providing it, "
        "must provide the information those regulations require to the "
        "recipient they designate, in accordance with them. Gap: pharmacy "
        "technician (provincial law)." + REGS_GAP + DEBT,
        [
            "the pharmacist dispenses a substance in connection with the "
            "provision of medical assistance in dying, or the pharmacy "
            "technician dispenses a substance to aid a medical practitioner "
            "or nurse practitioner in providing a person with medical "
            "assistance in dying",
            "the person is not exempted under the s. 241.31(3) regulations",
        ],
        "a pharmacist who dispenses a substance in connection with the "
        "provision of medical assistance in dying, or the person permitted "
        "to act as a pharmacy technician under the laws of a province who "
        "dispenses a substance to aid a medical practitioner or nurse "
        "practitioner in providing a person with medical assistance in "
        "dying, must, in accordance with those regulations, provide the "
        "information required by those regulations to the recipient "
        "designated in those regulations.",
        overrides=[E("exception", "241.31(3)", UNLESS_EXEMPT)],
        defLinks=PRAC + [PH],
    ),
    R(
        "CC-241.31-3",
        "241.31(3)",
        "241.31",
        "duty",
        "the Minister of Health",
        "The Minister of Health must make the regulations the Minister "
        "considers necessary (a) respecting the provision and collection, to "
        "monitor medical assistance in dying, of information on requests "
        "for and provision of it, including the information to be given at "
        "various stages by practitioners, preliminary assessors, "
        "pharmacists and pharmacy technicians (among it the elements "
        "considered in assessments, race or Indigenous identity with the "
        "person's consent, and disability, as defined in s. 2 of the "
        "Accessible Canada Act, with the person's consent, other than "
        "information that must be provided in relation to the assessment of "
        "eligibility and the application of safeguards), its form, manner "
        "and time, the designation of a recipient, and collection from "
        "coroners and medical examiners; (b) respecting the use, analysis "
        "and interpretation of the information, including to find "
        "inequality, systemic inequality or disadvantage based on race, "
        "Indigenous identity, disability or other characteristics (the "
        "French adds « soit sur l’intersection de telles caractéristiques "
        "», which the English does not say; the English is encoded); (b.1) "
        "respecting its protection, publication and disclosure; (c) "
        "respecting its disposal; and (d) exempting a class of persons from "
        "s. 241.31(1) to (2), on any terms specified. Gaps: disability "
        "(Accessible Canada Act s. 2) and the content of the regulations."
        + DEBT,
        [
            "the regulations are those the Minister of Health considers "
            "necessary",
            "(a) the provision and collection of information relating to "
            "requests for, and the provision of, medical assistance in dying, "
            "for the purpose of monitoring it, including the information to "
            "be provided, its form, manner and time, the designated "
            "recipient, and collection from coroners and medical examiners",
            "(b) the use, analysis and interpretation of that information",
            "(b.1) the protection, publication and disclosure of that "
            "information",
            "(c) the disposal of that information",
            "(d) exempting, on any terms that may be specified, a class of "
            "persons from s. 241.31(1) to (2)",
        ],
        "The Minister of Health must make regulations that he or she "
        "considers necessary (a) respecting the provision and collection, "
        "for the purpose of monitoring medical assistance in dying, of "
        "information relating to requests for, and the provision of, "
        "medical assistance in dying, including",
        defLinks=PRAC + [PH],
    ),
    R(
        "CC-241.31-3.1",
        "241.31(3.1)",
        "241.31",
        "duty",
        "the Minister of Health",
        "The Minister of Health, after consulting representatives of the "
        "provincial governments responsible for health, must establish "
        "guidelines on the information to be included on death certificates "
        "where medical assistance in dying has been provided, which may "
        "include how to identify it clearly as the manner of death and the "
        "illness, disease or disability that prompted the request." + DEBT,
        [
            "the Minister has consulted representatives of the provincial "
            "governments responsible for health",
            "the guidelines concern death certificates in cases where "
            "medical assistance in dying has been provided",
        ],
        "The Minister of Health, after consultation with representatives of "
        "the provincial governments responsible for health, must establish "
        "guidelines on the information to be included on death certificates "
        "in cases where medical assistance in dying has been provided, "
        "which may include the way in which to clearly identify medical "
        "assist\u00adance in dying as the manner of death, as well as the illness, "
        "disease or disability that prompted the request for medical "
        "assistance in dying.",
        defLinks=[MAID],
    ),
    R(
        "CC-241.31-4",
        "241.31(4)",
        "241.31",
        "prohibition",
        "a medical practitioner, nurse practitioner, person responsible for "
        "preliminary assessments, pharmacist or pharmacy technician",
        "A medical practitioner or nurse practitioner who knowingly fails to "
        "comply with s. 241.31(1), a person responsible for preliminary "
        "assessments who knowingly fails to comply with s. 241.31(1.1), or a "
        "pharmacist or pharmacy technician who knowingly fails to comply "
        "with s. 241.31(2), is " + HYBRID.format(term="two years")
        + ". External gap: " + SUMMARY_GAP + "." + DEBT,
        [
            "the person knowingly fails to comply with the filing duty in "
            "s. 241.31(1), (1.1) or (2) that applies to them",
        ],
        "A medical practitioner or nurse practitioner who knowingly fails to "
        "comply with subsection (1), a person having the responsibility to "
        "carry out preliminary assessments who knowingly fails to comply "
        "with subsection (1.1) or a pharmacist or pharmacy technician who "
        "knowingly fails to comply with subsection (2), (a) is guilty of an "
        "indictable offence and liable to a term of imprisonment of not "
        "more than two years; or (b) is guilty of an offence punishable on "
        "summary conviction.",
        defLinks=[MP, NP, PH],
    ),
    R(
        "CC-241.31-5",
        "241.31(5)",
        "241.31",
        "prohibition",
        "everyone",
        "Everyone who knowingly contravenes the regulations made under "
        "s. 241.31(3) is " + HYBRID.format(term="two years")
        + ". External gap: " + SUMMARY_GAP + "." + REGS_GAP + DEBT,
        ["the person knowingly contravenes the s. 241.31(3) regulations"],
        "Everyone who knowingly contravenes the regulations made under "
        "subsection (3) (a) is guilty of an indictable offence and liable to "
        "a term of imprisonment of not more than two years; or (b) is "
        "guilty of an offence punishable on summary conviction.",
    ),
    R(
        "CC-241.31-6",
        "241.31(6)",
        "241.31",
        "duty",
        "the Minister of Health",
        "In performing functions or duties under s. 241.31(3), the Minister "
        "of Health must, when appropriate, consult with the minister "
        "responsible for the status of persons with disabilities." + DEBT,
        [
            "the Minister is performing functions or duties under "
            "s. 241.31(3)",
            "consultation is appropriate",
        ],
        "In performing his or her functions or duties under subsection (3), "
        "the Minister of Health must, when appropriate, consult with the "
        "minister responsible for the status of persons with disabilities.",
    ),
    # ---------------- s. 241.4: forgery and destruction of documents ----------------
    R(
        "CC-241.4-1",
        "241.4(1)",
        "241.4",
        "prohibition",
        "everyone",
        "Everyone who commits forgery in relation to a request for medical "
        "assistance in dying commits an offence; the punishment is in "
        "s. 241.4(3). Relied on by reference: forgery (s. 366, outside this "
        "block)." + DEBT,
        [
            "the person commits forgery in relation to a request for medical "
            "assistance in dying",
        ],
        "Everyone commits an offence who commits forgery in relation to a "
        "request for medical assistance in dying.",
        defLinks=[MAID],
    ),
    R(
        "CC-241.4-2",
        "241.4(2)",
        "241.4",
        "prohibition",
        "everyone",
        "Everyone who destroys a document relating to a request for medical "
        "assistance in dying, with intent to interfere with (a) another "
        "person's access to it, (b) the lawful assessment of a request for "
        "it, (c) another person invoking an exemption under s. 227(1) or "
        "(2), 241(2) to (5) or 245(2), or (d) a person's provision of "
        "information under s. 241.31, commits an offence; the punishment is "
        "in s. 241.4(3). The s. 241 exemptions are encoded here; ss. 227(1) "
        "and (2) are relied on from cc-homicide-causation (CC-227-1, "
        "CC-227-2) and s. 245(2) by reference (cc-bodily-harm-threats). "
        "Gap: the intent to interfere (case law)." + DEBT,
        [
            "the person destroys a document that relates to a request for "
            "medical assistance in dying",
            "the person intends to interfere with (a) another person's "
            "access to medical assistance in dying, (b) the lawful "
            "assessment of a request for it, (c) another person invoking an "
            "exemption under s. 227(1) or (2), 241(2) to (5) or 245(2), or "
            "(d) the provision by a person of information under s. 241.31",
        ],
        "Everyone commits an offence who destroys a document that relates to "
        "a request for medical assistance in dying with intent to interfere "
        "with",
        defLinks=[MAID, DOC],
    ),
    R(
        "CC-241.4-3",
        "241.4(3)",
        "241.4",
        "penalty",
        "a court sentencing a person who commits an offence under s. 241.4(1) "
        "or (2)",
        "Everyone who commits an offence under s. 241.4(1) or (2) is "
        + HYBRID.format(term="five years") + ". External gap: "
        + SUMMARY_GAP + "." + DEBT,
        ["the person has committed an offence under s. 241.4(1) or (2)"],
        "Everyone who commits an offence under subsection (1) or (2) is "
        "guilty of (a) an indictable offence and liable to imprisonment for "
        "a term of not more than five years; or (b) an offence punishable on "
        "summary conviction.",
    ),
    R(
        DOC,
        "241.4(4)",
        "241.4",
        "definition",
        "the Act",
        "In s. 241.4(2), 'document' has the same meaning as in s. 321 "
        "(outside this block; relied on by reference).",
        [],
        "In subsection (2), document has the same meaning as in section 321.",
    ),
    # ---------------- s. 242: neglect to obtain assistance in childbirth ----------------
    R(
        "CC-242",
        "242",
        "242",
        "prohibition",
        "a female person who is pregnant and about to be delivered",
        "A female person who, being pregnant and about to be delivered, "
        "fails to make provision for reasonable assistance in respect of "
        "her delivery, with intent that the child shall not live or with "
        "intent to conceal its birth, is, if the child is permanently "
        "injured as a result of the failure or dies immediately before, "
        "during or a short time after birth as a result of it, "
        + HYBRID.format(term="five years") + ". Relied on from "
        "cc-homicide-causation: when a child becomes a human being "
        "(s. 223). Gaps: reasonable assistance and a short time after birth "
        "(case law). External gap: " + SUMMARY_GAP + "." + DEBT,
        [
            "the person is pregnant and about to be delivered",
            "the person fails to make provision for reasonable assistance in "
            "respect of her delivery",
            "the person intends that the child shall not live, or intends to "
            "conceal the birth of the child",
            "the child is permanently injured as a result of the failure, or "
            "dies immediately before, during or in a short time after birth "
            "as a result of the failure",
        ],
        "A female person who, being pregnant and about to be delivered, "
        "with intent that the child shall not live or with intent to "
        "conceal the birth of the child, fails to make provision for "
        "reasonable assistance in respect of her delivery is, if the child "
        "is permanently injured as a result of the failure or dies "
        "immediately before, during or in a short time after birth, as a "
        "result of the failure, guilty of (a) an indictable offence and "
        "liable to imprisonment for a term of not more than five years; or "
        "(b) an offence punishable on summary conviction.",
    ),
    # ---------------- s. 243: concealing body of child ----------------
    R(
        "CC-243",
        "243",
        "243",
        "prohibition",
        "every person",
        "Every person who in any manner disposes of the dead body of a "
        "child, with intent to conceal the fact that its mother has been "
        "delivered of it, whether the child died before, during or after "
        "birth, is " + HYBRID.format(term="two years") + ". Gaps: child, "
        "including a child that died before birth, and disposes (no "
        "statutory definition; case law). External gap: " + SUMMARY_GAP
        + "." + DEBT,
        [
            "the person in any manner disposes of the dead body of a child",
            "the person intends to conceal the fact that the child's mother "
            "has been delivered of it",
            "whether the child died before, during or after birth",
        ],
        "Every person who in any manner disposes of the dead body of a "
        "child, with intent to conceal the fact that its mother has been "
        "delivered of it, whether the child died before, during or after "
        "birth, is guilty of (a) an indictable offence and liable to "
        "imprisonment for a term of not more than two years; or (b) an "
        "offence punishable on summary conviction.",
    ),
]


DATA = D1 + D2 + D3

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-241-2", "241(1)(b)", "exception"),
    ("CC-241-5", "241(1)(b)", "exception"),
    ("CC-241-5.1", "241(1)(a)", "forGreaterCertainty"),
    ("CC-241-6", "241(5)", "forGreaterCertainty"),
    ("CC-241.2-2.1", "241.2(2)(a)", "deeming"),
    ("CC-241.2-3-h", "241.2(3.2)", "subjectTo"),
    ("CC-241.2-3.3", "241.2(3.2)", "forGreaterCertainty"),
    ("CC-241.2-5.1", "241.2(5)", "notwithstanding"),
    ("CC-241.3-SAFE", "241.2(3.2)", "subjectTo"),
    ("CC-241.31-2", "241.31(3)", "exception"),
]


def _lean(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


# Pre-drafting golden cases fixed from the provision text before the draft
# was run (12 Dec 2026). See notes golden.md and claim #942.
GOLDEN = [
    (
        "golden_241_exemptions_reach_only_the_aiding_offence",
        '(["CC-241-2", "CC-241-3", "CC-241-4", "CC-241-5"].all (fun i => '
        'edgeExists rules i "241(1)(b)" .exception && '
        '!(edgeExists rules i "241(1)(a)" .exception))) = true',
    ),
    (
        "golden_241_2_waiver_lifts_only_3h_and_3_4_ends_it",
        '(edgeExists rules "CC-241.2-3.2" "241.2(3)(h)" .exception && '
        '!(edgeExists rules "CC-241.2-3.2" "241.2(3.1)(k)" .exception) && '
        'rule_CC_241_2_3_2.overrides.length == 1 && '
        'rule_CC_241_2_3_1_k.overrides.isEmpty && '
        'edgeExists rules "CC-241.2-3.4" "241.2(3.2)" .exception) = true',
    ),
    (
        "golden_241_2_3_1_i_ninety_clear_days",
        '(rule_CC_241_2_3_1_i.amounts.map (·.2) = [⟨90, 1⟩] && '
        'rule_CC_241_2_3_1_i.kind == .duty) = true',
    ),
    (
        "golden_241_2_safeguard_counts",
        '((rules.filter (fun r => r.kind == .duty && r.actor == '
        + _lean(ACT3) + ')).length == 8 && '
        '(rules.filter (fun r => r.kind == .duty && r.actor == '
        + _lean(ACT31) + ')).length == 12) = true',
    ),
    (
        "golden_241_3_safeguard_offence",
        '(edgeExists rules "CC-241.3-SAFE" "241.2(3.2)" .subjectTo && '
        'rule_CC_241_3_SAFE.kind == .prohibition && '
        'rule_CC_241_2_8.kind == .duty && '
        'rule_CC_241_2_3_a.kind == .duty) = true',
    ),
]


CC_MAID_CONDS = {
    'CC-240.1-1-a': '.and (.fact .obtainsOrganForTransplantIntoSelfOrOther) (.or (.fact .knowsNeitherDonorNorAuthorizedGaveInformedConsent) (.fact .recklessAsToInformedConsent))',
    'CC-240.1-1-b': '.and (.fact .carriesOutParticipatesOrFacilitatesOrganRemoval) (.or (.fact .knowsNeitherDonorNorAuthorizedGaveInformedConsent) (.fact .recklessAsToInformedConsent))',
    'CC-240.1-1-c': '.and (.fact .doesAnythingInConnectionWithOrganRemoval) (.and (.fact .actsOnBehalfAtDirectionOrInAssociationWithRemover) (.or (.fact .knowsNeitherDonorNorAuthorizedGaveInformedConsent) (.fact .recklessAsToInformedConsent)))',
    'CC-240.1-2': '.and (.fact .obtainsParticipatesOrFacilitatesObtainingOrganFromOther) (.and (.fact .purposeIsTransplantIntoSelfOrOther) (.or (.fact .knowsOrganObtainedForConsideration) (.fact .recklessAsToConsideration)))',
    'CC-240.1-3': '.or (.fact .committedOffence240_1_1) (.fact .committedOffence240_1_2)',
    'CC-241-1-a': '.or (.fact .counselsPersonToDieBySuicide) (.fact .abetsPersonInDyingBySuicide)',
    'CC-241-1-b': '.fact .aidsPersonToDieBySuicide',
    'CC-241-2': '.and (.fact .practitionerProvidesMaidToPerson) (.fact .maidProvidedInAccordanceWithS241_2)',
    'CC-241-3': '.and (.fact .doesAnythingToAidPractitionerProvideMaid) (.fact .maidProvidedInAccordanceWithS241_2)',
    'CC-241-4': '.and (.fact .pharmacistDispensesSubstanceToNonPractitioner) (.and (.fact .dispensedFurtherToPractitionerMaidPrescription) (.fact .maidProvidedInAccordanceWithS241_2))',
    'CC-241-5': '.and (.fact .actsAtOtherPersonsExplicitRequest) (.and (.fact .purposeIsAidSelfAdministerPrescribedMaidSubstance) (.fact .maidProvidedInAccordanceWithS241_2))',
    'CC-241-5.1': '.fact .healthCareProfessionalProvidesLawfulMaidInfo',
    'CC-241-6': '.and (.fact .invokesExemptionInS241_2_To_5) (.fact .hasReasonableButMistakenBeliefAboutExemptionFact)',
    'CC-241.1-MAID': '.or (.fact .practitionerAdministersLethalSubstanceAtRequest) (.fact .practitionerPrescribesOrProvidesSubstanceForSelfAdminAtRequest)',
    'CC-241.1-NP': '.and (.fact .isRegisteredNurse) (.and (.fact .entitledUnderProvincialLawAsNpOrEquivalent) (.fact .entitledToAutonomouslyDiagnoseTestPrescribeAndTreat))',
    'CC-241.2-1': '.and (.fact .eligibleForCanadianGovFundedHealthServicesOrWaitingPeriod) (.and (.ageYearsAtLeast 18) (.and (.fact .capableOfHealthDecisions) (.and (.fact .hasGrievousAndIrremediableMedicalCondition) (.and (.fact .madeVoluntaryRequestFreeOfExternalPressure) (.fact .givesInformedConsentAfterSufferingReliefAndPalliativeInfo)))))',
    'CC-241.2-2': '.and (.fact .hasSeriousAndIncurableIllnessDiseaseOrDisability) (.and (.not (.fact .conditionIsMentalIllnessOnly)) (.and (.fact .inAdvancedStateOfIrreversibleDeclineInCapability) (.fact .causesEnduringIntolerableUnrelievableSuffering)))',
    'CC-241.2-3-a': '.and (.fact .naturalDeathReasonablyForeseeable) (.fact .beforeProvidingMaid)',
    'CC-241.2-3-b': '.and (.fact .naturalDeathReasonablyForeseeable) (.and (.fact .beforeProvidingMaid) (.and (.or (.fact .requestInWritingSignedDatedByRequester) (.fact .requestInWritingSignedDatedByProxyUnderS241_2_4)) (.fact .requestSignedDatedAfterInformedOfGimcByPractitioner)))',
    'CC-241.2-3-c': '.and (.fact .naturalDeathReasonablyForeseeable) (.fact .beforeProvidingMaid)',
    'CC-241.2-3-d': '.and (.fact .naturalDeathReasonablyForeseeable) (.fact .beforeProvidingMaid)',
    'CC-241.2-3-e': '.and (.fact .naturalDeathReasonablyForeseeable) (.fact .beforeProvidingMaid)',
    'CC-241.2-3-f': '.and (.fact .naturalDeathReasonablyForeseeable) (.fact .beforeProvidingMaid)',
    'CC-241.2-3-g': '.and (.fact .naturalDeathReasonablyForeseeable) (.and (.fact .beforeProvidingMaid) (.fact .personHasDifficultyCommunicating))',
    'CC-241.2-3-h': '.and (.fact .naturalDeathReasonablyForeseeable) (.and (.fact .beforeProvidingMaid) (.not (.fact .finalConsentWaiverS241_2_3_2Applies)))',
    'CC-241.2-3.1-a': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.fact .beforeProvidingMaid)',
    'CC-241.2-3.1-b': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.and (.fact .beforeProvidingMaid) (.and (.or (.fact .requestInWritingSignedDatedByRequester) (.fact .requestInWritingSignedDatedByProxyUnderS241_2_4)) (.fact .requestSignedDatedAfterInformedOfGimcByPractitioner)))',
    'CC-241.2-3.1-c': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.fact .beforeProvidingMaid)',
    'CC-241.2-3.1-d': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.fact .beforeProvidingMaid)',
    'CC-241.2-3.1-e': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.fact .beforeProvidingMaid)',
    'CC-241.2-3.1-e.1': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.and (.fact .beforeProvidingMaid) (.and (.not (.fact .providingPractitionerHasConditionExpertise)) (.not (.fact .secondPractitionerHasConditionExpertise))))',
    'CC-241.2-3.1-f': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.fact .beforeProvidingMaid)',
    'CC-241.2-3.1-g': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.fact .beforeProvidingMaid)',
    'CC-241.2-3.1-h': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.fact .beforeProvidingMaid)',
    'CC-241.2-3.1-i': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.and (.fact .beforeProvidingMaid) (.or (.clearDaysAtLeast 90) (.and (.fact .assessmentsCompleted) (.and (.fact .bothPractitionersOpineCapacityLossImminent) (.fact .firstPractitionerConsidersShorterPeriodAppropriate)))))',
    'CC-241.2-3.1-j': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.and (.fact .beforeProvidingMaid) (.fact .personHasDifficultyCommunicating))',
    'CC-241.2-3.1-k': '.and (.not (.fact .naturalDeathReasonablyForeseeable)) (.fact .beforeProvidingMaid)',
    'CC-241.2-3.2': '.and (.fact .naturalDeathReasonablyForeseeable) (.and (.fact .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss) (.and (.fact .enteredWrittenArrangementForAdminOnSpecifiedDay) (.and (.fact .informedOfRiskOfLosingCapacityBeforeSpecifiedDay) (.and (.fact .consentedInWrittenArrangementToAdminIfCapacityLost) (.and (.fact .hasLostCapacityToConsentToMaid) (.and (.not (.and (.fact .demonstratesRefusalOrResistanceByWordsSoundsOrGestures) (.not (.fact .wordsSoundsGesturesInvoluntaryResponseToContact)))) (.fact .substanceAdministeredPerArrangementTerms)))))))',
    'CC-241.2-3.3': '.fact .wordsSoundsGesturesInvoluntaryResponseToContact',
    'CC-241.2-3.4': '.and (.fact .demonstratesRefusalOrResistanceByWordsSoundsOrGestures) (.and (.not (.fact .wordsSoundsGesturesInvoluntaryResponseToContact)) (.fact .maidProvidedOnBasisOfAdvanceConsentS241_2_3_2_a_iv))',
    'CC-241.2-3.5': '.and (.fact .lostCapacityAfterSelfAdministeringS241_2Substance) (.and (.fact .enteredWrittenArrangementForPresenceAndSecondSubstance) (.and (.fact .selfAdministeredFirstSubstanceAndDidNotDieWithinPeriod) (.fact .secondSubstanceAdministeredPerArrangementTerms)))',
    'CC-241.2-4': '.and (.fact .requesterUnableToSignAndDateRequest) (.and (.ageYearsAtLeast 18) (.and (.fact .understandsNatureOfMaidRequest) (.and (.not (.fact .knowsOrBelievesBeneficiaryOrMaterialBenefitFromDeath)) (.fact .signsAndDatesInPresenceOnBehalfAndExpressDirection))))',
    'CC-241.2-5': '.and (.ageYearsAtLeast 18) (.and (.fact .understandsNatureOfMaidRequest) (.and (.not (.fact .knowsOrBelievesBeneficiaryOrMaterialBenefitFromDeath)) (.and (.not (.fact .ownsOrOperatesRequesterCareOrResidenceFacility)) (.and (.not (.fact .directlyInvolvedInProvidingHealthCareToRequester)) (.not (.fact .directlyProvidesPersonalCareToRequester))))))',
    'CC-241.2-5.1': '.and (.ageYearsAtLeast 18) (.and (.fact .understandsNatureOfMaidRequest) (.and (.not (.fact .knowsOrBelievesBeneficiaryOrMaterialBenefitFromDeath)) (.and (.not (.fact .ownsOrOperatesRequesterCareOrResidenceFacility)) (.and (.fact .providesHealthOrPersonalCareAsPrimaryOccupation) (.and (.fact .paidToProvideCareToRequester) (.and (.not (.fact .isProvidingMaidPractitioner)) (.not (.fact .isSecondOpinionPractitioner))))))))',
    'CC-241.2-6': '.and (.not (.fact .practitionerIsMentorOrSupervisorOfOther)) (.and (.not (.fact .practitionerKnowsOrBelievesNonStandardBenefitFromDeath)) (.not (.fact .practitionerConnectedAffectingObjectivity)))',
    'CC-241.2-7': '.fact .practitionerProvidesMaidToPerson',
    'CC-241.2-8': '.and (.fact .practitionerPrescribesOrObtainsSubstanceForMaid) (.fact .beforeAnyPharmacistDispensesSubstance)',
    'CC-241.3-SAFE': '.and (.fact .practitionerProvidesMaidToPerson) (.or (.fact .knowinglyFailsNonWaivableSafeguardOrS241_2_8) (.and (.fact .knowinglyFailsS241_2_3_h) (.not (.fact .finalConsentWaiverS241_2_3_2Applies))))',
    'CC-241.31-1': '.and (.or (.fact .practitionerCarriesOutS241_2_1Assessment) (.fact .practitionerReceivesWrittenMaidRequest)) (.not (.fact .exemptedUnderS241_31_3Regulations))',
    'CC-241.31-1.1': '.and (.fact .responsibleForPreliminaryS241_2_1Assessments) (.not (.fact .exemptedUnderS241_31_3Regulations))',
    'CC-241.31-2': '.and (.or (.fact .pharmacistDispensesSubstanceInConnectionWithMaid) (.fact .pharmacyTechnicianDispensesSubstanceToAidPractitionerMaid)) (.not (.fact .exemptedUnderS241_31_3Regulations))',
    'CC-241.31-3': '.and (.fact .ministerConsidersRegulationsNecessary) (.and (.fact .regsCoverMonitoringProvisionAndCollection) (.and (.fact .regsCoverUseAnalysisAndInterpretation) (.and (.fact .regsCoverProtectionPublicationAndDisclosure) (.and (.fact .regsCoverDisposal) (.fact .regsCoverClassExemptionsFromS241_31_1_To_2)))))',
    'CC-241.31-3.1': '.and (.fact .ministerConsultedProvincialHealthRepresentatives) (.fact .guidelinesConcernDeathCertificatesWhereMaidProvided)',
    'CC-241.31-4': '.or (.fact .practitionerKnowinglyFailsS241_31_1) (.or (.fact .preliminaryAssessorKnowinglyFailsS241_31_1_1) (.fact .pharmacistOrTechKnowinglyFailsS241_31_2))',
    'CC-241.31-5': '.fact .knowinglyContravenesS241_31_3Regulations',
    'CC-241.31-6': '.and (.fact .ministerPerformingS241_31_3FunctionsOrDuties) (.fact .consultationWithDisabilitiesMinisterAppropriate)',
    'CC-241.4-1': '.fact .commitsForgeryInRelationToMaidRequest',
    'CC-241.4-2': '.and (.fact .destroysDocumentRelatingToMaidRequest) (.or (.fact .intendsInterfereWithAccessToMaid) (.or (.fact .intendsInterfereWithLawfulAssessment) (.or (.fact .intendsInterfereWithInvokingMaidExemption) (.fact .intendsInterfereWithS241_31InfoProvision))))',
    'CC-241.4-3': '.or (.fact .committedOffence241_4_1) (.fact .committedOffence241_4_2)',
    'CC-242': '.and (.fact .isFemalePregnantAndAboutToBeDelivered) (.and (.fact .failsToProvideReasonableDeliveryAssistance) (.and (.or (.fact .intendsChildShallNotLive) (.fact .intendsToConcealBirthOfChild)) (.or (.fact .childPermanentlyInjuredAsResultOfFailure) (.fact .childDiesNearBirthAsResultOfFailure))))',
    'CC-243': '.and (.fact .disposesOfDeadBodyOfChild) (.fact .intendsToConcealMotherDeliveredOfChild)',
}

LIFT_WITNESSES = [
    ('lift_CC_240_1_1_a_pos_1', 'rule_CC_240_1_1_a', '{ facts := [.knowsNeitherDonorNorAuthorizedGaveInformedConsent, .obtainsOrganForTransplantIntoSelfOrOther] }', 'true'),
    ('lift_CC_240_1_1_a_neg_2', 'rule_CC_240_1_1_a', '{ facts := [.knowsNeitherDonorNorAuthorizedGaveInformedConsent] }', 'false'),
    ('lift_CC_240_1_1_a_pos_3', 'rule_CC_240_1_1_a', '{ facts := [.obtainsOrganForTransplantIntoSelfOrOther, .recklessAsToInformedConsent] }', 'true'),
    ('lift_CC_240_1_1_a_neg_4', 'rule_CC_240_1_1_a', '{ facts := [.obtainsOrganForTransplantIntoSelfOrOther] }', 'false'),
    ('lift_CC_240_1_1_b_pos_1', 'rule_CC_240_1_1_b', '{ facts := [.carriesOutParticipatesOrFacilitatesOrganRemoval, .knowsNeitherDonorNorAuthorizedGaveInformedConsent] }', 'true'),
    ('lift_CC_240_1_1_b_neg_2', 'rule_CC_240_1_1_b', '{ facts := [.knowsNeitherDonorNorAuthorizedGaveInformedConsent] }', 'false'),
    ('lift_CC_240_1_1_b_pos_3', 'rule_CC_240_1_1_b', '{ facts := [.carriesOutParticipatesOrFacilitatesOrganRemoval, .recklessAsToInformedConsent] }', 'true'),
    ('lift_CC_240_1_1_b_neg_4', 'rule_CC_240_1_1_b', '{ facts := [.carriesOutParticipatesOrFacilitatesOrganRemoval] }', 'false'),
    ('lift_CC_240_1_1_c_pos_1', 'rule_CC_240_1_1_c', '{ facts := [.actsOnBehalfAtDirectionOrInAssociationWithRemover, .doesAnythingInConnectionWithOrganRemoval, .knowsNeitherDonorNorAuthorizedGaveInformedConsent] }', 'true'),
    ('lift_CC_240_1_1_c_neg_2', 'rule_CC_240_1_1_c', '{ facts := [.actsOnBehalfAtDirectionOrInAssociationWithRemover, .knowsNeitherDonorNorAuthorizedGaveInformedConsent] }', 'false'),
    ('lift_CC_240_1_1_c_neg_3', 'rule_CC_240_1_1_c', '{ facts := [.actsOnBehalfAtDirectionOrInAssociationWithRemover, .doesAnythingInConnectionWithOrganRemoval] }', 'false'),
    ('lift_CC_240_1_1_c_pos_4', 'rule_CC_240_1_1_c', '{ facts := [.actsOnBehalfAtDirectionOrInAssociationWithRemover, .doesAnythingInConnectionWithOrganRemoval, .recklessAsToInformedConsent] }', 'true'),
    ('lift_CC_240_1_1_c_neg_5', 'rule_CC_240_1_1_c', '{ facts := [.doesAnythingInConnectionWithOrganRemoval, .knowsNeitherDonorNorAuthorizedGaveInformedConsent] }', 'false'),
    ('lift_CC_240_1_2_pos_1', 'rule_CC_240_1_2', '{ facts := [.knowsOrganObtainedForConsideration, .obtainsParticipatesOrFacilitatesObtainingOrganFromOther, .purposeIsTransplantIntoSelfOrOther] }', 'true'),
    ('lift_CC_240_1_2_neg_2', 'rule_CC_240_1_2', '{ facts := [.knowsOrganObtainedForConsideration, .purposeIsTransplantIntoSelfOrOther] }', 'false'),
    ('lift_CC_240_1_2_neg_3', 'rule_CC_240_1_2', '{ facts := [.obtainsParticipatesOrFacilitatesObtainingOrganFromOther, .purposeIsTransplantIntoSelfOrOther] }', 'false'),
    ('lift_CC_240_1_2_pos_4', 'rule_CC_240_1_2', '{ facts := [.obtainsParticipatesOrFacilitatesObtainingOrganFromOther, .purposeIsTransplantIntoSelfOrOther, .recklessAsToConsideration] }', 'true'),
    ('lift_CC_240_1_2_neg_5', 'rule_CC_240_1_2', '{ facts := [.knowsOrganObtainedForConsideration, .obtainsParticipatesOrFacilitatesObtainingOrganFromOther] }', 'false'),
    ('lift_CC_240_1_3_pos_1', 'rule_CC_240_1_3', '{ facts := [.committedOffence240_1_1] }', 'true'),
    ('lift_CC_240_1_3_neg_2', 'rule_CC_240_1_3', '{ facts := [] }', 'false'),
    ('lift_CC_240_1_3_pos_3', 'rule_CC_240_1_3', '{ facts := [.committedOffence240_1_2] }', 'true'),
    ('lift_CC_241_1_a_pos_1', 'rule_CC_241_1_a', '{ facts := [.counselsPersonToDieBySuicide] }', 'true'),
    ('lift_CC_241_1_a_neg_2', 'rule_CC_241_1_a', '{ facts := [] }', 'false'),
    ('lift_CC_241_1_a_pos_3', 'rule_CC_241_1_a', '{ facts := [.abetsPersonInDyingBySuicide] }', 'true'),
    ('lift_CC_241_1_b_pos_1', 'rule_CC_241_1_b', '{ facts := [.aidsPersonToDieBySuicide] }', 'true'),
    ('lift_CC_241_1_b_neg_2', 'rule_CC_241_1_b', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_pos_1', 'rule_CC_241_2', '{ facts := [.maidProvidedInAccordanceWithS241_2, .practitionerProvidesMaidToPerson] }', 'true'),
    ('lift_CC_241_2_neg_2', 'rule_CC_241_2', '{ facts := [.maidProvidedInAccordanceWithS241_2] }', 'false'),
    ('lift_CC_241_2_neg_3', 'rule_CC_241_2', '{ facts := [.practitionerProvidesMaidToPerson] }', 'false'),
    ('lift_CC_241_3_pos_1', 'rule_CC_241_3', '{ facts := [.doesAnythingToAidPractitionerProvideMaid, .maidProvidedInAccordanceWithS241_2] }', 'true'),
    ('lift_CC_241_3_neg_2', 'rule_CC_241_3', '{ facts := [.maidProvidedInAccordanceWithS241_2] }', 'false'),
    ('lift_CC_241_3_neg_3', 'rule_CC_241_3', '{ facts := [.doesAnythingToAidPractitionerProvideMaid] }', 'false'),
    ('lift_CC_241_4_pos_1', 'rule_CC_241_4', '{ facts := [.dispensedFurtherToPractitionerMaidPrescription, .maidProvidedInAccordanceWithS241_2, .pharmacistDispensesSubstanceToNonPractitioner] }', 'true'),
    ('lift_CC_241_4_neg_2', 'rule_CC_241_4', '{ facts := [.dispensedFurtherToPractitionerMaidPrescription, .maidProvidedInAccordanceWithS241_2] }', 'false'),
    ('lift_CC_241_4_neg_3', 'rule_CC_241_4', '{ facts := [.maidProvidedInAccordanceWithS241_2, .pharmacistDispensesSubstanceToNonPractitioner] }', 'false'),
    ('lift_CC_241_4_neg_4', 'rule_CC_241_4', '{ facts := [.dispensedFurtherToPractitionerMaidPrescription, .pharmacistDispensesSubstanceToNonPractitioner] }', 'false'),
    ('lift_CC_241_5_pos_1', 'rule_CC_241_5', '{ facts := [.actsAtOtherPersonsExplicitRequest, .maidProvidedInAccordanceWithS241_2, .purposeIsAidSelfAdministerPrescribedMaidSubstance] }', 'true'),
    ('lift_CC_241_5_neg_2', 'rule_CC_241_5', '{ facts := [.maidProvidedInAccordanceWithS241_2, .purposeIsAidSelfAdministerPrescribedMaidSubstance] }', 'false'),
    ('lift_CC_241_5_neg_3', 'rule_CC_241_5', '{ facts := [.actsAtOtherPersonsExplicitRequest, .maidProvidedInAccordanceWithS241_2] }', 'false'),
    ('lift_CC_241_5_neg_4', 'rule_CC_241_5', '{ facts := [.actsAtOtherPersonsExplicitRequest, .purposeIsAidSelfAdministerPrescribedMaidSubstance] }', 'false'),
    ('lift_CC_241_5_1_pos_1', 'rule_CC_241_5_1', '{ facts := [.healthCareProfessionalProvidesLawfulMaidInfo] }', 'true'),
    ('lift_CC_241_5_1_neg_2', 'rule_CC_241_5_1', '{ facts := [] }', 'false'),
    ('lift_CC_241_6_pos_1', 'rule_CC_241_6', '{ facts := [.hasReasonableButMistakenBeliefAboutExemptionFact, .invokesExemptionInS241_2_To_5] }', 'true'),
    ('lift_CC_241_6_neg_2', 'rule_CC_241_6', '{ facts := [.hasReasonableButMistakenBeliefAboutExemptionFact] }', 'false'),
    ('lift_CC_241_6_neg_3', 'rule_CC_241_6', '{ facts := [.invokesExemptionInS241_2_To_5] }', 'false'),
    ('lift_CC_241_1_MAID_pos_1', 'rule_CC_241_1_MAID', '{ facts := [.practitionerAdministersLethalSubstanceAtRequest] }', 'true'),
    ('lift_CC_241_1_MAID_neg_2', 'rule_CC_241_1_MAID', '{ facts := [] }', 'false'),
    ('lift_CC_241_1_MAID_pos_3', 'rule_CC_241_1_MAID', '{ facts := [.practitionerPrescribesOrProvidesSubstanceForSelfAdminAtRequest] }', 'true'),
    ('lift_CC_241_1_NP_pos_1', 'rule_CC_241_1_NP', '{ facts := [.entitledToAutonomouslyDiagnoseTestPrescribeAndTreat, .entitledUnderProvincialLawAsNpOrEquivalent, .isRegisteredNurse] }', 'true'),
    ('lift_CC_241_1_NP_neg_2', 'rule_CC_241_1_NP', '{ facts := [.entitledToAutonomouslyDiagnoseTestPrescribeAndTreat, .entitledUnderProvincialLawAsNpOrEquivalent] }', 'false'),
    ('lift_CC_241_1_NP_neg_3', 'rule_CC_241_1_NP', '{ facts := [.entitledToAutonomouslyDiagnoseTestPrescribeAndTreat, .isRegisteredNurse] }', 'false'),
    ('lift_CC_241_1_NP_neg_4', 'rule_CC_241_1_NP', '{ facts := [.entitledUnderProvincialLawAsNpOrEquivalent, .isRegisteredNurse] }', 'false'),
    ('lift_CC_241_2_1_pos_1', 'rule_CC_241_2_1', '{ facts := [.capableOfHealthDecisions, .eligibleForCanadianGovFundedHealthServicesOrWaitingPeriod, .givesInformedConsentAfterSufferingReliefAndPalliativeInfo, .hasGrievousAndIrremediableMedicalCondition, .madeVoluntaryRequestFreeOfExternalPressure], ageYears := 18 }', 'true'),
    ('lift_CC_241_2_1_neg_2', 'rule_CC_241_2_1', '{ facts := [.capableOfHealthDecisions, .givesInformedConsentAfterSufferingReliefAndPalliativeInfo, .hasGrievousAndIrremediableMedicalCondition, .madeVoluntaryRequestFreeOfExternalPressure], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_1_neg_3', 'rule_CC_241_2_1', '{ facts := [.capableOfHealthDecisions, .eligibleForCanadianGovFundedHealthServicesOrWaitingPeriod, .givesInformedConsentAfterSufferingReliefAndPalliativeInfo, .hasGrievousAndIrremediableMedicalCondition], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_1_neg_4', 'rule_CC_241_2_1', '{ facts := [.capableOfHealthDecisions, .eligibleForCanadianGovFundedHealthServicesOrWaitingPeriod, .givesInformedConsentAfterSufferingReliefAndPalliativeInfo, .hasGrievousAndIrremediableMedicalCondition, .madeVoluntaryRequestFreeOfExternalPressure], ageYears := 17 }', 'false'),
    ('lift_CC_241_2_1_neg_5', 'rule_CC_241_2_1', '{ facts := [.eligibleForCanadianGovFundedHealthServicesOrWaitingPeriod, .givesInformedConsentAfterSufferingReliefAndPalliativeInfo, .hasGrievousAndIrremediableMedicalCondition, .madeVoluntaryRequestFreeOfExternalPressure], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_1_neg_6', 'rule_CC_241_2_1', '{ facts := [.capableOfHealthDecisions, .eligibleForCanadianGovFundedHealthServicesOrWaitingPeriod, .givesInformedConsentAfterSufferingReliefAndPalliativeInfo, .madeVoluntaryRequestFreeOfExternalPressure], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_1_neg_7', 'rule_CC_241_2_1', '{ facts := [.capableOfHealthDecisions, .eligibleForCanadianGovFundedHealthServicesOrWaitingPeriod, .hasGrievousAndIrremediableMedicalCondition, .madeVoluntaryRequestFreeOfExternalPressure], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_2_pos_1', 'rule_CC_241_2_2', '{ facts := [.causesEnduringIntolerableUnrelievableSuffering, .hasSeriousAndIncurableIllnessDiseaseOrDisability, .inAdvancedStateOfIrreversibleDeclineInCapability] }', 'true'),
    ('lift_CC_241_2_2_neg_2', 'rule_CC_241_2_2', '{ facts := [.causesEnduringIntolerableUnrelievableSuffering, .inAdvancedStateOfIrreversibleDeclineInCapability] }', 'false'),
    ('lift_CC_241_2_2_neg_3', 'rule_CC_241_2_2', '{ facts := [.causesEnduringIntolerableUnrelievableSuffering, .hasSeriousAndIncurableIllnessDiseaseOrDisability] }', 'false'),
    ('lift_CC_241_2_2_neg_4', 'rule_CC_241_2_2', '{ facts := [.causesEnduringIntolerableUnrelievableSuffering, .conditionIsMentalIllnessOnly, .hasSeriousAndIncurableIllnessDiseaseOrDisability, .inAdvancedStateOfIrreversibleDeclineInCapability] }', 'false'),
    ('lift_CC_241_2_2_neg_5', 'rule_CC_241_2_2', '{ facts := [.hasSeriousAndIncurableIllnessDiseaseOrDisability, .inAdvancedStateOfIrreversibleDeclineInCapability] }', 'false'),
    ('lift_CC_241_2_3_a_pos_1', 'rule_CC_241_2_3_a', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'true'),
    ('lift_CC_241_2_3_a_neg_2', 'rule_CC_241_2_3_a', '{ facts := [.beforeProvidingMaid] }', 'false'),
    ('lift_CC_241_2_3_a_neg_3', 'rule_CC_241_2_3_a', '{ facts := [.naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_b_pos_1', 'rule_CC_241_2_3_b', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable, .requestInWritingSignedDatedByRequester, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'true'),
    ('lift_CC_241_2_3_b_neg_2', 'rule_CC_241_2_3_b', '{ facts := [.beforeProvidingMaid, .requestInWritingSignedDatedByRequester, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'false'),
    ('lift_CC_241_2_3_b_neg_3', 'rule_CC_241_2_3_b', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'false'),
    ('lift_CC_241_2_3_b_pos_4', 'rule_CC_241_2_3_b', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable, .requestInWritingSignedDatedByProxyUnderS241_2_4, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'true'),
    ('lift_CC_241_2_3_b_neg_5', 'rule_CC_241_2_3_b', '{ facts := [.naturalDeathReasonablyForeseeable, .requestInWritingSignedDatedByRequester, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'false'),
    ('lift_CC_241_2_3_b_neg_6', 'rule_CC_241_2_3_b', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable, .requestInWritingSignedDatedByRequester] }', 'false'),
    ('lift_CC_241_2_3_c_pos_1', 'rule_CC_241_2_3_c', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'true'),
    ('lift_CC_241_2_3_c_neg_2', 'rule_CC_241_2_3_c', '{ facts := [.beforeProvidingMaid] }', 'false'),
    ('lift_CC_241_2_3_c_neg_3', 'rule_CC_241_2_3_c', '{ facts := [.naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_d_pos_1', 'rule_CC_241_2_3_d', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'true'),
    ('lift_CC_241_2_3_d_neg_2', 'rule_CC_241_2_3_d', '{ facts := [.beforeProvidingMaid] }', 'false'),
    ('lift_CC_241_2_3_d_neg_3', 'rule_CC_241_2_3_d', '{ facts := [.naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_e_pos_1', 'rule_CC_241_2_3_e', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'true'),
    ('lift_CC_241_2_3_e_neg_2', 'rule_CC_241_2_3_e', '{ facts := [.beforeProvidingMaid] }', 'false'),
    ('lift_CC_241_2_3_e_neg_3', 'rule_CC_241_2_3_e', '{ facts := [.naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_f_pos_1', 'rule_CC_241_2_3_f', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'true'),
    ('lift_CC_241_2_3_f_neg_2', 'rule_CC_241_2_3_f', '{ facts := [.beforeProvidingMaid] }', 'false'),
    ('lift_CC_241_2_3_f_neg_3', 'rule_CC_241_2_3_f', '{ facts := [.naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_g_pos_1', 'rule_CC_241_2_3_g', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable, .personHasDifficultyCommunicating] }', 'true'),
    ('lift_CC_241_2_3_g_neg_2', 'rule_CC_241_2_3_g', '{ facts := [.beforeProvidingMaid, .personHasDifficultyCommunicating] }', 'false'),
    ('lift_CC_241_2_3_g_neg_3', 'rule_CC_241_2_3_g', '{ facts := [.naturalDeathReasonablyForeseeable, .personHasDifficultyCommunicating] }', 'false'),
    ('lift_CC_241_2_3_g_neg_4', 'rule_CC_241_2_3_g', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_h_pos_1', 'rule_CC_241_2_3_h', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'true'),
    ('lift_CC_241_2_3_h_neg_2', 'rule_CC_241_2_3_h', '{ facts := [.beforeProvidingMaid] }', 'false'),
    ('lift_CC_241_2_3_h_neg_3', 'rule_CC_241_2_3_h', '{ facts := [.naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_h_neg_4', 'rule_CC_241_2_3_h', '{ facts := [.beforeProvidingMaid, .finalConsentWaiverS241_2_3_2Applies, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_a_pos_1', 'rule_CC_241_2_3_1_a', '{ facts := [.beforeProvidingMaid] }', 'true'),
    ('lift_CC_241_2_3_1_a_neg_2', 'rule_CC_241_2_3_1_a', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_a_neg_3', 'rule_CC_241_2_3_1_a', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_1_b_pos_1', 'rule_CC_241_2_3_1_b', '{ facts := [.beforeProvidingMaid, .requestInWritingSignedDatedByRequester, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'true'),
    ('lift_CC_241_2_3_1_b_neg_2', 'rule_CC_241_2_3_1_b', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable, .requestInWritingSignedDatedByRequester, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'false'),
    ('lift_CC_241_2_3_1_b_neg_3', 'rule_CC_241_2_3_1_b', '{ facts := [.beforeProvidingMaid, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'false'),
    ('lift_CC_241_2_3_1_b_pos_4', 'rule_CC_241_2_3_1_b', '{ facts := [.beforeProvidingMaid, .requestInWritingSignedDatedByProxyUnderS241_2_4, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'true'),
    ('lift_CC_241_2_3_1_b_neg_5', 'rule_CC_241_2_3_1_b', '{ facts := [.requestInWritingSignedDatedByRequester, .requestSignedDatedAfterInformedOfGimcByPractitioner] }', 'false'),
    ('lift_CC_241_2_3_1_b_neg_6', 'rule_CC_241_2_3_1_b', '{ facts := [.beforeProvidingMaid, .requestInWritingSignedDatedByRequester] }', 'false'),
    ('lift_CC_241_2_3_1_c_pos_1', 'rule_CC_241_2_3_1_c', '{ facts := [.beforeProvidingMaid] }', 'true'),
    ('lift_CC_241_2_3_1_c_neg_2', 'rule_CC_241_2_3_1_c', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_c_neg_3', 'rule_CC_241_2_3_1_c', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_1_d_pos_1', 'rule_CC_241_2_3_1_d', '{ facts := [.beforeProvidingMaid] }', 'true'),
    ('lift_CC_241_2_3_1_d_neg_2', 'rule_CC_241_2_3_1_d', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_d_neg_3', 'rule_CC_241_2_3_1_d', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_1_e_pos_1', 'rule_CC_241_2_3_1_e', '{ facts := [.beforeProvidingMaid] }', 'true'),
    ('lift_CC_241_2_3_1_e_neg_2', 'rule_CC_241_2_3_1_e', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_e_neg_3', 'rule_CC_241_2_3_1_e', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_1_e_1_pos_1', 'rule_CC_241_2_3_1_e_1', '{ facts := [.beforeProvidingMaid] }', 'true'),
    ('lift_CC_241_2_3_1_e_1_neg_2', 'rule_CC_241_2_3_1_e_1', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_e_1_neg_3', 'rule_CC_241_2_3_1_e_1', '{ facts := [.beforeProvidingMaid, .providingPractitionerHasConditionExpertise] }', 'false'),
    ('lift_CC_241_2_3_1_e_1_neg_4', 'rule_CC_241_2_3_1_e_1', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_1_e_1_neg_5', 'rule_CC_241_2_3_1_e_1', '{ facts := [.beforeProvidingMaid, .secondPractitionerHasConditionExpertise] }', 'false'),
    ('lift_CC_241_2_3_1_f_pos_1', 'rule_CC_241_2_3_1_f', '{ facts := [.beforeProvidingMaid] }', 'true'),
    ('lift_CC_241_2_3_1_f_neg_2', 'rule_CC_241_2_3_1_f', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_f_neg_3', 'rule_CC_241_2_3_1_f', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_1_g_pos_1', 'rule_CC_241_2_3_1_g', '{ facts := [.beforeProvidingMaid] }', 'true'),
    ('lift_CC_241_2_3_1_g_neg_2', 'rule_CC_241_2_3_1_g', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_g_neg_3', 'rule_CC_241_2_3_1_g', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_1_h_pos_1', 'rule_CC_241_2_3_1_h', '{ facts := [.beforeProvidingMaid] }', 'true'),
    ('lift_CC_241_2_3_1_h_neg_2', 'rule_CC_241_2_3_1_h', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_h_neg_3', 'rule_CC_241_2_3_1_h', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_1_i_pos_1', 'rule_CC_241_2_3_1_i', '{ facts := [.beforeProvidingMaid, .bothPractitionersOpineCapacityLossImminent, .firstPractitionerConsidersShorterPeriodAppropriate], clearDaysSinceFirstAssessment := 90 }', 'true'),
    ('lift_CC_241_2_3_1_i_neg_2', 'rule_CC_241_2_3_1_i', '{ facts := [.beforeProvidingMaid, .bothPractitionersOpineCapacityLossImminent, .firstPractitionerConsidersShorterPeriodAppropriate, .naturalDeathReasonablyForeseeable], clearDaysSinceFirstAssessment := 90 }', 'false'),
    ('lift_CC_241_2_3_1_i_neg_3', 'rule_CC_241_2_3_1_i', '{ facts := [.assessmentsCompleted, .beforeProvidingMaid, .firstPractitionerConsidersShorterPeriodAppropriate], clearDaysSinceFirstAssessment := 89 }', 'false'),
    ('lift_CC_241_2_3_1_i_pos_4', 'rule_CC_241_2_3_1_i', '{ facts := [.assessmentsCompleted, .beforeProvidingMaid, .bothPractitionersOpineCapacityLossImminent, .firstPractitionerConsidersShorterPeriodAppropriate], clearDaysSinceFirstAssessment := 89 }', 'true'),
    ('lift_CC_241_2_3_1_i_neg_5', 'rule_CC_241_2_3_1_i', '{ facts := [.bothPractitionersOpineCapacityLossImminent, .firstPractitionerConsidersShorterPeriodAppropriate], clearDaysSinceFirstAssessment := 90 }', 'false'),
    ('lift_CC_241_2_3_1_i_neg_6', 'rule_CC_241_2_3_1_i', '{ facts := [.beforeProvidingMaid, .bothPractitionersOpineCapacityLossImminent, .firstPractitionerConsidersShorterPeriodAppropriate], clearDaysSinceFirstAssessment := 89 }', 'false'),
    ('lift_CC_241_2_3_1_i_neg_7', 'rule_CC_241_2_3_1_i', '{ facts := [.assessmentsCompleted, .beforeProvidingMaid, .bothPractitionersOpineCapacityLossImminent], clearDaysSinceFirstAssessment := 89 }', 'false'),
    ('lift_CC_241_2_3_1_j_pos_1', 'rule_CC_241_2_3_1_j', '{ facts := [.beforeProvidingMaid, .personHasDifficultyCommunicating] }', 'true'),
    ('lift_CC_241_2_3_1_j_neg_2', 'rule_CC_241_2_3_1_j', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable, .personHasDifficultyCommunicating] }', 'false'),
    ('lift_CC_241_2_3_1_j_neg_3', 'rule_CC_241_2_3_1_j', '{ facts := [.personHasDifficultyCommunicating] }', 'false'),
    ('lift_CC_241_2_3_1_j_neg_4', 'rule_CC_241_2_3_1_j', '{ facts := [.beforeProvidingMaid] }', 'false'),
    ('lift_CC_241_2_3_1_k_pos_1', 'rule_CC_241_2_3_1_k', '{ facts := [.beforeProvidingMaid] }', 'true'),
    ('lift_CC_241_2_3_1_k_neg_2', 'rule_CC_241_2_3_1_k', '{ facts := [.beforeProvidingMaid, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_1_k_neg_3', 'rule_CC_241_2_3_1_k', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_2_pos_1', 'rule_CC_241_2_3_2', '{ facts := [.consentedInWrittenArrangementToAdminIfCapacityLost, .enteredWrittenArrangementForAdminOnSpecifiedDay, .hasLostCapacityToConsentToMaid, .informedOfRiskOfLosingCapacityBeforeSpecifiedDay, .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss, .naturalDeathReasonablyForeseeable, .substanceAdministeredPerArrangementTerms] }', 'true'),
    ('lift_CC_241_2_3_2_neg_2', 'rule_CC_241_2_3_2', '{ facts := [.consentedInWrittenArrangementToAdminIfCapacityLost, .enteredWrittenArrangementForAdminOnSpecifiedDay, .hasLostCapacityToConsentToMaid, .informedOfRiskOfLosingCapacityBeforeSpecifiedDay, .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss, .substanceAdministeredPerArrangementTerms] }', 'false'),
    ('lift_CC_241_2_3_2_neg_3', 'rule_CC_241_2_3_2', '{ facts := [.consentedInWrittenArrangementToAdminIfCapacityLost, .demonstratesRefusalOrResistanceByWordsSoundsOrGestures, .enteredWrittenArrangementForAdminOnSpecifiedDay, .hasLostCapacityToConsentToMaid, .informedOfRiskOfLosingCapacityBeforeSpecifiedDay, .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss, .naturalDeathReasonablyForeseeable, .substanceAdministeredPerArrangementTerms] }', 'false'),
    ('lift_CC_241_2_3_2_pos_4', 'rule_CC_241_2_3_2', '{ facts := [.consentedInWrittenArrangementToAdminIfCapacityLost, .demonstratesRefusalOrResistanceByWordsSoundsOrGestures, .enteredWrittenArrangementForAdminOnSpecifiedDay, .hasLostCapacityToConsentToMaid, .informedOfRiskOfLosingCapacityBeforeSpecifiedDay, .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss, .naturalDeathReasonablyForeseeable, .substanceAdministeredPerArrangementTerms, .wordsSoundsGesturesInvoluntaryResponseToContact] }', 'true'),
    ('lift_CC_241_2_3_2_neg_5', 'rule_CC_241_2_3_2', '{ facts := [.consentedInWrittenArrangementToAdminIfCapacityLost, .enteredWrittenArrangementForAdminOnSpecifiedDay, .hasLostCapacityToConsentToMaid, .informedOfRiskOfLosingCapacityBeforeSpecifiedDay, .naturalDeathReasonablyForeseeable, .substanceAdministeredPerArrangementTerms] }', 'false'),
    ('lift_CC_241_2_3_2_neg_6', 'rule_CC_241_2_3_2', '{ facts := [.consentedInWrittenArrangementToAdminIfCapacityLost, .hasLostCapacityToConsentToMaid, .informedOfRiskOfLosingCapacityBeforeSpecifiedDay, .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss, .naturalDeathReasonablyForeseeable, .substanceAdministeredPerArrangementTerms] }', 'false'),
    ('lift_CC_241_2_3_2_neg_7', 'rule_CC_241_2_3_2', '{ facts := [.consentedInWrittenArrangementToAdminIfCapacityLost, .enteredWrittenArrangementForAdminOnSpecifiedDay, .hasLostCapacityToConsentToMaid, .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss, .naturalDeathReasonablyForeseeable, .substanceAdministeredPerArrangementTerms] }', 'false'),
    ('lift_CC_241_2_3_2_neg_8', 'rule_CC_241_2_3_2', '{ facts := [.enteredWrittenArrangementForAdminOnSpecifiedDay, .hasLostCapacityToConsentToMaid, .informedOfRiskOfLosingCapacityBeforeSpecifiedDay, .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss, .naturalDeathReasonablyForeseeable, .substanceAdministeredPerArrangementTerms] }', 'false'),
    ('lift_CC_241_2_3_2_neg_9', 'rule_CC_241_2_3_2', '{ facts := [.consentedInWrittenArrangementToAdminIfCapacityLost, .enteredWrittenArrangementForAdminOnSpecifiedDay, .informedOfRiskOfLosingCapacityBeforeSpecifiedDay, .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss, .naturalDeathReasonablyForeseeable, .substanceAdministeredPerArrangementTerms] }', 'false'),
    ('lift_CC_241_2_3_2_neg_10', 'rule_CC_241_2_3_2', '{ facts := [.consentedInWrittenArrangementToAdminIfCapacityLost, .enteredWrittenArrangementForAdminOnSpecifiedDay, .hasLostCapacityToConsentToMaid, .informedOfRiskOfLosingCapacityBeforeSpecifiedDay, .metS241_2_1AndOtherS241_2_3SafeguardsBeforeCapacityLoss, .naturalDeathReasonablyForeseeable] }', 'false'),
    ('lift_CC_241_2_3_3_pos_1', 'rule_CC_241_2_3_3', '{ facts := [.wordsSoundsGesturesInvoluntaryResponseToContact] }', 'true'),
    ('lift_CC_241_2_3_3_neg_2', 'rule_CC_241_2_3_3', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_3_4_pos_1', 'rule_CC_241_2_3_4', '{ facts := [.demonstratesRefusalOrResistanceByWordsSoundsOrGestures, .maidProvidedOnBasisOfAdvanceConsentS241_2_3_2_a_iv] }', 'true'),
    ('lift_CC_241_2_3_4_neg_2', 'rule_CC_241_2_3_4', '{ facts := [.maidProvidedOnBasisOfAdvanceConsentS241_2_3_2_a_iv] }', 'false'),
    ('lift_CC_241_2_3_4_neg_3', 'rule_CC_241_2_3_4', '{ facts := [.demonstratesRefusalOrResistanceByWordsSoundsOrGestures, .maidProvidedOnBasisOfAdvanceConsentS241_2_3_2_a_iv, .wordsSoundsGesturesInvoluntaryResponseToContact] }', 'false'),
    ('lift_CC_241_2_3_4_neg_4', 'rule_CC_241_2_3_4', '{ facts := [.demonstratesRefusalOrResistanceByWordsSoundsOrGestures] }', 'false'),
    ('lift_CC_241_2_3_5_pos_1', 'rule_CC_241_2_3_5', '{ facts := [.enteredWrittenArrangementForPresenceAndSecondSubstance, .lostCapacityAfterSelfAdministeringS241_2Substance, .secondSubstanceAdministeredPerArrangementTerms, .selfAdministeredFirstSubstanceAndDidNotDieWithinPeriod] }', 'true'),
    ('lift_CC_241_2_3_5_neg_2', 'rule_CC_241_2_3_5', '{ facts := [.enteredWrittenArrangementForPresenceAndSecondSubstance, .secondSubstanceAdministeredPerArrangementTerms, .selfAdministeredFirstSubstanceAndDidNotDieWithinPeriod] }', 'false'),
    ('lift_CC_241_2_3_5_neg_3', 'rule_CC_241_2_3_5', '{ facts := [.enteredWrittenArrangementForPresenceAndSecondSubstance, .lostCapacityAfterSelfAdministeringS241_2Substance, .secondSubstanceAdministeredPerArrangementTerms] }', 'false'),
    ('lift_CC_241_2_3_5_neg_4', 'rule_CC_241_2_3_5', '{ facts := [.lostCapacityAfterSelfAdministeringS241_2Substance, .secondSubstanceAdministeredPerArrangementTerms, .selfAdministeredFirstSubstanceAndDidNotDieWithinPeriod] }', 'false'),
    ('lift_CC_241_2_3_5_neg_5', 'rule_CC_241_2_3_5', '{ facts := [.enteredWrittenArrangementForPresenceAndSecondSubstance, .lostCapacityAfterSelfAdministeringS241_2Substance, .selfAdministeredFirstSubstanceAndDidNotDieWithinPeriod] }', 'false'),
    ('lift_CC_241_2_4_pos_1', 'rule_CC_241_2_4', '{ facts := [.requesterUnableToSignAndDateRequest, .signsAndDatesInPresenceOnBehalfAndExpressDirection, .understandsNatureOfMaidRequest], ageYears := 18 }', 'true'),
    ('lift_CC_241_2_4_neg_2', 'rule_CC_241_2_4', '{ facts := [.signsAndDatesInPresenceOnBehalfAndExpressDirection, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_4_neg_3', 'rule_CC_241_2_4', '{ facts := [.knowsOrBelievesBeneficiaryOrMaterialBenefitFromDeath, .requesterUnableToSignAndDateRequest, .signsAndDatesInPresenceOnBehalfAndExpressDirection, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_4_neg_4', 'rule_CC_241_2_4', '{ facts := [.requesterUnableToSignAndDateRequest, .signsAndDatesInPresenceOnBehalfAndExpressDirection, .understandsNatureOfMaidRequest], ageYears := 17 }', 'false'),
    ('lift_CC_241_2_4_neg_5', 'rule_CC_241_2_4', '{ facts := [.requesterUnableToSignAndDateRequest, .signsAndDatesInPresenceOnBehalfAndExpressDirection], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_4_neg_6', 'rule_CC_241_2_4', '{ facts := [.requesterUnableToSignAndDateRequest, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_pos_1', 'rule_CC_241_2_5', '{ facts := [.understandsNatureOfMaidRequest], ageYears := 18 }', 'true'),
    ('lift_CC_241_2_5_neg_2', 'rule_CC_241_2_5', '{ facts := [.understandsNatureOfMaidRequest], ageYears := 17 }', 'false'),
    ('lift_CC_241_2_5_neg_3', 'rule_CC_241_2_5', '{ facts := [.directlyInvolvedInProvidingHealthCareToRequester, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_neg_4', 'rule_CC_241_2_5', '{ facts := [], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_neg_5', 'rule_CC_241_2_5', '{ facts := [.knowsOrBelievesBeneficiaryOrMaterialBenefitFromDeath, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_neg_6', 'rule_CC_241_2_5', '{ facts := [.ownsOrOperatesRequesterCareOrResidenceFacility, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_neg_7', 'rule_CC_241_2_5', '{ facts := [.directlyProvidesPersonalCareToRequester, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_1_pos_1', 'rule_CC_241_2_5_1', '{ facts := [.paidToProvideCareToRequester, .providesHealthOrPersonalCareAsPrimaryOccupation, .understandsNatureOfMaidRequest], ageYears := 18 }', 'true'),
    ('lift_CC_241_2_5_1_neg_2', 'rule_CC_241_2_5_1', '{ facts := [.paidToProvideCareToRequester, .providesHealthOrPersonalCareAsPrimaryOccupation, .understandsNatureOfMaidRequest], ageYears := 17 }', 'false'),
    ('lift_CC_241_2_5_1_neg_3', 'rule_CC_241_2_5_1', '{ facts := [.isProvidingMaidPractitioner, .paidToProvideCareToRequester, .providesHealthOrPersonalCareAsPrimaryOccupation, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_1_neg_4', 'rule_CC_241_2_5_1', '{ facts := [.paidToProvideCareToRequester, .providesHealthOrPersonalCareAsPrimaryOccupation], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_1_neg_5', 'rule_CC_241_2_5_1', '{ facts := [.knowsOrBelievesBeneficiaryOrMaterialBenefitFromDeath, .paidToProvideCareToRequester, .providesHealthOrPersonalCareAsPrimaryOccupation, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_1_neg_6', 'rule_CC_241_2_5_1', '{ facts := [.ownsOrOperatesRequesterCareOrResidenceFacility, .paidToProvideCareToRequester, .providesHealthOrPersonalCareAsPrimaryOccupation, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_1_neg_7', 'rule_CC_241_2_5_1', '{ facts := [.paidToProvideCareToRequester, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_1_neg_8', 'rule_CC_241_2_5_1', '{ facts := [.providesHealthOrPersonalCareAsPrimaryOccupation, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_5_1_neg_9', 'rule_CC_241_2_5_1', '{ facts := [.isSecondOpinionPractitioner, .paidToProvideCareToRequester, .providesHealthOrPersonalCareAsPrimaryOccupation, .understandsNatureOfMaidRequest], ageYears := 18 }', 'false'),
    ('lift_CC_241_2_6_pos_1', 'rule_CC_241_2_6', '{ facts := [] }', 'true'),
    ('lift_CC_241_2_6_neg_2', 'rule_CC_241_2_6', '{ facts := [.practitionerIsMentorOrSupervisorOfOther] }', 'false'),
    ('lift_CC_241_2_6_neg_3', 'rule_CC_241_2_6', '{ facts := [.practitionerKnowsOrBelievesNonStandardBenefitFromDeath] }', 'false'),
    ('lift_CC_241_2_6_neg_4', 'rule_CC_241_2_6', '{ facts := [.practitionerConnectedAffectingObjectivity] }', 'false'),
    ('lift_CC_241_2_7_pos_1', 'rule_CC_241_2_7', '{ facts := [.practitionerProvidesMaidToPerson] }', 'true'),
    ('lift_CC_241_2_7_neg_2', 'rule_CC_241_2_7', '{ facts := [] }', 'false'),
    ('lift_CC_241_2_8_pos_1', 'rule_CC_241_2_8', '{ facts := [.beforeAnyPharmacistDispensesSubstance, .practitionerPrescribesOrObtainsSubstanceForMaid] }', 'true'),
    ('lift_CC_241_2_8_neg_2', 'rule_CC_241_2_8', '{ facts := [.beforeAnyPharmacistDispensesSubstance] }', 'false'),
    ('lift_CC_241_2_8_neg_3', 'rule_CC_241_2_8', '{ facts := [.practitionerPrescribesOrObtainsSubstanceForMaid] }', 'false'),
    ('lift_CC_241_3_SAFE_pos_1', 'rule_CC_241_3_SAFE', '{ facts := [.knowinglyFailsNonWaivableSafeguardOrS241_2_8, .practitionerProvidesMaidToPerson] }', 'true'),
    ('lift_CC_241_3_SAFE_neg_2', 'rule_CC_241_3_SAFE', '{ facts := [.knowinglyFailsNonWaivableSafeguardOrS241_2_8] }', 'false'),
    ('lift_CC_241_3_SAFE_neg_3', 'rule_CC_241_3_SAFE', '{ facts := [.finalConsentWaiverS241_2_3_2Applies, .knowinglyFailsS241_2_3_h, .practitionerProvidesMaidToPerson] }', 'false'),
    ('lift_CC_241_3_SAFE_pos_4', 'rule_CC_241_3_SAFE', '{ facts := [.knowinglyFailsS241_2_3_h, .practitionerProvidesMaidToPerson] }', 'true'),
    ('lift_CC_241_3_SAFE_neg_5', 'rule_CC_241_3_SAFE', '{ facts := [.practitionerProvidesMaidToPerson] }', 'false'),
    ('lift_CC_241_31_1_pos_1', 'rule_CC_241_31_1', '{ facts := [.practitionerCarriesOutS241_2_1Assessment] }', 'true'),
    ('lift_CC_241_31_1_neg_2', 'rule_CC_241_31_1', '{ facts := [] }', 'false'),
    ('lift_CC_241_31_1_pos_3', 'rule_CC_241_31_1', '{ facts := [.practitionerReceivesWrittenMaidRequest] }', 'true'),
    ('lift_CC_241_31_1_neg_4', 'rule_CC_241_31_1', '{ facts := [.exemptedUnderS241_31_3Regulations, .practitionerCarriesOutS241_2_1Assessment] }', 'false'),
    ('lift_CC_241_31_1_1_pos_1', 'rule_CC_241_31_1_1', '{ facts := [.responsibleForPreliminaryS241_2_1Assessments] }', 'true'),
    ('lift_CC_241_31_1_1_neg_2', 'rule_CC_241_31_1_1', '{ facts := [] }', 'false'),
    ('lift_CC_241_31_1_1_neg_3', 'rule_CC_241_31_1_1', '{ facts := [.exemptedUnderS241_31_3Regulations, .responsibleForPreliminaryS241_2_1Assessments] }', 'false'),
    ('lift_CC_241_31_2_pos_1', 'rule_CC_241_31_2', '{ facts := [.pharmacistDispensesSubstanceInConnectionWithMaid] }', 'true'),
    ('lift_CC_241_31_2_neg_2', 'rule_CC_241_31_2', '{ facts := [] }', 'false'),
    ('lift_CC_241_31_2_pos_3', 'rule_CC_241_31_2', '{ facts := [.pharmacyTechnicianDispensesSubstanceToAidPractitionerMaid] }', 'true'),
    ('lift_CC_241_31_2_neg_4', 'rule_CC_241_31_2', '{ facts := [.exemptedUnderS241_31_3Regulations, .pharmacistDispensesSubstanceInConnectionWithMaid] }', 'false'),
    ('lift_CC_241_31_3_pos_1', 'rule_CC_241_31_3', '{ facts := [.ministerConsidersRegulationsNecessary, .regsCoverClassExemptionsFromS241_31_1_To_2, .regsCoverDisposal, .regsCoverMonitoringProvisionAndCollection, .regsCoverProtectionPublicationAndDisclosure, .regsCoverUseAnalysisAndInterpretation] }', 'true'),
    ('lift_CC_241_31_3_neg_2', 'rule_CC_241_31_3', '{ facts := [.regsCoverClassExemptionsFromS241_31_1_To_2, .regsCoverDisposal, .regsCoverMonitoringProvisionAndCollection, .regsCoverProtectionPublicationAndDisclosure, .regsCoverUseAnalysisAndInterpretation] }', 'false'),
    ('lift_CC_241_31_3_neg_3', 'rule_CC_241_31_3', '{ facts := [.ministerConsidersRegulationsNecessary, .regsCoverClassExemptionsFromS241_31_1_To_2, .regsCoverMonitoringProvisionAndCollection, .regsCoverProtectionPublicationAndDisclosure, .regsCoverUseAnalysisAndInterpretation] }', 'false'),
    ('lift_CC_241_31_3_neg_4', 'rule_CC_241_31_3', '{ facts := [.ministerConsidersRegulationsNecessary, .regsCoverClassExemptionsFromS241_31_1_To_2, .regsCoverDisposal, .regsCoverProtectionPublicationAndDisclosure, .regsCoverUseAnalysisAndInterpretation] }', 'false'),
    ('lift_CC_241_31_3_neg_5', 'rule_CC_241_31_3', '{ facts := [.ministerConsidersRegulationsNecessary, .regsCoverClassExemptionsFromS241_31_1_To_2, .regsCoverDisposal, .regsCoverMonitoringProvisionAndCollection, .regsCoverProtectionPublicationAndDisclosure] }', 'false'),
    ('lift_CC_241_31_3_neg_6', 'rule_CC_241_31_3', '{ facts := [.ministerConsidersRegulationsNecessary, .regsCoverClassExemptionsFromS241_31_1_To_2, .regsCoverDisposal, .regsCoverMonitoringProvisionAndCollection, .regsCoverUseAnalysisAndInterpretation] }', 'false'),
    ('lift_CC_241_31_3_neg_7', 'rule_CC_241_31_3', '{ facts := [.ministerConsidersRegulationsNecessary, .regsCoverDisposal, .regsCoverMonitoringProvisionAndCollection, .regsCoverProtectionPublicationAndDisclosure, .regsCoverUseAnalysisAndInterpretation] }', 'false'),
    ('lift_CC_241_31_3_1_pos_1', 'rule_CC_241_31_3_1', '{ facts := [.guidelinesConcernDeathCertificatesWhereMaidProvided, .ministerConsultedProvincialHealthRepresentatives] }', 'true'),
    ('lift_CC_241_31_3_1_neg_2', 'rule_CC_241_31_3_1', '{ facts := [.guidelinesConcernDeathCertificatesWhereMaidProvided] }', 'false'),
    ('lift_CC_241_31_3_1_neg_3', 'rule_CC_241_31_3_1', '{ facts := [.ministerConsultedProvincialHealthRepresentatives] }', 'false'),
    ('lift_CC_241_31_4_pos_1', 'rule_CC_241_31_4', '{ facts := [.practitionerKnowinglyFailsS241_31_1] }', 'true'),
    ('lift_CC_241_31_4_neg_2', 'rule_CC_241_31_4', '{ facts := [] }', 'false'),
    ('lift_CC_241_31_4_pos_3', 'rule_CC_241_31_4', '{ facts := [.preliminaryAssessorKnowinglyFailsS241_31_1_1] }', 'true'),
    ('lift_CC_241_31_4_pos_4', 'rule_CC_241_31_4', '{ facts := [.pharmacistOrTechKnowinglyFailsS241_31_2] }', 'true'),
    ('lift_CC_241_31_5_pos_1', 'rule_CC_241_31_5', '{ facts := [.knowinglyContravenesS241_31_3Regulations] }', 'true'),
    ('lift_CC_241_31_5_neg_2', 'rule_CC_241_31_5', '{ facts := [] }', 'false'),
    ('lift_CC_241_31_6_pos_1', 'rule_CC_241_31_6', '{ facts := [.consultationWithDisabilitiesMinisterAppropriate, .ministerPerformingS241_31_3FunctionsOrDuties] }', 'true'),
    ('lift_CC_241_31_6_neg_2', 'rule_CC_241_31_6', '{ facts := [.consultationWithDisabilitiesMinisterAppropriate] }', 'false'),
    ('lift_CC_241_31_6_neg_3', 'rule_CC_241_31_6', '{ facts := [.ministerPerformingS241_31_3FunctionsOrDuties] }', 'false'),
    ('lift_CC_241_4_1_pos_1', 'rule_CC_241_4_1', '{ facts := [.commitsForgeryInRelationToMaidRequest] }', 'true'),
    ('lift_CC_241_4_1_neg_2', 'rule_CC_241_4_1', '{ facts := [] }', 'false'),
    ('lift_CC_241_4_2_pos_1', 'rule_CC_241_4_2', '{ facts := [.destroysDocumentRelatingToMaidRequest, .intendsInterfereWithAccessToMaid] }', 'true'),
    ('lift_CC_241_4_2_neg_2', 'rule_CC_241_4_2', '{ facts := [.intendsInterfereWithAccessToMaid] }', 'false'),
    ('lift_CC_241_4_2_pos_3', 'rule_CC_241_4_2', '{ facts := [.destroysDocumentRelatingToMaidRequest, .intendsInterfereWithInvokingMaidExemption] }', 'true'),
    ('lift_CC_241_4_2_neg_4', 'rule_CC_241_4_2', '{ facts := [.destroysDocumentRelatingToMaidRequest] }', 'false'),
    ('lift_CC_241_4_2_pos_5', 'rule_CC_241_4_2', '{ facts := [.destroysDocumentRelatingToMaidRequest, .intendsInterfereWithLawfulAssessment] }', 'true'),
    ('lift_CC_241_4_2_pos_6', 'rule_CC_241_4_2', '{ facts := [.destroysDocumentRelatingToMaidRequest, .intendsInterfereWithS241_31InfoProvision] }', 'true'),
    ('lift_CC_241_4_3_pos_1', 'rule_CC_241_4_3', '{ facts := [.committedOffence241_4_1] }', 'true'),
    ('lift_CC_241_4_3_neg_2', 'rule_CC_241_4_3', '{ facts := [] }', 'false'),
    ('lift_CC_241_4_3_pos_3', 'rule_CC_241_4_3', '{ facts := [.committedOffence241_4_2] }', 'true'),
    ('lift_CC_242_pos_1', 'rule_CC_242', '{ facts := [.childPermanentlyInjuredAsResultOfFailure, .failsToProvideReasonableDeliveryAssistance, .intendsChildShallNotLive, .isFemalePregnantAndAboutToBeDelivered] }', 'true'),
    ('lift_CC_242_neg_2', 'rule_CC_242', '{ facts := [.childPermanentlyInjuredAsResultOfFailure, .failsToProvideReasonableDeliveryAssistance, .intendsChildShallNotLive] }', 'false'),
    ('lift_CC_242_neg_3', 'rule_CC_242', '{ facts := [.childPermanentlyInjuredAsResultOfFailure, .failsToProvideReasonableDeliveryAssistance, .isFemalePregnantAndAboutToBeDelivered] }', 'false'),
    ('lift_CC_242_pos_4', 'rule_CC_242', '{ facts := [.childDiesNearBirthAsResultOfFailure, .failsToProvideReasonableDeliveryAssistance, .intendsToConcealBirthOfChild, .isFemalePregnantAndAboutToBeDelivered] }', 'true'),
    ('lift_CC_242_neg_5', 'rule_CC_242', '{ facts := [.childPermanentlyInjuredAsResultOfFailure, .intendsChildShallNotLive, .isFemalePregnantAndAboutToBeDelivered] }', 'false'),
    ('lift_CC_242_neg_6', 'rule_CC_242', '{ facts := [.failsToProvideReasonableDeliveryAssistance, .intendsChildShallNotLive, .isFemalePregnantAndAboutToBeDelivered] }', 'false'),
    ('lift_CC_243_pos_1', 'rule_CC_243', '{ facts := [.disposesOfDeadBodyOfChild, .intendsToConcealMotherDeliveredOfChild] }', 'true'),
    ('lift_CC_243_neg_2', 'rule_CC_243', '{ facts := [.intendsToConcealMotherDeliveredOfChild] }', 'false'),
    ('lift_CC_243_neg_3', 'rule_CC_243', '{ facts := [.disposesOfDeadBodyOfChild] }', 'false'),
]

STRUCTURAL_THEOREMS = [
    (
        "all_conditional_rules_lifted",
        "(rules.filter (fun r => !r.conditions.isEmpty && r.ccMaidCond.isNone)).isEmpty = true",
        "by decide",
    ),
    (
        "track1_and_track2_mutually_exclusive",
        "∀ c : CcMaidCase, !(evalRuleCcMaidCond rule_CC_241_2_3_a c && evalRuleCcMaidCond rule_CC_241_2_3_1_a c)",
        "by intro c; dsimp only [evalRuleCcMaidCond, rule_CC_241_2_3_a, rule_CC_241_2_3_1_a, evalCcMaidCond]; cases c.facts.contains .naturalDeathReasonablyForeseeable <;> cases c.facts.contains .beforeProvidingMaid <;> decide",
    ),
    (
        "s241_2_1_requires_age_18_exact_boundary",
        "evalRuleCcMaidCond rule_CC_241_2_1 { facts := [.eligibleForCanadianGovFundedHealthServicesOrWaitingPeriod, .capableOfHealthDecisions, .hasGrievousAndIrremediableMedicalCondition, .madeVoluntaryRequestFreeOfExternalPressure, .givesInformedConsentAfterSufferingReliefAndPalliativeInfo], ageYears := 17 } = false ∧ evalRuleCcMaidCond rule_CC_241_2_1 { facts := [.eligibleForCanadianGovFundedHealthServicesOrWaitingPeriod, .capableOfHealthDecisions, .hasGrievousAndIrremediableMedicalCondition, .madeVoluntaryRequestFreeOfExternalPressure, .givesInformedConsentAfterSufferingReliefAndPalliativeInfo], ageYears := 18 } = true",
        "by decide",
    ),
    (
        "s241_2_2_1_mental_illness_excludes_gimc",
        "∀ c : CcMaidCase, c.facts.contains .conditionIsMentalIllnessOnly = true → evalRuleCcMaidCond rule_CC_241_2_2 c = false",
        "by intro c h; dsimp only [evalRuleCcMaidCond, rule_CC_241_2_2, evalCcMaidCond]; rw [h]; cases c.facts.contains .hasSeriousAndIncurableIllnessDiseaseOrDisability <;> rfl",
    ),
    (
        "s241_2_3_1_i_90_clear_days_boundary",
        "evalRuleCcMaidCond rule_CC_241_2_3_1_i { facts := [.beforeProvidingMaid], clearDaysSinceFirstAssessment := 89 } = false ∧ evalRuleCcMaidCond rule_CC_241_2_3_1_i { facts := [.beforeProvidingMaid], clearDaysSinceFirstAssessment := 90 } = true",
        "by decide",
    ),
    (
        "s241_2_3_1_i_imminent_capacity_loss_shortens_period",
        "evalRuleCcMaidCond rule_CC_241_2_3_1_i { facts := [.beforeProvidingMaid, .assessmentsCompleted, .bothPractitionersOpineCapacityLossImminent, .firstPractitionerConsidersShorterPeriodAppropriate], clearDaysSinceFirstAssessment := 10 } = true",
        "by decide",
    ),
    (
        "s241_2_3_3_involuntary_response_does_not_invalidate_waiver",
        "∀ c : CcMaidCase, c.facts.contains .wordsSoundsGesturesInvoluntaryResponseToContact = true → evalRuleCcMaidCond rule_CC_241_2_3_4 c = false",
        "by intro c h; dsimp only [evalRuleCcMaidCond, rule_CC_241_2_3_4, evalCcMaidCond]; rw [h]; cases c.facts.contains .demonstratesRefusalOrResistanceByWordsSoundsOrGestures <;> rfl",
    ),
    (
        "s241_2_3_4_voluntary_refusal_blocks_waiver",
        "∀ c : CcMaidCase, c.facts.contains .demonstratesRefusalOrResistanceByWordsSoundsOrGestures = true → c.facts.contains .wordsSoundsGesturesInvoluntaryResponseToContact = false → evalRuleCcMaidCond rule_CC_241_2_3_2 c = false",
        "by intro c h1 h2; dsimp only [evalRuleCcMaidCond, rule_CC_241_2_3_2, evalCcMaidCond]; rw [h1, h2]; simp",
    ),
    (
        "s241_2_5_1_rescues_paid_caregiver_but_excludes_practitioners",
        "(evalRuleCcMaidCond rule_CC_241_2_5 { facts := [.understandsNatureOfMaidRequest, .directlyProvidesPersonalCareToRequester, .providesHealthOrPersonalCareAsPrimaryOccupation, .paidToProvideCareToRequester], ageYears := 18 } = false ∧ evalRuleCcMaidCond rule_CC_241_2_5_1 { facts := [.understandsNatureOfMaidRequest, .directlyProvidesPersonalCareToRequester, .providesHealthOrPersonalCareAsPrimaryOccupation, .paidToProvideCareToRequester], ageYears := 18 } = true) ∧ (∀ c : CcMaidCase, (c.facts.contains .isProvidingMaidPractitioner = true ∨ c.facts.contains .isSecondOpinionPractitioner = true) → evalRuleCcMaidCond rule_CC_241_2_5_1 c = false)",
        "by refine ⟨by decide, ?_⟩; intro c h; dsimp only [evalRuleCcMaidCond, rule_CC_241_2_5_1, evalCcMaidCond]; rcases h with h | h <;> rw [h] <;> simp",
    ),
    (
        "s241_3_waiver_immunizes_only_s241_2_3_h",
        "evalRuleCcMaidCond rule_CC_241_3_SAFE { facts := [.practitionerProvidesMaidToPerson, .knowinglyFailsS241_2_3_h, .finalConsentWaiverS241_2_3_2Applies] } = false ∧ evalRuleCcMaidCond rule_CC_241_3_SAFE { facts := [.practitionerProvidesMaidToPerson, .knowinglyFailsS241_2_3_h] } = true ∧ evalRuleCcMaidCond rule_CC_241_3_SAFE { facts := [.practitionerProvidesMaidToPerson, .knowinglyFailsNonWaivableSafeguardOrS241_2_8, .finalConsentWaiverS241_2_3_2Applies] } = true",
        "by decide",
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
        "-- Generated by tools/rules_cc-maid-suicide-organs.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-maid-suicide-organs "
        "(ss. 240.1 to 243)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.MaidSuicideOrgans")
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
        if r["id"] in CC_MAID_CONDS:
            lines.append(f"    defLinks := [{links}],")
            lines.append(f"    ccMaidCond := some ({CC_MAID_CONDS[r['id']]}) }}")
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
            f"theorem {tname} : evalRuleCcMaidCond {rname} {case_lean} = {exp_lean} := by decide"
        )
    lines.append("")
    for tname, stmt, proof in STRUCTURAL_THEOREMS:
        lines.append(f"theorem {tname} : {stmt} := {proof}")
    lines.append("")
    lines.append("end CaLaw.Rules.MaidSuicideOrgans")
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
            # example "..., clear days"), and the number followed by that
            # unit must appear verbatim in the rule's quote.
            printed = f"{a[1]:,} " + a[0].rsplit(", ", 1)[-1]
            if a[2] != 1 or printed not in r["quote"]:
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
        f"{CHAPTER} cc-maid-suicide-organs: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered MaidSuicideOrgans.lean"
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
