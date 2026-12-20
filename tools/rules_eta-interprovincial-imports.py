#!/usr/bin/env python3
"""Rules layer: Excise Tax Act (E-15), block eta-interprovincial-imports:
Part IX, Division IV.1 — tax on property and services brought into
a participating province: the s. 220.01 definitions, carriers and
in-transit property (ss. 220.02, 220.03), the selected listed
financial institution rule (s. 220.04), tax on tangible personal
property brought in from another province (s. 220.05), tax on
supplies by unregistered non-residents (s. 220.06), tax on imported
commercial goods (s. 220.07), tax on intangible personal property
and services acquired in another province (s. 220.08), and returns
and payment (s. 220.09).

Block id: eta-interprovincial-imports. Claim issue #883
(eta-imports-admin). Statement hash: stmt-055733fc, from the
block's own brief page.

Steward's split on issue #883: eta-import-goods landed first
(PR #1039) and eta-imported-taxable-supplies second (PR #1061);
this is the next sub-block in the split decision order. Claim
issue #883 stays open.

Source: E-15.xml (EN and FR), lims:pit-date 2026-10-29,
laws-lois-xml commit 37bd482b1bbcff2da542853f6b14c7cf5b6f836f.

Golden expectations, fixed from the statute before the draft:
1. s. 220.06(1) para. (a) branch: rate 8%, consideration $10,000,
   fair market value $12,000 gives tax of $800 (the lesser amount
   is the consideration).
2. s. 220.06(1) para. (a) branch: rate 8%, consideration $10,000,
   fair market value $9,000 gives tax of $720 (the lesser amount
   is the fair market value).
3. s. 220.07(1): rate 8% on a value of $20,000 gives $1,600.
4. s. 220.07(1): a value of $0 gives $0.
5. s. 220.09(3): tax payable $1,000 less a prescribed deduction
   of $250 gives $750.
6. s. 220.09(3): tax payable $100 less a prescribed deduction of
   $250 gives $0 (the deduction cannot take the amount below
   zero; it is a deduction from the tax payable).

Design Plan v2: the rules that compute amounts carry typed Expr
formulas (3 of them). The ss. 220.05(1) and 220.08(1) taxes are
"the amount determined in prescribed manner", which no closed
formula over named inputs can state, so they stay in prose and
their statements say so. The s. 220.06(1) formula is the
para. (a) branch of the description of B (the lesser of the
consideration and the fair market value); the para. (b)
prescribed-value branch and the para. (c) fair-market-value
branch stay in prose in the statement. All conditions are prose,
kept as marked debt; no typed Cond is claimed, so this block
lands at stage prose-encoded and a lift is a separate Lift claim.

Run: python3 tools/rules_eta-interprovincial-imports.py
Then: lake build CaLaw (the slice is imported by CaLaw.lean)

Second reading: a separate same-family bilingual pass (Anthropic
Claude, Muse Spark) over every encoded rule against the
statute in both languages is recorded in the pull request body
and the block's registry entry.

Drafter: Anthropic Claude, Muse Spark
Reader: Anthropic Claude, Muse Spark (second reading,
same family as the drafter)
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "E-15"
BLOCK = "eta-interprovincial-imports"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaInterprovincialImports.lean")
NAMESPACE = "CaLaw.Rules.EtaInterprovincialImports"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = {
    "considerationValue",
    "fairMarketValue",
    "goodsValue",
    "prescribedDeduction",
    "provTaxRate",
    "taxPayable",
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


def rate(r, e):
    return {"rate": [r, e]}


def excess(a, b):
    return {"excess": [a, b]}


def lesser(a, b):
    return {"lesser": [a, b]}


def greater(a, b):
    return {"greater": [a, b]}


def edge(kind, target, words, note=""):
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


def rule(rid, provision, section, kind, actor, statement, *,
         conditions=(), overrides=(), formula=None, amounts=(),
         def_links=()):
    return {
        "id": rid,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": "",
        "formula": formula,
        "amounts": [list(a) for a in amounts],
        "defLinks": list(def_links),
    }


ACT = "the Act"
DATA = [
    # ---- s. 220.01 definitions ----
    rule("IPI-220.01-PA", "220.01", "220.01", "definition", ACT,
         "“provincial authority” means any department or agency of a province that is empowered under the laws of that province to collect, at the time when a specified motor vehicle is registered in the province, any specified provincial tax imposed in respect of the specified motor vehicle. The definition applies in Division IV.1.",
         def_links=["IPI-220.01-SPT"]),
    rule("IPI-220.01-SPT", "220.01", "220.01", "definition", ACT,
         "“specified provincial tax” means (a) for a vehicle registered in Nova Scotia, the tax imposed under Part IIA of the Revenue Act, S.N.S. 1995-96, c. 17; (b) for a vehicle registered in New Brunswick, the tax imposed under Part V of the Harmonized Sales Tax Act, S.N.B. 1997, c. H-1.01; (c) for a vehicle registered in Newfoundland and Labrador, the tax imposed under the Retail Sales Tax Act, R.S.N.L. 1990, c. R-15 (each as amended from time to time); and (d) for a vehicle registered in any other participating province, a prescribed tax."),
    rule("IPI-220.01-SV", "220.01", "220.01", "definition", ACT,
         "“specified value”, in respect of a specified motor vehicle that a person is required to register under the laws of a participating province relating to the registration of motor vehicles, means the value that would be attributed to the specified motor vehicle by the provincial authority for that province for the purpose of calculating the specified provincial tax payable if, at the time of registration, that tax were payable in respect of the specified motor vehicle.",
         def_links=["IPI-220.01-PA", "IPI-220.01-SPT"]),
    rule("IPI-220.01-TPP", "220.01", "220.01", "definition", ACT,
         "“tangible personal property” includes a mobile home that is not affixed to land and a floating home. The definition applies in Division IV.1."),
    # ---- ss. 220.02, 220.03, 220.04 ----
    rule("IPI-220.02-1", "220.02", "220.02", "applicationGate", ACT,
         "Carriers: where a particular person brings property into a province on behalf of another person, for the purposes of Division IV.1 the other person, and not the particular person, is deemed to have brought the property into the province.",
         overrides=[edge("deeming", "brought into the province by the other person",
                         "the other person and not the particular person is deemed to have brought the property into the province")],
         def_links=["IPI-220.01-TPP"]),
    rule("IPI-220.03-1", "220.03", "220.03", "applicationGate", ACT,
         "In transit: where at any time a person brings tangible personal property into a province in the course of transporting property from a place outside the province to another place outside the province, and the property is not stored in the province for purposes that are not incidental to the transportation, the person is deemed for the purposes of Division IV.1 not to have brought the property into the province at that time.",
         conditions=["The property is brought into the province in the course of transporting property from a place outside the province to another place outside the province",
                     "The property is not stored in the province for purposes that are not incidental to the transportation"],
         overrides=[edge("deeming", "not to have brought the property into the province at that time",
                         "the person is deemed for the purposes of this Division not to have brought the property into the province at that time")],
         def_links=["IPI-220.01-TPP"]),
    rule("IPI-220.04-1", "220.04", "220.04", "exemption", "a selected listed financial institution",
         "Selected listed financial institutions: if tax under Division IV.1 would, in the absence of this section, become payable by a person when the person is a selected listed financial institution, that tax is not payable unless it is a prescribed amount of tax.",
         overrides=[edge("exception", "this Division", "that tax is not payable unless it is a prescribed amount of tax")]),
    # ---- s. 220.05 ----
    rule("IPI-220.05-1", "220.05(1)", "220.05", "duty", "a person who brings tangible personal property into a participating province from another province",
         "Tax in participating province: subject to Part IX, if at a particular time a person brings tangible personal property into a participating province from another province, the person shall pay tax to Her Majesty in right of Canada equal to the amount determined in prescribed manner. The amount is prescribed, so no typed formula is stated; this statement records that.",
         conditions=["Subject to Part IX", "The property is tangible personal property brought into a participating province from another province"],
         overrides=[edge("subjectTo", "this Part", "Subject to this Part")],
         def_links=["IPI-220.01-TPP"]),
    rule("IPI-220.05-2", "220.05(2)", "220.05", "definition", ACT,
         "Tax under subsec. 220.05(1) on property brought into a participating province becomes payable (a) for a specified motor vehicle that the person is required to register under the laws of the province relating to the registration of motor vehicles, on the earlier of the day the person so registers the vehicle and the day on or before which the person is required to register the vehicle; and (b) in any other case, on the day the property is brought into the province."),
    rule("IPI-220.05-3", "220.05(3)", "220.05", "exemption", ACT,
         "No tax is payable under subsec. 220.05(1) (a) in respect of property that is included in Part I of Schedule X and is not prescribed property; or (b) in prescribed circumstances.",
         overrides=[edge("exception", "220.05(1)", "No tax is payable under subsection (1)")]),
    rule("IPI-220.05-3.1", "220.05(3.1)", "220.05", "exemption", ACT,
         "Pension entities: no tax is payable under subsec. 220.05(1) in respect of property if a person that is a pension entity of a pension plan is the recipient of a particular supply of the property made by a participating employer of the pension plan and one of paras. (a) to (d) holds: the amount determined for B in the formula in para. 172.1(5)(c), the amount determined for the pension plan under the description of B in para. 172.1(5.1)(c), the amount determined for B in para. 172.1(6)(c) for every deemed supply of an employer resource, or the amount determined for the pension plan under the description of B in para. 172.1(6.1)(c) for every such supply, is greater than zero. Only the paragraph structure is stated here; the full s. 172.1 formula conditions stay in the provision text and are prose debt.",
         conditions=["The recipient of the particular supply is a pension entity of a pension plan and the supplier is a participating employer of the pension plan",
                     "One of the para. (a) to (d) amounts determined under s. 172.1 is greater than zero"],
         overrides=[edge("exception", "220.05(1)", "No tax is payable under subsection (1) in respect of property if a person that is a pension entity")],
         amounts=[("pensionFormulaBFloor", 0, 1)]),
    rule("IPI-220.05-4", "220.05(4)", "220.05", "exemption", ACT,
         "Application in offshore areas: subsec. 220.05(1) does not apply to property brought into the Nova Scotia offshore area or the Newfoundland offshore area by a person unless the property is brought into the area for consumption, use or supply in the course of an offshore activity.",
         overrides=[edge("exception", "220.05(1)", "Subsection (1) does not apply to property brought into the Nova Scotia offshore area")]),
    # ---- s. 220.06 ----
    rule("IPI-220.06-1", "220.06(1)", "220.06", "duty", "a recipient of a taxable supply of tangible personal property from an unregistered non-resident supplier",
         "Supply by unregistered non-resident: subject to Part IX, where a person is the recipient of a taxable supply (other than a zero-rated or prescribed supply) of tangible personal property that is, at a particular time, delivered or made available to the person in a participating province, or sent by mail or courier to an address in the participating province, by a non-resident supplier who is not registered under Subdivision D of Division V, the person shall pay tax to Her Majesty in right of Canada equal to A × B, where A is the tax rate for the participating province and B is (a) for an arm's length sale by a non-resident person, the lesser of the value of the consideration paid or payable for the supply and the fair market value of the property at the particular time (typed formula: provTaxRate × lesser(considerationValue, fairMarketValue), the para. (a) branch), (b) despite para. (a), for prescribed property supplied in prescribed circumstances, the value determined in the prescribed manner, and (c) in any other case, the fair market value of the property at the particular time. The para. (b) and (c) branches stay in prose; this statement records them.",
         conditions=["Subject to Part IX",
                     "The supply is a taxable supply other than a zero-rated or prescribed supply",
                     "The supplier is a non-resident who is not registered under Subdivision D of Division V",
                     "The property is delivered or made available to the person in a participating province, or sent by mail or courier to an address in the participating province"],
         overrides=[
             edge("subjectTo", "this Part", "Subject to this Part"),
             edge("exception", "a zero-rated or prescribed supply", "other than a zero-rated or prescribed supply"),
             edge("notwithstanding", "220.06(1)", "notwithstanding paragraph (a), in the case of prescribed property supplied in prescribed circumstances")],
         formula=mul(var("provTaxRate"), lesser(var("considerationValue"), var("fairMarketValue"))),
         def_links=["IPI-220.01-TPP"]),
    rule("IPI-220.06-2", "220.06(2)", "220.06", "definition", ACT,
         "Tax under subsec. 220.06(1) in respect of property supplied to a person in a participating province becomes payable on the day the property is delivered or made available to the person in the province."),
    rule("IPI-220.06-3", "220.06(3)", "220.06", "exemption", ACT,
         "No tax is payable under subsec. 220.06(1) (a) in respect of property that is a specified motor vehicle that is required to be registered under the laws of a participating province relating to the registration of motor vehicles, or that is included in Part I of Schedule X and is not prescribed property; or (b) in prescribed circumstances.",
         overrides=[edge("exception", "220.06(1)", "No tax is payable under subsection (1)")]),
    rule("IPI-220.06-4", "220.06(4)", "220.06", "exemption", ACT,
         "Application in offshore areas: subsec. 220.06(1) does not apply to a supply of property that is delivered or made available to the recipient in the Nova Scotia offshore area or the Newfoundland offshore area, or that is sent to the recipient at an address in the Nova Scotia offshore area or the Newfoundland offshore area, unless the property is acquired by the recipient for consumption, use or supply in the course of an offshore activity.",
         overrides=[edge("exception", "220.06(1)", "Subsection (1) does not apply to a supply of property that is delivered or made available to the recipient in the Nova Scotia offshore area")]),
    # ---- s. 220.07 ----
    rule("IPI-220.07-1", "220.07(1)", "220.07", "duty", "every person who brings a specified motor vehicle or commercial goods into a participating province from a place outside Canada",
         "Imported commercial goods: subject to Part IX, every person who brings into a participating province from a place outside Canada (a) a specified motor vehicle, or (b) goods that are accounted for as commercial goods (within the meaning assigned by subsec. 212.1(1)) under section 32 of the Customs Act and who is liable under that Act to pay duties on the vehicle or goods, or would be so liable if they were subject to duty, shall pay, in addition to the tax imposed under section 212, tax calculated at the tax rate for that participating province on the value of the vehicle or goods. Typed formula: provTaxRate × goodsValue.",
         conditions=["Subject to Part IX",
                     "The vehicle or goods are brought into a participating province from a place outside Canada",
                     "The person is liable under the Customs Act to pay duties on the vehicle or goods, or would be so liable if they were subject to duty"],
         overrides=[edge("subjectTo", "this Part", "Subject to this Part")],
         formula=mul(var("provTaxRate"), var("goodsValue"))),
    rule("IPI-220.07-2", "220.07(2)", "220.07", "exemption", ACT,
         "Tax under subsec. 220.07(1) does not apply to (a) goods, other than a specified motor vehicle, brought into a participating province from a place outside Canada by a registrant (other than a registrant whose net tax is determined under section 225.1 or under Part IV or V of the Streamlined Accounting (GST/HST) Regulations) for consumption, use or supply exclusively in the course of commercial activities of the registrant; (b) a mobile home or a floating home that has been used or occupied in Canada as a place of residence for individuals; or (c) goods included in Schedule VII.",
         overrides=[edge("exception", "220.07(1)", "Tax under subsection (1) does not apply to")]),
    rule("IPI-220.07-3", "220.07(3)", "220.07", "definition", ACT,
         "Value of goods: for the purposes of s. 220.07, the value of goods brought into a province is equal to (a) for a specified motor vehicle that a person is required to register under the laws of the province relating to the registration of motor vehicles, the specified value; (b) for prescribed property brought into a province in prescribed circumstances, the value determined in prescribed manner; and (c) in any other case, the value of the goods determined in accordance with section 215.",
         def_links=["IPI-220.01-SV"]),
    rule("IPI-220.07-4", "220.07(4)", "220.07", "definition", ACT,
         "Tax under subsec. 220.07(1) on goods brought into a participating province by a person becomes payable by that person (a) for a specified motor vehicle that the person is required to register under the laws of the province relating to the registration of motor vehicles, on the earlier of the day the person so registers the vehicle and the day on or before which the person is required to register the vehicle; and (b) in any other case, on the day on which the goods are brought into the province."),
    rule("IPI-220.07-5", "220.07(5)", "220.07", "exemption", ACT,
         "Use in offshore areas: subsec. 220.07(1) does not apply to goods brought into the Nova Scotia offshore area or the Newfoundland offshore area by a person unless the goods are brought into the area for consumption, use or supply in the course of an offshore activity.",
         overrides=[edge("exception", "220.07(1)", "Subsection (1) does not apply to goods brought into the Nova Scotia offshore area")]),
    # ---- s. 220.08 ----
    rule("IPI-220.08-1", "220.08(1)", "220.08", "duty", "every person resident in a participating province who is the recipient of a taxable supply of intangible personal property or a service acquired for consumption, use or supply in another participating province",
         "Tax in participating province: subject to Part IX, every person that is resident in a participating province and is the recipient of a taxable supply made in a particular province of intangible personal property or a service that is acquired by the person for consumption, use or supply in whole or in part in any participating province that is not the particular province must pay to Her Majesty in right of Canada, each time an amount of consideration for the supply becomes due or is paid without having become due, tax equal to the amount determined in prescribed manner. The amount is prescribed, so no typed formula is stated; this statement records that.",
         conditions=["Subject to Part IX",
                     "The person is resident in a participating province",
                     "The supply is made in a particular province and acquired for consumption, use or supply in whole or in part in a participating province that is not the particular province"],
         overrides=[edge("subjectTo", "this Part", "Subject to this Part")]),
    rule("IPI-220.08-2", "220.08(2)", "220.08", "definition", ACT,
         "Tax under subsec. 220.08(1) that is calculated on an amount of consideration for a supply that becomes due at any time, or is paid at any time without having become due, becomes payable at that time."),
    rule("IPI-220.08-3", "220.08(3)", "220.08", "exemption", ACT,
         "No tax is payable under subsec. 220.08(1) (a) in respect of a supply of intangible personal property or a service that is included in Part II of Schedule X and is not a prescribed supply; or (b) in prescribed circumstances.",
         overrides=[edge("exception", "220.08(1)", "No tax is payable under subsection (1)")]),
    rule("IPI-220.08-3.1", "220.08(3.1)", "220.08", "exemption", ACT,
         "Pension entities: no tax is payable under subsec. 220.08(1) in respect of a particular supply of property or a service made by a participating employer of a pension plan to a person that is a pension entity of the pension plan if one of paras. (a) to (d) holds: the amount determined for B in the formula in para. 172.1(5)(c), the amount determined for the pension plan under the description of B in para. 172.1(5.1)(c), the amount determined for B in para. 172.1(6)(c) for every deemed supply of an employer resource, or the amount determined for the pension plan under the description of B in para. 172.1(6.1)(c) for every such supply, is greater than zero. Only the paragraph structure is stated here; the full s. 172.1 formula conditions stay in the provision text and are prose debt.",
         conditions=["The particular supply is made by a participating employer of a pension plan to a person that is a pension entity of the pension plan",
                     "One of the para. (a) to (d) amounts determined under s. 172.1 is greater than zero"],
         overrides=[edge("exception", "220.08(1)", "No tax is payable under subsection (1) in respect of a particular supply of property or a service")],
         amounts=[("pensionFormulaBFloor", 0, 1)]),
    rule("IPI-220.08-4", "220.08(4)", "220.08", "exemption", ACT,
         "Application in offshore areas: subsec. 220.08(1) does not apply to a supply of property or a service made to a person who is resident in the Nova Scotia offshore area or the Newfoundland offshore area unless the property or service is acquired for consumption, use or supply in the course of an offshore activity or the person is also resident in a participating province that is not an offshore area.",
         overrides=[edge("exception", "220.08(1)", "Subsection (1) does not apply to a supply of property or a service made to a person who is resident in the Nova Scotia offshore area")]),
    rule("IPI-220.08-5", "220.08(5)", "220.08", "definition", ACT,
         "Use in offshore areas: for the purposes of subsec. 220.08(1), a person that acquires property or a service for consumption, use or supply in the Nova Scotia offshore area or the Newfoundland offshore area is deemed to acquire the property or service for consumption, use or supply in that area only to the extent that it is acquired for consumption, use or supply in that area in the course of an offshore activity.",
         overrides=[edge("deeming", "acquired for consumption, use or supply in the offshore area only in the course of an offshore activity",
                         "is deemed to acquire the property or service for consumption, use or supply in that area only to the extent that it is acquired for consumption, use or supply in that area in the course of an offshore activity")]),
    # ---- s. 220.09 ----
    rule("IPI-220.09-1", "220.09(1)", "220.09", "duty", "a person by whom tax under this Division is payable",
         "Returns and payment: where tax under Division IV.1 becomes payable by a person, (a) where the person is a registrant, the person shall, on or before the day on or before which the person's return under section 238 for the reporting period in which the tax became payable is required to be filed, pay the tax to the Receiver General and report the tax in that return; and (b) in any other case, the person shall, on or before the last day of the month following the calendar month in which the tax became payable, pay the tax to the Receiver General and file with the Minister in prescribed manner a return in respect of the tax in prescribed form containing prescribed information.",
         conditions=["Tax under this Division is payable by the person"]),
    rule("IPI-220.09-2", "220.09(2)", "220.09", "applicationGate", ACT,
         "Exception: despite subsec. 220.09(1), if the tax under section 220.05, 220.06 or 220.07 is payable to Her Majesty in right of Canada by a person in respect of a specified motor vehicle that the person is required to register under the laws of a participating province relating to the registration of motor vehicles, the person shall pay the tax to the provincial authority in its capacity as agent of Her Majesty in right of Canada at the earlier of the time at which the person registers the vehicle and the time at or before which the person is required to register it, and (a) if the person is a registrant, the person is not required to report the tax in a return; and (b) if the person is not a registrant, the person is not required to file a return in respect of the tax.",
         overrides=[edge("notwithstanding", "220.09(1)", "Despite subsection (1), if the tax under section 220.05, 220.06 or 220.07 is payable")],
         def_links=["IPI-220.01-PA"]),
    rule("IPI-220.09-3", "220.09(3)", "220.09", "duty", "a person by whom tax under this Division is payable",
         "Deduction for prescribed amount: where tax under Division IV.1 becomes payable by a person and all or any portion of that tax is an amount that is prescribed for the purpose of subsec. 234(3), that amount shall be deducted from the tax payable in determining the amount required under subsec. 220.09(1) to be paid. Typed formula: taxPayable − prescribedDeduction, floored at zero because a deduction from an amount payable cannot make it negative.",
         conditions=["All or any portion of the tax payable is an amount prescribed for the purpose of subsec. 234(3)"],
         formula=excess(var("taxPayable"), var("prescribedDeduction"))),
    rule("IPI-220.09-4", "220.09(4)", "220.09", "exemption", ACT,
         "No return required: where the amount that a person is required to pay to the Receiver General under subsec. 220.09(1) is nil, the person is not required to file a return under this Division.",
         amounts=[("amountRequiredNil", 0, 1)]),
]

QUOTES = {
    "IPI-220.01-PA": "provincial authority means any department or agency of a province that is empowered under the laws of that province to collect, at the time when a specified motor vehicle is registered in the province, any specified provincial tax imposed in respect of the specified motor vehicle",
    "IPI-220.01-SPT": "specified provincial tax means (a) in the case of a vehicle registered in the province of Nova Scotia, the tax imposed under Part IIA of the Revenue Act",
    "IPI-220.01-SV": "means the value that would be attributed to the specified motor vehicle by the provincial authority for that province for the purpose of calculating the specified provincial tax payable",
    "IPI-220.01-TPP": "tangible personal property includes a mobile home that is not affixed to land and a floating home",
    "IPI-220.02-1": "the other person and not the particular person is deemed to have brought the property into the province",
    "IPI-220.03-1": "the person is deemed for the purposes of this Division not to have brought the property into the province at that time",
    "IPI-220.04-1": "that tax is not payable unless it is a prescribed amount of tax",
    "IPI-220.05-1": "if at a particular time a person brings tangible personal property into a participating province from another province, the person shall pay tax to Her Majesty in right of Canada equal to the amount determined in prescribed manner",
    "IPI-220.05-2": "Tax under subsection (1) on property brought into a participating province by a person becomes payable",
    "IPI-220.05-3": "No tax is payable under subsection (1) (a) in respect of property that is included in Part I of Schedule X and is not prescribed property",
    "IPI-220.05-3.1": "No tax is payable under subsection (1) in respect of property if a person that is a pension entity of a pension plan is the recipient of a particular supply of the property made by a participating employer of the pension plan",
    "IPI-220.05-4": "Subsection (1) does not apply to property brought into the Nova Scotia offshore area or the Newfoundland offshore area by a person unless the property is brought into the area for consumption, use or supply in the course of an offshore activity",
    "IPI-220.06-1": "the person shall pay tax to Her Majesty in right of Canada equal to the amount determined by the formula A × B where A is the tax rate for the participating province",
    "IPI-220.06-2": "Tax under subsection (1) in respect of property supplied to a person in a participating province becomes payable on the day the property is delivered or made available to the person in the province",
    "IPI-220.06-3": "No tax is payable under subsection (1) (a) in respect of property that is a specified motor vehicle that is required to be registered under the laws of a participating province relating to the registration of motor vehicles",
    "IPI-220.06-4": "Subsection (1) does not apply to a supply of property that is delivered or made available to the recipient in the Nova Scotia offshore area or the Newfoundland offshore area",
    "IPI-220.07-1": "shall pay, in addition to the tax imposed under section 212, tax calculated at the tax rate for that participating province on the value of the vehicle or goods",
    "IPI-220.07-2": "Tax under subsection (1) does not apply to (a) goods, other than a specified motor vehicle, brought into a participating province from a place outside Canada by a registrant",
    "IPI-220.07-3": "the value of goods brought into a province is equal to (a) in the case of a specified motor vehicle that a person is required to register under the laws of the province relating to the registration of motor vehicles, the specified value",
    "IPI-220.07-4": "Tax under subsection (1) on goods brought into a participating province by a person becomes payable by that person",
    "IPI-220.07-5": "Subsection (1) does not apply to goods brought into the Nova Scotia offshore area or the Newfoundland offshore area by a person unless the goods are brought into the area for consumption, use or supply in the course of an offshore activity",
    "IPI-220.08-1": "every person that is resident in a participating province and is the recipient of a taxable supply made in a particular province of intangible personal property or a service that is acquired by the person for consumption, use or supply in whole or in part in any participating province that is not the particular province must pay to Her Majesty in right of Canada",
    "IPI-220.08-2": "Tax under subsection (1) that is calculated on an amount of consideration for a supply that becomes due at any time, or is paid at any time without having become due, becomes payable at that time",
    "IPI-220.08-3": "No tax is payable under subsection (1) (a) in respect of a supply of intangible personal property or a service that is included in Part II of Schedule X and is not a prescribed supply",
    "IPI-220.08-3.1": "No tax is payable under subsection (1) in respect of a particular supply of property or a service made by a participating employer of a pension plan to a person that is a pension entity of the pension plan",
    "IPI-220.08-4": "Subsection (1) does not apply to a supply of property or a service made to a person who is resident in the Nova Scotia offshore area or the Newfoundland offshore area unless",
    "IPI-220.08-5": "a person that acquires property or a service for consumption, use or supply in the Nova Scotia offshore area or the Newfoundland offshore area is deemed to acquire the property or service for consumption, use or supply in that area only to the extent that it is acquired for consumption, use or supply in that area in the course of an offshore activity",
    "IPI-220.09-1": "where the person is a registrant, the person shall, on or before the day on or before which the person’s return under section 238 for the reporting period in which the tax became payable is required to be filed, pay the tax to the Receiver General and",
    "IPI-220.09-2": "the person shall pay the tax to the provincial authority in its capacity as agent of Her Majesty in right of Canada at the earlier of the time at which the person registers the vehicle",
    "IPI-220.09-3": "that amount shall be deducted from the tax payable in determining the amount required under subsection (1) to be paid",
    "IPI-220.09-4": "Where the amount that a person is required to pay to the Receiver General under subsection (1) is nil, the person is not required to file a return under this Division",
}

COMBOS = [
    ("IPI-220.05-3", "220.05(1)", "exception"),
    ("IPI-220.07-2", "220.07(1)", "exception"),
    ("IPI-220.08-3", "220.08(1)", "exception"),
    ("IPI-220.05-1", "this Part", "subjectTo"),
    ("IPI-220.09-2", "220.09(1)", "notwithstanding"),
]

EVALUATOR = r"""
/-- Whole dollars as an amount, for golden cases. -/
def d (n : Int) : Amount := Amount.ofInt n

