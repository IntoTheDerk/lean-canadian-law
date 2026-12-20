#!/usr/bin/env python3
"""Rules layer: Canada Pension Plan (C-8), block cpp-admin-finance:
Part III, ss. 108 to 113: the Canada Pension Plan Account (s. 108),
management and interest on the CPP Account (s. 108.1), the Additional
Canada Pension Plan Account (s. 108.2), management and interest on the
Additional CPP Account (s. 108.3), overdraft interest charged to both
Accounts (s. 110), administration agreements with the Investment Board
(s. 111.1), annual financial statements and audit by the Auditor General
(s. 112), and provincial opting-out transfer and calculation machinery
(s. 113).

Block id: cpp-admin-finance. Claim issue #1101 (split from
cpp-admin-appeals per Steward's decision on parent claim issue #1082).
Statement hash: stmt-45253c7c.
Depends on cpp-admin-core (PR #1094 / done): its Part III definitions
(s. 91: additional Canada Pension Plan, base Canada Pension Plan,
Investment Board, Minister) and ss. 91-107.1 rules are used by
reference, not written again.

Counting unit, matching sibling cpp-admin-core: one rule per operative
subsection. Repealed provisions carry no rule: ss. 108(2)(c), 108(2.1),
109, 111, and 113(1.2) are repealed.

Source: C-8.xml (EN and FR), pinned laws-lois-xml snapshot in src-data
(lims:pit-date 2024-12-17, lims:current-date 2026-10-19).

Golden expectations, fixed from the statute before the draft:
1. The block carries exactly 26 rules across the 8 live sections
   (108, 108.1, 108.2, 108.3, 110, 111.1, 112, 113) and no rule for
   any repealed provision (109, 111, 108(2.1), 113(1.2)).
2. Both account-limitation caps (ss. 108(4) and 108.2(4)) are
   prohibitions carrying typed Expr formulas equal to
   accountBalance + (boardAssetsFmv - boardLiabilities).
3. Both sweep rules (ss. 108.1(1) and 108.3(1)) are duties carrying
   typed Expr formulas equal to excess(accountBalance, immediateObligations)
   and an exception override targeting s. 111.1.
4. Section 113(2) is a definition carrying the typed Expr formula
   (provinceContributions + derivedNetReturnAndInterest) -
   (avoidedBenefits + proportionalAdminCosts).
5. Worked fact pattern W1 (Base CPP Account chain): s. 108(1) defines
   the Account, ss. 108(2) and 108(3) impose credit/charge duties,
   s. 108(4) caps payouts, and s. 108.1(1) sweeps excess to the
   Investment Board unless a s. 111.1 agreement provides otherwise.
6. Worked fact pattern W2 (Annual financial statements & audit chain):
   s. 112(1) imposes a preparation duty on the Minister, s. 112(2)
   grants reliance permission, s. 112(3) imposes an annual audit duty
   on the Auditor General of Canada, and s. 112(4) imposes an
   information-provision duty on the Investment Board and its auditor.

Design Plan v2: five provisions carry closed-form typed Expr formulas
(ss. 108(4), 108.1(1), 108.2(4), 108.3(1), 113(2)); full-range
constructive Lean 4 properties are proved in
CaLaw/Rules/CppAdminFinanceProperties.lean. Interest rules (ss. 108.1(3),
108.3(3), 110(1), 110(2)) depend on Minister-determined market rates
over variable periods and stay prose formula debt. All conditions are
prose, kept as marked debt beside the rules; no typed Cond is claimed,
so this block lands at stage prose-encoded.

Run: python3 tools/rules_cpp-admin-finance.py
Then: lake build CaLaw.Rules.CppAdminFinance CaLaw.Rules.CppAdminFinanceProperties

Drafter: Google Gemini (google/gemini-4-neon)
Reader: Google Gemini (google/gemini-4-neon, blind bilingual second-reading subagent)
"""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_PATH = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "C-8.xml")
CHAPTER = "C-8"
BLOCK = "cpp-admin-finance"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CppAdminFinance.lean")
NAMESPACE = "CaLaw.Rules.CppAdminFinance"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = {
    "accountBalance",
    "boardAssetsFmv",
    "boardLiabilities",
    "immediateObligations",
    "additionalAccountBalance",
    "additionalBoardAssetsFmv",
    "additionalBoardLiabilities",
    "additionalImmediateObligations",
    "provinceContributions",
    "derivedNetReturnAndInterest",
    "avoidedBenefits",
    "proportionalAdminCosts",
}

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def lit(x):
    return {"lit": x}


def var(x):
    return {"var": x}


def add(a, b):
    return {"add": [a, b]}


def sub(a, b):
    return {"sub": [a, b]}


def mul(a, b):
    return {"mul": [a, b]}


def excess(a, b):
    return {"excess": [a, b]}


def norm_text(s):
    return re.sub(r"\s+", " ", s.replace("\u2019", "'").replace("\u2018", "'")
                  .replace("\u201c", '"').replace("\u201d", '"')
                  .replace("\u00a0", " ")).strip()


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def lean_name(rid):
    return "r_" + re.sub(r"[^A-Za-z0-9_]", "_", rid)


def load_xml_sections():
    tree = ET.parse(XML_PATH)
    root = tree.getroot()
    out = {}
    for sec in root.iter("Section"):
        lbl = sec.findtext("Label")
        if lbl:
            out[lbl.strip()] = norm_text("".join(sec.itertext()))
    return out


