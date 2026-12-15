#!/usr/bin/env python3
# Drafter: Anthropic Claude, Muse Spark
# Reader: Anthropic Claude, Muse Spark (separate pass, second
# reading of the lifted fields only; same family as the drafter,
# so the reading stands as a second reading and earns no
# cross-family credit)
"""Rules layer: Excise Tax Act (E-15), block eta-import-goods:
Part IX, Division III — tax on the importation of goods (s. 212),
the additional tax for a participating province (s. 212.1), the
Schedule VII exception (s. 213), security (s. 213.1) and import
certificates (s. 213.2), payment and collection under the Customs
Act (s. 214), the s. 212.1 deduction (s. 214.1), the value of
goods (s. 215), import rebates (s. 215.1), and determinations,
appraisals and appeals (s. 216).

Block id: eta-import-goods. Claim issue #883 (eta-imports-admin).
Statement hash: stmt-4f0fd5bf (the parent eta-imports-admin brief;
the sub-block has no agent brief of its own, the page returns 404).

Steward's split on issue #883: the parent block eta-imports-admin
is replaced by this first sub-block plus twelve unclaimed
remainder sub-blocks (eta-imported-taxable-supplies,
eta-interprovincial-imports, eta-admin-general,
eta-admin-return-interest, eta-admin-relief-penalties,
eta-admin-records-enforcement, eta-admin-assessments,
eta-admin-objections-appeals, eta-admin-collection-core,
eta-admin-collection-liability, eta-admin-offences,
eta-admin-service). Claim issue #883 stays open.

Source: E-15.xml (EN and FR), lims:pit-date 2026-10-29,
laws-lois-xml commit 37bd482b1bbcff2da542853f6b14c7cf5b6f836f.

Golden expectations, fixed from the statute before the draft:
1. s. 212: goods with a s. 215 value of $10,000 bear tax of $500
   (5%); a value of $0 bears $0.
2. s. 215(1) with s. 212 (worked fact pattern): value for duty
   $10,000 plus $1,500 of duties and taxes gives a value of
   $11,500, and the s. 212 tax on that value is $575.
3. s. 212.1(2) (worked fact pattern): at a participating province
   tax rate of 8%, goods with a value of $10,000 bear additional
   tax of $800.
4. s. 214.1: s. 212.1 tax of $800 with a prescribed portion of
   $300 leaves $500 to be paid and collected under s. 214.
5. s. 216(6): tax paid $900 against tax required $575 gives a
   rebate of the $325 excess; tax paid $500 against $575 required
   gives no rebate.

Design Plan v2: the rules that compute amounts carry typed Expr
formulas (6 of them). The s. 215.1(2) rebate formula divides one
variable by another (B/C), which the Expr type cannot state, so
that computation stays in prose and its statement says so.

Lift (claim #1053, 2026-12-13): all 16 conditional rules carry
typed EtaImpCond predicates over EtaImpCase (37 atomic
EtaImpFact constructors plus the typed Nat windows
daysSinceReleaseLe and yearsSinceTaxPaidLe), restating 35 of
the 37 prose condition entries, with 60 kernel-checked
cond_etaimp_* decide theorems plus all_conditional_rules_lifted
(61 total lift theorems). Remaining prose debt, named: the
"Subject to Part IX" chapeau entry on IMP-212-1 and
IMP-212.1-2 (2 entries) stays prose; it is the subordination
chapeau of the charging provisions, already carried as each
rule's typed subjectTo override edge to "this Part", and states
no fact about a case, so no EtaImpFact restates it. The prose
stays in `conditions` either way.

Lift second reading: an independent same-family reading
(Anthropic Claude, Muse Spark, separate pass) judged the
lifted fields only: the 16 etaImpCond values against the 37
prose condition entries and the provision text. It sustained
all 16 liftings; 3 findings were raised and not sustained (the
s. 215 value entry on IMP-212-1 and IMP-212.1-2 is a measure
limb rather than a condition, answered by the entry's place in
the encoded conditions list, where the lift restates what is
listed; the s. 213.2(1) purpose entry is a scope qualifier on
the power rather than a case fact, answered the same way; the
s. 215.1(1)(b) window runs from release, day 60 in and day 61
out, which the daysSinceReleaseLe 60 boundary cases pin). The
reading stands as a second reading, earns no cross-family
credit, and the lifted fields stay in the judgement queue.

Run: python3 tools/rules_eta-import-goods.py
Then: lake build CaLaw (the slice is imported by CaLaw.lean)

Second reading: an independent same-family reading (Anthropic
Claude, Muse Spark, separate run) judged all 28 rules,
336 fields. It sustained 5 findings, all one defect: the
"as if / as though" application clauses in ss. 215.1(3), 216(2),
216(3), 216(5) and 216(6) carried no deeming edge, where s. 214's
parallel clause did. The five deeming edges are now encoded.
9 further findings were raised and not sustained. The reading is
recorded in full in the block's registry entry.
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
BLOCK = "eta-import-goods"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaImportGoods.lean")
NAMESPACE = "CaLaw.Rules.EtaImportGoods"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = {
    "customsValueForDuty",
    "dutiesAndTaxesPayable",
    "participatingProvinceTaxRate",
    "prescribed2343Amount",
    "tax2121Payable",
    "taxPaidOnGoods",
    "taxRequiredOnGoods",
    "valueOfGoods",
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
        "etaImpCond": None,
    }


IMPORTER = ("every person who is liable under the Customs Act to pay "
            "duty on imported goods, or who would be so liable if the "
            "goods were subject to duty")

DATA = [
    rule(
        "IMP-212-1", "212", "212", "duty", IMPORTER,
        "Tax on imported goods: the person shall pay to Her Majesty "
        "in right of Canada tax on the goods calculated at the rate "
        "of 5% of the value of the goods (the s. 215 value). Section "
        "213 takes goods included in Schedule VII out of the charge.",
        conditions=[
            "Subject to Part IX",
            "The goods are imported goods",
            "The value of the goods is the s. 215 value",
        ],
        overrides=[
            edge("subjectTo", "this Part", "Subject to this Part"),
        ],
        formula=rate("5/100", var("valueOfGoods")),
        amounts=[("rateOfTax", 5, 100)],
        def_links=["IMP-215-1"],
    ),
    rule(
        "IMP-212.1-CG", "212.1(1)", "212.1", "definition", "the Act",
        "“commercial goods” means goods that are imported for sale "
        "or for any commercial, industrial, occupational, "
        "institutional or other like use. The definition applies "
        "in s. 212.1.",
    ),
    rule(
        "IMP-212.1-2", "212.1(2)", "212.1", "duty", IMPORTER,
        "Additional tax on goods imported into a participating "
        "province: in addition to the s. 212 tax, the person shall "
        "pay tax on the goods calculated at the tax rate for a "
        "participating province on the value of the goods (the "
        "s. 215 value), where the paragraph (a) or (b) route holds. "
        "Subsections (3) and (4) take classes of goods out of the "
        "paragraph (b) route.",
        conditions=[
            "Subject to Part IX",
            "(a) the goods are prescribed goods imported at a place "
            "in the participating province, or (b) the goods are not "
            "prescribed for the purposes of paragraph (a) and the "
            "person is resident in the participating province",
            "The value of the goods is the s. 215 value",
        ],
        overrides=[
            edge("subjectTo", "this Part", "Subject to this Part"),
        ],
        formula=mul(var("participatingProvinceTaxRate"),
                    var("valueOfGoods")),
        def_links=["IMP-215-1"],
    ),
    rule(
        "IMP-212.1-3", "212.1(3)", "212.1", "exemption",
        "a person liable under s. 212.1(2)(b)",
        "Paragraph 212.1(2)(b) does not apply to goods that are "
        "accounted for as commercial goods under s. 32 of the "
        "Customs Act, to specified motor vehicles, or to a mobile "
        "home or a floating home that has been used or occupied in "
        "Canada by any individual.",
        conditions=[
            "The goods would otherwise be taxed under the paragraph "
            "212.1(2)(b) route",
        ],
        overrides=[
            edge("exception", "212.1(2)",
                 "Paragraph (2)(b) does not apply to goods that are "
                 "accounted for as commercial goods under section 32 "
                 "of the Customs Act"),
        ],
        def_links=["IMP-212.1-CG"],
    ),
    rule(
        "IMP-212.1-4", "212.1(4)", "212.1", "exemption",
        "a person liable under s. 212.1(2)(b)",
        "Paragraph 212.1(2)(b) does not apply to goods imported by "
        "or on behalf of a person resident in the Nova Scotia "
        "offshore area or the Newfoundland offshore area, unless "
        "the goods are imported for consumption, use or supply in "
        "the course of an offshore activity or the person is also "
        "resident in a participating province that is not an "
        "offshore area.",
        conditions=[
            "The person is resident in the Nova Scotia offshore "
            "area or the Newfoundland offshore area",
            "The goods are not imported for consumption, use or "
            "supply in the course of an offshore activity",
            "The person is not also resident in a participating "
            "province that is not an offshore area",
        ],
        overrides=[
            edge("exception", "212.1(2)",
                 "Paragraph (2)(b) does not apply to goods imported "
                 "by or on behalf of a person that is resident in "
                 "the Nova Scotia offshore area or the Newfoundland "
                 "offshore area unless"),
        ],
    ),
    rule(
        "IMP-213-1", "213", "213", "exemption",
        "a person importing goods",
        "No tax under Division III is payable in respect of goods "
        "included in Schedule VII.",
        conditions=[
            "The goods are included in Schedule VII",
        ],
        overrides=[
            edge("exception", "this Division",
                 "No tax under this Division is payable in respect "
                 "of goods included in Schedule VII",
                 "Schedule VII lists the non-taxable importations; "
                 "its items are not encoded in this slice."),
        ],
    ),
    rule(
        "IMP-213.1-1", "213.1", "213.1", "power", "the Minister",
        "For the purposes of Division III, the Minister may require "
        "a person mentioned in s. 212 or 212.1 who imports goods to "
        "provide security, in an amount determined by the Minister "
        "and subject to such terms and conditions as the Minister "
        "may specify, for the payment of any amount that is or may "
        "become payable by the person under this Division, where "
        "provisions of the Customs Act, the Customs Tariff or any "
        "other laws relating to customs under which security may "
        "be required do not apply to the payment of that amount.",
        conditions=[
            "The person is mentioned in s. 212 or s. 212.1 and "
            "imports goods",
            "Provisions of the Customs Act, the Customs Tariff or "
            "other laws relating to customs under which security "
            "may be required do not apply to the payment of that "
            "amount",
        ],
    ),
    rule(
        "IMP-213.2-IC", "213.2(1)", "213.2", "definition", "the Act",
        "An “import certificate” is the written authorization the "
        "Minister issues under s. 213.2(1) for the purpose of "
        "applying, on and after the effective date specified in "
        "the authorization, s. 8.1 of Schedule VII in respect of "
        "goods of a particular class imported by the registrant.",
    ),
    rule(
        "IMP-213.2-1", "213.2(1)", "213.2", "power", "the Minister",
        "On the request of a registrant who imports goods, the "
        "Minister may issue to the registrant, subject to such "
        "conditions as the Minister may specify, an import "
        "certificate for goods of a particular class imported by "
        "the registrant; in that event the Minister shall assign "
        "to the registrant a number to be disclosed when the "
        "goods are accounted for under s. 32 of the Customs Act.",
        conditions=[
            "The registrant imports goods",
            "The registrant requests the authorization",
            "The certificate is for the purpose of applying s. 8.1 "
            "of Schedule VII to goods of a particular class "
            "imported by the registrant",
        ],
        def_links=["IMP-213.2-IC"],
    ),
    rule(
        "IMP-213.2-2", "213.2(2)", "213.2", "duty",
        "a registrant requesting an import certificate",
        "A request for an import certificate shall contain "
        "prescribed information and be filed with the Minister in "
        "prescribed manner.",
        def_links=["IMP-213.2-IC"],
    ),
    rule(
        "IMP-213.2-3", "213.2(3)", "213.2", "power", "the Minister",
        "After giving a person to whom an import certificate has "
        "been issued reasonable written notice, the Minister may "
        "cancel the person's import certificate where a ground in "
        "paragraph (a), (b) or (c) holds; where the Minister "
        "cancels the certificate, the Minister shall notify the "
        "person in writing of the cancellation and the effective "
        "date of the cancellation.",
        conditions=[
            "(a) the person fails to comply with any condition "
            "attached to the certificate or any provision of this "
            "Division, or (b) the Minister determines that the "
            "certificate is no longer required for the purposes "
            "for which it was issued, or generally for the "
            "purposes of this Division, or (c) it can reasonably "
            "be expected that the person will no longer be "
            "importing goods of a class in respect of which the "
            "certificate was issued in circumstances in which the "
            "goods would be included in Schedule VII",
            "The Minister has given the person reasonable written "
            "notice",
        ],
        def_links=["IMP-213.2-IC"],
    ),
    rule(
        "IMP-213.2-4", "213.2(4)", "213.2", "prohibition",
        "the Minister",
        "Where the Minister has cancelled an import certificate "
        "in circumstances described in paragraph 213.2(3)(a) "
        "(failure to comply), the Minister shall not issue a new "
        "certificate under s. 213.2(1) before the day that is two "
        "years after the day on which the cancellation is "
        "effective.",
        conditions=[
            "The cancellation was in circumstances described in "
            "paragraph 213.2(3)(a)",
        ],
        amounts=[("newCertificateBarYears", 2, 1)],
        def_links=["IMP-213.2-IC"],
    ),
    rule(
        "IMP-213.2-5", "213.2(5)", "213.2", "definition", "the Act",
        "An import certificate issued under s. 213.2 ceases to "
        "have effect on the earlier of (a) the effective date of "
        "the cancellation of the certificate under s. 213.2(3), "
        "and (b) the day that is three years after the effective "
        "date of the certificate.",
        amounts=[("certificateLifeYears", 3, 1)],
        def_links=["IMP-213.2-IC"],
    ),
    rule(
        "IMP-214-1", "214", "214", "duty",
        "every person who pays tax under this Division",
        "Tax on goods under this Division shall be paid and "
        "collected under the Customs Act, and interest and "
        "penalties shall be imposed, calculated, paid and "
        "collected under that Act, as if the tax were a customs "
        "duty levied on the goods under the Customs Tariff; for "
        "those purposes, the Customs Act, with such modifications "
        "as the circumstances require, applies subject to this "
        "Division.",
        overrides=[
            edge("deeming",
                 "a customs duty levied on the goods under the "
                 "Customs Tariff",
                 "as if the tax were a customs duty levied on the "
                 "goods under the Customs Tariff",
                 "The deeming routes payment, collection, interest "
                 "and penalties through the Customs Act; it does "
                 "not change the character of the tax under this "
                 "Part."),
            edge("subjectTo", "this Division",
                 "subject to this Division"),
        ],
    ),
    rule(
        "IMP-214.1-1", "214.1", "214.1", "definition", "the Act",
        "Where tax under s. 212.1 is payable by a person and all "
        "or any portion of that tax is an amount that is "
        "prescribed for the purposes of subsection 234(3), that "
        "amount shall be deducted from that tax in determining "
        "the amount required to be paid and collected under "
        "s. 214: amount payable = tax2121Payable − "
        "prescribed2343Amount. The prescribed amounts themselves "
        "are set by regulation and are not encoded.",
        conditions=[
            "Tax under s. 212.1 is payable by the person",
            "All or a portion of that tax is an amount prescribed "
            "for the purposes of subsection 234(3)",
        ],
        formula=sub(var("tax2121Payable"),
                    var("prescribed2343Amount")),
    ),
    rule(
        "IMP-215-1", "215(1)", "215", "definition", "the Act",
        "For the purposes of this Division, the value of goods "
        "shall be deemed to be equal to the total of (a) the "
        "value of the goods, as it would be determined under the "
        "Customs Act for the purpose of calculating duties "
        "imposed on the goods at a percentage rate, whether the "
        "goods are in fact subject to duty, and (b) the amount "
        "of all duties and taxes, if any, payable on the goods "
        "under the Customs Tariff, the Excise Act, 2001, the "
        "Special Import Measures Act, this Act (other than this "
        "Part) or any other law relating to customs.",
        overrides=[
            edge("deeming",
                 "the value of goods for the purposes of this "
                 "Division",
                 "the value of goods shall be deemed to be equal "
                 "to the total of"),
        ],
        formula=add(var("customsValueForDuty"),
                    var("dutiesAndTaxesPayable")),
    ),
    rule(
        "IMP-215-2", "215(2)", "215", "definition", "the Act",
        "Notwithstanding subsection 215(1), for the purposes of "
        "this Division, the value of goods imported in "
        "prescribed circumstances shall be determined in "
        "prescribed manner. The prescribed circumstances and "
        "manner are in the Regulations and are not encoded.",
        conditions=[
            "The goods are imported in prescribed circumstances",
        ],
        overrides=[
            edge("notwithstanding", "215(1)",
                 "Notwithstanding subsection (1)"),
        ],
    ),
    rule(
        "IMP-215-3", "215(3)", "215", "definition", "the Act",
        "The value of goods that are being imported for the first "
        "time after having been processed (as defined in "
        "subsection 2(1) of the Value of Imported Goods (GST/HST) "
        "Regulations) outside Canada shall be determined for the "
        "purposes of this Division without regard to section 13 "
        "of those Regulations, where the conditions in paragraphs "
        "(a) and (b) hold.",
        conditions=[
            "(a) the value of the goods would, but for this "
            "subsection, be determined for the purposes of this "
            "Division under section 13 of those Regulations",
            "(b) the goods are the same goods, in their processed "
            "state, as other goods, or incorporate, as a result "
            "of their processing, other goods, that were last "
            "imported in circumstances in which no tax was "
            "payable under this Division because of section 8.1 "
            "or 11 of Schedule VII",
        ],
        overrides=[
            edge("exception",
                 "section 13 of the Value of Imported Goods "
                 "(GST/HST) Regulations",
                 "shall be determined for the purposes of this "
                 "Division without regard to section 13 of those "
                 "Regulations"),
        ],
    ),
    rule(
        "IMP-215.1-1", "215.1(1)", "215.1", "duty", "the Minister",
        "Where the conditions in paragraphs (a) to (c) hold, the "
        "Minister shall, subject to section 263, pay a rebate to "
        "the person equal to the amount of the tax paid on the "
        "goods (consignment goods exported back to the supplier).",
        conditions=[
            "(a) the person paid tax under this Division on goods "
            "that were acquired by the person on consignment, "
            "approval, sale-or-return basis or other similar terms",
            "(b) the goods are, within sixty days after their "
            "release and before they are used or consumed "
            "otherwise than on a trial basis, exported by the "
            "person for the purpose of returning them to the "
            "supplier and are not damaged after their release and "
            "before the exportation",
            "(c) within two years after the day the tax was paid, "
            "the person files with the Minister an application, "
            "in prescribed form containing prescribed information, "
            "for a rebate of the tax",
        ],
        overrides=[
            edge("subjectTo", "263", "subject to section 263"),
        ],
        formula=var("taxPaidOnGoods"),
        amounts=[("exportWindowDays", 60, 1),
                 ("applicationWindowYears", 2, 1)],
    ),
    rule(
        "IMP-215.1-2", "215.1(2)", "215.1", "duty", "the Minister",
        "Where the conditions in paragraphs (a) to (d) hold, the "
        "Minister shall, subject to section 263, pay a rebate to "
        "the person equal to the amount determined by the formula "
        "(A × B) + [A × (B/C) × D], where A is the total of the "
        "rate of tax imposed under section 212 at the time the "
        "goods were accounted for under subsection 32(1), (2) or "
        "(5) of the Customs Act and, where an amount was paid as "
        "tax under section 212.1, the rate of tax imposed under "
        "that section at that time; B is the amount of the "
        "abatement or refund granted under the Customs Act; C is "
        "the amount of the duties that were the subject of the "
        "abatement or refund; and D is the value for duty of the "
        "goods under that Act. The formula divides one variable "
        "by another (B/C), which the Expr type cannot state, so "
        "this computation stays in prose under docs/rule-shape.md.",
        conditions=[
            "(a) the person paid an amount as tax under this "
            "Division on goods that were imported (i) for "
            "consumption, use or supply otherwise than "
            "exclusively in the course of a commercial activity "
            "of the person, or (ii) for consumption, use or "
            "supply in the course of a commercial activity of the "
            "person and the person was, at the time of the "
            "release of the goods, a small supplier who was not "
            "registered under Subdivision D of Division V",
            "(b) the Minister of Public Safety and Emergency "
            "Preparedness has, under any of sections 73, 74 and "
            "76 of the Customs Act, granted an abatement or "
            "refund of all or part of the duties paid on the goods",
            "(c) the person has not been and is not entitled to "
            "be compensated under a warranty for loss suffered "
            "because of any of the circumstances described in "
            "those sections by receiving a supply of replacement "
            "parts, or replacement property, that are goods "
            "included in section 5 of Schedule VII",
            "(d) within two years after the day the amount was "
            "paid as tax under this Division, the person files "
            "with the Minister an application, in prescribed form "
            "containing prescribed information, for a rebate of "
            "the amount",
        ],
        overrides=[
            edge("subjectTo", "263", "subject to section 263"),
        ],
        amounts=[("applicationWindowYears", 2, 1)],
    ),
    rule(
        "IMP-215.1-3", "215.1(3)", "215.1", "applicationGate",
        "the Act",
        "Subject to section 263, sections 73, 74 and 76 of the "
        "Customs Act apply, with any modifications that the "
        "circumstances require, to an amount paid by a person as "
        "tax under this Division as though the amount were "
        "duties paid under that Act, where the conditions in "
        "paragraphs (a) to (d) hold.",
        conditions=[
            "(a) the amount was paid as tax on goods that were "
            "imported (i) for consumption, use or supply "
            "otherwise than exclusively in the course of a "
            "commercial activity of the person, or (ii) for "
            "consumption, use or supply in the course of a "
            "commercial activity of the person and the person "
            "was, at the time of the release of the goods, a "
            "small supplier who was not registered under "
            "Subdivision D of Division V",
            "(b) if the goods had been subject to duties paid "
            "under that Act, an abatement or refund of the whole "
            "or part of the duties could have been granted under "
            "section 73, 74 or 76 of that Act because of "
            "circumstances (i) described in paragraph 73(a) or "
            "(b), any of paragraphs 74(1)(a) to (c) or "
            "subsection 76(1) of that Act, or (ii) in which an "
            "error was made in the determination under "
            "subsection 58(2) of that Act of the value of the "
            "goods and the determination has not been the "
            "subject of a decision under any of sections 59 to "
            "61 of that Act",
            "(c) the person has not been and is not entitled to "
            "be compensated under a warranty for loss suffered "
            "because of any of those circumstances by receiving "
            "a supply of replacement parts, or replacement "
            "property, that are goods included in section 5 of "
            "Schedule VII",
            "(d) within two years after the day on which the "
            "amount was paid as tax under this Division, the "
            "person files with the Minister an application, in "
            "prescribed form containing prescribed information, "
            "for a rebate of the amount",
        ],
        overrides=[
            edge("subjectTo", "263", "Subject to section 263"),
            edge("deeming",
                 "duties paid under the Customs Act",
                 "as though the amount were duties paid under "
                 "that Act",
                 "The abatement and refund provisions apply to "
                 "the tax only as though it were duties; the tax "
                 "keeps its character under this Part."),
        ],
    ),
    rule(
        "IMP-216-DTS", "216(1)", "216", "definition", "the Act",
        "“determination of the tax status of goods” means a "
        "determination, re-determination or further "
        "re-determination that the goods are, or are not, "
        "included in Schedule VII. The term applies in s. 216.",
    ),
    rule(
        "IMP-216-2", "216(2)", "216", "applicationGate", "the Act",
        "Subject to subsections (4) to (6), the Customs Act "
        "(other than subsections 67(2) and (3) and sections 68 "
        "and 70) and the regulations made under that Act apply, "
        "with such modifications as the circumstances require, "
        "to the determination of the tax status of goods for the "
        "purposes of this Division as if it were the "
        "determination, re-determination or further "
        "re-determination, as the case requires, of the tariff "
        "classification of the goods.",
        overrides=[
            edge("subjectTo", "216(4)",
                 "Subject to subsections (4) to (6)",
                 "Subsections (4) to (6) qualify the application "
                 "in three ways: the reading rule in (4), the "
                 "appeal route in (5), and the rebate in (6). "
                 "The full note sits on this first edge."),
            edge("subjectTo", "216(5)",
                 "Subject to subsections (4) to (6)"),
            edge("subjectTo", "216(6)",
                 "Subject to subsections (4) to (6)"),
            edge("deeming",
                 "the determination, re-determination or further "
                 "re-determination of the tariff classification of "
                 "the goods",
                 "as if it were the determination, "
                 "re-determination or further re-determination, "
                 "as the case requires, of the tariff "
                 "classification of the goods"),
        ],
        def_links=["IMP-216-DTS"],
    ),
    rule(
        "IMP-216-3", "216(3)", "216", "applicationGate", "the Act",
        "The Customs Act and the regulations made under that Act "
        "apply, with such modifications as the circumstances "
        "require, to the appraisal, re-appraisal or further "
        "re-appraisal of the value of goods for the purposes of "
        "this Division as if it were the appraisal, re-appraisal "
        "or further re-appraisal, as the case requires, of the "
        "value for duty of the goods.",
        overrides=[
            edge("deeming",
                 "the appraisal, re-appraisal or further "
                 "re-appraisal of the value for duty of the goods",
                 "as if it were the appraisal, re-appraisal or "
                 "further re-appraisal, as the case requires, of "
                 "the value for duty of the goods"),
        ],
    ),
    rule(
        "IMP-216-4", "216(4)", "216", "definition", "the Act",
        "In applying the Customs Act to a determination of the "
        "tax status of goods, the references in that Act to the "
        "“Canadian International Trade Tribunal” shall be read "
        "as references to the “Tax Court of Canada”.",
        overrides=[
            edge("deeming",
                 "the “Canadian International Trade Tribunal” in "
                 "the Customs Act",
                 "shall be read as references to the “Tax Court "
                 "of Canada”",
                 "A reading rule: the substitution applies only "
                 "in applying the Customs Act to a determination "
                 "of the tax status of goods."),
        ],
        def_links=["IMP-216-DTS"],
    ),
    rule(
        "IMP-216-5", "216(5)", "216", "applicationGate", "the Act",
        "The provisions of this Part and of the Tax Court of "
        "Canada Act that apply to an appeal taken under section "
        "302 apply, with any modifications that the circumstances "
        "require, to an appeal taken under subsection 67(1) of "
        "the Customs Act from a decision of the President of the "
        "Canada Border Services Agency made under section 60 or "
        "61 of that Act in a determination of the tax status of "
        "goods as if the decision of the President were a "
        "confirmation of an assessment or a reassessment made by "
        "the Minister under subsection 301(3) or (4) as a "
        "consequence of a notice of objection filed under "
        "subsection 301(1.1) by the person to whom the President "
        "is required to give notice under section 60 or 61 of "
        "that Act of the decision.",
        overrides=[
            edge("deeming",
                 "a confirmation of an assessment or a "
                 "reassessment made by the Minister under "
                 "subsection 301(3) or (4)",
                 "as if the decision of the President were a "
                 "confirmation of an assessment or a reassessment "
                 "made by the Minister under subsection 301(3) "
                 "or (4)"),
        ],
        def_links=["IMP-216-DTS"],
    ),
    rule(
        "IMP-216-6", "216(6)", "216", "duty", "the Minister",
        "If, because of an appraisal, a re-appraisal or a "
        "further re-appraisal of the value of goods or a "
        "determination of the tax status of goods, it is "
        "determined that the amount that was paid as tax under "
        "this Division on the goods exceeds the amount of tax "
        "that is required under this Division to be paid on the "
        "goods and a refund of the excess would be given under "
        "paragraph 59(3)(b) or 65(1)(b) of the Customs Act if "
        "the tax under this Division on the goods were a customs "
        "duty on the goods levied under the Customs Tariff, a "
        "rebate of the excess (taxPaidOnGoods − "
        "taxRequiredOnGoods, floored at zero) shall, subject to "
        "section 263, be paid to the person who paid the excess, "
        "and the provisions of the Customs Act that relate to "
        "the payment of such refunds and interest on such "
        "refunds apply, with any modifications that the "
        "circumstances require, as if the rebate of the excess "
        "were a refund of duty.",
        conditions=[
            "The excess arises because of an appraisal, "
            "re-appraisal or further re-appraisal of the value "
            "of goods, or a determination of the tax status of "
            "goods",
            "A refund of the excess would be given under "
            "paragraph 59(3)(b) or 65(1)(b) of the Customs Act if "
            "the tax under this Division on the goods were a "
            "customs duty on the goods levied under the Customs "
            "Tariff",
        ],
        overrides=[
            edge("subjectTo", "263", "subject to section 263"),
            edge("deeming",
                 "a refund of duty",
                 "as if the rebate of the excess were a refund "
                 "of duty",
                 "The Customs Act refund and interest provisions "
                 "apply to the rebate as if it were a refund of "
                 "duty."),
        ],
        formula=excess(var("taxPaidOnGoods"),
                       var("taxRequiredOnGoods")),
        def_links=["IMP-216-DTS"],
    ),
    rule(
        "IMP-216-7", "216(7)", "216", "applicationGate", "the Act",
        "Subject to section 263, section 69 of the Customs Act "
        "applies, with such modifications as the circumstances "
        "require, where an appeal in respect of the value of "
        "goods or a determination of the tax status of goods is "
        "taken for the purpose of determining whether tax under "
        "this Division on the goods is payable or of "
        "determining the amount of such tax.",
        overrides=[
            edge("subjectTo", "263", "Subject to section 263"),
        ],
        def_links=["IMP-216-DTS"],
    ),
]

QUOTES = {
    "IMP-212-1":
        "every person who is liable under the Customs Act to pay "
        "duty on imported goods, or who would be so liable if the "
        "goods were subject to duty, shall pay to Her Majesty in "
        "right of Canada tax on the goods calculated at the rate "
        "of 5% on the value of the goods",
    "IMP-212.1-CG":
        "commercial goods means goods that are imported for sale "
        "or for any commercial, industrial, occupational, "
        "institutional or other like use",
    "IMP-212.1-2":
        "every person that is liable under the Customs Act to "
        "pay duty on imported goods, or would be so liable if "
        "the goods were subject to duty, shall pay to Her Majesty "
        "in right of Canada, in addition to the tax imposed by "
        "section 212, a tax on the goods calculated at the tax "
        "rate for a participating province on the value of the "
        "goods if",
    "IMP-212.1-3":
        "Paragraph (2)(b) does not apply to goods that are "
        "accounted for as commercial goods under section 32 of "
        "the Customs Act , specified motor vehicles or a mobile "
        "home or a floating home that has been used or occupied "
        "in Canada by any individual",
    "IMP-212.1-4":
        "Paragraph (2)(b) does not apply to goods imported by or "
        "on behalf of a person that is resident in the Nova "
        "Scotia offshore area or the Newfoundland offshore area "
        "unless the goods are imported for consumption, use or "
        "supply in the course of an offshore activity or the "
        "person is also resident in a participating province "
        "that is not an offshore area",
    "IMP-213-1":
        "No tax under this Division is payable in respect of "
        "goods included in Schedule VII",
    "IMP-213.1-1":
        "the Minister may require a person mentioned in section "
        "212 or 212.1 who imports goods to provide security, in "
        "an amount determined by the Minister and subject to "
        "such terms and conditions as the Minister may specify, "
        "for the payment of any amount that is or may become "
        "payable by the person under this Division",
    "IMP-213.2-IC":
        "a written authorization (in this section referred to "
        "as an “import certificate”) for the purpose of "
        "applying, on and after the effective date specified in "
        "the authorization, section 8.1 of Schedule VII in "
        "respect of goods of a particular class imported by the "
        "registrant",
    "IMP-213.2-1":
        "The Minister may, on the request of a registrant who "
        "imports goods, issue to the registrant, subject to "
        "such conditions as the Minister may specify, a written "
        "authorization (in this section referred to as an "
        "“import certificate”) for the purpose of applying, on "
        "and after the effective date specified in the "
        "authorization, section 8.1 of Schedule VII in respect "
        "of goods of a particular class imported by the "
        "registrant, in which event the Minister shall assign "
        "to the registrant a number to be disclosed when the "
        "goods are accounted for under section 32 of the "
        "Customs Act",
    "IMP-213.2-2":
        "A request for an import certificate shall contain "
        "prescribed information and be filed with the Minister "
        "in prescribed manner",
    "IMP-213.2-3":
        "The Minister may, after giving a person to whom an "
        "import certificate has been issued reasonable written "
        "notice, cancel the import certificate of the person if",
    "IMP-213.2-4":
        "Where the Minister has cancelled the import "
        "certificate of a person in circumstances described in "
        "paragraph (3)(a), the Minister shall not issue a new "
        "certificate under subsection (1) before the day that "
        "is two years after the day on which the cancellation "
        "is effective",
    "IMP-213.2-5":
        "An import certificate issued under this section ceases "
        "to have effect on the earlier of",
    "IMP-214-1":
        "Tax on goods under this Division shall be paid and "
        "collected under the Customs Act , and interest and "
        "penalties shall be imposed, calculated, paid and "
        "collected under that Act, as if the tax were a "
        "customs duty levied on the goods under the Customs "
        "Tariff",
    "IMP-214.1-1":
        "Where tax under section 212.1 is payable by a person "
        "and all or any portion of that tax is an amount that "
        "is prescribed for the purposes of subsection 234(3), "
        "that amount shall be deducted from that tax in "
        "determining the amount required to be paid and "
        "collected under section 214",
    "IMP-215-1":
        "the value of goods shall be deemed to be equal to the "
        "total of (a) the value of the goods, as it would be "
        "determined under the Customs Act for the purpose of "
        "calculating duties imposed on the goods at a "
        "percentage rate, whether the goods are in fact subject "
        "to duty, and (b) the amount of all duties and taxes, "
        "if any, payable on the goods under the Customs Tariff "
        ", the Excise Act, 2001, the Special Import Measures "
        "Act , this Act (other than this Part) or any other law "
        "relating to customs",
    "IMP-215-2":
        "Notwithstanding subsection (1), for the purposes of "
        "this Division, the value of goods imported in "
        "prescribed circumstances shall be determined in "
        "prescribed manner",
    "IMP-215-3":
        "The value of goods that are being imported for the "
        "first time after having been processed (as defined in "
        "subsection 2(1) of the Value of Imported Goods "
        "(GST/HST) Regulations ) outside Canada shall be "
        "determined for the purposes of this Division without "
        "regard to section 13 of those Regulations if",
    "IMP-215.1-1":
        "the Minister shall, subject to section 263, pay a "
        "rebate to the person equal to the amount of the tax "
        "paid on the goods",
    "IMP-215.1-2":
        "the Minister shall, subject to section 263, pay a "
        "rebate to the person equal to the amount determined "
        "by the formula (A × B) + [A × (B/C) × D] where A is "
        "the total of the rate of tax imposed under section "
        "212 at the time the goods were accounted for under "
        "subsection 32(1), (2) or (5) of the Customs Act",
    "IMP-215.1-3":
        "Subject to section 263, sections 73, 74 and 76 of the "
        "Customs Act apply, with any modifications that the "
        "circumstances require, to an amount paid by a person "
        "as tax under this Division as though the amount were "
        "duties paid under that Act, where",
    "IMP-216-DTS":
        "determination of the tax status of goods means a "
        "determination, re-determination or further "
        "re-determination that the goods are, or are not, "
        "included in Schedule VII",
    "IMP-216-2":
        "Subject to subsections (4) to (6), the Customs Act "
        "(other than subsections 67(2) and (3) and sections 68 "
        "and 70) and the regulations made under that Act apply, "
        "with such modifications as the circumstances require, "
        "to the determination of the tax status of goods for "
        "the purposes of this Division as if it were the "
        "determination, re-determination or further "
        "re-determination, as the case requires, of the tariff "
        "classification of the goods",
    "IMP-216-3":
        "The Customs Act and the regulations made under that "
        "Act apply, with such modifications as the circumstances "
        "require, to the appraisal, re-appraisal or further "
        "re-appraisal of the value of goods for the purposes of "
        "this Division as if it were the appraisal, re-appraisal "
        "or further re-appraisal, as the case requires, of the "
        "value for duty of the goods",
    "IMP-216-4":
        "the references in that Act to the “Canadian "
        "International Trade Tribunal” shall be read as "
        "references to the “Tax Court of Canada”",
    "IMP-216-5":
        "The provisions of this Part and of the Tax Court of "
        "Canada Act that apply to an appeal taken under section "
        "302 apply, with any modifications that the "
        "circumstances require, to an appeal taken under "
        "subsection 67(1) of the Customs Act from a decision of "
        "the President of the Canada Border Services Agency "
        "made under section 60 or 61 of that Act in a "
        "determination of the tax status of goods",
    "IMP-216-6":
        "a rebate of the excess shall, subject to section 263, "
        "be paid to the person who paid the excess",
    "IMP-216-7":
        "section 69 of the Customs Act applies, with such "
        "modifications as the circumstances require, where an "
        "appeal in respect of the value of goods or a "
        "determination of the tax status of goods is taken for "
        "the purpose of determining whether tax under this "
        "Division on the goods is payable",
}

COMBOS = [
    ("IMP-212.1-3", "212.1(2)", "exception"),
    ("IMP-212.1-4", "212.1(2)", "exception"),
    ("IMP-215-2", "215(1)", "notwithstanding"),
    ("IMP-216-2", "216(4)", "subjectTo"),
]

EVALUATOR = r"""
/-- Whole dollars as an amount, for golden cases. -/
def d (n : Int) : Amount := Amount.ofInt n