/-- A rule's formula, or zero where the rule does not compute. -/
def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit (d 0))

/-- s. 220.06(1) tax, para. (a) branch of B: `rate x lesser(consideration, FMV)`. -/
def tax22006 (rate consideration fmv : Amount) : Amount :=
  evalExpr [("provTaxRate", rate), ("considerationValue", consideration),
            ("fairMarketValue", fmv)] (ruleFormula rule_IPI_220_06_1)

/-- s. 220.07(1) tax: `provincial tax rate x value of the vehicle or goods`. -/
def tax22007 (rate value : Amount) : Amount :=
  evalExpr [("provTaxRate", rate), ("goodsValue", value)] (ruleFormula rule_IPI_220_07_1)

/-- s. 220.09(3) net amount: `tax payable - prescribed deduction`, floored. -/
def net22009 (tax deduction : Amount) : Amount :=
  evalExpr [("taxPayable", tax), ("prescribedDeduction", deduction)] (ruleFormula rule_IPI_220_09_3)
"""

GOLDEN = [
    ("golden_fp1_tax22006_consideration_less",
     "amountEq (tax22006 ⟨8, 100⟩ (d 10000) (d 12000)) (d 800) = true"),
    ("golden_fp2_tax22006_fmv_less",
     "amountEq (tax22006 ⟨8, 100⟩ (d 10000) (d 9000)) (d 720) = true"),
    ("golden_fp3_tax22007_eight_percent",
     "amountEq (tax22007 ⟨8, 100⟩ (d 20000)) (d 1600) = true"),
    ("golden_fp4_tax22007_zero_value",
     "amountEq (tax22007 ⟨8, 100⟩ (d 0)) (d 0) = true"),
    ("golden_fp5_net22009_deduction",
     "amountEq (net22009 (d 1000) (d 250)) (d 750) = true"),
    ("golden_fp6_net22009_floor",
     "amountEq (net22009 (d 100) (d 250)) (d 0) = true"),
]

INTERACTIONS = [
    ("combo_net_after_tax22007",
     "amountEq (net22009 (tax22007 ⟨8, 100⟩ (d 20000)) (d 600)) (d 1000) = true"),
    ("combo_tax22006_equal_values",
     "amountEq (tax22006 ⟨8, 100⟩ (d 5000) (d 5000)) (d 400) = true"),
    ("combo_tax22006_zero_rate",
     "amountEq (tax22006 (d 0) (d 5000) (d 4000)) (d 0) = true"),
]


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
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


def lean_name(rid):
    return "rule_" + rid.replace("-", "_").replace(".", "_")


def parse_rate(s):
    a, b = s.split("/")
    if "." in a:
        ip, fp = a.split(".")
        scale = 10 ** len(fp)
        return (int(ip) * scale + int(fp), int(b) * scale)
    return (int(a), int(b))


def parse_lit(s):
    if "/" in s:
        return parse_rate(s)
    return (int(s), 1)


def render_expr(e):
    (k, v), = e.items()
    if k == "lit":
        n, d = parse_lit(v)
        return f"Expr.lit ⟨{n}, {d}⟩"
    if k == "var":
        return f"Expr.var {lean_str(v)}"
    if k == "rate":
        n, d = parse_rate(v[0])
        return f"Expr.rate ⟨{n}, {d}⟩ ({render_expr(v[1])})"
    a, b = v
    return f"Expr.{k} ({render_expr(a)}) ({render_expr(b)})"


def check_expr(e, rid, failures):
    if not isinstance(e, dict) or len(e) != 1:
        failures.append(f"{rid}: malformed formula node {e!r}")
        return
    (k, v), = e.items()
    if k == "lit":
        try:
            parse_lit(v)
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
            parse_rate(v[0])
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


# Lift claim #1208. Drafter: OpenAI Codex (GPT-6).
# Reader: separate OpenAI Codex (GPT-6) bilingual second reading.
# Each alternative is a conjunction. An established alternative satisfies the gate.
GATES = {
    "IPI-220.03-1": [
        ["tangiblePropertyBroughtInTransitBetweenOutsidePlaces", "noNonIncidentalStorageInProvince"],
    ],
    "IPI-220.05-1": [["tangibleGoodsBroughtIntoParticipatingProvinceFromAnotherProvince"]],
    "IPI-220.05-3.1": [["pensionSupplyFromParticipatingEmployer", "positiveAmountUnderCompleteSection172_1Branch"]],
    "IPI-220.06-1": [
        ["qualifyingTaxableTangibleSupply", "unregisteredNonresidentSupplier", "deliveredOrMadeAvailableInParticipatingProvince"],
        ["qualifyingTaxableTangibleSupply", "unregisteredNonresidentSupplier", "mailedOrCourieredToParticipatingProvince"],
    ],
    "IPI-220.07-1": [
        ["specifiedVehicleOrAccountedCommercialGoodsBroughtIntoParticipatingProvinceFromAbroad", "liableForCustomsDuties"],
        ["specifiedVehicleOrAccountedCommercialGoodsBroughtIntoParticipatingProvinceFromAbroad", "wouldBeLiableIfDutiable"],
    ],
    "IPI-220.08-1": [["residentInParticipatingProvince", "taxableIntangibleOrServiceSupply",
                      "acquiredForUseConsumptionOrSupplyInOtherParticipatingProvince"]],
    "IPI-220.08-3.1": [["pensionSupplyFromParticipatingEmployer", "positiveAmountUnderCompleteSection172_1Branch"]],
    "IPI-220.09-1": [["divisionTaxPayable"]],
    "IPI-220.09-3": [["divisionTaxPayable", "portionOfThisDivisionTaxPrescribedUnder234_3"]],
}


def render_facts(facts):
    return "[" + ", ".join(f".{fact}" for fact in facts) + "]"


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Excise Tax Act (E-15): rules block eta-interprovincial-imports,",
        "-- Part IX Division IV.1: property and services brought into a participating province.",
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
        gate = r.get("ipiCond")
        if gate:
            alternatives = ", ".join(render_facts(facts) for facts in gate)
            lines.append(f"    defLinks := [{links}],")
            lines.append(f"    ipiCond := some [{alternatives}] }}")
        else:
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
    lines += ["", "theorem all_explicit_condition_rules_lifted :",
              "    rules.all (fun r => r.conditions.isEmpty == r.ipiCond.isNone) = true := by decide"]
    for rid, alternatives in GATES.items():
        name = lean_name(rid)
        for i, facts in enumerate(alternatives, start=1):
            lines.append(f"theorem {name}_gate_{i} : evalRuleIpiCond {name} {render_facts(facts)} = true := by decide")
            for j, missing in enumerate(facts, start=1):
                present = [fact for fact in facts if fact != missing]
                lines.append(f"theorem {name}_gate_{i}_without_{j} : evalRuleIpiCond {name} {render_facts(present)} = false := by decide")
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
    cache = json.load(open(CACHE, encoding="utf-8"))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    rules = DATA
    if {r["id"] for r in rules if r["conditions"]} != GATES.keys():
        raise ValueError("Typed gates must cover all explicit conditional rules")
    for r in rules:
        if r["id"] in GATES:
            r["ipiCond"] = GATES[r["id"]]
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
        if not (r["provision"] == r["section"] or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or r["quote"] not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["kind"] != "deeming" and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        if r["formula"] is not None:
            check_expr(r["formula"], r["id"], failures)
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(o["target"] == target and o["kind"] == kind for o in r["overrides"]) for r in rules):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")
    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, COMBOS, SLICE)
    with open(EXPORT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")
    edges = [o for r in rules for o in r["overrides"]]
    resolved = sum(1 for o in edges if o["targetEncoded"])
    total_links = sum(len(r["defLinks"]) for r in rules)
    n_formula = sum(1 for r in rules if r["formula"] is not None)
    n_conds = sum(len(r["conditions"]) for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, "
        f"{n_formula} typed formulas, {n_conds} prose conditions, "
        f"{len(COMBOS)} combination theorems"
    )
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
