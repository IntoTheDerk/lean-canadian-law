#!/usr/bin/env python3
# Drafter: Google Gemini (Antigravity, Gemini 4 Neon)
# Reader: Anthropic Claude (independent blind bilingual cross-family second reading, Claude Code CLI, Fable 5.2)
"""Rules block pcmltfr-msb-vasp-reporting-b: Proceeds of Crime (Money
Laundering) and Terrorist Financing Regulations (SOR/2002-184),
ss. 124, 124.1, 125, 126, 127, 128, 129, 131, and 132 (9 live sections):
electronic funds transfer and virtual currency travel rules (ss. 124,
124.1), foreign and virtual currency CAD conversion (s. 125), the
24-hour aggregation deeming rules for cash, initiated international
EFTs, finally received EFTs, and virtual currency receipts together
with their $75 million large-entity/public-body/pension-fund
application gates (ss. 126–129), report transmission format and
complete-reporting clarification (s. 131), and report filing deadlines
(s. 132).

Remainder sub-block of pcmltfr-msb-vasp-reporting, split by Steward on
claim issue #700; claimed whole as issue #1164 (untriggered: 9 live
sections, 21 rules, 23 closure terms).
Statement hash: stmt-58315106, from claim issue #1164.
Depends on: pcmltfr-msb-vasp-reporting-a (reuses its 19 encoded
definition IDs via CaLaw.Rules.PcmltfrMsbVaspReportingA.definitionIds
without re-encoding them).

No provision computes a numeric formula from inputs in the current
Formula AST (window-aggregation machinery for summing transactions
over a rolling 24-hour window is future machinery, tracked as prose
debt). Every numeric threshold ($10,000, 2 transactions, 24 consecutive
hours, $75,000,000 minimum net assets, 5 working days, 15 days) is
recorded as an exact rational amount alongside prose conditions.

Run: python3 tools/rules_pcmltfr-msb-vasp-reporting-b.py
Then: lake env lean CaLaw/Rules/PcmltfrMsbVaspReportingB.lean
"""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
REG_XML = os.path.join(
    ROOT, "src-data", "laws-lois-xml", "eng", "regulations", "SOR-2002-184.xml"
)
REG_CHAPTER = "SOR/2002-184"
BLOCK = "pcmltfr-msb-vasp-reporting-b"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "PcmltfrMsbVaspReportingB.lean")
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")
NAMESPACE = "CaLaw.Rules.PcmltfrMsbVaspReportingB"

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}

# Reused definition IDs from dependency block pcmltfr-msb-vasp-reporting-a
D_ACT = "PCMLTFR-D-ACT"
D_CASH = "PCMLTFR-D-CASH"
D_CENTRE = "PCMLTFR-D-CENTRE"
D_EFT = "PCMLTFR-D-EFT"
D_ENTITY = "PCMLTFR-D-ENTITY"
D_FINAL = "PCMLTFR-D-FINAL-RECEIPT"
D_FIN_ENTITY = "PCMLTFR-D-FINANCIAL-ENTITY"
D_FMSB = "PCMLTFR-D-FMSB"
D_INIT = "PCMLTFR-D-INITIATION"
D_IEFT = "PCMLTFR-D-IEFT"
D_LCASH = "PCMLTFR-D-LARGE-CASH-RECORD"
D_LVC = "PCMLTFR-D-LARGE-VC-RECORD"
D_MSB = "PCMLTFR-D-MSB"
D_PERSON = "PCMLTFR-D-PERSON"
D_PRESCRIBED = "PCMLTFR-D-PRESCRIBED"
D_PUBLIC = "PCMLTFR-D-PUBLIC-BODY"
D_VC = "PCMLTFR-D-VIRTUAL-CURRENCY"

BLOCK_A_DEFS = {
    D_ACT, D_CASH, D_CENTRE, "PCMLTFR-D-CLIENT", "PCMLTFR-D-CPS",
    D_EFT, D_ENTITY, D_FINAL, D_FIN_ENTITY, D_FMSB, D_INIT, D_IEFT,
    D_LCASH, D_LVC, D_MSB, D_PERSON, D_PRESCRIBED, D_PUBLIC, D_VC,
}

PERSON_ENTITY = [D_PERSON, D_ENTITY]
WINDOW_AMOUNTS = [
    ("24-hour aggregation threshold in dollars", 10000, 1),
    ("minimum transactions for 24-hour aggregation", 2, 1),
    ("aggregation window in consecutive hours", 24, 1),
]
NET_ASSETS_75M = [
    ("minimum net assets on last audited balance sheet in dollars", 75000000, 1),
]