/-- A rule's formula, or zero where the rule does not compute. -/
def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit (d 0))

/-- s. 212 tax on imported goods: `5% of the value of the goods`. -/
def importTax (valueOfGoods : Amount) : Amount :=
  evalExpr [("valueOfGoods", valueOfGoods)] (ruleFormula rule_IMP_212_1)

/-- s. 212.1(2) additional tax: `participating province tax rate x value`. -/
def provincialImportTax (provRate valueOfGoods : Amount) : Amount :=
  evalExpr [("participatingProvinceTaxRate", provRate),
            ("valueOfGoods", valueOfGoods)] (ruleFormula rule_IMP_212_1_2)

/-- s. 215(1) value of goods: `customs value for duty + duties and taxes`. -/
def valueOfGoods215 (customsValue dutiesTaxes : Amount) : Amount :=
  evalExpr [("customsValueForDuty", customsValue),
            ("dutiesAndTaxesPayable", dutiesTaxes)]
    (ruleFormula rule_IMP_215_1)

/-- s. 214.1 amount to be paid and collected: `s. 212.1 tax - prescribed portion`. -/
def amountPayable2141 (tax ded : Amount) : Amount :=
  evalExpr [("tax2121Payable", tax),
            ("prescribed2343Amount", ded)] (ruleFormula rule_IMP_214_1_1)

