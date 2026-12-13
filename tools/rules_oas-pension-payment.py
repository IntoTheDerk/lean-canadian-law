#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
"""Rules block oas-pension-payment: Old Age Security Act (O-9), Part I
in part, ss. 8 to 9.3: commencement and duration of the pension (s. 8),
suspension where the pensioner leaves Canada or ceases to reside in
Canada, and for failure to comply (s. 9), request that the pension cease
and its reinstatement (s. 9.1), resumption after incarceration (s. 9.2),
and request to cancel the pension (s. 9.3). Closed over the s. 2
definitions those sections use (10 terms, re-encoded here as the sibling
OAS blocks do, so definition links resolve inside the block).

Remainder sub-block of the former block oas-pension (Part I, ss. 3 to
9.3), split per Steward's decision on claim issue #756; the sibling
oas-pension-eligibility-amount covers ss. 3 to 7.1.

Statement hash: stmt-cbe338fd (the oas-pension brief hash, carried by
the sibling from claim issue #756). Claim issue: #935.

No provision computes an amount; no rule carries a typed formula. The
two "later of" date choices (ss. 8(2), 9.1(4)) are recorded as
conditions. Prose conditions in `conditions` are recorded as marked debt
under Design Plan v2.

Marked gaps (definition closure): relied on by reference: the s. 5(3)
incarceration rule (oas-pension-eligibility-amount, OASP-5-3). Named
gaps: residence in Canada and absence from Canada, and the prescribed
earlier effective dates, manner and time (Old Age Security
Regulations).

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/OasPensionPayment.lean and
results/oas-pension-payment-rules.json.

Run: python3 tools/rules_oas-pension-payment.py
Then: lake env lean CaLaw/Rules/OasPensionPayment.lean
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "O-9"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "OasPensionPayment.lean")
JSON_OUT = os.path.join(ROOT, "results", "oas-pension-payment-rules.json")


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




DEBT = " Prose conditions remain Design Plan v2 marked debt."
RES_GAP = (
    " Named gaps: residence in Canada and absence from Canada (meaning set "
    "by the Old Age Security Regulations, outside this block)."
)



def fr_note(french):
    return (
        " Bilingual note: the English says payment 'may be continued without "
        "suspension'; the French is mandatory and opens with a "
        "notwithstanding (\u00ab " + french + " \u00bb). The English is "
        "encoded, and the exception edge carries the same effect."
    )


RES_ONLY_GAP = (
    " Named gap: residence in Canada (meaning set by the Old Age Security "
    "Regulations, outside this block)."
)

DATA = [
    # ---------------- s. 2 definitions used by ss. 8 to 9.3 ----------------
    R(
        "OASPAY-2-PENSION", "2", "2", "definition", "the Act",
        "“pension” means a monthly pension authorized to be paid "
        "under Part I. Part I is ss. 3 to 9.3: ss. 3 to 7.1 are in sibling "
        "block oas-pension-eligibility-amount, and ss. 8 to 9.3 are encoded "
        "here.",
        [],
        "pension means a monthly pension authorized to be paid under Part I;",
    ),
    R(
        "OASPAY-2-PENSIONER", "2", "2", "definition", "the Act",
        "“pensioner” means a person whose application for a pension "
        "has been approved.",
        [],
        "pensioner means a person whose application for a pension has been "
        "approved;",
        defLinks=["OASPAY-2-APPLICATION", "OASPAY-2-PENSION"],
    ),
    R(
        "OASPAY-2-APPLICATION", "2", "2", "definition", "the Act",
        "“application” means an application for a benefit. "
        "Bilingual note: English-only defined term ('Version anglaise "
        "seulement'); the French text says 'demande' in context.",
        [],
        "application means an application for a benefit;",
        defLinks=["OASPAY-2-BENEFIT"],
    ),
    R(
        "OASPAY-2-APPLICANT", "2", "2", "definition", "the Act",
        "“applicant” means a person who has applied, or is deemed to "
        "have applied, for a benefit, or with respect to whom an application "
        "for a benefit has been waived.",
        [],
        "applicant means a person who has applied, or is deemed to have "
        "applied, for a benefit, or with respect to whom an application for a "
        "benefit has been waived;",
        defLinks=["OASPAY-2-BENEFIT", "OASPAY-2-APPLICATION"],
    ),
    R(
        "OASPAY-2-BENEFIT", "2", "2", "definition", "the Act",
        "“benefit” means a pension, supplement or allowance.",
        [],
        "benefit means a pension, supplement or allowance;",
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-SUPPLEMENT",
                  "OASPAY-2-ALLOWANCE"],
    ),
    R(
        "OASPAY-2-MINISTER", "2", "2", "definition", "the Act",
        "“Minister” means the Minister of Employment and Social "
        "Development.",
        [],
        "Minister means the Minister of Employment and Social Development;",
    ),
    R(
        "OASPAY-2-PRESCRIBED", "2", "2", "definition", "the Act",
        "“prescribed” means prescribed by the regulations. "
        "Bilingual note: English-only defined term; the French says "
        "'prévus par règlement' or 'réglementaires'. The Old Age Security "
        "Regulations are outside this block.",
        [],
        "prescribed means prescribed by the regulations;",
    ),
    R(
        "OASPAY-2-SUPPLEMENT", "2", "2", "definition", "the Act",
        "“supplement” means a monthly guaranteed income supplement "
        "authorized to be paid under Part II (block oas-gis, not encoded "
        "here).",
        [],
        "supplement means a monthly guaranteed income supplement authorized "
        "to be paid under Part II;",
    ),
    R(
        "OASPAY-2-ALLOWANCE", "2", "2", "definition", "the Act",
        "“allowance” means the allowance authorized to be paid under "
        "Part III (block oas-allowance, not encoded here).",
        [],
        "allowance means the allowance authorized to be paid under Part III;",
    ),
    R(
        "OASPAY-2-RELEASE", "2", "2", "definition", "the Act",
        "“release”, in relation to a person who has been "
        "incarcerated, means release from custody on earned remission, at the "
        "expiry of a sentence, or on parole or statutory release that has not "
        "been terminated or revoked.",
        [],
        "release , in relation to a person who has been incarcerated, means "
        "release from custody on earned remission, at the expiry of a "
        "sentence, or on parole or statutory release that has not been "
        "terminated or revoked.",
    ),
    # ---------------- s. 8: Commencement and duration ----------------
    R(
        "OASPAY-8-1A", "8(1)", "8", "duty", "the Crown",
        "Payment of a pension to a person begins in the first month after "
        "the person's application is approved." + DEBT,
        ["the person's application for a pension has been approved"],
        "Payment of pension to any person shall commence in the first month "
        "after the application therefor has been approved",
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-APPLICATION"],
    ),
    R(
        "OASPAY-8-1B", "8(1)", "8", "permission", "the Minister",
        "Where an application is approved after the last day of the month in "
        "which it was received, the approval may take effect as of an earlier "
        "date prescribed by regulation, but not before the day the "
        "application was received. Named gap: the prescribed earlier date "
        "(Old Age Security Regulations)." + DEBT,
        [
            "the application is approved after the last day of the month in "
            "which it was received",
            "the earlier effective date is as prescribed by regulation",
            "the earlier effective date is not before the day on which the "
            "application was received",
        ],
        "but where an application is approved after the last day of the "
        "month in which it was received, the approval may be effective as of "
        "such earlier date, not prior to the day on which the application was "
        "received, as may be prescribed by regulation.",
        defLinks=["OASPAY-2-APPLICATION", "OASPAY-2-PENSION",
                  "OASPAY-2-PRESCRIBED"],
    ),
    R(
        "OASPAY-8-2", "8(2)", "8", "permission", "the Minister",
        "Despite s. 8(1), where an applicant turned 65 before the day the "
        "application was received, the approval may take effect as of an "
        "earlier day prescribed by regulation, but not before the later of "
        "(a) one year before the day the application was received and (b) "
        "the day the applicant turned 65. The 'later of' floor is recorded as "
        "a condition, not a typed formula (it chooses a date, not an amount). "
        "Named gap: the prescribed earlier day." + DEBT,
        [
            "the person has applied to receive a pension",
            "the person attained the age of 65 years before the day on which "
            "the application was received",
            "the earlier effective day is as prescribed by regulation",
            "the earlier effective day is not before the later of (a) the day "
            "one year before the day on which the application was received "
            "and (b) the day on which the applicant attained the age of 65 "
            "years",
        ],
        "Notwithstanding subsection (1), where a person who has applied to "
        "receive a pension attained the age of sixty-five years before the "
        "day on which the application was received, the approval of the "
        "application may be effective as of such earlier day, not before the "
        "later of (a) a day one year before the day on which the application "
        "was received, and (b) the day on which the applicant attained the "
        "age of sixty-five years, as may be prescribed by regulation.",
        overrides=[
            E(
                "notwithstanding",
                "8(1)",
                "Notwithstanding subsection (1)",
                "The 65-plus retroactivity applies despite the s. 8(1) limits "
                "on the effective date of approval.",
            )
        ],
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-APPLICATION",
                  "OASPAY-2-APPLICANT", "OASPAY-2-PRESCRIBED"],
    ),
    R(
        "OASPAY-8-2.1", "8(2.1)", "8", "duty", "the Crown",
        "Despite s. 8(1), if the application of a person described in "
        "s. 5(3) (incarcerated) is approved while the person is incarcerated, "
        "payment of the pension begins in respect of the month in which the "
        "person is released, but only after the person notifies the Minister "
        "in writing, before or after release. Relied on by reference: the "
        "s. 5(3) incarceration rule (sibling block "
        "oas-pension-eligibility-amount, OASP-5-3)." + DEBT,
        [
            "the person is a person described in s. 5(3)",
            "the person's application is approved while the person is "
            "incarcerated",
            "the person is released",
            "the person notifies the Minister in writing, before or after "
            "their release",
        ],
        "Despite subsection (1), if the application by a person described in "
        "subsection 5(3) is approved while that person is incarcerated, "
        "payment of their pension shall commence in respect of the month in "
        "which they are released but only after they notify the Minister in "
        "writing before or after their release.",
        overrides=[
            E(
                "notwithstanding",
                "8(1)",
                "Despite subsection (1)",
                "For an applicant approved while incarcerated, payment starts "
                "with the month of release, not the month after approval.",
            )
        ],
        defLinks=["OASPAY-2-APPLICATION", "OASPAY-2-PENSION",
                  "OASPAY-2-MINISTER", "OASPAY-2-RELEASE"],
    ),
    R(
        "OASPAY-8-3", "8(3)", "8", "duty", "the Crown",
        "Subject to the Act, the pension continues to be paid during the "
        "pensioner's lifetime and ceases with the payment for the month in "
        "which the pensioner dies.",
        [],
        "Subject to this Act, the pension shall continue to be paid during "
        "the lifetime of the pensioner and shall cease with the payment for "
        "the month in which the pensioner dies.",
        overrides=[
            E(
                "subjectTo",
                "the rest of the Old Age Security Act",
                "Subject to this Act",
                "Lifetime payment yields to the Act's other rules, such as "
                "the suspensions in s. 9 and the cessation and cancellation "
                "in ss. 9.1 and 9.3. The target is the Act as a whole, not a "
                "single provision, so the edge is not marked encoded.",
            )
        ],
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-PENSIONER"],
    ),
    # ---------------- s. 9: Suspension ----------------
    R(
        "OASPAY-9-1A", "9(1)", "9", "duty", "the Crown",
        "Where a pensioner, having left Canada before or after becoming a "
        "pensioner, has remained outside Canada after becoming a pensioner "
        "for six consecutive months, not counting the month of leaving, "
        "payment of the pension is suspended for any period the pensioner "
        "continues to be absent after those six months." + RES_GAP + DEBT,
        [
            "the pensioner left Canada, before or after becoming a pensioner",
            "the pensioner has remained outside Canada after becoming a "
            "pensioner for six consecutive months, exclusive of the month in "
            "which the pensioner left Canada",
            "the pensioner continues to be absent from Canada after those six "
            "months",
        ],
        "Where a pensioner, having left Canada either before or after "
        "becoming a pensioner, has remained outside Canada after becoming a "
        "pensioner for six consecutive months, exclusive of the month in "
        "which the pensioner left Canada, payment of the pension for any "
        "period the pensioner continues to be absent from Canada after those "
        "six months shall be suspended",
        defLinks=["OASPAY-2-PENSIONER", "OASPAY-2-PENSION"],
    ),
    R(
        "OASPAY-9-1B", "9(1)", "9", "permission", "the Minister",
        "Payment of a pension suspended under s. 9(1) may be resumed with "
        "the month in which the pensioner returns to Canada." + DEBT,
        [
            "payment of the pension was suspended under s. 9(1)",
            "the pensioner returns to Canada",
        ],
        "but payment may be resumed with the month in which the pensioner "
        "returns to Canada.",
        defLinks=["OASPAY-2-PENSIONER", "OASPAY-2-PENSION"],
    ),
    R(
        "OASPAY-9-2", "9(2)", "9", "exemption",
        "a pensioner outside Canada who had resided in Canada for at least "
        "twenty years after age eighteen when they left Canada",
        "In the circumstances of s. 9(1), payment may continue without "
        "suspension for any period the pensioner remains outside Canada if "
        "the pensioner establishes that, when they left Canada, they had "
        "resided in Canada for at least 20 years after turning 18."
        + RES_GAP + fr_note(
            "Malgr\u00e9 le paragraphe (1), il n\u2019y a pas suspension du "
            "service de la pension"
        ) + DEBT,
        [
            "the circumstances described in s. 9(1) apply",
            "the pensioner establishes that at the time they left Canada they "
            "had resided in Canada for at least twenty years after attaining "
            "the age of eighteen years",
        ],
        "In the circumstances described in subsection (1), payment of the "
        "pension may be continued without suspension for any period the "
        "pensioner remains outside Canada if the pensioner establishes that "
        "at the time the pensioner left Canada the pensioner had resided in "
        "Canada for at least twenty years after attaining the age of "
        "eighteen years.",
        overrides=[
            E(
                "exception",
                "9(1)",
                "payment of the pension may be continued without suspension",
                "Twenty years of adult residence in Canada takes the "
                "pensioner out of the s. 9(1) absence suspension.",
            )
        ],
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-PENSIONER"],
    ),
    R(
        "OASPAY-9-3A", "9(3)", "9", "duty", "the Crown",
        "Where a pensioner ceases to reside in Canada, before or after "
        "becoming a pensioner, payment of the pension is suspended six months "
        "after the end of the month in which they ceased to reside in "
        "Canada." + RES_GAP + DEBT,
        [
            "the pensioner ceases to reside in Canada, before or after "
            "becoming a pensioner",
            "six months have passed after the end of the month in which the "
            "pensioner ceased to reside in Canada",
        ],
        "Where a pensioner ceases to reside in Canada, whether before or "
        "after becoming a pensioner, payment of the pension shall be "
        "suspended six months after the end of the month in which the "
        "pensioner ceased to reside in Canada",
        defLinks=["OASPAY-2-PENSIONER", "OASPAY-2-PENSION"],
    ),
    R(
        "OASPAY-9-3B", "9(3)", "9", "permission", "the Minister",
        "Payment of a pension suspended under s. 9(3) may be resumed with "
        "the month in which the pensioner resumes residence in Canada."
        + DEBT,
        [
            "payment of the pension was suspended under s. 9(3)",
            "the pensioner resumes residence in Canada",
        ],
        "but payment may be resumed with the month in which the pensioner "
        "resumes residence in Canada.",
        defLinks=["OASPAY-2-PENSIONER", "OASPAY-2-PENSION"],
    ),
    R(
        "OASPAY-9-4", "9(4)", "9", "exemption",
        "a pensioner who had resided in Canada for at least twenty years "
        "after age eighteen when they ceased to reside in Canada",
        "In the circumstances of s. 9(3), payment may continue without "
        "suspension if the pensioner establishes that, when they ceased to "
        "reside in Canada, they had resided in Canada for at least 20 years "
        "after turning 18." + RES_ONLY_GAP + fr_note(
            "Malgr\u00e9 le paragraphe (3), le service de la pension n\u2019est "
            "pas suspendu"
        ) + DEBT,
        [
            "the circumstances described in s. 9(3) apply",
            "the pensioner establishes that at the time they ceased to reside "
            "in Canada they had resided in Canada for at least twenty years "
            "after attaining the age of eighteen years",
        ],
        "In the circumstances described in subsection (3), payment of the "
        "pension may be continued without suspension if the pensioner "
        "establishes that at the time the pensioner ceased to reside in "
        "Canada the pensioner had resided in Canada for at least twenty years "
        "after attaining the age of eighteen years.",
        overrides=[
            E(
                "exception",
                "9(3)",
                "payment of the pension may be continued without suspension",
                "Twenty years of adult residence in Canada takes the "
                "pensioner out of the s. 9(3) non-residence suspension.",
            )
        ],
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-PENSIONER"],
    ),
    R(
        "OASPAY-9-5A", "9(5)", "9", "power", "the Minister",
        "Where a pensioner fails to comply with any provision of the Act or "
        "the regulations, payment of the pension may be suspended." + DEBT,
        [
            "the pensioner fails to comply with any of the provisions of the "
            "Act or the regulations",
        ],
        "Where a pensioner fails to comply with any of the provisions of this "
        "Act or the regulations, payment of the pension may be suspended",
        defLinks=["OASPAY-2-PENSIONER", "OASPAY-2-PENSION"],
    ),
    R(
        "OASPAY-9-5B", "9(5)", "9", "permission", "the Minister",
        "Where a pension is suspended under s. 9(5), payment may be resumed "
        "when the pensioner has complied with the provisions of the Act or "
        "the regulations they had failed to comply with." + DEBT,
        [
            "payment of the pension was suspended under s. 9(5)",
            "the pensioner has complied with those provisions",
        ],
        "and where a pension is so suspended, payment may be resumed when the "
        "pensioner has complied with those provisions.",
        defLinks=["OASPAY-2-PENSIONER", "OASPAY-2-PENSION"],
    ),
    # ---------------- s. 9.1: Request that pension cease ----------------
    R(
        "OASPAY-9.1-1", "9.1(1)", "9.1", "permission", "a pensioner",
        "Any pensioner may ask the Minister in writing that their pension "
        "cease to be payable." + DEBT,
        ["the request is made to the Minister in writing"],
        "Any pensioner may make a request to the Minister in writing that "
        "their pension cease to be payable.",
        defLinks=["OASPAY-2-PENSIONER", "OASPAY-2-MINISTER",
                  "OASPAY-2-PENSION"],
    ),
    R(
        "OASPAY-9.1-2", "9.1(2)", "9.1", "duty", "the Crown",
        "A pension ceases to be payable on the last day of the month in which "
        "the Minister approves a request under s. 9.1(1)." + DEBT,
        ["the Minister approves a request under s. 9.1(1)"],
        "A pension shall cease to be payable on the last day of the month in "
        "which the Minister approves a request under subsection (1).",
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-MINISTER"],
    ),
    R(
        "OASPAY-9.1-3", "9.1(3)", "9.1", "permission", "a pensioner",
        "A pensioner whose pension has ceased to be payable under s. 9.1(2) "
        "may ask the Minister in writing that it be reinstated." + DEBT,
        [
            "the pensioner's pension has ceased to be payable under "
            "s. 9.1(2)",
            "the request is made to the Minister in writing",
        ],
        "A pensioner whose pension has ceased to be payable under subsection "
        "(2) may make a request in writing to the Minister that their pension "
        "be reinstated.",
        defLinks=["OASPAY-2-PENSIONER", "OASPAY-2-MINISTER",
                  "OASPAY-2-PENSION"],
    ),
    R(
        "OASPAY-9.1-4", "9.1(4)", "9.1", "duty", "the Crown",
        "A pension is reinstated, and payment begins, in the later of the "
        "month after the month in which the Minister receives a request under "
        "s. 9.1(3) and the month the pensioner chooses in the request. The "
        "'whichever is later' choice is recorded as a condition, not a typed "
        "formula (it chooses a month, not an amount)." + DEBT,
        [
            "the Minister has received a request under s. 9.1(3)",
            "payment commences in the month following the month of receipt "
            "or in the month chosen by the pensioner in the request, whichever "
            "is later",
        ],
        "A pension shall be reinstated and payment shall commence in the "
        "month following the month in which the Minister receives a request "
        "under subsection (3) or in the month chosen by the pensioner in the "
        "request, whichever is later.",
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-MINISTER",
                  "OASPAY-2-PENSIONER"],
    ),
    # ---------------- s. 9.2: Resumption after incarceration ----------------
    R(
        "OASPAY-9.2-RESUME", "9.2", "9.2", "duty", "the Crown",
        "Payment of a pension suspended because of s. 5(3) (incarceration) "
        "resumes in respect of the month in which the pensioner is released, "
        "but only after they notify the Minister in writing, before or after "
        "release. Relied on by reference: the s. 5(3) incarceration rule "
        "(sibling block oas-pension-eligibility-amount, OASP-5-3)." + DEBT,
        [
            "payment of the pension is suspended by virtue of s. 5(3)",
            "the pensioner is released",
            "the pensioner notifies the Minister in writing, before or after "
            "their release",
        ],
        "Payment of a pension that is suspended by virtue of subsection 5(3) "
        "shall resume in respect of the month in which a pensioner is "
        "released but only after they notify the Minister in writing before "
        "or after their release.",
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-PENSIONER",
                  "OASPAY-2-MINISTER", "OASPAY-2-RELEASE"],
    ),
    # ---------------- s. 9.3: Cancellation ----------------
    R(
        "OASPAY-9.3-1", "9.3(1)", "9.3", "permission", "a pensioner",
        "A pensioner may, in the prescribed manner and within the prescribed "
        "time after payment of the pension has begun, request cancellation "
        "of the pension. Named gaps: the prescribed manner and time (Old Age "
        "Security Regulations)." + DEBT,
        [
            "payment of the pension has commenced",
            "the request is made in the prescribed manner and within the "
            "prescribed time after payment commenced",
        ],
        "A pensioner may, in the prescribed manner and within the prescribed "
        "time after payment of a pension has commenced, request cancellation "
        "of that pension.",
        defLinks=["OASPAY-2-PENSIONER", "OASPAY-2-PRESCRIBED",
                  "OASPAY-2-PENSION"],
    ),
    R(
        "OASPAY-9.3-2-a", "9.3(2)(a)", "9.3", "definition", "the Act",
        "If a cancellation request is granted and every amount of the pension "
        "and related supplement and allowance is repaid within the prescribed "
        "time, the application for that pension is deemed never to have been "
        "made." + DEBT,
        [
            "the request under s. 9.3(1) is granted",
            "the amount of any pension and related supplement and allowance is "
            "repaid within the prescribed time",
        ],
        "If the request is granted and the amount of any pension and related "
        "supplement and allowance is repaid within the prescribed time, (a) "
        "the application for that pension is deemed never to have been made",
        overrides=[
            E(
                "deeming",
                "the application for the cancelled pension",
                "the application for that pension is deemed never to have "
                "been made",
                "On cancellation and repayment the application is treated as "
                "never made. The target is a subject matter, not a "
                "provision, so the edge is never marked encoded "
                "(docs/rule-shape.md).",
            )
        ],
        defLinks=["OASPAY-2-APPLICATION", "OASPAY-2-PENSION",
                  "OASPAY-2-SUPPLEMENT", "OASPAY-2-ALLOWANCE",
                  "OASPAY-2-PRESCRIBED"],
    ),
    R(
        "OASPAY-9.3-2-b", "9.3(2)(b)", "9.3", "definition", "the Act",
        "If a cancellation request is granted and the amounts are repaid "
        "within the prescribed time, the pension is deemed, for the purposes "
        "of the Act, not to have been payable during the period in question."
        + DEBT,
        [
            "the request under s. 9.3(1) is granted",
            "the amount of any pension and related supplement and allowance is "
            "repaid within the prescribed time",
        ],
        "(b) the pension is deemed for the purposes of this Act not to have "
        "been payable during the period in question.",
        overrides=[
            E(
                "deeming",
                "the cancelled pension's payability during the period in "
                "question",
                "the pension is deemed for the purposes of this Act not to "
                "have been payable during the period in question",
                "On cancellation and repayment the pension is treated as "
                "never payable for the period. The target is a subject "
                "matter, so the edge is never marked encoded.",
            )
        ],
        defLinks=["OASPAY-2-PENSION", "OASPAY-2-SUPPLEMENT",
                  "OASPAY-2-ALLOWANCE", "OASPAY-2-PRESCRIBED"],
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
    ("OASPAY-8-2", "8(1)", "notwithstanding"),
    ("OASPAY-8-2.1", "8(1)", "notwithstanding"),
    ("OASPAY-9-2", "9(1)", "exception"),
    ("OASPAY-9-4", "9(3)", "exception"),
    ("OASPAY-9.3-2-a", "the application for the cancelled pension", "deeming"),
]

# Pre-drafting golden cases fixed from the provision text before the draft
# was run (12 Dec 2026). See claim #935.
GOLDEN = [
    (
        "golden_9_twenty_year_residence_lifts_both_suspensions",
        '(edgeExists rules "OASPAY-9-2" "9(1)" .exception && '
        'edgeExists rules "OASPAY-9-4" "9(3)" .exception && '
        'rule_OASPAY_9_1A.kind == .duty && rule_OASPAY_9_3A.kind == .duty) '
        '= true',
    ),
    (
        "golden_8_retroactivity_and_release_override_commencement",
        '(edgeExists rules "OASPAY-8-2" "8(1)" .notwithstanding && '
        'edgeExists rules "OASPAY-8-2.1" "8(1)" .notwithstanding && '
        'rule_OASPAY_8_2.kind == .permission) = true',
    ),
    (
        "golden_9_3_cancellation_deems_both_ways",
        '(edgeExists rules "OASPAY-9.3-2-a" '
        '"the application for the cancelled pension" .deeming && '
        'edgeExists rules "OASPAY-9.3-2-b" '
        '"the cancelled pension\'s payability during the period in question" '
        '.deeming) = true',
    ),
    (
        "golden_release_rules_need_written_notice_and_release",
        '(rule_OASPAY_8_2_1.defLinks.contains "OASPAY-2-RELEASE" && '
        'rule_OASPAY_9_2_RESUME.defLinks.contains "OASPAY-2-RELEASE" && '
        'rule_OASPAY_9_2_RESUME.kind == .duty) = true',
    ),
    (
        "golden_pensioner_rests_on_an_approved_application",
        '(rule_OASPAY_2_PENSIONER.defLinks.contains "OASPAY-2-APPLICATION" && '
        'rule_OASPAY_9_1_1.defLinks.contains "OASPAY-2-PENSIONER" && '
        'rule_OASPAY_9_1_1.kind == .permission) = true',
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
        "-- Generated by tools/rules_oas-pension-payment.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Old Age Security Act (O-9): rules block oas-pension-payment "
        "(ss. 8 to 9.3)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.OasPensionPayment")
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
    lines.append("end CaLaw.Rules.OasPensionPayment")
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
        f"{CHAPTER} oas-pension-payment: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered OasPensionPayment.lean"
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