def E(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


def R(rid, provision, section, kind, actor, statement, *,
      conditions=(), overrides=(), quote="", amounts=(), def_links=(),
      local_def=False):
    statement = statement.strip()
    if conditions:
        statement += " Prose conditions are marked debt under Design Plan v2."
    return {
        "id": rid,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "formula": None,
        "amounts": list(amounts),
        "defLinks": list(def_links),
        "_localDef": local_def,
    }


DATA = [
    # --- s. 124: EFT Travel Rule (prescribed entities, transfers, info, policies) ---
    R(
        "PCMLTFR-124-1", "124(1)", "124", "definition", "the Act",
        "For section 9.5 of the Act, the prescribed persons or entities are financial entities, money services businesses, foreign money services businesses, and casinos that are required under SOR/2002-184 to keep a record in respect of an electronic funds transfer. Section 9.5 of the Act and the regulation-wide definition of casino (s. 1(2)) are external named gaps.",
        conditions=[
            "the person or entity is a financial entity, money services business, foreign money services business, or casino",
            "the person or entity is required under SOR/2002-184 to keep a record in respect of an electronic funds transfer",
        ],
        quote="For the purposes of section 9.5 of the Act, the prescribed persons or entities are the financial entities, money services businesses, foreign money services businesses and casinos that are required to keep a record under these Regulations in respect of an electronic funds transfer.",
        def_links=[D_ACT, D_PRESCRIBED] + PERSON_ENTITY + [D_FIN_ENTITY, D_MSB, D_FMSB, D_EFT],
        local_def=True,
    ),
    R(
        "PCMLTFR-124-2", "124(2)", "124", "definition", "the Act",
        "For section 9.5 of the Act, the prescribed electronic funds transfers are (a) subsection 1(2) electronic funds transfers that are SWIFT MT-103 messages or their equivalent, and (b) international electronic funds transfers, excluding—only in respect of financial entities and casinos—card or prepaid payment product transfers where the beneficiary has an agreement with the payment service provider permitting payment by that means for goods and services. Section 9.5 of the Act and the external terms casino, prepaid payment product, beneficiary, and payment service provider are named gaps.",
        conditions=[
            "paragraph (a) includes electronic funds transfers as defined in subsection 1(2) that are SWIFT MT-103 messages or their equivalent",
            "paragraph (b) includes international electronic funds transfers",
            "carve-out in paragraph (b) (applying only to financial entities and casinos): excludes international electronic funds transfers carried out by means of a credit or debit card or a prepaid payment product if the beneficiary has an agreement with the payment service provider permitting payment by that means for the provision of goods and services",
        ],
        overrides=[
            E(
                "exception",
                "card or prepaid payment product merchant transfers by financial entities and casinos",
                "other than, in respect of financial entities and casinos, those carried out by means of a credit or debit card or a prepaid payment product if the beneficiary has an agreement with the payment service provider that permits payment by that means for the provision of goods and services",
                "Carve-out narrows paragraph (b) for financial entities and casinos only; MSBs and foreign MSBs are not carved out.",
            ),
        ],
        quote="For the purposes of section 9.5 of the Act, the prescribed electronic funds transfers are (a) electronic funds transfers, as defined in subsection 1(2), that are SWIFT MT-103 messages or their equivalent; and (b) international electronic funds transfers",
        def_links=[D_ACT, D_PRESCRIBED, D_EFT, D_IEFT, D_FIN_ENTITY],
        local_def=True,
    ),
    R(
        "PCMLTFR-124-3", "124(3)", "124", "definition", "the Act",
        "For paragraph 9.5(a) of the Act, the prescribed information is the beneficiary's name and address and, if applicable, the beneficiary's account number or other reference number, if any. Paragraph 9.5(a) of the Act and beneficiary are external named gaps.",
        conditions=[
            "paragraph (a) prescribes the beneficiary's name and address",
            "paragraph (b) prescribes, if applicable, the account number or other reference number, if any, of the beneficiary",
        ],
        quote="For the purposes of paragraph 9.5(a) of the Act, the prescribed information is (a) the beneficiary’s name and address; and (b) if applicable, the account number or other reference number, if any, of the beneficiary.",
        def_links=[D_ACT, D_PRESCRIBED],
        local_def=True,
    ),
    R(
        "PCMLTFR-124-4", "124(4)", "124", "duty",
        "a person or entity referred to in subsection 124(1)",
        "Every person or entity referred to in subsection 124(1) must develop and apply written risk-based policies and procedures for determining whether to suspend or reject an incoming electronic funds transfer and what follow-up measures to take when, despite reasonable measures taken under paragraph 9.5(b) of the Act, the received transfer lacks any information required under paragraph 9.5(a) of the Act. English omits 'to' in 'referred in subsection (1)'; French reads 'visée au paragraphe (1)' with identical meaning. Paragraphs 9.5(a) and (b) of the Act are external named gaps.",
        conditions=[
            "the person or entity is referred to in subsection 124(1)",
            "an electronic funds transfer is received by the person or entity",
            "despite reasonable measures taken under paragraph 9.5(b) of the Act, the transfer does not have included with it any of the information required under paragraph 9.5(a) of the Act",
        ],
        quote="Every person or entity referred in subsection (1) must develop and apply written risk-based policies and procedures for determining, in the case of an electronic funds transfer received by them that, despite reasonable measures taken under paragraph 9.5(b) of the Act, does not have included with it any of the information required under paragraph 9.5(a) of the Act, whether they should suspend or reject the electronic funds transfer and any follow-up measures to be taken.",
        def_links=PERSON_ENTITY + ["PCMLTFR-124-1", "PCMLTFR-124-2", "PCMLTFR-124-3", D_EFT, D_ACT],
    ),

    # --- s. 124.1: Virtual Currency Travel Rule ---
    R(
        "PCMLTFR-124.1-1A", "124.1(1)(a)", "124.1", "duty",
        "a financial entity, money services business, or foreign money services business",
        "A financial entity, money services business, or foreign money services business required under SOR/2002-184 to keep a record in respect of a virtual currency transfer must include with the transfer the name, address, and (if any) account number or other reference number of both the person or entity who requested the transfer and the beneficiary. Beneficiary is an external named gap.",
        conditions=[
            "the actor is a financial entity, money services business, or foreign money services business",
            "the actor is required under SOR/2002-184 to keep a record in respect of a virtual currency transfer",
            "account number or other reference number is required if any exists",
        ],
        quote="include, with the transfer, the name, address and, if any, the account number or other reference number of both the person or entity who requested the transfer and the beneficiary; and",
        def_links=[D_FIN_ENTITY, D_MSB, D_FMSB, D_VC] + PERSON_ENTITY,
    ),
    R(
        "PCMLTFR-124.1-1B", "124.1(1)(b)", "124.1", "duty",
        "a financial entity, money services business, or foreign money services business",
        "A financial entity, money services business, or foreign money services business required under SOR/2002-184 to keep a record in respect of a virtual currency transfer must take reasonable measures to ensure that any virtual currency transfer it receives includes the originator and beneficiary information referred to in paragraph 124.1(1)(a).",
        conditions=[
            "the actor is a financial entity, money services business, or foreign money services business",
            "the actor is required under SOR/2002-184 to keep a record in respect of a virtual currency transfer",
            "the transfer is received by the actor",
        ],
        quote="take reasonable measures to ensure that any transfer received includes the information referred to in paragraph (a).",
        def_links=[D_FIN_ENTITY, D_MSB, D_FMSB, D_VC],
    ),
    R(
        "PCMLTFR-124.1-2", "124.1(2)", "124.1", "duty",
        "a person or entity referred to in subsection 124.1(1)",
        "Every person or entity referred to in subsection 124.1(1) must develop and apply written risk-based policies and procedures for determining whether to suspend or reject an incoming virtual currency transfer and what follow-up measures to take when, despite reasonable measures taken under paragraph 124.1(1)(b), the received transfer lacks any information required under paragraph 124.1(1)(a).",
        conditions=[
            "the person or entity is referred to in subsection 124.1(1)",
            "a virtual currency transfer is received by the person or entity",
            "despite reasonable measures taken under paragraph 124.1(1)(b), the transfer does not have included with it any of the information required under paragraph 124.1(1)(a)",
        ],
        quote="Every person or entity referred to in subsection (1) shall develop and apply written risk-based policies and procedures for determining, in the case of a virtual currency transfer received by them that, despite reasonable measures taken under paragraph (1)(b), does not have included with it any of the information required under paragraph (1)(a), whether they should suspend or reject the virtual currency transfer and any follow-up measures to be taken.",
        def_links=PERSON_ENTITY + [D_VC],
    ),

    # --- s. 125: Foreign Currency / Virtual Currency Conversion to CAD ---
    R(
        "PCMLTFR-125", "125", "125", "duty",
        "a person or entity required under SOR/2002-184 to convert the transaction amount into Canadian dollars",
        "If a transaction is conducted in a foreign currency or virtual currency, its amount must be converted into Canadian dollars using (a) the exchange rate published by the Bank of Canada for that currency in effect at the time of the transaction, or (b) if no Bank of Canada exchange rate is published for that currency, the exchange rate the person or entity would use in the ordinary course of business at the time of the transaction. Foreign currency (FR: devise) is plain meaning; no typed formula is attached because the conditional Bank-of-Canada-first fallback is not expressible in the current Formula AST.",
        conditions=[
            "the transaction is conducted in a foreign currency or virtual currency",
            "paragraph (a) applies when the Bank of Canada publishes an exchange rate for that foreign currency or virtual currency in effect at the time of the transaction",
            "paragraph (b) applies only if no exchange rate is published by the Bank of Canada for that foreign currency or virtual currency, using the ordinary-course-of-business exchange rate at the time of the transaction",
        ],
        quote="If a transaction is conducted in a foreign currency or virtual currency, the amount of the transaction shall be converted into Canadian dollars using (a) the exchange rate that is published by the Bank of Canada for that foreign currency or virtual currency and that is in effect at the time of the transaction; or (b) if no exchange rate is published by the Bank of Canada for that foreign currency or virtual currency, the exchange rate that the person or entity would use in the ordinary course of business at the time of the transaction.",
        def_links=[D_VC] + PERSON_ENTITY,
    ),

    # --- s. 126: 24-Hour Rule — Cash Receipts ---
    R(
        "PCMLTFR-126", "126", "126", "definition", "the Act",
        "If a person or entity required under SOR/2002-184 to report the receipt of cash or keep a large cash transaction record receives cash amounts totalling $10,000 or more in two or more transactions made within 24 consecutive hours, those transactions are deemed to be a single transaction of $10,000 or more if that person or entity knows they are conducted by the same person or entity, conducted on behalf of the same person or entity, or for the same beneficiary. English states 'in two or more transactions' while French uses the plural 'les réceptions de sommes en espèces'; under R. v. Daoust, the clearer English two-or-more threshold gives the shared meaning. Window-aggregation machinery over a rolling 24-hour period is future machinery (prose debt); beneficiary is an external named gap.",
        conditions=[
            "the recipient person or entity is required under SOR/2002-184 to report the receipt from a person or entity of an amount in cash or to keep a large cash transaction record",
            "amounts in cash received total $10,000 or more",
            "the amounts are received in two or more transactions made within 24 consecutive hours",
            "the recipient knows that (a) the transactions are conducted by the same person or entity, (b) the transactions are conducted on behalf of the same person or entity, or (c) the amounts are for the same beneficiary",
        ],
        overrides=[
            E(
                "deeming",
                "single transaction of $10,000 or more",
                "those transactions are deemed to be a single transaction of $10,000 or more",
                "Deems aggregated cash receipts within 24 consecutive hours to meet the single-transaction large cash reporting and recordkeeping threshold.",
            ),
        ],
        quote="receives amounts in cash that total $10,000 or more in two or more transactions that are made within 24 consecutive hours, those transactions are deemed to be a single transaction of $10,000 or more if that person or entity knows that",
        amounts=WINDOW_AMOUNTS,
        def_links=PERSON_ENTITY + [D_CASH, D_LCASH],
        local_def=True,
    ),

    # --- s. 127: 24-Hour Rule — Initiated International EFTs + Exemption Gate ---
    R(
        "PCMLTFR-127-1", "127(1)", "127", "definition", "the Act",
        "If a person or entity required under SOR/2002-184 to report the initiation of an international electronic funds transfer initiates two or more international electronic funds transfers totalling $10,000 or more within 24 consecutive hours, those transactions are deemed to be a single transaction of $10,000 or more if that person or entity knows that the transfers are initiated at the request of the same person or entity, the requests are made on behalf of the same person or entity, or the amounts are for the same beneficiary. English states 'two or more' while French uses the plural 'les télévirements internationaux'; under R. v. Daoust, two or more is the shared meaning. Window-aggregation machinery is future machinery (prose debt); beneficiary is an external named gap.",
        conditions=[
            "the person or entity is required under SOR/2002-184 to report the initiation of an international electronic funds transfer",
            "two or more international electronic funds transfers totalling $10,000 or more are initiated within 24 consecutive hours",
            "the person or entity knows that (a) the electronic funds transfers are initiated at the request of the same person or entity, (b) the requests are made on behalf of the same person or entity, or (c) the amounts are for the same beneficiary",
        ],
        overrides=[
            E(
                "deeming",
                "single transaction of $10,000 or more",
                "those transactions are deemed to be a single transaction of $10,000 or more",
                "Deems aggregated initiated international EFTs within 24 consecutive hours to meet the single-transaction reporting threshold.",
            ),
        ],
        quote="initiates two or more international electronic funds transfers that total $10,000 or more within 24 consecutive hours, those transactions are deemed to be a single transaction of $10,000 or more if that person or entity knows that",
        amounts=WINDOW_AMOUNTS,
        def_links=PERSON_ENTITY + [D_INIT, D_IEFT, D_EFT],
        local_def=True,
    ),
    R(
        "PCMLTFR-127-2", "127(2)", "127", "applicationGate", "the Act",
        "Paragraphs 127(1)(a) and (b) do not apply if the requests to initiate the electronic funds transfers are made by or on behalf of (a) a public body, (b) a corporation or trust having minimum net assets of $75 million on its last audited balance sheet, whose shares or units trade on a Canadian stock exchange or a stock exchange designated under subsection 262(1) of the Income Tax Act, and that operates in a FATF member country, or (c) an administrator of a federally or provincially regulated pension fund. Paragraph 127(1)(c) (same beneficiary) is not displaced. Income Tax Act subsection 262(1) and FATF membership are external named gaps.",
        conditions=[
            "the requests to initiate the electronic funds transfers are made by or on behalf of one of: (a) a public body; (b) a corporation or trust with minimum net assets of $75 million on its last audited balance sheet whose shares or units are traded on a Canadian stock exchange or a stock exchange designated under subsection 262(1) of the Income Tax Act and that operates in a country that is a member of the Financial Action Task Force; or (c) an administrator of a pension fund regulated under federal or provincial legislation",
        ],
        overrides=[
            E(
                "exception",
                "127(1)",
                "Paragraphs (1)(a) and (b) do not apply if",
                "Displaces paragraphs 127(1)(a) and (b) of the initiated-IEFT 24-hour rule (leaving paragraph 127(1)(c) intact).",
            ),
        ],
        quote="Paragraphs (1)(a) and (b) do not apply if the requests to initiate the electronic funds transfers are made by or on behalf of",
        amounts=NET_ASSETS_75M,
        def_links=[D_INIT, D_EFT, D_PUBLIC],
    ),

    # --- s. 128: 24-Hour Rule — Finally Received EFTs + Exemption Gate ---
    R(
        "PCMLTFR-128-1", "128(1)", "128", "definition", "the Act",
        "If a person or entity required under SOR/2002-184 to report the final receipt of an electronic funds transfer finally receives two or more electronic funds transfers totalling $10,000 or more within 24 consecutive hours, those transactions are deemed to be a single transaction of $10,000 or more if that person or entity knows that (a) the transfers are initiated at the request of the same person or entity or (b) the amounts are for the same beneficiary. English states 'two or more' while French uses the plural 'les télévirements'; under R. v. Daoust, two or more is the shared meaning. Window-aggregation machinery is future machinery (prose debt); beneficiary is an external named gap.",
        conditions=[
            "the person or entity is required under SOR/2002-184 to report the final receipt of an electronic funds transfer",
            "two or more electronic funds transfers totalling $10,000 or more are finally received within 24 consecutive hours",
            "the person or entity knows that (a) the electronic funds transfers are initiated at the request of the same person or entity, or (b) the amounts are for the same beneficiary",
        ],
        overrides=[
            E(
                "deeming",
                "single transaction of $10,000 or more",
                "those transactions are deemed to be a single transaction of $10,000 or more",
                "Deems aggregated finally received EFTs within 24 consecutive hours to meet the single-transaction reporting threshold.",
            ),
        ],
        quote="finally receives two or more electronic funds transfers that total $10,000 or more within 24 consecutive hours, those transactions are deemed to be a single transaction of $10,000 or more if that person or entity knows that",
        amounts=WINDOW_AMOUNTS,
        def_links=PERSON_ENTITY + [D_FINAL, D_EFT, D_INIT],
        local_def=True,
    ),
    R(
        "PCMLTFR-128-2", "128(2)", "128", "applicationGate", "the Act",
        "Paragraph 128(1)(b) (same beneficiary) does not apply if the beneficiary is (a) a public body, (b) a corporation or trust having minimum net assets of $75 million on its last audited balance sheet, whose shares or units trade on a Canadian stock exchange or a stock exchange designated under subsection 262(1) of the Income Tax Act, and that operates in a FATF member country, or (c) an administrator of a federally or provincially regulated pension fund. Paragraph 128(1)(a) (same initiator) is not displaced. Beneficiary, Income Tax Act subsection 262(1), and FATF membership are external named gaps.",
        conditions=[
            "the beneficiary is one of: (a) a public body; (b) a corporation or trust with minimum net assets of $75 million on its last audited balance sheet whose shares or units are traded on a Canadian stock exchange or a stock exchange designated under subsection 262(1) of the Income Tax Act and that operates in a country that is a member of the Financial Action Task Force; or (c) an administrator of a pension fund regulated under federal or provincial legislation",
        ],
        overrides=[
            E(
                "exception",
                "128(1)",
                "Paragraph (1)(b) does not apply if",
                "Displaces paragraph 128(1)(b) of the finally-received-EFT 24-hour rule (leaving paragraph 128(1)(a) intact).",
            ),
        ],
        quote="Paragraph (1)(b) does not apply if the beneficiary is",
        amounts=NET_ASSETS_75M,
        def_links=[D_PUBLIC],
    ),

    # --- s. 129: 24-Hour Rule — Virtual Currency Receipts + Exemption Gate ---
    R(
        "PCMLTFR-129-1", "129(1)", "129", "definition", "the Act",
        "If a person or entity required under SOR/2002-184 to report the receipt of virtual currency or keep a large virtual currency transaction record receives virtual currency amounts totalling $10,000 or more in two or more transactions made within 24 consecutive hours, those transactions are deemed to be a single transaction of $10,000 or more if that person or entity knows they are conducted by the same person or entity, conducted on behalf of the same person or entity, or for the same beneficiary. English states 'in two or more transactions' while French uses the plural 'les réceptions de sommes en monnaie virtuelle'; under R. v. Daoust, two or more is the shared meaning. Window-aggregation machinery is future machinery (prose debt); beneficiary is an external named gap.",
        conditions=[
            "the recipient person or entity is required under SOR/2002-184 to report the receipt from a person or entity of an amount in virtual currency or to keep a large virtual currency transaction record",
            "amounts in virtual currency received total $10,000 or more",
            "the amounts are received in two or more transactions made within 24 consecutive hours",
            "the recipient knows that (a) the transactions are conducted by the same person or entity, (b) the transactions are conducted on behalf of the same person or entity, or (c) the amounts are for the same beneficiary",
        ],
        overrides=[
            E(
                "deeming",
                "single transaction of $10,000 or more",
                "those transactions are deemed to be a single transaction of $10,000 or more",
                "Deems aggregated virtual currency receipts within 24 consecutive hours to meet the single-transaction reporting and recordkeeping threshold.",
            ),
        ],
        quote="receives amounts in virtual currency that total $10,000 or more in two or more transactions that are made within 24 consecutive hours, those transactions are deemed to be a single transaction of $10,000 or more if that person or entity knows that",
        amounts=WINDOW_AMOUNTS,
        def_links=PERSON_ENTITY + [D_VC, D_LVC],
        local_def=True,
    ),
    R(
        "PCMLTFR-129-2", "129(2)", "129", "applicationGate", "the Act",
        "Paragraph 129(1)(c) (same beneficiary) does not apply if the beneficiary is (a) a public body, (b) a corporation or trust having minimum net assets of $75 million on its last audited balance sheet, whose shares or units trade on a Canadian stock exchange or a stock exchange designated under subsection 262(1) of the Income Tax Act, and that operates in a FATF member country, or (c) an administrator of a federally or provincially regulated pension fund. Paragraphs 129(1)(a) and (b) are not displaced. Beneficiary, Income Tax Act subsection 262(1), and FATF membership are external named gaps.",
        conditions=[
            "the beneficiary is one of: (a) a public body; (b) a corporation or trust with minimum net assets of $75 million on its last audited balance sheet whose shares or units are traded on a Canadian stock exchange or a stock exchange designated under subsection 262(1) of the Income Tax Act and that operates in a country that is a member of the Financial Action Task Force; or (c) an administrator of a pension fund regulated under federal or provincial legislation",
        ],
        overrides=[
            E(
                "exception",
                "129(1)",
                "Paragraph (1)(c) does not apply if",
                "Displaces paragraph 129(1)(c) of the virtual currency 24-hour rule (leaving paragraphs 129(1)(a) and (b) intact).",
            ),
        ],
        quote="Paragraph (1)(c) does not apply if the beneficiary is",
        amounts=NET_ASSETS_75M,
        def_links=[D_PUBLIC],
    ),

    # --- s. 131: Report Format & All Known Information ---
    R(
        "PCMLTFR-131-1", "131(1)", "131", "duty",
        "a sender required to make a report to the Centre under SOR/2002-184",
        "A report required to be made to the Centre under SOR/2002-184 must be sent electronically in accordance with guidelines prepared by the Centre if the sender has the technical capabilities to do so. Centre guidelines are external administrative instruments (named gap).",
        conditions=[
            "a report is required to be made to the Centre under SOR/2002-184",
            "the sender has the technical capabilities to send the report electronically",
        ],
        quote="A report that is required to be made to the Centre under these Regulations shall be sent electronically in accordance with guidelines that are prepared by the Centre, if the sender has the technical capabilities to do so.",
        def_links=[D_CENTRE],
    ),
    R(
        "PCMLTFR-131-2", "131(2)", "131", "duty",
        "a sender required to make a report to the Centre under SOR/2002-184",
        "A report required to be made to the Centre under SOR/2002-184 must be sent in paper format in accordance with guidelines prepared by the Centre if the sender does not have the technical capabilities to send it electronically. Centre guidelines are external administrative instruments (named gap).",
        conditions=[
            "a report is required to be made to the Centre under SOR/2002-184",
            "the sender does not have the technical capabilities to send the report electronically",
        ],
        quote="The report shall be sent in paper format in accordance with guidelines that are prepared by the Centre, if the sender does not have the technical capabilities to send the report electronically.",
        def_links=[D_CENTRE],
    ),
    R(
        "PCMLTFR-131-3", "131(3)", "131", "duty",
        "a person or entity making a report under Schedules 1 to 7",
        "For greater certainty, although items in Schedules 1 to 7 are described in the singular, a person or entity must report all known information falling within an item (French: 'si plusieurs renseignements relevant d'un même article sont connus, la personne ou entité doit tous les fournir'). Schedules 1 to 7 are external named gaps.",
        conditions=[
            "the person or entity knows information (including multiple pieces of information) falling within an item in Schedules 1 to 7",
        ],
        overrides=[
            E(
                "forGreaterCertainty",
                "Schedules 1 to 7",
                "For greater certainty, although items in Schedules 1 to 7 are described in the singular",
                "Clarifies that singular phrasing in Schedules 1 to 7 does not limit reporting to a single datum per item.",
            ),
        ],
        quote="For greater certainty, although items in Schedules 1 to 7 are described in the singular, a person or entity shall report all known information that falls within an item.",
        def_links=PERSON_ENTITY,
    ),

    # --- s. 132: Report Filing Deadlines ---
    R(
        "PCMLTFR-132-1", "132(1)", "132", "duty",
        "a person or entity required to make an electronic funds transfer report",
        "A report required under SOR/2002-184 in respect of an electronic funds transfer must be sent to the Centre within five working days after the day on which the person or entity initiates or finally receives the electronic funds transfer, as the case may be. Working day is an external named gap.",
        conditions=[
            "a report is required under SOR/2002-184 in respect of an electronic funds transfer",
            "the five-working-day period runs after the day on which the person or entity initiates or finally receives the electronic funds transfer, as the case may be",
        ],
        quote="A report that is required to be made under these Regulations in respect of an electronic funds transfer shall be sent to the Centre within five working days after the day on which the person or entity initiates or finally receives the electronic funds transfer, as the case may be.",
        amounts=[("electronic funds transfer report deadline in working days", 5, 1)],
        def_links=[D_EFT, D_CENTRE] + PERSON_ENTITY + [D_INIT, D_FINAL],
    ),
    R(
        "PCMLTFR-132-2", "132(2)", "132", "duty",
        "a person or entity required to make a virtual currency receipt report",
        "A report required under SOR/2002-184 in respect of a receipt of an amount in virtual currency must be sent to the Centre within five working days after the day on which the person or entity receives the amount. Working day is an external named gap.",
        conditions=[
            "a report is required under SOR/2002-184 in respect of a receipt of an amount in virtual currency",
            "the five-working-day period runs after the day on which the person or entity receives the amount",
        ],
        quote="A report that is required to be made under these Regulations in respect of a receipt of an amount in virtual currency shall be sent to the Centre within five working days after the day on which the person or entity receives the amount.",
        amounts=[("virtual currency receipt report deadline in working days", 5, 1)],
        def_links=[D_VC, D_CENTRE] + PERSON_ENTITY,
    ),
    R(
        "PCMLTFR-132-3", "132(3)", "132", "duty",
        "a person or entity required to make a cash receipt or section 71 disbursement report",
        "A report required under SOR/2002-184 in respect of a receipt of an amount in cash or a disbursement referred to in section 71 must be sent to the Centre within 15 days after the day on which the person or entity receives the amount or makes the disbursement, as the case may be. Section 71 (casino disbursement) is an external named gap.",
        conditions=[
            "a report is required under SOR/2002-184 in respect of a receipt of an amount in cash or a disbursement referred to in section 71",
            "the 15-day period runs after the day on which the person or entity receives the amount or makes the disbursement, as the case may be",
        ],
        quote="A report that is required to be made under these Regulations in respect of a receipt of an amount in cash or in respect of a disbursement referred to in section 71 shall be sent to the Centre within 15 days after the day on which the person or entity receives the amount or makes the disbursement, as the case may be.",
        amounts=[("cash receipt or section 71 disbursement report deadline in days", 15, 1)],
        def_links=[D_CASH, D_CENTRE] + PERSON_ENTITY,
    ),
]

EXPECTED_SECTIONS = {"124", "124.1", "125", "126", "127", "128", "129", "131", "132"}
EXPECTED_PROVISIONS = {
    "124(1)", "124(2)", "124(3)", "124(4)",
    "124.1(1)(a)", "124.1(1)(b)", "124.1(2)",
    "125",
    "126",
    "127(1)", "127(2)",
    "128(1)", "128(2)",
    "129(1)", "129(2)",
    "131(1)", "131(2)", "131(3)",
    "132(1)", "132(2)", "132(3)",
}

COMBOS = [
    ("PCMLTFR-127-2", "127(1)", "exception"),
    ("PCMLTFR-128-2", "128(1)", "exception"),
    ("PCMLTFR-129-2", "129(1)", "exception"),
]


def section_texts_body(xml_path):
    """Parse strictly inside <Body>, stripping <MarginalNote> and <HistoricalNote>."""
    root = ET.parse(xml_path).getroot()
    body = root.find("Body")
    out = {}
    for sec in body.findall("Section"):
        lbl = sec.find("Label")
        if lbl is None or not lbl.text:
            continue
        key = lbl.text.strip()
        if key in out:
            continue
        parts = []
        def walk(el):
            if el.tag in ("MarginalNote", "HistoricalNote"):
                return
            if el.text:
                parts.append(el.text)
            for child in el:
                walk(child)
                if child.tail:
                    parts.append(child.tail)
        walk(sec)
        txt = re.sub(r"\s+", " ", " ".join(parts)).strip()
        # Normalize space before punctuation caused by tag boundaries
        txt = re.sub(r"\s+([,.;:)])", r"\1", txt)
        txt = re.sub(r"([(])\s+", r"\1", txt)
        out[key] = txt
    return out


def lean_str(value):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def lean_name(rid):
    return "rule_" + rid.replace(".", "_d").replace("-", "_")


def render(rules, labels, local_defs, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- PCMLTFR SOR/2002-184 sections 124, 124.1, 125, 126, 127, 128, 129, 131, and 132 (block B).",
        "-- Reuses the 19 definition IDs from CaLaw.Rules.PcmltfrMsbVaspReportingA.",
        "import CaLaw.Rules",
        "import CaLaw.Rules.PcmltfrMsbVaspReportingA",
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
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in local_defs)}] ++",
        "  CaLaw.Rules.PcmltfrMsbVaspReportingA.definitionIds",
        "",
    ]
    names = []
    for rule in rules:
        name = lean_name(rule["id"])
        names.append(name)
        lines.extend([
            f"def {name} : Rule :=",
            f"  {{ id := {lean_str(rule['id'])},",
            f"    provision := {lean_str(rule['provision'])},",
            f"    sectionLabel := {lean_str(rule['section'])},",
            f"    kind := .{rule['kind']},",
            f"    actor := {lean_str(rule['actor'])},",
            f"    statement := {lean_str(rule['statement'])},",
            f"    conditions := [{', '.join(lean_str(x) for x in rule['conditions'])}],",
        ])
        if rule["overrides"]:
            lines.append("    overrides := [")
            for edge in rule["overrides"]:
                lines.append(
                    f"      {{ kind := .{edge['kind']}, target := {lean_str(edge['target'])}, "
                    f"targetEncoded := {'true' if edge['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(edge['words'])}, note := {lean_str(edge['note'])} }},"
                )
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(rule['quote'])},")
        lines.append("    formula := none,")
        amounts = ", ".join(
            f"({lean_str(aname)}, ⟨{num}, {den}⟩)"
            for aname, num, den in rule["amounts"]
        )
        lines.append(f"    amounts := [{amounts}],")
        lines.append(
            f"    defLinks := [{', '.join(lean_str(x) for x in rule['defLinks'])}] }}"
        )
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.extend([
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ])
    for index, (rid, target, kind) in enumerate(COMBOS, 1):
        lines.append(
            f"theorem combo_{index} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(target)} .{kind} = true := by decide"
        )
    lines.extend([
        "",
        "-- Golden cases (verifications/pcmltfr-msb-vasp-reporting-b/golden.md)",
        "theorem golden_vc_travel_duties : (rule_PCMLTFR_124_d1_1A.kind == .duty) && (rule_PCMLTFR_124_d1_1B.kind == .duty) && (rule_PCMLTFR_124_d1_2.kind == .duty) = true := by decide",
        "theorem golden_currency_conversion_duty : rule_PCMLTFR_125.kind = .duty := by decide",
        "theorem golden_24h_cash_thresholds : rule_PCMLTFR_126.kind == .definition && rule_PCMLTFR_126.amounts.contains (\"24-hour aggregation threshold in dollars\", ⟨10000, 1⟩) && rule_PCMLTFR_126.amounts.contains (\"aggregation window in consecutive hours\", ⟨24, 1⟩) = true := by decide",
        "theorem golden_vc_75m_gate : rule_PCMLTFR_129_2.kind == .applicationGate && rule_PCMLTFR_129_2.amounts.contains (\"minimum net assets on last audited balance sheet in dollars\", ⟨75000000, 1⟩) = true := by decide",
        "theorem golden_report_deadlines : rule_PCMLTFR_132_1.amounts.contains (\"electronic funds transfer report deadline in working days\", ⟨5, 1⟩) && rule_PCMLTFR_132_2.amounts.contains (\"virtual currency receipt report deadline in working days\", ⟨5, 1⟩) && rule_PCMLTFR_132_3.amounts.contains (\"cash receipt or section 71 disbursement report deadline in days\", ⟨15, 1⟩) = true := by decide",
        "",
        f"end {NAMESPACE}",
        "",
    ])
    with open(path, "w", encoding="utf-8") as output:
        output.write("\n".join(lines))