/-- s. 216(6) rebate of the excess: `excess(tax paid, tax required)`. -/
def rebateExcess216 (paid required : Amount) : Amount :=
  evalExpr [("taxPaidOnGoods", paid),
            ("taxRequiredOnGoods", required)] (ruleFormula rule_IMP_216_6)
"""

GOLDEN = [
    ("golden_fp1_import_tax_five_percent",
     "amountEq (importTax (d 10000)) (d 500) = true"),
    ("golden_fp2_import_tax_zero_value",
     "amountEq (importTax (d 0)) (d 0) = true"),
    ("golden_fp3_value_215_customs_plus_duties",
     "amountEq (valueOfGoods215 (d 10000) (d 1500)) (d 11500) = true"),
    ("golden_fp4_provincial_import_tax_eight_percent",
     "amountEq (provincialImportTax ⟨8, 100⟩ (d 10000)) (d 800) = true"),
    ("golden_fp5_amount_payable_after_2141_deduction",
     "amountEq (amountPayable2141 (d 800) (d 300)) (d 500) = true"),
    ("golden_fp6_rebate_excess_paid_over_required",
     "amountEq (rebateExcess216 (d 900) (d 575)) (d 325) = true"),
    ("golden_fp7_rebate_none_when_paid_below_required",
     "amountEq (rebateExcess216 (d 500) (d 575)) (d 0) = true"),
]

INTERACTIONS = [
    ("combo_import_tax_on_215_value",
     "amountEq (importTax (valueOfGoods215 (d 10000) (d 1500))) (d 575) = true"),
    ("combo_rebate_zero_when_paid_equals_required",
     "amountEq (rebateExcess216 (d 575) (d 575)) (d 0) = true"),
    ("combo_import_tax_monotone_in_value",
     "amountLe (importTax (d 10000)) (importTax (d 20000)) = true"),
]


ETAIMP_FACTS = {
    "goodsAreImportedGoods",
    "valueOfGoodsIsSection215Value",
    "prescribedGoodsImportedAtPlaceInParticipatingProvince",
    "goodsNotPrescribedForPara212_1_2_a",
    "personResidentInParticipatingProvince",
    "wouldOtherwiseBeTaxedUnderPara212_1_2_b",
    "personResidentInNsOrNlOffshoreArea",
    "goodsImportedForOffshoreActivity",
    "personAlsoResidentInParticipatingProvinceNotOffshoreArea",
    "goodsIncludedInScheduleVII",
    "personMentionedIn212Or212_1WhoImportsGoods",
    "customsSecurityProvisionsDoNotApply",
    "registrantImportsGoods",
    "registrantRequestsImportCertificate",
    "certificateForApplyingScheduleVIISection8_1",
    "certificateHolderFailsToComplyWithConditionOrDivision",
    "certificateNoLongerRequired",
    "certificateHolderExpectedToStopImportingClassGoods",
    "reasonableWrittenNoticeGiven",
    "cancellationInCircumstancesOfPara213_2_3_a",
    "taxUnder212_1PayableByPerson",
    "portionOfTaxPrescribedForSubsection234_3",
    "goodsImportedInPrescribedCircumstances",
    "valueWouldBeDeterminedUnderRegulationsSection13",
    "sameOrIncorporatingGoodsLastImportedTaxFreeScheduleVII",
    "paidTaxOnConsignmentApprovalOrSaleOrReturnGoods",
    "goodsExportedBackToSupplierBeforeUseAndUndamaged",
    "rebateApplicationFiledInPrescribedForm",
    "paidAmountAsTaxOnImportedGoods",
    "goodsImportedForNonCommercialUse",
    "goodsImportedForCommercialUse",
    "smallSupplierNotRegisteredAtRelease",
    "abatementOrRefundOfDutiesGranted",
    "abatementOrRefundCouldHaveBeenGranted",
    "entitledToWarrantyCompensation",
    "excessArisesFromAppraisalOrTaxStatusDetermination",
    "refundOfExcessWouldBeGivenUnderCustomsAct",
}


def ef(x):
    return {"hasFact": x}


def eand(a, b):
    return {"and": [a, b]}


def eor(a, b):
    return {"or": [a, b]}


def enot(a):
    return {"not": a}


def eall(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = eand(res, x)
    return res


def eany(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = eor(res, x)
    return res


# Stage 4a typed EtaImpCond predicates for all 16 conditional rules
# (37 prose condition entries; the "Subject to Part IX" chapeau
# entries on IMP-212-1 and IMP-212.1-2 stay prose as named debt:
# they are the subordination chapeau, already carried as the
# subjectTo override edge, and state no fact about a case).
# Lift claim #1053.
ETAIMP_CONDS = {
    "IMP-212-1": eall(
        ef("goodsAreImportedGoods"),
        ef("valueOfGoodsIsSection215Value"),
    ),
    "IMP-212.1-2": eall(
        eor(
            ef("prescribedGoodsImportedAtPlaceInParticipatingProvince"),
            eall(
                ef("goodsNotPrescribedForPara212_1_2_a"),
                ef("personResidentInParticipatingProvince"),
            ),
        ),
        ef("valueOfGoodsIsSection215Value"),
    ),
    "IMP-212.1-3": ef("wouldOtherwiseBeTaxedUnderPara212_1_2_b"),
    "IMP-212.1-4": eall(
        ef("personResidentInNsOrNlOffshoreArea"),
        enot(ef("goodsImportedForOffshoreActivity")),
        enot(ef("personAlsoResidentInParticipatingProvinceNotOffshoreArea")),
    ),
    "IMP-213-1": ef("goodsIncludedInScheduleVII"),
    "IMP-213.1-1": eall(
        ef("personMentionedIn212Or212_1WhoImportsGoods"),
        ef("customsSecurityProvisionsDoNotApply"),
    ),
    "IMP-213.2-1": eall(
        ef("registrantImportsGoods"),
        ef("registrantRequestsImportCertificate"),
        ef("certificateForApplyingScheduleVIISection8_1"),
    ),
    "IMP-213.2-3": eall(
        eany(
            ef("certificateHolderFailsToComplyWithConditionOrDivision"),
            ef("certificateNoLongerRequired"),
            ef("certificateHolderExpectedToStopImportingClassGoods"),
        ),
        ef("reasonableWrittenNoticeGiven"),
    ),
    "IMP-213.2-4": ef("cancellationInCircumstancesOfPara213_2_3_a"),
    "IMP-214.1-1": eall(
        ef("taxUnder212_1PayableByPerson"),
        ef("portionOfTaxPrescribedForSubsection234_3"),
    ),
    "IMP-215-2": ef("goodsImportedInPrescribedCircumstances"),
    "IMP-215-3": eall(
        ef("valueWouldBeDeterminedUnderRegulationsSection13"),
        ef("sameOrIncorporatingGoodsLastImportedTaxFreeScheduleVII"),
    ),
    "IMP-215.1-1": eall(
        ef("paidTaxOnConsignmentApprovalOrSaleOrReturnGoods"),
        eall(
            {"daysSinceReleaseLe": 60},
            ef("goodsExportedBackToSupplierBeforeUseAndUndamaged"),
        ),
        eall(
            {"yearsSinceTaxPaidLe": 2},
            ef("rebateApplicationFiledInPrescribedForm"),
        ),
    ),
    "IMP-215.1-2": eall(
        eall(
            ef("paidAmountAsTaxOnImportedGoods"),
            eor(
                ef("goodsImportedForNonCommercialUse"),
                eall(
                    ef("goodsImportedForCommercialUse"),
                    ef("smallSupplierNotRegisteredAtRelease"),
                ),
            ),
        ),
        ef("abatementOrRefundOfDutiesGranted"),
        enot(ef("entitledToWarrantyCompensation")),
        eall(
            {"yearsSinceTaxPaidLe": 2},
            ef("rebateApplicationFiledInPrescribedForm"),
        ),
    ),
    "IMP-215.1-3": eall(
        eall(
            ef("paidAmountAsTaxOnImportedGoods"),
            eor(
                ef("goodsImportedForNonCommercialUse"),
                eall(
                    ef("goodsImportedForCommercialUse"),
                    ef("smallSupplierNotRegisteredAtRelease"),
                ),
            ),
        ),
        ef("abatementOrRefundCouldHaveBeenGranted"),
        enot(ef("entitledToWarrantyCompensation")),
        eall(
            {"yearsSinceTaxPaidLe": 2},
            ef("rebateApplicationFiledInPrescribedForm"),
        ),
    ),
    "IMP-216-6": eall(
        ef("excessArisesFromAppraisalOrTaxStatusDetermination"),
        ef("refundOfExcessWouldBeGivenUnderCustomsAct"),
    ),
}

COND_CASES = [
    # s. 212 charge: imported goods measured at the s. 215 value
    ("cond_etaimp_212_1_true", "evalRuleEtaImpCond rule_IMP_212_1 { facts := [.goodsAreImportedGoods, .valueOfGoodsIsSection215Value] } = true"),
    ("cond_etaimp_212_1_not_imported_false", "evalRuleEtaImpCond rule_IMP_212_1 { facts := [.valueOfGoodsIsSection215Value] } = false"),
    ("cond_etaimp_212_1_not_215_value_false", "evalRuleEtaImpCond rule_IMP_212_1 { facts := [.goodsAreImportedGoods] } = false"),
    # s. 212.1(2): paragraph (a) route, paragraph (b) route, each failure
    ("cond_etaimp_212_1_2_route_a_true", "evalRuleEtaImpCond rule_IMP_212_1_2 { facts := [.prescribedGoodsImportedAtPlaceInParticipatingProvince, .valueOfGoodsIsSection215Value] } = true"),
    ("cond_etaimp_212_1_2_route_b_true", "evalRuleEtaImpCond rule_IMP_212_1_2 { facts := [.goodsNotPrescribedForPara212_1_2_a, .personResidentInParticipatingProvince, .valueOfGoodsIsSection215Value] } = true"),
    ("cond_etaimp_212_1_2_route_b_not_resident_false", "evalRuleEtaImpCond rule_IMP_212_1_2 { facts := [.goodsNotPrescribedForPara212_1_2_a, .valueOfGoodsIsSection215Value] } = false"),
    ("cond_etaimp_212_1_2_route_a_not_215_value_false", "evalRuleEtaImpCond rule_IMP_212_1_2 { facts := [.prescribedGoodsImportedAtPlaceInParticipatingProvince] } = false"),
    ("cond_etaimp_212_1_2_no_route_false", "evalRuleEtaImpCond rule_IMP_212_1_2 { facts := [.valueOfGoodsIsSection215Value] } = false"),
    # s. 212.1(3): the paragraph (b) route must otherwise hold
    ("cond_etaimp_212_1_3_true", "evalRuleEtaImpCond rule_IMP_212_1_3 { facts := [.wouldOtherwiseBeTaxedUnderPara212_1_2_b] } = true"),
    ("cond_etaimp_212_1_3_false", "evalRuleEtaImpCond rule_IMP_212_1_3 {} = false"),
    # s. 212.1(4): offshore residence, neither unless-limb
    ("cond_etaimp_212_1_4_true", "evalRuleEtaImpCond rule_IMP_212_1_4 { facts := [.personResidentInNsOrNlOffshoreArea] } = true"),
    ("cond_etaimp_212_1_4_offshore_activity_false", "evalRuleEtaImpCond rule_IMP_212_1_4 { facts := [.personResidentInNsOrNlOffshoreArea, .goodsImportedForOffshoreActivity] } = false"),
    ("cond_etaimp_212_1_4_also_resident_false", "evalRuleEtaImpCond rule_IMP_212_1_4 { facts := [.personResidentInNsOrNlOffshoreArea, .personAlsoResidentInParticipatingProvinceNotOffshoreArea] } = false"),
    ("cond_etaimp_212_1_4_not_offshore_resident_false", "evalRuleEtaImpCond rule_IMP_212_1_4 {} = false"),
    # s. 213: Schedule VII inclusion
    ("cond_etaimp_213_1_true", "evalRuleEtaImpCond rule_IMP_213_1 { facts := [.goodsIncludedInScheduleVII] } = true"),
    ("cond_etaimp_213_1_false", "evalRuleEtaImpCond rule_IMP_213_1 {} = false"),
    # s. 213.1: person within ss. 212/212.1, customs security law not covering
    ("cond_etaimp_213_1_1_true", "evalRuleEtaImpCond rule_IMP_213_1_1 { facts := [.personMentionedIn212Or212_1WhoImportsGoods, .customsSecurityProvisionsDoNotApply] } = true"),
    ("cond_etaimp_213_1_1_no_person_false", "evalRuleEtaImpCond rule_IMP_213_1_1 { facts := [.customsSecurityProvisionsDoNotApply] } = false"),
    ("cond_etaimp_213_1_1_customs_covers_false", "evalRuleEtaImpCond rule_IMP_213_1_1 { facts := [.personMentionedIn212Or212_1WhoImportsGoods] } = false"),
    # s. 213.2(1): importing registrant, request, s. 8.1 purpose
    ("cond_etaimp_213_2_1_true", "evalRuleEtaImpCond rule_IMP_213_2_1 { facts := [.registrantImportsGoods, .registrantRequestsImportCertificate, .certificateForApplyingScheduleVIISection8_1] } = true"),
    ("cond_etaimp_213_2_1_no_request_false", "evalRuleEtaImpCond rule_IMP_213_2_1 { facts := [.registrantImportsGoods, .certificateForApplyingScheduleVIISection8_1] } = false"),
    ("cond_etaimp_213_2_1_no_imports_false", "evalRuleEtaImpCond rule_IMP_213_2_1 { facts := [.registrantRequestsImportCertificate, .certificateForApplyingScheduleVIISection8_1] } = false"),
    ("cond_etaimp_213_2_1_wrong_purpose_false", "evalRuleEtaImpCond rule_IMP_213_2_1 { facts := [.registrantImportsGoods, .registrantRequestsImportCertificate] } = false"),
    # s. 213.2(3): each cancellation ground with notice, ground without notice, notice without ground
    ("cond_etaimp_213_2_3_ground_a_true", "evalRuleEtaImpCond rule_IMP_213_2_3 { facts := [.certificateHolderFailsToComplyWithConditionOrDivision, .reasonableWrittenNoticeGiven] } = true"),
    ("cond_etaimp_213_2_3_ground_b_true", "evalRuleEtaImpCond rule_IMP_213_2_3 { facts := [.certificateNoLongerRequired, .reasonableWrittenNoticeGiven] } = true"),
    ("cond_etaimp_213_2_3_ground_c_true", "evalRuleEtaImpCond rule_IMP_213_2_3 { facts := [.certificateHolderExpectedToStopImportingClassGoods, .reasonableWrittenNoticeGiven] } = true"),
    ("cond_etaimp_213_2_3_no_notice_false", "evalRuleEtaImpCond rule_IMP_213_2_3 { facts := [.certificateHolderFailsToComplyWithConditionOrDivision] } = false"),
    ("cond_etaimp_213_2_3_no_ground_false", "evalRuleEtaImpCond rule_IMP_213_2_3 { facts := [.reasonableWrittenNoticeGiven] } = false"),
    # s. 213.2(4): the bar runs only from a paragraph (3)(a) cancellation
    ("cond_etaimp_213_2_4_true", "evalRuleEtaImpCond rule_IMP_213_2_4 { facts := [.cancellationInCircumstancesOfPara213_2_3_a] } = true"),
    ("cond_etaimp_213_2_4_false", "evalRuleEtaImpCond rule_IMP_213_2_4 {} = false"),
    # s. 214.1: s. 212.1 tax payable with a prescribed portion
    ("cond_etaimp_214_1_1_true", "evalRuleEtaImpCond rule_IMP_214_1_1 { facts := [.taxUnder212_1PayableByPerson, .portionOfTaxPrescribedForSubsection234_3] } = true"),
    ("cond_etaimp_214_1_1_no_tax_false", "evalRuleEtaImpCond rule_IMP_214_1_1 { facts := [.portionOfTaxPrescribedForSubsection234_3] } = false"),
    ("cond_etaimp_214_1_1_no_prescribed_portion_false", "evalRuleEtaImpCond rule_IMP_214_1_1 { facts := [.taxUnder212_1PayableByPerson] } = false"),
    # s. 215(2): prescribed circumstances
    ("cond_etaimp_215_2_true", "evalRuleEtaImpCond rule_IMP_215_2 { facts := [.goodsImportedInPrescribedCircumstances] } = true"),
    ("cond_etaimp_215_2_false", "evalRuleEtaImpCond rule_IMP_215_2 {} = false"),
    # s. 215(3): both paragraph (a) and (b) limbs
    ("cond_etaimp_215_3_true", "evalRuleEtaImpCond rule_IMP_215_3 { facts := [.valueWouldBeDeterminedUnderRegulationsSection13, .sameOrIncorporatingGoodsLastImportedTaxFreeScheduleVII] } = true"),
    ("cond_etaimp_215_3_no_a_false", "evalRuleEtaImpCond rule_IMP_215_3 { facts := [.sameOrIncorporatingGoodsLastImportedTaxFreeScheduleVII] } = false"),
    ("cond_etaimp_215_3_no_b_false", "evalRuleEtaImpCond rule_IMP_215_3 { facts := [.valueWouldBeDeterminedUnderRegulationsSection13] } = false"),
    # s. 215.1(1): consignment rebate, 60-day and 2-year boundaries included
    ("cond_etaimp_215_1_1_true", "evalRuleEtaImpCond rule_IMP_215_1_1 { facts := [.paidTaxOnConsignmentApprovalOrSaleOrReturnGoods, .goodsExportedBackToSupplierBeforeUseAndUndamaged, .rebateApplicationFiledInPrescribedForm], daysSinceRelease := 30, yearsSinceTaxPaid := 1 } = true"),
    ("cond_etaimp_215_1_1_boundaries_true", "evalRuleEtaImpCond rule_IMP_215_1_1 { facts := [.paidTaxOnConsignmentApprovalOrSaleOrReturnGoods, .goodsExportedBackToSupplierBeforeUseAndUndamaged, .rebateApplicationFiledInPrescribedForm], daysSinceRelease := 60, yearsSinceTaxPaid := 2 } = true"),
    ("cond_etaimp_215_1_1_day_61_false", "evalRuleEtaImpCond rule_IMP_215_1_1 { facts := [.paidTaxOnConsignmentApprovalOrSaleOrReturnGoods, .goodsExportedBackToSupplierBeforeUseAndUndamaged, .rebateApplicationFiledInPrescribedForm], daysSinceRelease := 61, yearsSinceTaxPaid := 1 } = false"),
    ("cond_etaimp_215_1_1_year_3_false", "evalRuleEtaImpCond rule_IMP_215_1_1 { facts := [.paidTaxOnConsignmentApprovalOrSaleOrReturnGoods, .goodsExportedBackToSupplierBeforeUseAndUndamaged, .rebateApplicationFiledInPrescribedForm], daysSinceRelease := 30, yearsSinceTaxPaid := 3 } = false"),
    ("cond_etaimp_215_1_1_not_consignment_false", "evalRuleEtaImpCond rule_IMP_215_1_1 { facts := [.goodsExportedBackToSupplierBeforeUseAndUndamaged, .rebateApplicationFiledInPrescribedForm], daysSinceRelease := 30, yearsSinceTaxPaid := 1 } = false"),
    ("cond_etaimp_215_1_1_not_exported_back_false", "evalRuleEtaImpCond rule_IMP_215_1_1 { facts := [.paidTaxOnConsignmentApprovalOrSaleOrReturnGoods, .rebateApplicationFiledInPrescribedForm], daysSinceRelease := 30, yearsSinceTaxPaid := 1 } = false"),
    ("cond_etaimp_215_1_1_no_application_false", "evalRuleEtaImpCond rule_IMP_215_1_1 { facts := [.paidTaxOnConsignmentApprovalOrSaleOrReturnGoods, .goodsExportedBackToSupplierBeforeUseAndUndamaged], daysSinceRelease := 30, yearsSinceTaxPaid := 1 } = false"),
    # s. 215.1(2): abatement rebate, both (a) routes and each other limb
    ("cond_etaimp_215_1_2_noncommercial_true", "evalRuleEtaImpCond rule_IMP_215_1_2 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForNonCommercialUse, .abatementOrRefundOfDutiesGranted, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 1 } = true"),
    ("cond_etaimp_215_1_2_small_supplier_true", "evalRuleEtaImpCond rule_IMP_215_1_2 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForCommercialUse, .smallSupplierNotRegisteredAtRelease, .abatementOrRefundOfDutiesGranted, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 2 } = true"),
    ("cond_etaimp_215_1_2_registered_supplier_false", "evalRuleEtaImpCond rule_IMP_215_1_2 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForCommercialUse, .abatementOrRefundOfDutiesGranted, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 1 } = false"),
    ("cond_etaimp_215_1_2_no_tax_paid_false", "evalRuleEtaImpCond rule_IMP_215_1_2 { facts := [.goodsImportedForNonCommercialUse, .abatementOrRefundOfDutiesGranted, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 1 } = false"),
    ("cond_etaimp_215_1_2_no_abatement_false", "evalRuleEtaImpCond rule_IMP_215_1_2 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForNonCommercialUse, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 1 } = false"),
    ("cond_etaimp_215_1_2_warranty_entitled_false", "evalRuleEtaImpCond rule_IMP_215_1_2 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForNonCommercialUse, .abatementOrRefundOfDutiesGranted, .entitledToWarrantyCompensation, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 1 } = false"),
    ("cond_etaimp_215_1_2_year_3_false", "evalRuleEtaImpCond rule_IMP_215_1_2 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForNonCommercialUse, .abatementOrRefundOfDutiesGranted, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 3 } = false"),
    # s. 215.1(3): the as-though application, hypothetical (b) limb
    ("cond_etaimp_215_1_3_noncommercial_true", "evalRuleEtaImpCond rule_IMP_215_1_3 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForNonCommercialUse, .abatementOrRefundCouldHaveBeenGranted, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 1 } = true"),
    ("cond_etaimp_215_1_3_small_supplier_true", "evalRuleEtaImpCond rule_IMP_215_1_3 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForCommercialUse, .smallSupplierNotRegisteredAtRelease, .abatementOrRefundCouldHaveBeenGranted, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 2 } = true"),
    ("cond_etaimp_215_1_3_no_hypothetical_refund_false", "evalRuleEtaImpCond rule_IMP_215_1_3 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForNonCommercialUse, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 1 } = false"),
    ("cond_etaimp_215_1_3_warranty_entitled_false", "evalRuleEtaImpCond rule_IMP_215_1_3 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForNonCommercialUse, .abatementOrRefundCouldHaveBeenGranted, .entitledToWarrantyCompensation, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 1 } = false"),
    ("cond_etaimp_215_1_3_year_3_false", "evalRuleEtaImpCond rule_IMP_215_1_3 { facts := [.paidAmountAsTaxOnImportedGoods, .goodsImportedForNonCommercialUse, .abatementOrRefundCouldHaveBeenGranted, .rebateApplicationFiledInPrescribedForm], yearsSinceTaxPaid := 3 } = false"),
    # s. 216(6): excess from an appraisal or determination, Customs refund route
    ("cond_etaimp_216_6_true", "evalRuleEtaImpCond rule_IMP_216_6 { facts := [.excessArisesFromAppraisalOrTaxStatusDetermination, .refundOfExcessWouldBeGivenUnderCustomsAct] } = true"),
    ("cond_etaimp_216_6_no_appraisal_false", "evalRuleEtaImpCond rule_IMP_216_6 { facts := [.refundOfExcessWouldBeGivenUnderCustomsAct] } = false"),
    ("cond_etaimp_216_6_no_customs_refund_false", "evalRuleEtaImpCond rule_IMP_216_6 { facts := [.excessArisesFromAppraisalOrTaxStatusDetermination] } = false"),
]


def render_etaimp_cond(c):
    (k, v), = c.items()
    if k == "hasFact":
        return f"EtaImpCond.hasFact .{v}"
    if k in ("daysSinceReleaseLe", "yearsSinceTaxPaidLe"):
        return f"EtaImpCond.{k} {v}"
    if k == "not":
        return f"EtaImpCond.not ({render_etaimp_cond(v)})"
    a, b = v
    return f"EtaImpCond.{k} ({render_etaimp_cond(a)}) ({render_etaimp_cond(b)})"


def check_etaimp_cond(c, rid, failures):
    if not isinstance(c, dict) or len(c) != 1:
        failures.append(f"{rid}: malformed etaImpCond node {c!r}")
        return
    (k, v), = c.items()
    if k == "hasFact":
        if v not in ETAIMP_FACTS:
            failures.append(f"{rid}: unknown EtaImpFact {v!r}")
    elif k in ("daysSinceReleaseLe", "yearsSinceTaxPaidLe"):
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            failures.append(f"{rid}: bad numeric bound for {k}: {v!r}")
    elif k == "not":
        check_etaimp_cond(v, rid, failures)
    elif k in ("and", "or"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_etaimp_cond(v[0], rid, failures)
        check_etaimp_cond(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown etaImpCond node {k!r}")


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


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Excise Tax Act (E-15): rules block eta-import-goods,",
        "-- Part IX Division III: tax on the importation of goods.",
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
        if r.get("etaImpCond") is not None:
            lines.append(f"    defLinks := [{links}],")
            lines.append(
                f"    etaImpCond := some ({render_etaimp_cond(r['etaImpCond'])}) }}")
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
    lines.append("")
    lines.append(
        "theorem all_conditional_rules_lifted : "
        "rules.all (fun r => r.conditions.isEmpty || r.etaImpCond.isSome) = true := by decide")
    for name, stmt in COND_CASES:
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
    cache = json.load(open(CACHE, encoding="utf-8"))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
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
        ec = ETAIMP_CONDS.get(r["id"])
        r["etaImpCond"] = ec
        if ec is not None:
            check_etaimp_cond(ec, r["id"], failures)
        elif r["conditions"]:
            failures.append(
                f"{r['id']}: conditional rule missing etaImpCond")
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
    lifted = sum(1 for r in rules if r.get("etaImpCond") is not None)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, "
        f"{n_formula} typed formulas, {n_conds} prose conditions, "
        f"{lifted} lifted conditions ({len(COND_CASES)} cond cases + coverage theorem), "
        f"{len(COMBOS)} combination theorems"
    )
    print("all quote, override-words, section, defLink, and etaImpCond checks pass")


if __name__ == "__main__":
    main()