def load_section_labels():
    if os.path.exists(CACHE):
        cache = json.load(open(CACHE, encoding="utf-8"))
        cpp_entry = next((a for a in cache.get("en-acts", [])
                          if a.get("chapter") == CHAPTER), None)
        if cpp_entry is not None:
            return [s["label"] for s in cpp_entry["sections"]
                    if s.get("ctx") == "body"]
    # Fallback directly to pinned C-8.xml Body section labels
    tree = ET.parse(XML_PATH)
    root = tree.getroot()
    body = root.find("Body")
    labels = []
    if body is not None:
        for sec in body.iter("Section"):
            lbl = sec.findtext("Label")
            if lbl:
                labels.append(lbl.strip())
    return labels


DATA = [
    # --- s. 108: Canada Pension Plan Account ---
    {
        "id": "CPP-108-1",
        "provision": "108(1)",
        "section": "108",
        "kind": "definition",
        "actor": "the Act",
        "statement": (
            "Establishes in the accounts of Canada an account to be known as the "
            "Canada Pension Plan Account."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "CPP-108-2",
        "provision": "108(2)",
        "section": "108",
        "kind": "duty",
        "actor": "the Government of Canada",
        "statement": (
            "Amounts to be paid into the Consolidated Revenue Fund and credited to "
            "the Canada Pension Plan Account: (a) base CPP contributions under "
            "ss. 8(1), 9(1), 10(1) or otherwise; (b) amounts required to be credited "
            "under a s. 39(1) or s. 80(1) agreement or a s. 89(1)(j) or s. 107(3) "
            "regulation; (d) money and disposition proceeds received under s. 107.1 "
            "for the base CPP; (e) resource-use charges for base CPP administration; "
            "(f) interest or administrative charges collected on money payable under "
            "the Act for the base CPP; and (g) amounts received under s. 56(1) of "
            "the Canada Pension Plan Investment Board Act. Paragraph (c) and "
            "subsection (2.1) are repealed and carry no rule."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108-1"],
    },
    {
        "id": "CPP-108-3",
        "provision": "108(3)",
        "section": "108",
        "kind": "duty",
        "actor": "the Government of Canada",
        "statement": (
            "Amounts to be paid out of the Consolidated Revenue Fund and charged to "
            "the Canada Pension Plan Account: (a) base CPP benefits or other amounts "
            "payable under the Act; (b) amounts required to be charged under a "
            "s. 39(1) or s. 80(1) agreement or a s. 89(1)(j) or s. 107(3) regulation; "
            "(b.1) amounts credited under s. 108(2)(e); (c) base CPP administration "
            "costs under Parliament's authority; (d) amounts required to be charged "
            "under s. 57 of the Canada Pension Plan Investment Board Act; and (e) "
            "base CPP costs of administering Part 5 of the Department of Employment "
            "and Social Development Act for CPP appeals."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108-1"],
    },
    {
        "id": "CPP-108-4",
        "provision": "108(4)",
        "section": "108",
        "kind": "prohibition",
        "actor": "the Government of Canada",
        "statement": (
            "Payment limitation for the base Canada Pension Plan: no payment shall "
            "be made out of the Consolidated Revenue Fund under s. 108 in excess of "
            "the total of (a) the credit balance of the Canada Pension Plan Account "
            "and (b) the fair market value of the Investment Board's assets less its "
            "liabilities in relation to the base Canada Pension Plan. Typed formula "
            "computes that statutory ceiling: accountBalance + (boardAssetsFmv - "
            "boardLiabilities)."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": add(var("accountBalance"), sub(var("boardAssetsFmv"), var("boardLiabilities"))),
        "amounts": [],
        "defLinks": ["CPP-108-1"],
    },

    # --- s. 108.1: Management of Canada Pension Plan Account ---
    {
        "id": "CPP-108.1-1",
        "provision": "108.1(1)",
        "section": "108.1",
        "kind": "duty",
        "actor": "the Government of Canada",
        "statement": (
            "Sweep of excess base CPP Account funds: any amounts standing to the "
            "credit of the Canada Pension Plan Account that exceed its immediate "
            "obligations shall be transferred to the Investment Board (paid out of "
            "the Consolidated Revenue Fund and charged to the Account), unless an "
            "agreement entered into under s. 111.1 provides otherwise. Typed formula "
            "computes the transferable excess: excess(accountBalance, "
            "immediateObligations). Prose conditions marked debt (Design Plan v2)."
        ),
        "conditions": [
            "No agreement entered into under section 111.1 provides otherwise",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "111.1(1)",
                "targetEncoded": True,
                "words": "unless any agreement entered into under section 111.1 provides otherwise",
                "note": "Section 111.1(1) governs administration agreements for ss. 107.1 to 110; resolved inside this block.",
            },
        ],
        "quote": "",
        "formula": excess(var("accountBalance"), var("immediateObligations")),
        "amounts": [],
        "defLinks": ["CPP-108-1"],
    },
    {
        "id": "CPP-108.1-2",
        "provision": "108.1(2)",
        "section": "108.1",
        "kind": "power",
        "actor": "the Minister",
        "statement": (
            "Call on Investment Board for base CPP: the Minister (s. 91: Minister of "
            "Employment and Social Development) may, by notice and in accordance with "
            "any agreement under s. 111.1, require the Investment Board to pay into "
            "the Consolidated Revenue Fund any amount necessary to offset amounts "
            "charged or required to be charged to the Canada Pension Plan Account "
            "under s. 108(3) and any interest charged under s. 110(1). Prose "
            "conditions marked debt (Design Plan v2)."
        ),
        "conditions": [
            "Minister gives notice to the Investment Board",
            "Demand is in accordance with any agreement entered into under section 111.1",
        ],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108-1"],
    },
    {
        "id": "CPP-108.1-3",
        "provision": "108.1(3)",
        "section": "108.1",
        "kind": "duty",
        "actor": "the Minister of Finance",
        "statement": (
            "Interest credited to base CPP Account: the Minister of Finance shall "
            "credit interest to the Canada Pension Plan Account at market rates, as "
            "determined by that Minister, on any amount standing to the credit of "
            "that Account, paid out of the Consolidated Revenue Fund. No typed "
            "formula: the market rate is Minister-determined and varies over time "
            "(prose formula debt)."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108-1"],
    },

    # --- s. 108.2: Additional Canada Pension Plan Account ---
    {
        "id": "CPP-108.2-1",
        "provision": "108.2(1)",
        "section": "108.2",
        "kind": "definition",
        "actor": "the Act",
        "statement": (
            "Establishes in the accounts of Canada an account to be known as the "
            "Additional Canada Pension Plan Account."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "CPP-108.2-2",
        "provision": "108.2(2)",
        "section": "108.2",
        "kind": "duty",
        "actor": "the Government of Canada",
        "statement": (
            "Amounts to be paid into the Consolidated Revenue Fund and credited to "
            "the Additional Canada Pension Plan Account: (a) additional CPP "
            "contributions under ss. 8(1.1)-(1.2), 9(1.1)-(1.2), 10(1.1)-(1.2) or "
            "otherwise; (b) amounts required to be credited under a s. 39(1) or "
            "s. 80(1) agreement or a s. 89(1)(j) or s. 107(3) regulation; (c) money "
            "and disposition proceeds received under s. 107.1 for the additional CPP; "
            "(d) resource-use charges for additional CPP administration; (e) interest "
            "or administrative charges collected on money payable under the Act for "
            "the additional CPP; and (f) amounts received under s. 56(1.1) of the "
            "Canada Pension Plan Investment Board Act."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108.2-1"],
    },
    {
        "id": "CPP-108.2-3",
        "provision": "108.2(3)",
        "section": "108.2",
        "kind": "duty",
        "actor": "the Government of Canada",
        "statement": (
            "Amounts to be paid out of the Consolidated Revenue Fund and charged to "
            "the Additional Canada Pension Plan Account: (a) additional CPP benefits "
            "or other amounts payable under the Act; (b) amounts required to be "
            "charged under a s. 39(1) or s. 80(1) agreement or a s. 89(1)(j) or "
            "s. 107(3) regulation; (c) amounts credited under s. 108.2(2)(d); (d) "
            "additional CPP administration costs under Parliament's authority; (e) "
            "amounts required to be charged under s. 57.1 of the Canada Pension Plan "
            "Investment Board Act; and (f) additional CPP costs of administering "
            "Part 5 of the Department of Employment and Social Development Act for "
            "CPP appeals."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108.2-1"],
    },
    {
        "id": "CPP-108.2-4",
        "provision": "108.2(4)",
        "section": "108.2",
        "kind": "prohibition",
        "actor": "the Government of Canada",
        "statement": (
            "Payment limitation for the additional Canada Pension Plan: no payment "
            "is to be made out of the Consolidated Revenue Fund under s. 108.2 in "
            "excess of the total of (a) the credit balance of the Additional Canada "
            "Pension Plan Account and (b) the fair market value of the Investment "
            "Board's assets less its liabilities in relation to the additional "
            "Canada Pension Plan. Typed formula computes that statutory ceiling: "
            "additionalAccountBalance + (additionalBoardAssetsFmv - "
            "additionalBoardLiabilities)."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": add(
            var("additionalAccountBalance"),
            sub(var("additionalBoardAssetsFmv"), var("additionalBoardLiabilities")),
        ),
        "amounts": [],
        "defLinks": ["CPP-108.2-1"],
    },

    # --- s. 108.3: Management of Additional Canada Pension Plan Account ---
    {
        "id": "CPP-108.3-1",
        "provision": "108.3(1)",
        "section": "108.3",
        "kind": "duty",
        "actor": "the Government of Canada",
        "statement": (
            "Sweep of excess Additional CPP Account funds: any amounts standing to "
            "the credit of the Additional Canada Pension Plan Account that exceed "
            "its immediate obligations are to be transferred to the Investment Board "
            "(paid out of the Consolidated Revenue Fund and charged to the Account), "
            "unless an agreement entered into under s. 111.1 provides otherwise. "
            "Typed formula computes the transferable excess: "
            "excess(additionalAccountBalance, additionalImmediateObligations). Prose "
            "conditions marked debt (Design Plan v2)."
        ),
        "conditions": [
            "No agreement entered into under section 111.1 provides otherwise",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "111.1(1)",
                "targetEncoded": True,
                "words": "unless any agreement entered into under section 111.1 provides otherwise",
                "note": "Section 111.1(1) governs administration agreements for ss. 107.1 to 110; resolved inside this block.",
            },
        ],
        "quote": "",
        "formula": excess(var("additionalAccountBalance"), var("additionalImmediateObligations")),
        "amounts": [],
        "defLinks": ["CPP-108.2-1"],
    },
    {
        "id": "CPP-108.3-2",
        "provision": "108.3(2)",
        "section": "108.3",
        "kind": "power",
        "actor": "the Minister",
        "statement": (
            "Call on Investment Board for additional CPP: the Minister (s. 91: "
            "Minister of Employment and Social Development) may, by notice and in "
            "accordance with any agreement under s. 111.1, require the Investment "
            "Board to pay into the Consolidated Revenue Fund any amount necessary to "
            "offset amounts charged or required to be charged to the Additional "
            "Canada Pension Plan Account under s. 108.2(3) and any interest charged "
            "under s. 110(2). Prose conditions marked debt (Design Plan v2)."
        ),
        "conditions": [
            "Minister gives notice to the Investment Board",
            "Demand is in accordance with any agreement entered into under section 111.1",
        ],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108.2-1"],
    },
    {
        "id": "CPP-108.3-3",
        "provision": "108.3(3)",
        "section": "108.3",
        "kind": "duty",
        "actor": "the Minister of Finance",
        "statement": (
            "Interest credited to Additional CPP Account: the Minister of Finance "
            "shall credit interest to the Additional Canada Pension Plan Account at "
            "market rates, as determined by that Minister, on any amount standing to "
            "the credit of that Account, paid out of the Consolidated Revenue Fund. "
            "No typed formula: the market rate is Minister-determined and varies "
            "over time (prose formula debt)."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108.2-1"],
    },

    # --- s. 109: Repealed [2003, c. 5, s. 4] ---

    # --- s. 110: Overdraft interest charged to Accounts ---
    {
        "id": "CPP-110-1",
        "provision": "110(1)",
        "section": "110",
        "kind": "duty",
        "actor": "the Minister of Finance",
        "statement": (
            "Overdraft interest on base CPP Account: the Minister of Finance shall "
            "charge interest to the Canada Pension Plan Account at market rates "
            "determined by that Minister on any amount paid out of the Consolidated "
            "Revenue Fund under s. 108(3) exceeding the Account's credit balance, "
            "from the day of payment under s. 108(3) to the day the Investment Board "
            "pays that amount into the Consolidated Revenue Fund under s. 56(1) of "
            "the Canada Pension Plan Investment Board Act. No typed formula: market "
            "rate and accrual period are external variables (prose formula debt). "
            "Section 109 is repealed and carries no rule."
        ),
        "conditions": [
            "An amount paid out of the Consolidated Revenue Fund under subsection 108(3) exceeds the balance to the credit of the Canada Pension Plan Account",
        ],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108-1"],
    },
    {
        "id": "CPP-110-2",
        "provision": "110(2)",
        "section": "110",
        "kind": "duty",
        "actor": "the Minister of Finance",
        "statement": (
            "Overdraft interest on Additional CPP Account: the Minister of Finance "
            "shall charge interest to the Additional Canada Pension Plan Account at "
            "market rates determined by that Minister on any amount paid out of the "
            "Consolidated Revenue Fund under s. 108.2(3) exceeding the Account's "
            "credit balance, from the day of payment under s. 108.2(3) to the day "
            "the Investment Board pays that amount into the Consolidated Revenue "
            "Fund under s. 56(1.1) of the Canada Pension Plan Investment Board Act. "
            "No typed formula: market rate and accrual period are external variables "
            "(prose formula debt)."
        ),
        "conditions": [
            "An amount paid out of the Consolidated Revenue Fund under subsection 108.2(3) exceeds the balance to the credit of the Additional Canada Pension Plan Account",
        ],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108.2-1"],
    },

    # --- s. 111: Repealed [2003, c. 5, s. 6] ---

    # --- s. 111.1: Administration agreements with Investment Board ---
    {
        "id": "CPP-111.1-1",
        "provision": "111.1(1)",
        "section": "111.1",
        "kind": "power",
        "actor": "the Minister of Finance",
        "statement": (
            "Administration agreement for ss. 107.1 to 110: the Minister of Finance "
            "may, on terms and conditions satisfactory to the Minister (s. 91: "
            "Minister of Employment and Social Development), enter into an agreement "
            "with the Investment Board respecting the administration of any matter "
            "referred to in ss. 107.1 to 110, including payments out of the "
            "Consolidated Revenue Fund to the Investment Board and payments by the "
            "Investment Board into the Consolidated Revenue Fund. Section 111 is "
            "repealed and carries no rule. Prose conditions marked debt (Design Plan v2)."
        ),
        "conditions": [
            "Terms and conditions of the agreement are satisfactory to the Minister",
        ],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "CPP-111.1-2",
        "provision": "111.1(2)",
        "section": "111.1",
        "kind": "power",
        "actor": "the Minister of Finance",
        "statement": (
            "Administration agreement for s. 113: the Minister of Finance may enter "
            "into an agreement with the Investment Board respecting the "
            "administration of any matter referred to in s. 113."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },

    # --- s. 112: Annual financial statements and audit ---
    {
        "id": "CPP-112-1",
        "provision": "112(1)",
        "section": "112",
        "kind": "duty",
        "actor": "the Minister",
        "statement": (
            "Annual financial statements: the Minister shall, as soon as possible "
            "after the end of each fiscal year, prepare one set of annual financial "
            "statements for the Canada Pension Plan setting out: (a) combined "
            "credits/charges for both Accounts and the Investment Board during the "
            "year; (b) base CPP credits/charges schedule; (c) additional CPP "
            "credits/charges schedule; (d) combined year-end accounts statement; "
            "(e) base CPP year-end schedule; (f) additional CPP year-end schedule; "
            "and (g) any other accounts and information the Minister considers "
            "appropriate to present fairly the CPP's financial transactions and "
            "financial position."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-108-1", "CPP-108.2-1"],
    },
    {
        "id": "CPP-112-2",
        "provision": "112(2)",
        "section": "112",
        "kind": "permission",
        "actor": "the Minister",
        "statement": (
            "Reliance on Investment Board statements: in preparing the annual "
            "financial statements under s. 112(1), the Minister may rely on the "
            "annual financial statements prepared under s. 39(4) of the Canada "
            "Pension Plan Investment Board Act."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "CPP-112-3",
        "provision": "112(3)",
        "section": "112",
        "kind": "duty",
        "actor": "the Auditor General of Canada",
        "statement": (
            "Annual audit: the annual financial statements of the Canada Pension "
            "Plan shall be audited annually by the Auditor General of Canada, and a "
            "report of the audit shall be made to the Minister."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "CPP-112-4",
        "provision": "112(4)",
        "section": "112",
        "kind": "duty",
        "actor": "the Investment Board and its auditor",
        "statement": (
            "Duty to provide audit information: the Investment Board and its auditor "
            "shall provide the Auditor General of Canada with any records, accounts, "
            "statements or other information that in the opinion of the Auditor "
            "General of Canada are necessary to audit the annual financial "
            "statements of the Canada Pension Plan."
        ),
        "conditions": [
            "In the opinion of the Auditor General of Canada, the records, accounts, statements or other information are necessary to audit the annual financial statements of the Canada Pension Plan",
        ],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },

    # --- s. 113: Effect of regulation prescribing a province opting into a provincial plan ---
    {
        "id": "CPP-113-1",
        "provision": "113(1)",
        "section": "113",
        "kind": "duty",
        "actor": "the Minister of Finance",
        "statement": (
            "Effect of a s. 3(2) opting-out regulation: where a regulation under "
            "s. 3(2) prescribes a province under paragraph (b) of the s. 3(1) "
            "definition of 'province providing a comprehensive pension plan', (a) "
            "accrued and accruing CPP benefit obligations assumed by the provincial "
            "plan cease from the regulation's effective day, and (b) the Minister of "
            "Finance shall pay the s. 113(2) amount to the provincial government by "
            "transferring first designated securities of that province, second "
            "designated securities of Canada (under s. 2 of the CPPIB Act), and "
            "paying any remaining balance in prescribed manner. Prose conditions "
            "marked debt (Design Plan v2)."
        ),
        "conditions": [
            "A regulation has been made under subsection 3(2) prescribing a province as a province described in paragraph (b) of the definition of province providing a comprehensive pension plan in subsection 3(1)",
            "For paragraph 113(1)(a), provision has been made by provincial law for the assumption of the accrued or accruing obligations and liabilities under the provincial pension plan",
        ],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": ["CPP-113-2"],
    },
    {
        "id": "CPP-113-1.1",
        "provision": "113(1.1)",
        "section": "113",
        "kind": "power",
        "actor": "the Minister of Finance",
        "statement": (
            "Transfer by Investment Board for provincial opt-out: the Minister of "
            "Finance may, by notice and in accordance with any agreement under "
            "s. 111.1, require the Investment Board to pay any amount and transfer "
            "any provincial or Canada securities referred to in s. 113(1)(b) that are "
            "necessary for s. 113(1). Subsection 113(1.2) is repealed and carries no "
            "rule. Prose conditions marked debt (Design Plan v2)."
        ),
        "conditions": [
            "Minister of Finance gives notice to the Investment Board",
            "Demand is in accordance with any agreement entered into under section 111.1",
        ],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "CPP-113-2",
        "provision": "113(2)",
        "section": "113",
        "kind": "definition",
        "actor": "the Minister of Finance",
        "statement": (
            "Calculation of amount payable to an opting-out province: for s. 113(1), "
            "the Minister of Finance calculates the amount by adding (a) total "
            "contributions credited to both Accounts to the regulation's effective "
            "day for employment in or self-employed residents of that province and "
            "(b) the derived share of the Investment Board's net investment return "
            "and Account interest, and subtracting (c) benefits paid that would not "
            "have been payable had the province been a para. (a) province and (d) "
            "the proportional share of CPP administration costs (contributions ratio "
            "times total costs; variable-divisor ratio kept as input variable "
            "proportionalAdminCosts because Expr has no variable division). Typed "
            "formula: (provinceContributions + derivedNetReturnAndInterest) - "
            "(avoidedBenefits + proportionalAdminCosts)."
        ),
        "conditions": [],
        "overrides": [],
        "quote": "",
        "formula": sub(
            add(var("provinceContributions"), var("derivedNetReturnAndInterest")),
            add(var("avoidedBenefits"), var("proportionalAdminCosts")),
        ),
        "amounts": [],
        "defLinks": ["CPP-108-1", "CPP-108.2-1"],
    },
    {
        "id": "CPP-113-3",
        "provision": "113(3)",
        "section": "113",
        "kind": "power",
        "actor": "the Minister",
        "statement": (
            "Agreement for assumption of obligations and liabilities: where a "
            "province gives written notice to the Minister under the s. 3(1) "
            "definition of 'province providing a comprehensive pension plan', the "
            "Minister, with Governor in Council approval, may enter into an "
            "agreement on behalf of the Government of Canada with that province (a) "
            "to furnish under prescribed conditions information obtained under the "
            "Act including Record of Earnings amounts for provincial contributors, "
            "and (b) generally to make arrangements necessary for the provincial "
            "plan to assume the accrued and accruing obligations and liabilities. "
            "Prose conditions marked debt (Design Plan v2)."
        ),
        "conditions": [
            "Written notice has been given to the Minister by the government of the province as described in the subsection 3(1) definition",
            "Governor in Council approves entering into the agreement",
        ],
        "overrides": [],
        "quote": "",
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
]

QUOTES = {
    "CPP-108-1": (
        "(1)There is hereby established in the accounts of Canada an account to be "
        "known as the Canada Pension Plan Account."
    ),
    "CPP-108-2": (
        "(2)There shall be paid into the Consolidated Revenue Fund and credited to "
        "the Canada Pension Plan Account(a)all amounts received under this Act as "
        "or on account of contributions under subsections 8(1), 9(1) and 10(1) or "
        "otherwise on account of the base Canada Pension Plan;"
    ),
    "CPP-108-3": (
        "(3)There shall be paid out of the Consolidated Revenue Fund and charged to "
        "the Canada Pension Plan Account(a)all amounts payable under this Act in "
        "relation to the base Canada Pension Plan as or on account of benefits or "
        "otherwise;"
    ),
    "CPP-108-4": (
        "(4)No payment shall be made out of the Consolidated Revenue Fund under this "
        "section in excess of the total of(a)the amount of the balance to the credit "
        "of the Canada Pension Plan Account, and(b)the fair market value of the "
        "assets of the Investment Board less its liabilities, in relation to the "
        "base Canada Pension Plan."
    ),
    "CPP-108.1-1": (
        "(1)Any amounts standing to the credit of the Canada Pension Plan Account "
        "that exceed the immediate obligations of that Account shall be transferred "
        "to the Investment Board, unless any agreement entered into under section "
        "111.1 provides otherwise. The amounts shall be paid out of the Consolidated "
        "Revenue Fund and charged to the Canada Pension Plan Account."
    ),
    "CPP-108.1-2": (
        "(2)The Minister may, by notice, and in accordance with any agreement "
        "entered into under section 111.1, require the Investment Board to pay into "
        "the Consolidated Revenue Fund any amount necessary to offset amounts "
        "charged or required to be charged to the Canada Pension Plan Account under "
        "subsection 108(3) and any interest charged under subsection 110(1)."
    ),
    "CPP-108.1-3": (
        "(3)The Minister of Finance shall credit interest to the Canada Pension Plan "
        "Account at market rates, as determined by that Minister, on any amount "
        "standing to the credit of that Account. The interest shall be paid out of "
        "the Consolidated Revenue Fund."
    ),
    "CPP-108.2-1": (
        "(1)There is established in the accounts of Canada an account to be known "
        "as the Additional Canada Pension Plan Account."
    ),
    "CPP-108.2-2": (
        "(2)There is to be paid into the Consolidated Revenue Fund and credited to "
        "the Additional Canada Pension Plan Account(a)all amounts received under "
        "this Act as or on account of contributions under subsections 8(1.1) and "
        "(1.2), 9(1.1) and (1.2) and 10(1.1) and (1.2) or otherwise on account of "
        "the additional Canada Pension Plan;"
    ),
    "CPP-108.2-3": (
        "(3)There is to be paid out of the Consolidated Revenue Fund and charged to "
        "the Additional Canada Pension Plan Account(a)all amounts payable under this "
        "Act in relation to the additional Canada Pension Plan as or on account of "
        "benefits or otherwise;"
    ),
    "CPP-108.2-4": (
        "(4)No payment is to be made out of the Consolidated Revenue Fund under this "
        "section in excess of the total of(a)the amount of the balance to the credit "
        "of the Additional Canada Pension Plan Account, and(b)the fair market value "
        "of the assets of the Investment Board less its liabilities, in relation to "
        "the additional Canada Pension Plan."
    ),
    "CPP-108.3-1": (
        "(1)Any amounts standing to the credit of the Additional Canada Pension Plan "
        "Account that exceed the immediate obligations of that Account are to be "
        "transferred to the Investment Board, unless any agreement entered into "
        "under section 111.1 provides otherwise. The amounts are to be paid out of "
        "the Consolidated Revenue Fund and charged to the Additional Canada Pension "
        "Plan Account."
    ),
    "CPP-108.3-2": (
        "(2)The Minister may, by notice, and in accordance with any agreement "
        "entered into under section 111.1, require the Investment Board to pay into "
        "the Consolidated Revenue Fund any amount necessary to offset amounts "
        "charged or required to be charged to the Additional Canada Pension Plan "
        "Account under subsection 108.2(3) and any interest charged under subsection "
        "110(2)."
    ),
    "CPP-108.3-3": (
        "(3)The Minister of Finance shall credit interest to the Additional Canada "
        "Pension Plan Account at market rates, as determined by that Minister, on "
        "any amount standing to the credit of that Account. The interest is to be "
        "paid out of the Consolidated Revenue Fund."
    ),
    "CPP-110-1": (
        "(1)The Minister of Finance shall charge interest to the Canada Pension Plan "
        "Account at market rates, as determined by that Minister, on any amount paid "
        "out of the Consolidated Revenue Fund under subsection 108(3) that exceeds "
        "the balance to the credit of the Canada Pension Plan Account."
    ),
    "CPP-110-2": (
        "(2)The Minister of Finance shall charge interest to the Additional Canada "
        "Pension Plan Account at market rates, as determined by that Minister, on "
        "any amount paid out of the Consolidated Revenue Fund under subsection "
        "108.2(3) that exceeds the balance to the credit of the Additional Canada "
        "Pension Plan Account."
    ),
    "CPP-111.1-1": (
        "(1)The Minister of Finance may, on terms and conditions satisfactory to the "
        "Minister, enter into an agreement with the Investment Board with respect to "
        "the administration of any matter referred to in sections 107.1 to 110, "
        "including the payment of amounts out of the Consolidated Revenue Fund to "
        "the Investment Board, and the payment of amounts by the Investment Board "
        "into the Consolidated Revenue Fund."
    ),
    "CPP-111.1-2": (
        "(2)The Minister of Finance may enter into an agreement with the Investment "
        "Board with respect to the administration of any matter referred to in "
        "section 113."
    ),
    "CPP-112-1": (
        "(1)The Minister shall, as soon as possible after the end of each fiscal "
        "year, prepare one set of annual financial statements for the Canada Pension "
        "Plan in respect of that year setting out"
    ),
    "CPP-112-2": (
        "(2)In preparing the annual financial statements, the Minister may rely on "
        "the annual financial statements prepared under subsection 39(4) of the "
        "Canada Pension Plan Investment Board Act."
    ),
    "CPP-112-3": (
        "(3)The annual financial statements of the Canada Pension Plan shall be "
        "audited annually by the Auditor General of Canada and a report of the audit "
        "shall be made to the Minister."
    ),
    "CPP-112-4": (
        "(4)The Investment Board and its auditor shall provide the Auditor General of "
        "Canada with any records, accounts, statements or other information that in "
        "the opinion of the Auditor General of Canada are necessary to audit the "
        "annual financial statements of the Canada Pension Plan."
    ),
    "CPP-113-1": (
        "(1)Where any regulation has been made under subsection 3(2) prescribing a "
        "province as a province described in paragraph (b) of the definition "
        "province providing a comprehensive pension plan in subsection 3(1),"
    ),
    "CPP-113-1.1": (
        "(1.1)The Minister of Finance may, by notice, and in accordance with any "
        "agreement entered into under section 111.1, require the Investment Board to "
        "pay to that Minister any amount, and to transfer to that Minister any "
        "securities of the province or of Canada referred to in paragraph (1)(b), "
        "that are necessary for the purposes of subsection (1)."
    ),
    "CPP-113-2": (
        "(2)For the purposes of subsection (1), the amount to be calculated as "
        "provided in this subsection in the case of any province shall be calculated "
        "by the Minister of Finance as the amount obtained by adding"
    ),
    "CPP-113-3": (
        "(3)Where notice in writing has been given to the Minister by the government "
        "of a province as described in the definition province providing a "
        "comprehensive pension plan in subsection 3(1), the Minister, with the "
        "approval of the Governor in Council, may on behalf of the Government of "
        "Canada enter into an agreement with the government of that province,"
    ),
}

COMBOS = [
    ("CPP-108.1-1", "111.1(1)", "exception"),
    ("CPP-108.3-1", "111.1(1)", "exception"),
]

EVALUATOR = """
def baseCap108 (bal assets liab : Amount) : Amount :=
  evalExpr [("accountBalance", bal), ("boardAssetsFmv", assets), ("boardLiabilities", liab)]
    (r_CPP_108_4.formula.getD (.lit (Amount.ofInt 0)))

def baseSweep1081 (bal oblig : Amount) : Amount :=
  evalExpr [("accountBalance", bal), ("immediateObligations", oblig)]
    (r_CPP_108_1_1.formula.getD (.lit (Amount.ofInt 0)))

def addCap1082 (bal assets liab : Amount) : Amount :=
  evalExpr [("additionalAccountBalance", bal), ("additionalBoardAssetsFmv", assets), ("additionalBoardLiabilities", liab)]
    (r_CPP_108_2_4.formula.getD (.lit (Amount.ofInt 0)))

def addSweep1083 (bal oblig : Amount) : Amount :=
  evalExpr [("additionalAccountBalance", bal), ("additionalImmediateObligations", oblig)]
    (r_CPP_108_3_1.formula.getD (.lit (Amount.ofInt 0)))

def optOutAmount113 (contrib ret ben admin : Amount) : Amount :=
  evalExpr [("provinceContributions", contrib), ("derivedNetReturnAndInterest", ret), ("avoidedBenefits", ben), ("proportionalAdminCosts", admin)]
    (r_CPP_113_2.formula.getD (.lit (Amount.ofInt 0)))
"""

GOLDEN = [
    ("golden_rule_count", "rules.length = 26"),
    ("golden_base_cap_sample",
     "baseCap108 (Amount.ofInt 100) (Amount.ofInt 500) (Amount.ofInt 50) = Amount.ofInt 550"),
    ("golden_base_sweep_positive",
     "baseSweep1081 (Amount.ofInt 300) (Amount.ofInt 120) = Amount.ofInt 180"),
    ("golden_base_sweep_floored",
     "baseSweep1081 (Amount.ofInt 100) (Amount.ofInt 150) = Amount.ofInt 0"),
    ("golden_add_cap_sample",
     "addCap1082 (Amount.ofInt 80) (Amount.ofInt 400) (Amount.ofInt 30) = Amount.ofInt 450"),
    ("golden_add_sweep_positive",
     "addSweep1083 (Amount.ofInt 250) (Amount.ofInt 90) = Amount.ofInt 160"),
    ("golden_opt_out_113_sample",
     "optOutAmount113 (Amount.ofInt 1000) (Amount.ofInt 250) (Amount.ofInt 400) (Amount.ofInt 50) = Amount.ofInt 800"),
]

INTERACTIONS = [
    ("interaction_w1_base_chain",
     "r_CPP_108_1.kind = .definition ∧ r_CPP_108_2.kind = .duty ∧ r_CPP_108_3.kind = .duty ∧ r_CPP_108_4.kind = .prohibition ∧ r_CPP_108_1_1.kind = .duty"),
    ("interaction_w2_audit_chain",
     "r_CPP_112_1.kind = .duty ∧ r_CPP_112_2.kind = .permission ∧ r_CPP_112_3.kind = .duty ∧ r_CPP_112_4.kind = .duty"),
]


def parse_rat(s):
    if "/" in s:
        n, d = s.split("/", 1)
        return int(n), int(d)
    return int(s), 1


def render_expr(e):
    (k, v), = e.items()
    if k == "lit":
        n, d = parse_rat(str(v))
        return f".lit ⟨{n}, {d}⟩"
    if k == "var":
        return f".var {lean_str(v)}"
    if k == "rate":
        n, d = parse_rat(v[0])
        return f".rate ⟨{n}, {d}⟩ ({render_expr(v[1])})"
    a, b = v
    return f".{k} ({render_expr(a)}) ({render_expr(b)})"


def check_expr(e, rid, failures):
    if not isinstance(e, dict) or len(e) != 1:
        failures.append(f"{rid}: malformed formula node {e!r}")
        return
    (k, v), = e.items()
    if k == "lit":
        try:
            parse_rat(str(v))
        except Exception:
            failures.append(f"{rid}: bad lit {v!r}")
    elif k == "var":
        if v not in VARS:
            failures.append(f"{rid}: undeclared variable {v!r}")
    elif k == "rate":
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed rate {v!r}")
            return
        try:
            parse_rat(v[0])
        except Exception:
            failures.append(f"{rid}: bad rate {v[0]!r}")
        check_expr(v[1], rid, failures)
    elif k in ("add", "sub", "mul", "excess", "lesser", "greater"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_expr(v[0], rid, failures)
        check_expr(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown formula node {k!r}")


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Canada Pension Plan (C-8): rules block cpp-admin-finance,",
        "-- Part III, ss. 108 to 113: Canada Pension Plan Account, Additional Account,",
        "-- interest, administration agreements, annual financial statements, and s. 113 opt-out.",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "set_option maxHeartbeats 0",
        "",
        f"namespace {NAMESPACE}",
        "",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(lean_str(x) for x in labels)}]",
        "",
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}]",
        "",
    ]
    names = []
    for r in rules:
        name = lean_name(r["id"])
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
                    f"targetEncoded := {'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, "
                    f"note := {lean_str(o['note'])} }},")
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        if r["formula"] is not None:
            lines.append(f"    formula := some ({render_expr(r['formula'])}),")
        else:
            lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"])
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines += [
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ]
    for i, (rid, target, kind) in enumerate(combos):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(target)} .{kind} = true := by decide")
    lines.append(EVALUATOR)
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    for name, stmt in INTERACTIONS:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines += ["", f"end {NAMESPACE}", ""]
    formula_names = [lean_name(r["id"]) for r in rules if r["formula"] is not None]
    if formula_names:
        lines.append("namespace CaLaw.Rules")
        lines.append(f"export {NAMESPACE} ({' '.join(formula_names)})")
        lines.append("end CaLaw.Rules")
        lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    for r in DATA:
        r["quote"] = QUOTES[r["id"]]
    labels = load_section_labels()
    texts = load_xml_sections()
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    names = [lean_name(r["id"]) for r in rules]
    if len(names) != len(set(names)):
        failures.append("duplicate Lean definition names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer for {CHAPTER}")
        if not (r["provision"] == r["section"]
                or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or norm_text(r["quote"]) not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if norm_text(o["words"]) not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["kind"] != "deeming"
                                  and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        if r["formula"] is not None:
            check_expr(r["formula"], r["id"], failures)
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(
                o["target"] == target and o["kind"] == kind
                for o in r["overrides"]) for r in rules):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")
    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, COMBOS, SLICE)
    os.makedirs(os.path.dirname(EXPORT), exist_ok=True)
    with open(EXPORT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")
    edges = [o for r in rules for o in r["overrides"]]
    resolved = sum(1 for o in edges if o["targetEncoded"])
    total_links = sum(len(r["defLinks"]) for r in rules)
    n_formula = sum(1 for r in rules if r["formula"] is not None)
    n_conds = sum(len(r["conditions"]) for r in rules)
    kinds = Counter(r["kind"] for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules "
        f"({len(definition_ids)} definitions; kinds: "
        f"{dict(sorted(kinds.items()))}), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, "
        f"{n_formula} typed formulas, {n_conds} prose conditions, "
        f"{len(COMBOS)} combination theorems"
    )
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