def main():
    with open(CACHE, encoding="utf-8") as source:
        cache = json.load(source)
    reg_inst = {inst["chapter"]: inst for inst in cache["en-regs"]}[REG_CHAPTER]
    reg_labels = [s["label"] for s in reg_inst["sections"] if s["ctx"] == "body"]
    texts = section_texts_body(REG_XML)

    failures = []
    ids = [rule["id"] for rule in DATA]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    names = [lean_name(rid) for rid in ids]
    if len(names) != len(set(names)):
        failures.append("duplicate Lean definition names")

    got_secs = {rule["section"] for rule in DATA}
    if got_secs != EXPECTED_SECTIONS:
        failures.append(f"section coverage mismatch: {sorted(got_secs)} vs {sorted(EXPECTED_SECTIONS)}")
    got_provs = {rule["provision"] for rule in DATA}
    if got_provs != EXPECTED_PROVISIONS:
        failures.append(f"provision coverage mismatch: missing {sorted(EXPECTED_PROVISIONS - got_provs)} extra {sorted(got_provs - EXPECTED_PROVISIONS)}")

    local_defs = [rule["id"] for rule in DATA if rule["_localDef"]]
    valid_def_ids = set(local_defs) | BLOCK_A_DEFS
    provisions = {rule["provision"] for rule in DATA}
    output_rules = []

    for original in DATA:
        rule = dict(original)
        rule.pop("_localDef")
        if rule["kind"] not in KINDS:
            failures.append(f"{rule['id']}: bad kind {rule['kind']}")
        if rule["section"] not in reg_labels:
            failures.append(f"{rule['id']}: section {rule['section']} not in structural labels")
        if not (rule["provision"] == rule["section"] or rule["provision"].startswith(rule["section"] + "(")):
            failures.append(f"{rule['id']}: provision does not match its section")
        text = texts.get(rule["section"])
        if text is None:
            failures.append(f"{rule['id']}: no XML section text")
            continue
        if not rule["quote"] or rule["quote"] not in text:
            failures.append(f"{rule['id']}: quote is not a verbatim operative substring")
        if rule["formula"] is not None:
            failures.append(f"{rule['id']}: unexpected formula")
        for edge in rule["overrides"]:
            if edge["kind"] not in OKINDS:
                failures.append(f"{rule['id']}: bad override kind {edge['kind']}")
            if not edge["words"] or edge["words"] not in text:
                failures.append(f"{rule['id']}: override words are not verbatim operative text")
            edge["targetEncoded"] = edge["kind"] != "deeming" and edge["target"] in provisions
        for link in rule["defLinks"]:
            if link not in valid_def_ids:
                failures.append(f"{rule['id']}: dangling defLink {link}")
        for amount in rule["amounts"]:
            if len(amount) != 3 or not isinstance(amount[1], int) or not isinstance(amount[2], int) or amount[2] <= 0:
                failures.append(f"{rule['id']}: bad amount {amount!r}")
        output_rules.append(rule)

    for rid, target, kind in COMBOS:
        if not any(
            rule["id"] == rid and any(e["target"] == target and e["kind"] == kind for e in rule["overrides"])
            for rule in output_rules
        ):
            failures.append(f"combo {rid} to {target} ({kind}) is missing")

    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(output_rules, reg_labels, local_defs, SLICE)
    with open(EXPORT, "w", encoding="utf-8") as output:
        json.dump(output_rules, output, indent=1, ensure_ascii=False)
        output.write("\n")

    edges = [edge for rule in output_rules for edge in rule["overrides"]]
    resolved = sum(1 for edge in edges if edge["targetEncoded"])
    by_kind = {}
    for rule in output_rules:
        by_kind[rule["kind"]] = by_kind.get(rule["kind"], 0) + 1
    print(
        f"{REG_CHAPTER} {BLOCK}: {len(output_rules)} rules ({by_kind}), "
        f"{len(local_defs)} local definitions (+19 reused from block A), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, {len(edges) - resolved} marked unencoded), "
        f"{len(COMBOS)} combination theorems"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for failure in failures:
            print(" -", failure)
        sys.exit(1)
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
