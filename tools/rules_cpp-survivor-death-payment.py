#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
"""Rules block cpp-survivor-death-payment: Canada Pension Plan (C-8),
Part II, the payment sub-block of cpp-survivor-death: late
applications for a deceased child's or orphan's benefit, payment to
the estate and deemed receipt (s. 60(3) to (5)); payment of the death
benefit (s. 71); when the survivor's pension starts (s. 72),
continues and ends (s. 73); when the orphan's benefit starts
(s. 74(2)(b)), the two-contributor cap and the meaning of parent
(s. 74(3) and (3.1)); the presumption of decision-making
responsibility (s. 75(2)); and when the orphan's benefit ends and the
deemed orphan's benefit application (s. 76(2) and (3)). Third
sub-block of Steward's split on claim issue #943; claimed as issue
#1004 (no sizing trigger).

Statement hash: stmt-13410e81 (the cpp-survivor-death brief hash, from
claim issue #943, as carried by cpp-survivor-death-entitlement).
Claim issue: #1004.

No provision computes an amount from inputs; no rule carries a typed
formula. The ages, periods, the two-contributor cap and the 20%
parenting-time line are recorded in `amounts`, and the tool checks
that each number and its unit are printed in the rule's quote. Prose
conditions in `conditions` are recorded as marked debt under Design
Plan v2.

Marked gaps (definition closure): encoded in-block: parent
(s. 74(3.1)) and the s. 75(2) presumptions of decision-making
responsibility. Relied on by reference (landed blocks): contributor
and prescribed (cpp-contributions), provincial pension plan
(CPP-3-PPP), the survivor's pension, death benefit and orphan's
benefit entitlements (cpp-survivor-death-entitlement), and CPP-60-1,
CPP-60-2, CPP-74-1, CPP-74-2 (paragraph (a)), CPP-75-1 and CPP-76-1
(cpp-retirement and cpp-disability). Named gaps: survivor, survivor
with dependent children, orphan, dependent child, child and disabled
contributor's child (s. 42(1)); decision-making responsibility and
parenting time (s. 42(1), from the Divorce Act); estate; Minister;
disabled (s. 42(2)); the s. 62 limit on payment after approval; the
division of unadjusted pensionable earnings (ss. 55 to 55.3,
cpp-adjustments-admin); the repealed s. 2(1) definition of spouse
read by s. 73(2); "reasonable inquiries"; and the Canada Pension Plan
Regulations (prescribed persons, bodies, time interval and amount).

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/CppSurvivorDeathPayment.lean and
results/cpp-survivor-death-payment-rules.json.

Run: python3 tools/rules_cpp-survivor-death-payment.py
Then: lake env lean CaLaw/Rules/CppSurvivorDeathPayment.lean
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "C-8"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CppSurvivorDeathPayment.lean")
JSON_OUT = os.path.join(ROOT, "results", "cpp-survivor-death-payment-rules.json")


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

DMR = ["CPP-75-2-A", "CPP-75-2-B"]
NOT_BEFORE_12 = (
    "the benefit is not payable for any month earlier than the twelfth "
    "month preceding the month following the month in which the "
    "application was received"
)
S62 = (
    "Section 62 (outside this block, in the shared Part II payment "
    "machinery) limits payment after approval; this rule yields to it."
)

D1 = [
    # ---------------- s. 60(3) to (5): applications after death ----------------
    R(
        "CPP-60-3",
        "60(3)",
        "60",
        "permission",
        "the person or agency having decision-making responsibility for the "
        "deceased child or orphan at the time of the death, or, if there is "
        "none, any person or agency the Minister directs",
        "Where a disabled contributor's child's benefit or an orphan's "
        "benefit would have been payable to a child or orphan on an "
        "application made before the child's or orphan's death, and the "
        "child or orphan dies after 31 December 1977 before reaching 18 "
        "years of age with no application made, an application may be made "
        "within one year after the death by the person or agency having "
        "decision-making responsibility for the child or orphan at the time "
        "of the death or, if there is none, by any person or agency the "
        "Minister directs. The marginal note calls this an exception: it "
        "lets a different applicant apply, within one year, for a benefit "
        "the s. 60(2) estate rule (CPP-60-2, cpp-retirement) would "
        "otherwise govern; ss. 60(4) and (5) then apply to it." + DEBT,
        [
            "a disabled contributor's child's benefit would, if the "
            "application had been approved, have been payable to a child of "
            "a disabled contributor on an application made before the "
            "child's death, or an orphan's benefit would, if the application "
            "had been approved, have been payable to an orphan of a "
            "contributor on an application made before the orphan's death",
            "the child or orphan died after December 31, 1977, not having "
            "reached 18 years of age",
            "no application had been made at the time of the death",
            "the application is made within one year after the death",
            "the applicant is the person or agency having decision-making "
            "responsibility for the child or orphan at the time of the "
            "death or, if there was none, a person or agency the Minister "
            "directs",
        ],
        "If a disabled contributor’s child’s benefit would, if the "
        "application had been approved, have been payable to a child of a "
        "disabled contributor on application made prior to the death of the "
        "child or an orphan’s benefit would, if the application had been "
        "approved, have been payable to an orphan of a contributor on "
        "application made prior to the death of the orphan and the child or "
        "orphan dies after December 31, 1977, not having reached 18 years of "
        "age, and no application has been made at the time of the death of "
        "the child or orphan, an application may be made within one year "
        "after the death by the person or agency having decision-making "
        "responsibility in respect of the child or orphan at the time of the "
        "death or, if there is at that time no such person or agency, by any "
        "person or agency that the Minister may direct.",
        amounts=[
            ("age the child or orphan had not reached at death, years", 18, 1),
            ("time after the death to apply, year", 1, 1),
        ],
        defLinks=DMR,
    ),
    R(
        "CPP-60-4",
        "60(4)",
        "60",
        "duty",
        "the Minister",
        "Where an application is made under s. 60(2) or (3), a benefit that "
        "would have been payable to the deceased person referred to in "
        "s. 60(2), or to the deceased child or orphan referred to in "
        "s. 60(3), must be paid to the estate or to a person prescribed by "
        "regulation (Canada Pension Plan Regulations, a named gap). The "
        "text is passive; the Minister is named as the payer, as in "
        "s. 71(1)." + DEBT,
        [
            "an application is made under subsection 60(2) or (3)",
            "the benefit would have been payable to the deceased person "
            "referred to in subsection 60(2) or to the deceased child or "
            "orphan referred to in subsection 60(3)",
        ],
        "Where an application is made pursuant to subsection (2) or (3), a "
        "benefit that would have been payable to a deceased person referred "
        "to in subsection (2) or a deceased child or orphan referred to in "
        "subsection (3) shall be paid to the estate or such person as may be "
        "prescribed by regulation.",
    ),
    R(
        "CPP-60-5-A",
        "60(5)(a)",
        "60",
        "definition",
        "the Act",
        "An application made under s. 60(2) or (3) is deemed to have been "
        "received on the date of the death of a person who, before the "
        "death, would have been entitled, on approval of an application, to "
        "payment of a benefit under the Act." + DEBT,
        [
            "the application is made under subsection 60(2) or (3)",
            "the deceased person would, before the death, have been entitled "
            "on approval of an application to payment of a benefit under "
            "the Act",
        ],
        "Any application made pursuant to subsection (2) or (3) is deemed to "
        "have been received (a) on the date of the death of a person who, "
        "prior to his death, would have been entitled, on approval of an "
        "application, to payment of a benefit under this Act; or",
        overrides=[
            E(
                "deeming",
                "the date of receipt of an application made under "
                "subsection 60(2) or (3)",
                "is deemed to have been received",
                "Deems the date of receipt; the date then feeds the "
                "commencement rules (for example the twelve-month limit in "
                "ss. 72 and 74(2)). Deeming edges are never marked encoded.",
            )
        ],
    ),
    R(
        "CPP-60-5-B",
        "60(5)(b)",
        "60",
        "definition",
        "the Act",
        "An application made under s. 60(2) or (3) is deemed to have been "
        "received on the date of the death of a child or orphan referred to "
        "in s. 60(3), if the person or agency having decision-making "
        "responsibility for the child or orphan did not apply before the "
        "death." + DEBT,
        [
            "the application is made under subsection 60(2) or (3)",
            "the deceased is a child or orphan referred to in subsection "
            "60(3)",
            "the person or agency having decision-making responsibility for "
            "the child or orphan did not make an application before the "
            "death",
        ],
        "(b) on the date of the death of a child or an orphan referred to in "
        "subsection (3) if the person or agency having decision-making "
        "responsibility in respect of the child or orphan did not make an "
        "application prior to the death of the child or orphan.",
        overrides=[
            E(
                "deeming",
                "the date of receipt of an application made under "
                "subsection 60(2) or (3)",
                "is deemed to have been received",
                "Deems the date of receipt for a deceased child or orphan. "
                "Deeming edges are never marked encoded.",
            )
        ],
        defLinks=DMR,
    ),
    # ---------------- s. 71: payment of the death benefit ----------------
    R(
        "CPP-71-1",
        "71(1)",
        "71",
        "duty",
        "the Minister",
        "Where payment of a death benefit is approved, the Minister must pay "
        "the death benefit to the estate of the contributor, except as "
        "provided in s. 71(2) and (3)." + DEBT,
        ["payment of a death benefit is approved"],
        "Where payment of a death benefit is approved, the Minister shall, "
        "except as provided in subsections (2) and (3), pay the death "
        "benefit to the estate of the contributor.",
        overrides=[
            E(
                "exception",
                "71(2)",
                "except as provided in subsections (2) and (3)",
                "The Minister's power to direct payment to a prescribed "
                "person or body displaces payment to the estate.",
            ),
            E(
                "exception",
                "71(3)",
                "except as provided in subsections (2) and (3)",
                "Once paid under s. 71(2), the Minister is not liable to pay "
                "again, including to the estate.",
            ),
        ],
    ),
    R(
        "CPP-71-2",
        "71(2)",
        "71",
        "power",
        "the Minister",
        "The Minister may direct payment of a death benefit, in whole or in "
        "part, to a person or body prescribed by regulation where (a) the "
        "Minister is satisfied, after making reasonable inquiries, that "
        "there is no estate; (b) the estate has not applied for the death "
        "benefit within the prescribed time interval after the "
        "contributor's death; or (c) the contributor died before 1 January "
        "2019 and the death benefit is less than the prescribed amount. Any "
        "one of the three is enough." + DEBT,
        [
            "payment of a death benefit is approved (implied by s. 71(1), to "
            "which s. 71(2) is the exception)",
            "one of: (a) the Minister is satisfied, after making reasonable "
            "inquiries, that there is no estate; (b) the estate has not "
            "applied for the death benefit within the prescribed time "
            "interval following the contributor's death; or (c) the "
            "contributor died before January 1, 2019 and the amount of the "
            "death benefit is less than the prescribed amount",
            "the payee is a person or body prescribed by regulation",
        ],
        "The Minister may direct payment of a death benefit in whole or in "
        "part to such person or body as is prescribed where (a) he is "
        "satisfied, after making reasonable inquiries, that there is no "
        "estate; (b) the estate has not applied for the death benefit within "
        "the prescribed time interval following the contributor’s death; or "
        "(c) if the contributor’s death occurs before January 1, 2019, the "
        "amount of the death benefit is less than the prescribed amount.",
    ),
    R(
        "CPP-71-3",
        "71(3)",
        "71",
        "exemption",
        "the Minister",
        "Where a payment has been made under s. 71(2), the Minister is not "
        "liable to make that payment to any later applicant." + DEBT,
        ["a payment of the death benefit has been made under subsection "
         "71(2)",
         "the claim is by an applicant after that payment"],
        "Where a payment has been made pursuant to subsection (2), the "
        "Minister is not liable to make that payment to any subsequent "
        "applicant.",
    ),
    # ---------------- s. 72: start of the survivor's pension ----------------
    R(
        "CPP-72-A",
        "72(a)",
        "72",
        "definition",
        "the Act",
        "Subject to s. 62, where payment of a survivor's pension is approved "
        "and s. 44(1)(d)(i) applies, the pension is payable for each month "
        "beginning with the month after the month in which (i) the "
        "contributor died, for a survivor who at the contributor's death had "
        "reached 35 years of age or was a survivor with dependent children; "
        "(ii) the survivor became a survivor under 65 years of age who is "
        "disabled, for any other survivor; or (iii) the survivor reached 65 "
        "years of age, for a survivor described in neither (i) nor (ii). In "
        "no case is the pension payable for a month earlier than the twelfth "
        "month before the month after the month in which the application "
        "was received; those closing words govern both paragraphs and are "
        "quoted on CPP-72-B." + DEBT,
        [
            "payment of a survivor's pension is approved",
            "subparagraph 44(1)(d)(i) applies",
            "the starting month is the month following the month in which: "
            "the contributor died, if the survivor had reached 35 years of "
            "age at the contributor's death or was a survivor with dependent "
            "children; otherwise, the survivor became a survivor who, not "
            "having reached 65 years of age, is disabled; otherwise, the "
            "survivor reached 65 years of age",
            NOT_BEFORE_12.replace("benefit", "pension"),
        ],
        "Subject to section 62, if payment of a survivor’s pension is "
        "approved, the pension is payable for each month commencing with, "
        "(a) if subparagraph 44(1)(d)(i) applies, the month following the "
        "month in which (i) the contributor died, in the case of a survivor "
        "who at the time of the death of the contributor had reached 35 "
        "years of age or was a survivor with dependent children, (ii) the "
        "survivor became a survivor who, not having reached 65 years of age, "
        "is disabled, in the case of a survivor other than a survivor "
        "described in subparagraph (i), or (iii) the survivor reached 65 "
        "years of age, in the case of a survivor other than a survivor "
        "described in subparagraph (i) or (ii); or",
        overrides=[E("subjectTo", "62", "Subject to section 62", S62)],
        amounts=[
            ("age reached at the contributor's death, years", 35, 1),
            ("age before which a disabled survivor qualifies, and age at which any other survivor starts, years", 65, 1),
        ],
    ),
    R(
        "CPP-72-B",
        "72(b)",
        "72",
        "definition",
        "the Act",
        "Subject to s. 62, where payment of a survivor's pension is approved "
        "and s. 44(1)(d)(ii) applies, the pension is payable for each month "
        "beginning with the month after the month in which the contributor "
        "died, but in no case for a month earlier than the twelfth month "
        "before the month after the month in which the application was "
        "received." + DEBT,
        [
            "payment of a survivor's pension is approved",
            "subparagraph 44(1)(d)(ii) applies",
            NOT_BEFORE_12.replace("benefit", "pension"),
        ],
        "(b) if subparagraph 44(1)(d)(ii) applies, the month following the "
        "month in which the contributor died. However, in no case is the "
        "pension payable earlier than for the twelfth-month preceding the "
        "month following the month in which the application was received.",
        overrides=[E("subjectTo", "62", "Subject to section 62", S62)],
    ),
    # ---------------- s. 73: duration of the survivor's pension ----------------
    R(
        "CPP-73-1",
        "73(1)",
        "73",
        "definition",
        "the Act",
        "Subject to the Act, a survivor's pension continues to be paid during "
        "the lifetime of the beneficiary and ends with the payment for the "
        "month in which the beneficiary dies. Section 73(3) is the "
        "exception within this block." + DEBT,
        ["a survivor's pension is payable to the beneficiary"],
        "Subject to this Act, a survivor’s pension shall continue to be paid "
        "during the lifetime of the beneficiary, and shall cease with the "
        "payment for the month in which the beneficiary dies.",
        overrides=[
            E(
                "subjectTo",
                "this Act",
                "Subject to this Act",
                "General subjection to the rest of the Act, not to a single "
                "provision. Inside this block, s. 73(3) ends the pension "
                "earlier and carries its own notwithstanding edge to "
                "s. 73(1).",
            )
        ],
    ),
    R(
        "CPP-73-2",
        "73(2)",
        "73",
        "saving",
        "the Act",
        "Where a contributor died on or after 1 January 1998 but before "
        "s. 73(2) came into force (31 July 2000), and a survivor's pension "
        "was payable immediately before then to a survivor who had been "
        "married to the contributor at the death, approving a survivor's "
        "pension for the same death to a survivor who was the contributor's "
        "common-law partner at the death (and was not a person described in "
        "subparagraph (a)(ii) of the s. 2(1) definition of spouse as it then "
        "read, a named gap) does not affect the married survivor's right to "
        "keep receiving the pension under s. 73(1)." + DEBT,
        [
            "the contributor died on or after January 1, 1998 but before "
            "subsection 73(2) came into force",
            "a survivor's pension was, immediately before that coming into "
            "force, payable to a survivor who had been married to the "
            "contributor at the time of the contributor's death",
            "payment of a survivor's pension for the same death is approved "
            "to a survivor who was the contributor's common-law partner at "
            "the time of the death and was not a person described in "
            "subparagraph (a)(ii) of the definition spouse in subsection "
            "2(1) as that definition read at that time",
        ],
        "If (a) a contributor died on or after January 1, 1998 but before "
        "the coming into force of this subsection, and (b) a survivor’s "
        "pension was, immediately before that coming into force, payable to "
        "a survivor who had been married to the contributor at the time of "
        "the contributor’s death, the approval of payment of a survivor’s "
        "pension, in respect of that contributor’s death, to a survivor who "
        "was the contributor’s common-law partner at the time of the "
        "contributor’s death and was not a person described in subparagraph "
        "(a)(ii) of the definition spouse in subsection 2(1) as that "
        "definition read at that time, does not affect the right of the "
        "survivor referred to in paragraph (b) to continue to receive the "
        "survivor’s pension in accordance with subsection (1).",
        overrides=[
            E(
                "exception",
                "73(1)",
                "does not affect the right of the survivor referred to in "
                "paragraph (b) to continue to receive the survivor’s pension "
                "in accordance with subsection (1)",
                "Saving: approving a survivor's pension to the common-law "
                "partner for the same death does not end the married "
                "survivor's right under s. 73(1) to keep receiving the "
                "pension.",
            )
        ],
    ),
    R(
        "CPP-73-3",
        "73(3)",
        "73",
        "definition",
        "the Act",
        "Despite s. 73(1), a survivor's pension ends with the payment for "
        "the month of the effective date of the approval of a division of "
        "unadjusted pensionable earnings between the survivor and the "
        "contributor under s. 55.1(1)(b) (cpp-adjustments-admin, a named "
        "gap), unless at the contributor's death the survivor had been "
        "cohabiting with the contributor in a new conjugal relationship for "
        "a continuous period of at least one year." + DEBT,
        [
            "a division of unadjusted pensionable earnings between the "
            "survivor and the contributor is approved under paragraph "
            "55.1(1)(b)",
            "at the time of the contributor's death the survivor had not "
            "been cohabiting with the contributor in a new conjugal "
            "relationship for a continuous period of at least one year",
        ],
        "Despite subsection (1), a survivor’s pension shall cease with the "
        "payment for the month of the effective date of the approval of a "
        "division of unadjusted pensionable earnings between the survivor "
        "and the contributor under paragraph 55.1(1)(b) unless, at the time "
        "of the contributor’s death, the survivor had been cohabiting with "
        "the contributor in a new conjugal relationship for a continuous "
        "period of at least one year.",
        overrides=[
            E(
                "notwithstanding",
                "73(1)",
                "Despite subsection (1)",
                "Ends the pension before the beneficiary's death on a "
                "division of unadjusted pensionable earnings.",
            )
        ],
        amounts=[("continuous cohabitation period, year", 1, 1)],
    ),
    # ---------------- s. 74(2)(b), (3), (3.1) ----------------
    R(
        "CPP-74-2-B",
        "74(2)(b)",
        "74",
        "definition",
        "the Act",
        "Subject to s. 62, where payment of an orphan's benefit in respect of "
        "a contributor is approved, the benefit is payable for each month "
        "beginning with the later of (i) the month after the month in which "
        "the contributor died and (ii) the month after the month in which "
        "the child was born, but in no case earlier than the twelfth month "
        "before the month after the month in which the application was "
        "received. Paragraph (a), the disabled contributor's child's "
        "benefit, is CPP-74-2 in cpp-disability." + DEBT,
        [
            "payment of an orphan's benefit in respect of a contributor is "
            "approved",
            "the starting month is the later of the month following the "
            "month in which the contributor died and the month next "
            "following the month in which the child was born",
            NOT_BEFORE_12,
        ],
        "(b) in the case of an orphan’s benefit, the later of (i) the month "
        "following the month in which the contributor died, and (ii) the "
        "month next following the month in which the child was born, but in "
        "no case earlier than the twelfth month preceding the month "
        "following the month in which the application was received.",
        overrides=[E("subjectTo", "62", "Subject to section 62", S62)],
    ),
    R(
        "CPP-74-3",
        "74(3)",
        "74",
        "prohibition",
        "the Minister",
        "Once a disabled contributor's child's benefit or an orphan's "
        "benefit has become payable to a person under the Act or a "
        "provincial pension plan in respect of a contributor, no disabled "
        "contributor's child's benefit or orphan's benefit is payable to "
        "that person under the Act in respect of any other contributor, "
        "except another parent of that person; and in no case is such a "
        "benefit paid to that person in respect of more than two "
        "contributors." + DEBT,
        [
            "a disabled contributor's child's benefit or an orphan's benefit "
            "has become payable to the person under the Act or under a "
            "provincial pension plan in respect of a contributor",
            "the benefit claimed is in respect of another contributor who is "
            "not another parent of the person, or would make more than two "
            "contributors in respect of whom such a benefit is paid to the "
            "person",
        ],
        "Where a disabled contributor’s child’s benefit has become payable "
        "to a child under this Act or under a provincial pension plan in "
        "respect of any contributor thereunder or an orphan’s benefit has "
        "become payable to an orphan under this Act or under a provincial "
        "pension plan in respect of any contributor thereunder, no disabled "
        "contributor’s child’s benefit or orphan’s benefit is payable to "
        "that person under this Act in respect of any other such contributor "
        "except another parent of that person, and in no case shall such a "
        "benefit be paid to that person in respect of more than two "
        "contributors.",
        amounts=[("most contributors for whom such a benefit is paid, contributors", 2, 1)],
        defLinks=["CPP-74-3.1"],
    ),
    R(
        "CPP-74-3.1",
        "74(3.1)",
        "74",
        "definition",
        "the Act",
        "In s. 74(3), parent has the reciprocal meaning to that of child "
        "(s. 42(1), a named gap): a person is a parent of a child if the "
        "child is their child." + DEBT,
        [],
        "In subsection (3), parent has the reciprocal meaning to that of "
        "“child”.",
    ),
    # ---------------- s. 75(2): presumed decision-making responsibility ----------------
    R(
        "CPP-75-2-A",
        "75(2)(a)",
        "75",
        "definition",
        "the Act",
        "For the purposes of Part II, in the absence of evidence to the "
        "contrary, the contributor is presumed to have decision-making "
        "responsibility for a disabled contributor's child, unless the "
        "contributor has less than 20% of the parenting time for the "
        "child." + DEBT,
        [
            "there is no evidence to the contrary",
            "the child is a disabled contributor's child of the contributor",
            "the contributor does not have less than 20% of the parenting "
            "time in respect of the child",
        ],
        "For the purposes of this Part, in the absence of any evidence to "
        "the contrary, the following person is presumed to have "
        "decision-making responsibility for the child or orphan, as the case "
        "may be: (a) the contributor, in relation to a disabled "
        "contributor’s child, except if the contributor has less than 20% of "
        "the parenting time in respect of the child; and",
        amounts=[("parenting-time line below which the presumption does not apply, %", 20, 1)],
    ),
    R(
        "CPP-75-2-B",
        "75(2)(b)",
        "75",
        "definition",
        "the Act",
        "For the purposes of Part II, in the absence of evidence to the "
        "contrary, the survivor of the contributor, if any, is presumed to "
        "have decision-making responsibility for an orphan of the "
        "contributor, unless the survivor has less than 20% of the "
        "parenting time for the orphan." + DEBT,
        [
            "there is no evidence to the contrary",
            "the contributor has a survivor and the child is an orphan of "
            "the contributor",
            "the survivor does not have less than 20% of the parenting time "
            "in respect of the orphan",
        ],
        "(b) the survivor, if any, of the contributor, in relation to an "
        "orphan, except if the survivor has less than 20% of the parenting "
        "time in respect of the orphan.",
        amounts=[("parenting-time line below which the presumption does not apply, %", 20, 1)],
    ),
    # ---------------- s. 76(2) and (3) ----------------
    R(
        "CPP-76-2",
        "76(2)",
        "76",
        "definition",
        "the Act",
        "An orphan's benefit ceases to be payable with the payment for the "
        "month in which the child ceases to be a dependent child (s. 42(1), "
        "a named gap) or dies." + DEBT,
        ["an orphan's benefit is payable",
         "the child ceases to be a dependent child or dies in that month"],
        "An orphan’s benefit ceases to be payable with the payment for the "
        "month in which the child ceases to be a dependent child or dies.",
    ),
    R(
        "CPP-76-3",
        "76(3)",
        "76",
        "definition",
        "the Act",
        "Where, because a contributor dies, a disabled contributor's child's "
        "benefit ceases to be payable to a person who is 18 years of age or "
        "older at the time of the death, that person is deemed to have made "
        "an application under s. 60 for an orphan's benefit in the month in "
        "which the contributor died." + DEBT,
        [
            "a disabled contributor's child's benefit ceases to be payable "
            "to the person by reason of the death of the contributor",
            "the person is 18 years of age or older at the time of that death",
        ],
        "Where, by reason of the death of a contributor, a disabled "
        "contributor’s child’s benefit ceases to be payable to a person who "
        "is 18 years of age or older at the time of that death, an "
        "application under section 60 for an orphan’s benefit shall be "
        "deemed to have been made by that person in the month in which the "
        "contributor died.",
        overrides=[
            E(
                "deeming",
                "an application under section 60 for an orphan's benefit, "
                "made in the month in which the contributor died",
                "shall be deemed to have been made",
                "Deems an application, so the orphan's benefit can follow "
                "the disabled contributor's child's benefit without a gap. "
                "Deeming edges are never marked encoded.",
            )
        ],
        amounts=[("age at the time of the contributor's death, years", 18, 1)],
    ),
]


DATA = D1

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CPP-71-1", "71(2)", "exception"),
    ("CPP-71-1", "71(3)", "exception"),
    ("CPP-72-A", "62", "subjectTo"),
    ("CPP-72-B", "62", "subjectTo"),
    ("CPP-73-3", "73(1)", "notwithstanding"),
    ("CPP-74-2-B", "62", "subjectTo"),
]


# Pre-drafting golden cases fixed from the provision text before the draft
# was run (13 Dec 2026). See notes golden.md and claim #1004.
GOLDEN = [
    (
        "golden_71_death_benefit_to_estate",
        '(rule_CPP_71_1.kind == .duty && rule_CPP_71_1.actor == "the Minister" && '
        'edgeExists rules "CPP-71-1" "71(2)" .exception && '
        'edgeExists rules "CPP-71-1" "71(3)" .exception && '
        'rule_CPP_71_1.overrides.all (·.targetEncoded) && '
        'rule_CPP_71_2.kind == .power && rule_CPP_71_3.kind == .exemption) = true',
    ),
    (
        "golden_72_commencement_subject_to_62",
        '([rule_CPP_72_A, rule_CPP_72_B].all (fun r => r.kind == .definition && '
        'r.actor == "the Act" && r.overrides.length == 1 && '
        'r.overrides.all (fun o => o.target == "62" && o.kind == .subjectTo && '
        '!o.targetEncoded)) && '
        'rule_CPP_72_A.amounts.map (·.2) = [⟨35, 1⟩, ⟨65, 1⟩]) = true',
    ),
    (
        "golden_73_cessation_despite_lifetime",
        '(edgeExists rules "CPP-73-3" "73(1)" .notwithstanding && '
        'rule_CPP_73_3.overrides.all (·.targetEncoded) && '
        'rule_CPP_73_3.amounts.map (·.2) = [⟨1, 1⟩] && '
        'rule_CPP_73_2.kind == .saving) = true',
    ),
    (
        "golden_74_two_contributor_cap",
        '(rule_CPP_74_3.kind == .prohibition && '
        'rule_CPP_74_3.amounts.map (·.2) = [⟨2, 1⟩] && '
        'rule_CPP_74_3.defLinks == ["CPP-74-3.1"] && '
        'rule_CPP_74_3_1.kind == .definition) = true',
    ),
    (
        "golden_75_presumption_twenty_percent",
        '([rule_CPP_75_2_A, rule_CPP_75_2_B].all (fun r => '
        'r.kind == .definition && r.amounts.map (·.2) == [⟨20, 1⟩])) = true',
    ),
    (
        "golden_deemed_dates_not_encoded",
        '([rule_CPP_60_5_A, rule_CPP_60_5_B, rule_CPP_76_3].all (fun r => '
        'r.overrides.length == 1 && '
        'r.overrides.all (fun o => o.kind == .deeming && !o.targetEncoded))) = true',
    ),
]


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {1: "one", 2: "two"}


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


CPPSDP_FACTS = {
    "benefitWouldHaveBeenPayableBeforeDeath",
    "applicationMadeBeforeDeath",
    "applicantHasDecisionMakingOrMinisterDirected",
    "appliedUnderS60_2Or3",
    "benefitWouldHaveBeenPayableToDeceased",
    "deceasedEntitledBeforeDeath",
    "deceasedIsS60_3ChildOrOrphan",
    "decisionMakerAppliedBeforeDeath",
    "deathBenefitApproved",
    "ministerSatisfiedNoEstate",
    "estateDidNotApplyInPrescribedTime",
    "deathBenefitBelowPrescribedAmount",
    "payeePrescribedByReg",
    "paymentMadeUnderS71_2",
    "claimByApplicantAfterPayment",
    "survivorPensionApproved",
    "subpara44_1d_iApplies",
    "subpara44_1d_iiApplies",
    "survivorWithDependentChildren",
    "survivorIsDisabled",
    "survivorPensionPayableToBeneficiary",
    "deathBeforeS73_2InForce",
    "marriedSurvivorPensionPayableBeforeInForce",
    "clpSurvivorApprovedNotOldSpouseDef",
    "divisionApprovedUnderS55_1_1b",
    "orphanBenefitApproved",
    "childOrOrphanBenefitAlreadyPayable",
    "otherContributorIsAnotherParent",
    "evidenceToTheContrary",
    "childIsDisabledContributorsChild",
    "contributorHasSurvivorAndOrphan",
    "orphanBenefitPayable",
    "childCeasesToBeDependentChild",
    "childDiesInMonth",
    "disabledChildBenefitCeasesOnContributorDeath",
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


# Stage 4a typed CppSdpCond predicates for all 18 conditional rules (0 string atoms).
CPPSDP_CONDS = {
    "CPP-60-3": sall(
        sf("benefitWouldHaveBeenPayableBeforeDeath"),
        {"deathDateAfter": 19771231},
        {"childAgeAtDeathBelow": 18},
        snot(sf("applicationMadeBeforeDeath")),
        {"monthsAfterDeathAppliedAtMost": 12},
        sf("applicantHasDecisionMakingOrMinisterDirected"),
    ),
    "CPP-60-4": sand(sf("appliedUnderS60_2Or3"), sf("benefitWouldHaveBeenPayableToDeceased")),
    "CPP-60-5-A": sand(sf("appliedUnderS60_2Or3"), sf("deceasedEntitledBeforeDeath")),
    "CPP-60-5-B": sall(
        sf("appliedUnderS60_2Or3"),
        sf("deceasedIsS60_3ChildOrOrphan"),
        snot(sf("decisionMakerAppliedBeforeDeath")),
    ),
    "CPP-71-1": sf("deathBenefitApproved"),
    "CPP-71-2": sall(
        sf("deathBenefitApproved"),
        sf("payeePrescribedByReg"),
        sany(
            sf("ministerSatisfiedNoEstate"),
            sf("estateDidNotApplyInPrescribedTime"),
            sand({"deathDateBefore": 20190101}, sf("deathBenefitBelowPrescribedAmount")),
        ),
    ),
    "CPP-71-3": sand(sf("paymentMadeUnderS71_2"), sf("claimByApplicantAfterPayment")),
    "CPP-72-A": sall(
        sf("survivorPensionApproved"),
        sf("subpara44_1d_iApplies"),
        {"monthsRetroactiveAtMost": 12},
        sany(
            {"survivorAgeAtDeathAtLeast": 35},
            sf("survivorWithDependentChildren"),
            sand({"survivorAgeBelow": 65}, sf("survivorIsDisabled")),
            {"survivorAgeAtLeast": 65},
        ),
    ),
    "CPP-72-B": sall(
        sf("survivorPensionApproved"),
        sf("subpara44_1d_iiApplies"),
        {"monthsRetroactiveAtMost": 12},
    ),
    "CPP-73-1": sf("survivorPensionPayableToBeneficiary"),
    "CPP-73-2": sall(
        {"deathDateAtLeast": 19980101},
        sf("deathBeforeS73_2InForce"),
        sf("marriedSurvivorPensionPayableBeforeInForce"),
        sf("clpSurvivorApprovedNotOldSpouseDef"),
    ),
    "CPP-73-3": sand(
        sf("divisionApprovedUnderS55_1_1b"),
        snot({"newCohabitationMonthsAtLeast": 12}),
    ),
    "CPP-74-2-B": sand(sf("orphanBenefitApproved"), {"monthsRetroactiveAtMost": 12}),
    "CPP-74-3": sand(
        sf("childOrOrphanBenefitAlreadyPayable"),
        sor(snot(sf("otherContributorIsAnotherParent")), {"totalBenefitContributorsAbove": 2}),
    ),
    "CPP-75-2-A": sall(
        snot(sf("evidenceToTheContrary")),
        sf("childIsDisabledContributorsChild"),
        {"parentingTimePercentAtLeast": 20},
    ),
    "CPP-75-2-B": sall(
        snot(sf("evidenceToTheContrary")),
        sf("contributorHasSurvivorAndOrphan"),
        {"parentingTimePercentAtLeast": 20},
    ),
    "CPP-76-2": sand(
        sf("orphanBenefitPayable"),
        sor(sf("childCeasesToBeDependentChild"), sf("childDiesInMonth")),
    ),
    "CPP-76-3": sand(
        sf("disabledChildBenefitCeasesOnContributorDeath"),
        {"personAgeAtContributorDeathAtLeast": 18},
    ),
}

COND_CASES = [
    # s. 60(3)-(5) late application for deceased child/orphan
    ("cond_cppsdp_60_3_valid", "evalRuleCppSdpCond rule_CPP_60_3 { deathYyyymmdd := 19780101, childAgeAtDeath := 17, monthsAfterDeathApplied := 12, facts := [.benefitWouldHaveBeenPayableBeforeDeath, .applicantHasDecisionMakingOrMinisterDirected] } = true"),
    ("cond_cppsdp_60_3_death_1977_false", "evalRuleCppSdpCond rule_CPP_60_3 { deathYyyymmdd := 19771231, childAgeAtDeath := 17, monthsAfterDeathApplied := 12, facts := [.benefitWouldHaveBeenPayableBeforeDeath, .applicantHasDecisionMakingOrMinisterDirected] } = false"),
    ("cond_cppsdp_60_3_age_18_false", "evalRuleCppSdpCond rule_CPP_60_3 { deathYyyymmdd := 20250101, childAgeAtDeath := 18, monthsAfterDeathApplied := 6, facts := [.benefitWouldHaveBeenPayableBeforeDeath, .applicantHasDecisionMakingOrMinisterDirected] } = false"),
    ("cond_cppsdp_60_3_month_13_late_false", "evalRuleCppSdpCond rule_CPP_60_3 { deathYyyymmdd := 20250101, childAgeAtDeath := 10, monthsAfterDeathApplied := 13, facts := [.benefitWouldHaveBeenPayableBeforeDeath, .applicantHasDecisionMakingOrMinisterDirected] } = false"),
    ("cond_cppsdp_60_3_prior_app_false", "evalRuleCppSdpCond rule_CPP_60_3 { deathYyyymmdd := 20250101, childAgeAtDeath := 10, monthsAfterDeathApplied := 6, facts := [.benefitWouldHaveBeenPayableBeforeDeath, .applicationMadeBeforeDeath, .applicantHasDecisionMakingOrMinisterDirected] } = false"),
    ("cond_cppsdp_60_4_true", "evalRuleCppSdpCond rule_CPP_60_4 { facts := [.appliedUnderS60_2Or3, .benefitWouldHaveBeenPayableToDeceased] } = true"),
    ("cond_cppsdp_60_4_false", "evalRuleCppSdpCond rule_CPP_60_4 { facts := [.appliedUnderS60_2Or3] } = false"),
    ("cond_cppsdp_60_5a_true", "evalRuleCppSdpCond rule_CPP_60_5_A { facts := [.appliedUnderS60_2Or3, .deceasedEntitledBeforeDeath] } = true"),
    ("cond_cppsdp_60_5a_false", "evalRuleCppSdpCond rule_CPP_60_5_A { facts := [.appliedUnderS60_2Or3] } = false"),
    ("cond_cppsdp_60_5b_true", "evalRuleCppSdpCond rule_CPP_60_5_B { facts := [.appliedUnderS60_2Or3, .deceasedIsS60_3ChildOrOrphan] } = true"),
    ("cond_cppsdp_60_5b_applied_before_false", "evalRuleCppSdpCond rule_CPP_60_5_B { facts := [.appliedUnderS60_2Or3, .deceasedIsS60_3ChildOrOrphan, .decisionMakerAppliedBeforeDeath] } = false"),
    # s. 71 death benefit payment
    ("cond_cppsdp_71_1_true", "evalRuleCppSdpCond rule_CPP_71_1 { facts := [.deathBenefitApproved] } = true"),
    ("cond_cppsdp_71_1_false", "evalRuleCppSdpCond rule_CPP_71_1 {} = false"),
    ("cond_cppsdp_71_2_no_estate_true", "evalRuleCppSdpCond rule_CPP_71_2 { facts := [.deathBenefitApproved, .payeePrescribedByReg, .ministerSatisfiedNoEstate] } = true"),
    ("cond_cppsdp_71_2_estate_late_true", "evalRuleCppSdpCond rule_CPP_71_2 { facts := [.deathBenefitApproved, .payeePrescribedByReg, .estateDidNotApplyInPrescribedTime] } = true"),
    ("cond_cppsdp_71_2_pre2019_low_amt_true", "evalRuleCppSdpCond rule_CPP_71_2 { deathYyyymmdd := 20181231, facts := [.deathBenefitApproved, .payeePrescribedByReg, .deathBenefitBelowPrescribedAmount] } = true"),
    ("cond_cppsdp_71_2_2019_low_amt_false", "evalRuleCppSdpCond rule_CPP_71_2 { deathYyyymmdd := 20190101, facts := [.deathBenefitApproved, .payeePrescribedByReg, .deathBenefitBelowPrescribedAmount] } = false"),
    ("cond_cppsdp_71_3_true", "evalRuleCppSdpCond rule_CPP_71_3 { facts := [.paymentMadeUnderS71_2, .claimByApplicantAfterPayment] } = true"),
    ("cond_cppsdp_71_3_false", "evalRuleCppSdpCond rule_CPP_71_3 { facts := [.paymentMadeUnderS71_2] } = false"),
    # s. 72 survivor's pension commencement
    ("cond_cppsdp_72_a_age35_at_death_true", "evalRuleCppSdpCond rule_CPP_72_A { survivorAgeAtDeath := 35, monthsRetroactive := 12, facts := [.survivorPensionApproved, .subpara44_1d_iApplies] } = true"),
    ("cond_cppsdp_72_a_dep_children_true", "evalRuleCppSdpCond rule_CPP_72_A { survivorAgeAtDeath := 30, monthsRetroactive := 6, facts := [.survivorPensionApproved, .subpara44_1d_iApplies, .survivorWithDependentChildren] } = true"),
    ("cond_cppsdp_72_a_disabled_under65_true", "evalRuleCppSdpCond rule_CPP_72_A { survivorAgeAtDeath := 30, survivorAge := 64, monthsRetroactive := 6, facts := [.survivorPensionApproved, .subpara44_1d_iApplies, .survivorIsDisabled] } = true"),
    ("cond_cppsdp_72_a_age65_true", "evalRuleCppSdpCond rule_CPP_72_A { survivorAgeAtDeath := 30, survivorAge := 65, monthsRetroactive := 0, facts := [.survivorPensionApproved, .subpara44_1d_iApplies] } = true"),
    ("cond_cppsdp_72_a_under35_healthy_under65_false", "evalRuleCppSdpCond rule_CPP_72_A { survivorAgeAtDeath := 34, survivorAge := 64, monthsRetroactive := 0, facts := [.survivorPensionApproved, .subpara44_1d_iApplies] } = false"),
    ("cond_cppsdp_72_a_retro_13m_false", "evalRuleCppSdpCond rule_CPP_72_A { survivorAgeAtDeath := 40, monthsRetroactive := 13, facts := [.survivorPensionApproved, .subpara44_1d_iApplies] } = false"),
    ("cond_cppsdp_72_b_true", "evalRuleCppSdpCond rule_CPP_72_B { monthsRetroactive := 12, facts := [.survivorPensionApproved, .subpara44_1d_iiApplies] } = true"),
    ("cond_cppsdp_72_b_retro_13m_false", "evalRuleCppSdpCond rule_CPP_72_B { monthsRetroactive := 13, facts := [.survivorPensionApproved, .subpara44_1d_iiApplies] } = false"),
    # s. 73 survivor's pension continuation, saving & credit-split cutoff
    ("cond_cppsdp_73_1_true", "evalRuleCppSdpCond rule_CPP_73_1 { facts := [.survivorPensionPayableToBeneficiary] } = true"),
    ("cond_cppsdp_73_1_false", "evalRuleCppSdpCond rule_CPP_73_1 {} = false"),
    ("cond_cppsdp_73_2_1998_true", "evalRuleCppSdpCond rule_CPP_73_2 { deathYyyymmdd := 19980101, facts := [.deathBeforeS73_2InForce, .marriedSurvivorPensionPayableBeforeInForce, .clpSurvivorApprovedNotOldSpouseDef] } = true"),
    ("cond_cppsdp_73_2_1997_false", "evalRuleCppSdpCond rule_CPP_73_2 { deathYyyymmdd := 19971231, facts := [.deathBeforeS73_2InForce, .marriedSurvivorPensionPayableBeforeInForce, .clpSurvivorApprovedNotOldSpouseDef] } = false"),
    ("cond_cppsdp_73_3_11m_cohab_true", "evalRuleCppSdpCond rule_CPP_73_3 { newCohabitationMonths := 11, facts := [.divisionApprovedUnderS55_1_1b] } = true"),
    ("cond_cppsdp_73_3_12m_cohab_false", "evalRuleCppSdpCond rule_CPP_73_3 { newCohabitationMonths := 12, facts := [.divisionApprovedUnderS55_1_1b] } = false"),
    # s. 74 orphan's benefit start & 2-contributor cap
    ("cond_cppsdp_74_2b_true", "evalRuleCppSdpCond rule_CPP_74_2_B { monthsRetroactive := 12, facts := [.orphanBenefitApproved] } = true"),
    ("cond_cppsdp_74_2b_retro_13m_false", "evalRuleCppSdpCond rule_CPP_74_2_B { monthsRetroactive := 13, facts := [.orphanBenefitApproved] } = false"),
    ("cond_cppsdp_74_3_non_parent_barred", "evalRuleCppSdpCond rule_CPP_74_3 { totalBenefitContributors := 2, facts := [.childOrOrphanBenefitAlreadyPayable] } = true"),
    ("cond_cppsdp_74_3_third_contributor_barred", "evalRuleCppSdpCond rule_CPP_74_3 { totalBenefitContributors := 3, facts := [.childOrOrphanBenefitAlreadyPayable, .otherContributorIsAnotherParent] } = true"),
    ("cond_cppsdp_74_3_two_parents_allowed", "evalRuleCppSdpCond rule_CPP_74_3 { totalBenefitContributors := 2, facts := [.childOrOrphanBenefitAlreadyPayable, .otherContributorIsAnotherParent] } = false"),
    # s. 75(2) 20% parenting-time presumption
    ("cond_cppsdp_75_2a_20pct_true", "evalRuleCppSdpCond rule_CPP_75_2_A { parentingTimePercent := 20, facts := [.childIsDisabledContributorsChild] } = true"),
    ("cond_cppsdp_75_2a_19pct_false", "evalRuleCppSdpCond rule_CPP_75_2_A { parentingTimePercent := 19, facts := [.childIsDisabledContributorsChild] } = false"),
    ("cond_cppsdp_75_2a_contrary_evidence_false", "evalRuleCppSdpCond rule_CPP_75_2_A { parentingTimePercent := 50, facts := [.childIsDisabledContributorsChild, .evidenceToTheContrary] } = false"),
    ("cond_cppsdp_75_2b_20pct_true", "evalRuleCppSdpCond rule_CPP_75_2_B { parentingTimePercent := 20, facts := [.contributorHasSurvivorAndOrphan] } = true"),
    ("cond_cppsdp_75_2b_19pct_false", "evalRuleCppSdpCond rule_CPP_75_2_B { parentingTimePercent := 19, facts := [.contributorHasSurvivorAndOrphan] } = false"),
    # s. 76(2)-(3) orphan's benefit end & deemed application at age 18
    ("cond_cppsdp_76_2_ceases_dep_true", "evalRuleCppSdpCond rule_CPP_76_2 { facts := [.orphanBenefitPayable, .childCeasesToBeDependentChild] } = true"),
    ("cond_cppsdp_76_2_dies_true", "evalRuleCppSdpCond rule_CPP_76_2 { facts := [.orphanBenefitPayable, .childDiesInMonth] } = true"),
    ("cond_cppsdp_76_2_continues_false", "evalRuleCppSdpCond rule_CPP_76_2 { facts := [.orphanBenefitPayable] } = false"),
    ("cond_cppsdp_76_3_age18_true", "evalRuleCppSdpCond rule_CPP_76_3 { personAgeAtContributorDeath := 18, facts := [.disabledChildBenefitCeasesOnContributorDeath] } = true"),
    ("cond_cppsdp_76_3_age17_false", "evalRuleCppSdpCond rule_CPP_76_3 { personAgeAtContributorDeath := 17, facts := [.disabledChildBenefitCeasesOnContributorDeath] } = false"),
]


def render_cppsdp_cond(c):
    (k, v), = c.items()
    if k == "hasFact":
        return f"CppSdpCond.hasFact .{v}"
    if k in ("deathDateAfter", "deathDateBefore", "deathDateAtLeast",
             "childAgeAtDeathBelow", "monthsAfterDeathAppliedAtMost",
             "survivorAgeAtDeathAtLeast", "survivorAgeBelow", "survivorAgeAtLeast",
             "monthsRetroactiveAtMost", "newCohabitationMonthsAtLeast",
             "totalBenefitContributorsAbove", "parentingTimePercentAtLeast",
             "personAgeAtContributorDeathAtLeast"):
        return f"CppSdpCond.{k} {v}"
    if k == "not":
        return f"CppSdpCond.not ({render_cppsdp_cond(v)})"
    a, b = v
    return f"CppSdpCond.{k} ({render_cppsdp_cond(a)}) ({render_cppsdp_cond(b)})"


def check_cppsdp_cond(c, rid, failures):
    if not isinstance(c, dict) or len(c) != 1:
        failures.append(f"{rid}: malformed cppSdpCond node {c!r}")
        return
    (k, v), = c.items()
    if k == "hasFact":
        if v not in CPPSDP_FACTS:
            failures.append(f"{rid}: unknown CppSdpFact {v!r}")
    elif k in ("deathDateAfter", "deathDateBefore", "deathDateAtLeast",
               "childAgeAtDeathBelow", "monthsAfterDeathAppliedAtMost",
               "survivorAgeAtDeathAtLeast", "survivorAgeBelow", "survivorAgeAtLeast",
               "monthsRetroactiveAtMost", "newCohabitationMonthsAtLeast",
               "totalBenefitContributorsAbove", "parentingTimePercentAtLeast",
               "personAgeAtContributorDeathAtLeast"):
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            failures.append(f"{rid}: bad numeric bound for {k}: {v!r}")
    elif k == "not":
        check_cppsdp_cond(v, rid, failures)
    elif k in ("and", "or"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_cppsdp_cond(v[0], rid, failures)
        check_cppsdp_cond(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown cppSdpCond node {k!r}")


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cpp-survivor-death-payment.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Canada Pension Plan (C-8): rules block cpp-survivor-death-payment "
        "(ss. 60(3) to (5) and 71 to 76, in part)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.CppSurvivorDeathPayment")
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
        if r.get("cppSdpCond") is not None:
            lines.append(f"    defLinks := [{links}],")
            lines.append(
                f"    cppSdpCond := some ({render_cppsdp_cond(r['cppSdpCond'])}) }}"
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
        "rules.all (fun r => r.conditions.isEmpty || r.cppSdpCond.isSome) = true := by decide"
    )
    for name, stmt in COND_CASES:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.CppSurvivorDeathPayment")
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
            # the statute spells it out ("one year"), in words. A percentage
            # is printed with no space ("20%").
            unit = a[0].rsplit(", ", 1)[-1]
            printed = (f"{a[1]:,}" + unit) if unit == "%" else (f"{a[1]:,} " + unit)
            forms = [printed]
            if a[1] in NUMBER_WORDS:
                forms.append(NUMBER_WORDS[a[1]] + " " + unit)
            if a[2] != 1 or not any(f in r["quote"] for f in forms):
                failures.append(
                    f"{r['id']}: amount {a[0]!r} ({a[1]}/{a[2]}) is not "
                    f"printed in the quote as {printed!r}"
                )
        sc = CPPSDP_CONDS.get(r["id"])
        r["cppSdpCond"] = sc
        if sc is not None:
            check_cppsdp_cond(sc, r["id"], failures)
        elif r["conditions"]:
            failures.append(
                f"{r['id']}: conditional rule missing cppSdpCond"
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
    lifted = sum(1 for r in rules if r.get("cppSdpCond") is not None)
    print(
        f"{CHAPTER} cpp-survivor-death-payment: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{lifted} lifted conditions ({len(COND_CASES)} cond cases + coverage theorem), "
        f"rendered CppSurvivorDeathPayment.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, defLink, and cppSdpCond checks pass"
    )


if __name__ == "__main__":
    main()
