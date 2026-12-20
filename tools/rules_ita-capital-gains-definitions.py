#!/usr/bin/env python3
# Drafter: Muse Spark (anthropic/claude-fable-5)
# Reader: Muse Spark (anthropic/claude-fable-5, separate blind bilingual second reading)
"""Rules layer: Income Tax Act (I-3.3), block ita-capital-gains-definitions:
Capital gains: remaining definitions, s. 54.2 and s. 55 (Division B,
Subdivision c in part).

This block encodes its whole registry scope:
- the s. 54 definitions not in ita-capital-gains-core: exemption
  threshold, flow-through share class of property, fresh-start date and
  specified property (the s. 54 definitions "disposition" and "eligible
  capital property" are repealed tombstones and yield no rules);
- s. 54.2 (shares received for all or substantially all of the assets
  of an active business deemed to be capital property);
- s. 55 (dividend stripping and safe income): the s. 55(1) definitions,
  the s. 55(2) deeming rule and its application and measurement rules
  (ss. 55(2.1) to (2.5)), the exceptions (s. 55(3)(a) and (b)) and
  their interpretation rules (ss. 55(3.01), (3.02)), the cases where
  the butterfly exception does not apply (ss. 55(3.1) to (3.5)), the
  anti-avoidance rule (s. 55(4)), the safe income computation rules
  (s. 55(5)(a) to (f)) and the deemed-listing rule (s. 55(6));
- plus 28 re-encoded closure definitions: terms defined outside
  ss. 54 to 55 that the block's rules use and that no earlier slice
  encodes (s. 248(1), s. 89(1), s. 66(15), s. 249(1), s. 251,
  s. 110.6(1) terms). Terms already encoded in earlier slices
  (capital property, adjusted cost base, proceeds of disposition,
  superficial loss, s. 257 in ita-capital-gains-core; flow-through
  entity and exempt capital gains balance in
  ita-capital-gains-dispositions; foreign affiliate in
  ita-foreign-affiliates; private corporation in ita-corp-basics)
  are relied on, not repeated.

Claim issue #1083 (sizing on earlier claim #146: about 90 rules,
about 70 closure terms). Statement hash stmt-4e9afa92.
Depends on ita-capital-gains-core (landed).

Run: python3 tools/rules_ita-capital-gains-definitions.py
Then: lake build CaLaw
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "I-3.3"
BLOCK = "ita-capital-gains-definitions"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CapitalGainsDefinitions.lean")
NAMESPACE = "CaLaw.Rules.CapitalGainsDefinitions"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = ['affiliateShareFmv', 'distA', 'distRatio', 'etA', 'etB', 'peA', 'peD', 'peRatio', 'pucIncrease', 'safeIncomeAmount', 'stockDivShareFmv', 'taxFreeSurplusBalance', 'taxablePart']

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def lit(x):
    return {"lit": str(x)}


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
    return {"kind": kind, "target": target, "words": words, "note": note}


def rule(rid, provision, section, kind, actor, statement, *,
         conditions=(), overrides=(), quote="",
         formula=None, amounts=(), def_links=()):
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
        "formula": formula,
        "amounts": list(amounts),
        "defLinks": list(def_links),
    }


ACT = "the Act"
TAXPAYER = "a taxpayer"
CORPORATION = "a corporation"

DATA = [

    rule(
        "ITA-54-ET", "54", "54", "definition", ACT,
        "In Subdivision c, exemption threshold, of a taxpayer at a particular time in respect of a flow-through share class of property, means the amount determined by the formula A - B, where A is the total of (a) the costs (computed without reference to subsection 66.3(3)) of flow-through shares included in the class before the particular time and issued to the taxpayer on or after the taxpayer's fresh-start date in respect of the class (other than shares the taxpayer was obligated before March 22, 2011 to acquire under a flow-through share agreement), and (b) the adjusted cost bases of partnership interests included in the class, computed on the stated assumptions, where the taxpayer acquired the interest on or after the fresh-start date or contributed capital on or after August 16, 2011, is later deemed by subsection 66(18) to have made or incurred an outlay or expense in respect of a flow-through share held by the partnership, and more than 50% of the fair market value of the partnership's assets is at some time attributable to property included in a flow-through share class of property; and B is the total of amounts each equal to the lesser of (a) the total of capital gains (other than gains referred to in paragraph 38.1(a)) from dispositions of property included in the class at an earlier time that is before the particular time and after the first acquisition described in the description of A, and (b) the taxpayer's exemption threshold in respect of the class immediately before that earlier time. Formula: etA - etB, the text's bare subtraction, carried as an excess node because s. 257 (encoded in ita-capital-gains-core as ITA-257) floors the result of an algebraic formula at nil. 'Flow-through share' (s. 66(15)), 'adjusted cost base', 'capital property' and 'disposition' are encoded in the closure and in ita-capital-gains-core.",
        conditions=[
            "amounts in the description of A are computed at a particular time in respect of a flow-through share class of property",
            "for para. (b) of the description of A, the partnership asset test is met at some time in the stated window",
        ],
        quote="exemption threshold , of a taxpayer at a particular time in respect of a flow-through share class of property, means the amount determined by the formula A – B",
        formula={'excess': [{'var': 'etA'}, {'var': 'etB'}]},
        amounts=[("partnership asset FMV threshold percent", 50, 1)],
        def_links=["ITA-54-FTSCP", "ITA-54-FSD", "ITA-66-FTS", "ITA-248-AMT"],
    ),
    rule(
        "ITA-54-FTSCP", "54", "54", "definition", ACT,
        "In Subdivision c, flow-through share class of property means a group of properties (a) in respect of a class of shares of the capital stock of a corporation, each of which is (i) a share of the class, if any share of the class or any right described in subparagraph (ii) is, at any time, a flow-through share to any person, (ii) a right to acquire a share of the class, if any share of that class or any such right is, at any time, a flow-through share to any person, or (iii) an identical property of a property described in subparagraph (i) or (ii); or (b) each of which is an interest in a partnership, if at any time more than 50% of the fair market value of the partnership's assets is attributable to property included in a flow-through share class of property.",
        conditions=[
            "a share of the class, or a right to acquire a share of the class, is at any time a flow-through share to any person, or the properties are partnership interests meeting the 50% asset test",
        ],
        quote="flow-through share class of property means a group of properties, (a) in respect of a class of shares of the capital stock of a corporation, each of which is (i) a share of the class, if any share of the class or any right described in subparagraph (ii) is, at any time, a flow-through share to any person, (ii) a right to acquire a share of the class",
        amounts=[("partnership asset FMV threshold percent", 50, 1)],
        def_links=["ITA-66-FTS"],
    ),
    rule(
        "ITA-54-FSD", "54", "54", "definition", ACT,
        "In Subdivision c, fresh-start date, of a taxpayer at a particular time in respect of a flow-through share class of property, means (a) for a partnership interest included in the class, the later of August 16, 2011 and the last day, if any, before the particular time on which the taxpayer held an interest in the partnership; and (b) for any other property included in the class, the later of March 22, 2011 and the last day, if any, before the particular time on which the taxpayer disposed of all property included in the class.",
        conditions=[
            "the date is determined at a particular time in respect of a flow-through share class of property",
        ],
        quote="fresh-start date , of a taxpayer at a particular time in respect of a flow-through share class of property, means (a) in the case of a partnership interest that is included in the flow-through share class of property, the day that is the later of (i) August 16, 2011",
        def_links=["ITA-54-FTSCP", "ITA-66-FTS"],
    ),
    rule(
        "ITA-54-SP", "54", "54", "definition", ACT,
        "In Subdivision c, specified property of a taxpayer is capital property of the taxpayer that is (a) a share, (b) a capital interest in a trust, (c) an interest in a partnership, or (d) an option to acquire specified property of the taxpayer. 'Capital property' is encoded in ita-capital-gains-core (ITA-54-CP).",
        conditions=[
            "the property is capital property of the taxpayer and is a share, a capital interest in a trust, an interest in a partnership, or an option to acquire specified property",
        ],
        quote="specified property of a taxpayer is capital property of the taxpayer that is (a) a share, (b) a capital interest in a trust, (c) an interest in a partnership, or (d) an option to acquire specified property of the taxpayer",
    ),
    rule(
        "ITA-54.2", "54.2", "54.2", "definition", ACT,
        "Where a person has disposed of property that consisted of all or substantially all of the assets used in an active business carried on by the person to a corporation for consideration that included shares of the corporation, the shares are deemed to be capital property of the person. 'Capital property' is encoded in ita-capital-gains-core (ITA-54-CP); 'disposition' and 'property' are encoded there from s. 248(1).",
        conditions=[
            "the person disposed of property consisting of all or substantially all of the assets used in an active business carried on by the person",
            "the disposition was to a corporation for consideration that included shares of the corporation",
        ],
        overrides=[
            edge("deeming", "shares received on a disposition of all or substantially all active business assets", "the shares shall be deemed to be capital property of the person", "s. 54.2 deems the shares received to be capital property of the person."),
        ],
        quote="Where any person has disposed of property that consisted of all or substantially all of the assets used in an active business carried on by that person to a corporation for consideration that included shares of the corporation, the shares shall be deemed to be capital property of the person",
    ),
    rule(
        "ITA-55-1-DIST", "55(1)", "55", "definition", ACT,
        "In s. 55, distribution means a direct or indirect transfer of property of a corporation (the distributing corporation) to one or more corporations (each a transferee corporation) where, in respect of each type of property owned by the distributing corporation immediately before the transfer, each transferee corporation receives property of that type the fair market value of which is equal to or approximates the amount determined by the formula A x B/C, where A is the fair market value, immediately before the transfer, of all property of that type then owned by the distributing corporation, B is the fair market value, immediately before the transfer, of all the shares of the capital stock of the distributing corporation then owned by the transferee corporation, and C is the fair market value, immediately before the transfer, of all the issued shares of the capital stock of the distributing corporation. Formula: distA x distRatio, where distRatio is the proportion B/C supplied as one exact amount, since the Expr type has no division by a variable (the convention of ita-capital-gains-core for the s. 40(2)(b) ratio). Subsection 55(3.02) reads this definition differently for a transfer by a specified corporation to an acquiror (ITA-55-3.02).",
        conditions=[
            "there is a direct or indirect transfer of property of the distributing corporation to one or more transferee corporations",
            "each transferee corporation receives, for each type of property, property of that type with fair market value equal to or approximating A x B/C",
        ],
        quote="distribution means a direct or indirect transfer of property of a corporation (referred to in this section as the “distributing corporation”) to one or more corporations (each of which is referred to in this section as a “transferee corporation”) where, in respect of each type of property owned by the distributing corporation immediately before the transfer, each transferee corporation receives property of that type the fair market value of which is equal to or approximates the amount determined by the formula A × B/C",
        formula={'mul': [{'var': 'distA'}, {'var': 'distRatio'}]},
        def_links=["ITA-55-1-SPECCORP", "ITA-248-AMT"],
    ),
    rule(
        "ITA-55-1-PA", "55(1)", "55", "definition", ACT,
        "In s. 55, permitted acquisition, in relation to a distribution by a distributing corporation, means an acquisition of property by a person or partnership on, or as part of, (a) a distribution, or (b) a permitted exchange or a permitted redemption in relation to a distribution by another distributing corporation.",
        conditions=[
            "the acquisition of property is on, or as part of, a distribution, a permitted exchange or a permitted redemption",
        ],
        quote="permitted acquisition , in relation to a distribution by a distributing corporation, means an acquisition of property by a person or partnership on, or as part of, (a) a distribution, or (b) a permitted exchange or permitted redemption in relation to a distribution by another distributing corporation",
        def_links=["ITA-55-1-DIST", "ITA-55-1-PE", "ITA-55-1-PR"],
    ),
    rule(
        "ITA-55-1-PE", "55(1)", "55", "definition", ACT,
        "In s. 55, permitted exchange, in relation to a distribution by a distributing corporation, means (a) an exchange of shares for shares of the capital stock of the distributing corporation to which subsection 51(1) or 86(1) applies or would, if the shares were capital property to the holder, apply, other than an exchange that resulted in an acquisition of control of the distributing corporation by any person or group of persons; and (b) an exchange of shares of the capital stock of the distributing corporation by one or more shareholders (each a participant) for shares of the capital stock of another corporation (the acquiror) in contemplation of the distribution where (i) no share of the capital stock of the acquiror outstanding immediately after the exchange (other than directors' qualifying shares) is owned at that time by any person or partnership other than a participant, and either (ii) the acquiror owns, immediately before the distribution, all the shares of the capital stock of the distributing corporation that were owned immediately before the exchange by a participant, or (iii) the fair market value, immediately before the distribution, of each participant's shares of the capital stock of the acquiror is equal to or approximates the amount determined by the formula (A x B/C) + D, with A, B, C and D as described in subparagraph (iii). Formula: (peA x peRatio) + peD for the subparagraph (iii) amount, peRatio being the proportion B/C supplied as one exact amount.",
        conditions=[
            "the exchange is an exchange described in para. (a) (a s. 51(1) or 86(1) exchange not resulting in an acquisition of control) or a participant exchange described in para. (b) in contemplation of the distribution",
        ],
        quote="permitted exchange , in relation to a distribution by a distributing corporation, means (a) an exchange of shares for shares of the capital stock of the distributing corporation",
        formula={'add': [{'mul': [{'var': 'peA'}, {'var': 'peRatio'}]}, {'var': 'peD'}]},
        def_links=["ITA-55-1-DIST", "ITA-55-1-SPECCLASS", "ITA-248-AMT", "ITA-248-SH"],
    ),
    rule(
        "ITA-55-1-PR", "55(1)", "55", "definition", ACT,
        "In s. 55, permitted redemption, in relation to a distribution by a distributing corporation, means (a) a redemption or purchase for cancellation by the distributing corporation, as part of the reorganization in which the distribution was made, of all the shares of its capital stock that were owned, immediately before the distribution, by a transferee corporation in relation to the distributing corporation; (b) a redemption or purchase for cancellation by a transferee corporation in relation to the distributing corporation, or by a corporation that, immediately after the redemption or purchase, was a subsidiary wholly-owned corporation of the transferee corporation, as part of that reorganization, of all of the shares of the capital stock of the transferee corporation or the subsidiary wholly-owned corporation that were acquired by the distributing corporation in consideration for the transfer of property received by the transferee corporation on the distribution; and (c) a redemption or purchase for cancellation by the distributing corporation, in contemplation of the distribution, of all the shares of its capital stock each of which is (i) a share of a specified class whose cost, at issuance, to its original owner was equal to the fair market value at that time of the consideration for which it was issued, or (ii) a share issued, in contemplation of the distribution, by the distributing corporation in exchange for a share described in subparagraph (i). 'Subsidiary wholly-owned corporation' is encoded in the closure (ITA-248-SWOC).",
        conditions=[
            "the redemption or purchase for cancellation is one described in para. (a), (b) or (c), made as part of the reorganization in which the distribution was made or in contemplation of the distribution",
        ],
        quote="permitted redemption , in relation to a distribution by a distributing corporation, means (a) a redemption or purchase for cancellation by the distributing corporation",
        def_links=["ITA-55-1-DIST", "ITA-55-1-SPECCLASS", "ITA-248-SWOC"],
    ),
    rule(
        "ITA-55-1-QP", "55(1)", "55", "definition", ACT,
        "In s. 55, qualified person, in relation to a distribution, means a person or partnership with whom the distributing corporation deals at arm's length at all times during the course of the series of transactions or events that includes the distribution if (a) at any time before the distribution, either (i) all of the shares of each class of the capital stock of the distributing corporation that includes shares that cause that person or partnership to be a specified shareholder of the distributing corporation (the exchanged shares) are, in the circumstances described in para. (a) of the definition permitted exchange, exchanged for consideration consisting solely of shares of a specified class of the capital stock of the distributing corporation (the new shares), or (ii) the terms or conditions of all of the exchanged shares are amended and the amended shares are shares of a specified class; (b) immediately before the exchange or amendment, the exchanged shares are listed on a designated stock exchange; (c) immediately after the exchange or amendment, the new shares or amended shares are listed on a designated stock exchange; (d) the exchanged shares would be shares of a specified class if they were not convertible into, or exchangeable for, other shares; (e) the new or amended shares and the exchanged shares are non-voting for the election of the board of directors except on a failure or default under their terms or conditions; and (f) no holder of the new or amended shares is entitled to receive on their redemption, cancellation or acquisition by the distributing corporation or a non-arm's length person an amount (other than a premium for early redemption) greater than the total of the fair market value of the consideration for which the exchanged shares were issued and any unpaid dividends on the new or amended shares. 'Arm's length' (s. 251(1)), 'specified shareholder' and 'designated stock exchange' (s. 248(1)) are encoded in the closure. For the purposes of this definition, s. 55(3.4) reads the 10% test in the definition specified shareholder as excluding shares of a specified class (ITA-55-3.4).",
        conditions=[
            "the person or partnership deals at arm's length with the distributing corporation at all times during the series that includes the distribution",
            "the conditions in paras. (a) to (f) of the definition are met",
        ],
        quote="qualified person , in relation to a distribution, means a person or partnership with whom the distributing corporation deals at arm’s length",
        def_links=["ITA-55-1-DIST", "ITA-55-1-SPECCLASS", "ITA-251-1", "ITA-248-SS", "ITA-248-DSE", "ITA-248-AMT", "ITA-248-DIV", "ITA-248-SH"],
    ),
    rule(
        "ITA-55-1-SIDT", "55(1)", "55", "definition", ACT,
        "In s. 55, safe-income determination time, for a transaction or event or a series of transactions or events, means the earlier of (a) the time immediately after the earliest disposition or increase in interest described in any of subparagraphs 55(3)(a)(i) to (v) that resulted from the transaction, event or series, and (b) the time immediately before the earliest time that a dividend is paid as part of the transaction, event or series.",
        conditions=[
            "a safe-income determination time is being determined for a transaction, event or series",
        ],
        quote="safe-income determination time for a transaction or event or a series of transactions or events means the time that is the earlier of (a) the time that is immediately after the earliest disposition or increase in interest",
        def_links=["ITA-248-DIV"],
    ),
    rule(
        "ITA-55-1-SPECCLASS", "55(1)", "55", "definition", ACT,
        "In s. 55, specified class means a class of shares of the capital stock of a distributing corporation where (a) the paid-up capital in respect of the class immediately before the beginning of the series of transactions or events that includes a distribution by the distributing corporation was not less than the fair market value of the consideration for which the shares of that class then outstanding were issued; (b) under neither the terms and conditions of the shares nor any agreement in respect of the shares are the shares convertible into or exchangeable for shares other than shares of a specified class or shares of the capital stock of a transferee corporation in relation to the distributing corporation; (c) no holder of the shares is entitled to receive on the redemption, cancellation or acquisition of the shares by the corporation or by a non-arm's length person an amount (other than a premium for early redemption) greater than the total of the fair market value of the consideration for which the shares were issued and any unpaid dividends on the shares; and (d) the shares are non-voting in respect of the election of the board of directors except on a failure or default under their terms or conditions. 'Paid-up capital' (s. 89(1)) is encoded in the closure (ITA-89-PUC).",
        conditions=[
            "the conditions in paras. (a) to (d) of the definition are met for the class",
        ],
        quote="specified class means a class of shares of the capital stock of a distributing corporation where (a) the paid-up capital in respect of the class",
        def_links=["ITA-55-1-DIST", "ITA-89-PUC", "ITA-248-AMT", "ITA-248-DIV"],
    ),
    rule(
        "ITA-55-1-SPECCORP", "55(1)", "55", "definition", ACT,
        "In s. 55, specified corporation, in relation to a distribution, means a distributing corporation (a) that is a public corporation or a specified wholly-owned corporation of a public corporation; (b) shares of the capital stock of which are exchanged for shares of the capital stock of another corporation (an acquiror) in an exchange to which the definition permitted exchange in this subsection would apply if that definition were read without reference to its para. (a) and subpara. (b)(ii); (c) that does not make a distribution, to a corporation that is not an acquiror, after 1998 and before the day that is three years after the day on which its shares are exchanged in a transaction described in para. (b); and (d) no acquiror in relation to which makes a distribution after 1998 and before that same day; and, for the purposes of paras. (c) and (d), (e) a corporation formed by an amalgamation of two or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations, and (f) where there has been a winding-up of a corporation to which subsection 88(1) applies, the parent is deemed to be the same corporation as, and a continuation of, the subsidiary. 'Public corporation' (s. 89(1)) is encoded in the closure (ITA-89-PUBCORP); 'specified wholly-owned corporation' is defined in this subsection (ITA-55-1-SWOC).",
        conditions=[
            "the conditions in paras. (a) to (d) of the definition are met",
        ],
        overrides=[
            edge("deeming", "amalgamated corporation as continuation of its predecessors for specified corporation purposes", "a corporation that is formed by an amalgamation of two or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations", "para. (e) of the definition, for the purposes of paras. (c) and (d)."),
            edge("deeming", "parent as continuation of subsidiary on an s. 88(1) winding-up for specified corporation purposes", "the parent is deemed to be the same corporation as, and a continuation of, the subsidiary", "para. (f) of the definition, for the purposes of paras. (c) and (d)."),
        ],
        quote="specified corporation in relation to a distribution means a distributing corporation (a) that is a public corporation or a specified wholly-owned corporation of a public corporation",
        amounts=[("no-distribution window in years", 3, 1)],
        def_links=["ITA-55-1-DIST", "ITA-55-1-PE", "ITA-55-1-SWOC", "ITA-89-PUBCORP"],
    ),
    rule(
        "ITA-55-1-SWOC", "55(1)", "55", "definition", ACT,
        "In s. 55, specified wholly-owned corporation of a public corporation means a corporation all of the outstanding shares of the capital stock of which (other than directors' qualifying shares and shares of a specified class) are held by (a) the public corporation, (b) a specified wholly-owned corporation of the public corporation, or (c) any combination of corporations described in para. (a) or (b).",
        conditions=[
            "all of the outstanding shares of the corporation (other than directors' qualifying shares and shares of a specified class) are held by the public corporation, a specified wholly-owned corporation of it, or a combination of them",
        ],
        quote="specified wholly-owned corporation of a public corporation means a corporation all of the outstanding shares of the capital stock of which",
        def_links=["ITA-55-1-SPECCLASS", "ITA-89-PUBCORP"],
    ),
    rule(
        "ITA-55-2", "55(2)", "55", "definition", ACT,
        "If s. 55(2) applies to a taxable dividend received by a dividend recipient (its application is determined by s. 55(2.1), ITA-55-2.1), notwithstanding any other provision of the Act, the amount of the dividend (other than the portion of it, if any, subject to tax under Part IV that is not refunded as a consequence of the payment of a dividend by a corporation where the payment is part of the series referred to in subsection (2.1)) is deemed (a) not to be a dividend received by the dividend recipient; (b) if the dividend is received on a redemption, acquisition or cancellation of a share, by the corporation that issued the share, to which subsection 84(2) or (3) applies, to be proceeds of disposition of the share that is redeemed, acquired or cancelled except to the extent that the dividend is otherwise included in computing those proceeds; and (c) if para. (b) does not apply to the dividend, to be a gain of the dividend recipient, for the year in which the dividend was received, from the disposition of a capital property. 'Taxable dividend' (s. 89(1)) and 'proceeds of disposition' (s. 54, ita-capital-gains-core) are encoded in the closure and the core block. Subsection 55(3) excepts dividends described in ITA-55-3A and ITA-55-3B; s. 55(5)(f) splits a dividend into separate taxable dividends (ITA-55-5F).",
        conditions=[
            "subsection 55(2) applies to the taxable dividend under subsection 55(2.1)",
        ],
        overrides=[
            edge("notwithstanding", "55(2.1)", "notwithstanding any other provision of this Act", "s. 55(2) operates notwithstanding any other provision of the Act; its application rule is s. 55(2.1)."),
            edge("deeming", "dividend amount deemed not to be a dividend received by the dividend recipient", "not to be a dividend received by the dividend recipient", "para. (a) deeming."),
            edge("deeming", "dividend amount deemed to be proceeds of disposition of the redeemed, acquired or cancelled share", "to be proceeds of disposition of the share that is redeemed, acquired or cancelled", "para. (b) deeming, where the dividend is received on an s. 84(2) or (3) redemption, acquisition or cancellation."),
            edge("deeming", "dividend amount deemed to be a gain from the disposition of a capital property", "to be a gain of the dividend recipient, for the year in which the dividend was received, from the disposition of a capital property", "para. (c) deeming, where para. (b) does not apply."),
        ],
        quote="Deemed proceeds or gain (2) If this subsection applies to a taxable dividend received by a dividend recipient, notwithstanding any other provision of this Act",
        def_links=["ITA-55-2.1", "ITA-89-TDIV", "ITA-248-DIV", "ITA-248-AMT"],
    ),
    rule(
        "ITA-55-2.1", "55(2.1)", "55", "definition", ACT,
        "Subsection 55(2) applies to a taxable dividend received by a corporation resident in Canada (the dividend recipient) as part of a transaction or event or a series of transactions or events if (a) the dividend recipient is entitled to a deduction in respect of the dividend under subsection 112(1) or (2) or 138(6); (b) either (i) one of the purposes of the payment or receipt of the dividend (or, for a dividend under subsection 84(3), one of its results) is to effect a significant reduction in the portion of the capital gain that, but for the dividend, would have been realized on a disposition at fair market value of any share of capital stock immediately before the dividend, or (ii) the dividend (other than a dividend received on an s. 84(2) or (3) redemption, acquisition or cancellation of a share by its issuer) is received on a share held as capital property by the dividend recipient and one of the purposes of the payment or receipt of the dividend is to effect a significant reduction in the fair market value of any share, or a significant increase in the cost of property, such that the total of the cost amounts of all properties of the dividend recipient immediately after the dividend is significantly greater than that total immediately before the dividend; and (c) the amount of the dividend exceeds the amount of the income earned or realized by any corporation, after 1971 and before the safe-income determination time for the transaction, event or series, that could reasonably be considered to contribute to the capital gain that could be realized on a disposition at fair market value, immediately before the dividend, of the share on which the dividend is received. Whether a dividend causes a significant reduction in fair market value is determined under s. 55(2.5) (ITA-55-2.5). The safe-income amount in para. (c) is computed under the s. 55(5) rules (ITA-55-5A to ITA-55-5F).",
        conditions=[
            "the dividend recipient is a corporation resident in Canada that received a taxable dividend as part of a transaction, event or series",
            "the dividend recipient is entitled to a deduction for the dividend under subsection 112(1) or (2) or 138(6)",
            "a purpose or result test in para. (b) is met",
            "the amount of the dividend exceeds the safe-income amount described in para. (c)",
        ],
        overrides=[
            edge("subjectTo", "55(2)", "Subsection (2) applies to a taxable dividend received by a corporation resident in Canada", "s. 55(2.1) is the application rule for s. 55(2)."),
        ],
        quote="Application of subsection (2) (2.1) Subsection (2) applies to a taxable dividend received by a corporation resident in Canada",
        def_links=["ITA-55-1-SIDT", "ITA-89-TDIV", "ITA-248-AMT", "ITA-248-DIV"],
    ),
    rule(
        "ITA-55-2.2", "55(2.2)", "55", "definition", ACT,
        "For the purpose of applying subsections 55(2), (2.1), (2.3) and (2.4), the amount of a stock dividend and the dividend recipient's entitlement to a deduction under subsection 112(1) or (2) or 138(6) in respect of that amount are determined as if para. (b) of the definition amount in subsection 248(1) read as follows: in the case of a stock dividend paid by a corporation, the greater of (i) the amount by which the paid-up capital of the corporation that paid the dividend is increased by reason of the payment of the dividend, and (ii) the fair market value of the share or shares issued as a stock dividend at the time of payment. Formula: greater(pucIncrease, stockDivShareFmv) for the amount of a stock dividend under this reading. 'Amount' and 'stock dividend' (s. 248(1)) and 'paid-up capital' (s. 89(1)) are encoded in the closure.",
        conditions=[
            "subsections 55(2), (2.1), (2.3) or (2.4) are being applied to a stock dividend",
        ],
        quote="Special rule — amount of the stock dividend (2.2) For the purpose of applying subsections (2), (2.1), (2.3) and (2.4), the amount of a stock dividend and the dividend recipient’s entitlement to a deduction",
        formula={'greater': [{'var': 'pucIncrease'}, {'var': 'stockDivShareFmv'}]},
        def_links=["ITA-248-AMT", "ITA-248-SDIV", "ITA-89-PUC"],
    ),
    rule(
        "ITA-55-2.3", "55(2.3)", "55", "definition", ACT,
        "If s. 55(2.3) applies in respect of a stock dividend (its application is determined by s. 55(2.4), ITA-55-2.4), (a) the amount of the stock dividend is deemed for the purpose of subsection 55(2) to be a separate taxable dividend to the extent of the portion of the amount that does not exceed the amount of the income earned or realized by any corporation, after 1971 and before the safe-income determination time for the transaction, event or series, that could reasonably be considered to contribute to the capital gain that could be realized on a disposition at fair market value, immediately before the dividend, of the share on which the dividend is received; and (b) the amount of that separate taxable dividend is deemed to reduce that safe-income amount. The separate-dividend amount is the lesser of the stock dividend amount and the safe-income amount; the typed lesser formula is carried by ITA-55-5F for the parallel s. 55(5)(f) split, and the computation here is prose debt: the Expr lesser node is not duplicated for this deeming because its two inputs are the same quantities named in ITA-55-5F with a different first input (the stock dividend amount rather than the taxable part).",
        conditions=[
            "subsection 55(2.3) applies in respect of the stock dividend under subsection 55(2.4)",
        ],
        overrides=[
            edge("subjectTo", "55(2.4)", "Stock dividends and safe income (2.3) If this subsection applies in respect of a stock dividend", "s. 55(2.4) is the application rule for s. 55(2.3)."),
            edge("deeming", "stock dividend amount deemed to be a separate taxable dividend up to the safe-income amount", "the amount of the stock dividend is deemed for the purpose of subsection (2) to be a separate taxable dividend", "para. (a) deeming."),
            edge("deeming", "separate taxable dividend amount deemed to reduce the safe-income amount", "is deemed to reduce the amount of the income earned or realized by any corporation", "para. (b) deeming."),
        ],
        quote="Stock dividends and safe income (2.3) If this subsection applies in respect of a stock dividend (a) the amount of the stock dividend is deemed for the purpose of subsection (2) to be a separate taxable dividend",
        def_links=["ITA-55-2.4", "ITA-55-1-SIDT", "ITA-248-SDIV", "ITA-89-TDIV", "ITA-248-AMT"],
    ),
    rule(
        "ITA-55-2.4", "55(2.4)", "55", "definition", ACT,
        "Subsection 55(2.3) applies in respect of a stock dividend if (a) a dividend recipient holds a share upon which it receives the stock dividend; (b) the fair market value of the share or shares issued as a stock dividend exceeds the amount by which the paid-up capital of the corporation that paid the stock dividend is increased because of the dividend; and (c) subsection 55(2) would apply to the dividend if subsection 55(2.1) were read without reference to its para. (c).",
        conditions=[
            "a dividend recipient holds a share on which it receives the stock dividend",
            "the fair market value of the shares issued as the stock dividend exceeds the paid-up capital increase from the dividend",
            "subsection 55(2) would apply to the dividend if subsection 55(2.1) were read without its para. (c)",
        ],
        overrides=[
            edge("subjectTo", "55(2.3)", "Application of subsection (2.3) (2.4) Subsection (2.3) applies in respect of a stock dividend if", "s. 55(2.4) is the application rule for s. 55(2.3)."),
        ],
        quote="Application of subsection (2.3) (2.4) Subsection (2.3) applies in respect of a stock dividend if",
        def_links=["ITA-248-SDIV", "ITA-89-PUC", "ITA-248-AMT", "ITA-55-2.1"],
    ),
    rule(
        "ITA-55-2.5", "55(2.5)", "55", "definition", ACT,
        "For the purpose of applying clause 55(2.1)(b)(ii)(A), whether a dividend causes a significant reduction in the fair market value of any share is determined as if the fair market value of the share, immediately before the dividend, was increased by an amount equal to the amount, if any, by which the fair market value of the dividend received on the share exceeds the fair market value of the share.",
        conditions=[
            "clause 55(2.1)(b)(ii)(A) is being applied to a dividend",
        ],
        overrides=[
            edge("exception", "55(2.1)", "For the purpose of applying clause (2.1)(b)(ii)(A)", "s. 55(2.5) supplies the measurement rule for the significant-reduction test in clause 55(2.1)(b)(ii)(A)."),
        ],
        quote="Determination of reduction in fair market value (2.5) For the purpose of applying clause (2.1)(b)(ii)(A), whether a dividend causes a significant reduction in the fair market value of any share",
        def_links=["ITA-55-2.1", "ITA-248-AMT", "ITA-248-DIV"],
    ),
    rule(
        "ITA-55-3A", "55(3)(a)", "55", "exemption", ACT,
        "Subsection 55(2) does not apply to a dividend received by a corporation (the dividend recipient) where the dividend is received on a redemption, acquisition or cancellation of a share, by the corporation that issued the share, to which subsection 84(2) or (3) applies, if, as part of the transaction or event or series of transactions or events as part of which the dividend is received, there was not at any particular time (i) a disposition of property (other than money disposed of on the payment of a dividend or on a reduction of the paid-up capital of a share, and other than property disposed of for proceeds not less than its fair market value) to a person or partnership that was an unrelated person immediately before the particular time; (ii) a significant increase (other than as a consequence of a disposition of shares for proceeds not less than their fair market value) in the total direct interest in any corporation of one or more persons or partnerships that were unrelated persons immediately before the particular time; (iii) a disposition, to a person or partnership who was an unrelated person immediately before the particular time, of shares of the capital stock of the dividend payer, or of property (other than shares of the capital stock of the dividend recipient) more than 10% of the fair market value of which was, at any time during the series, derived from any combination of shares of the capital stock and debt of the dividend payer; (iv) after the time the dividend was received, a disposition, to a person or partnership that was an unrelated person immediately before the particular time, of shares of the capital stock of the dividend recipient, or of property more than 10% of the fair market value of which was, at any time during the series, derived from any combination of shares of the capital stock and debt of the dividend recipient; and (v) a significant increase in the total of all direct interests in the dividend payer of one or more persons or partnerships who were unrelated persons immediately before the particular time. 'Unrelated person' is defined for this paragraph by s. 55(3.01)(a) (ITA-55-3.01A), and s. 55(3.01) supplies the other interpretation rules for this paragraph (ITA-55-3.01B to ITA-55-3.01H). 'Proceeds of disposition' is encoded in ita-capital-gains-core (s. 54), as read by s. 55(3.01)(d).",
        conditions=[
            "the dividend is received on an s. 84(2) or (3) redemption, acquisition or cancellation of a share by its issuer",
            "none of the events in subparagraphs (i) to (v) occurred at any particular time as part of the transaction, event or series",
        ],
        overrides=[
            edge("exception", "55(2)", "Subsection 55(2) does not apply to any dividend received by a corporation", "para. (a) excepts the dividend from s. 55(2) where none of the listed unrelated-person events occurred."),
        ],
        quote="Application (3) Subsection 55(2) does not apply to any dividend received by a corporation (in this subsection and subsection 55(3.01) referred to as the “dividend recipient”) (a) in the case of a dividend that is received on a redemption, acquisition or cancellation of a share",
        amounts=[("derived FMV threshold percent", 10, 1)],
        def_links=["ITA-55-3.01A", "ITA-89-TDIV", "ITA-89-PUC", "ITA-248-DIV", "ITA-55-2.1"],
    ),
    rule(
        "ITA-55-3B", "55(3)(b)", "55", "exemption", ACT,
        "Subsection 55(2) does not apply to a dividend received by a corporation (the dividend recipient) if the dividend was received (i) in the course of a reorganization in which a distributing corporation made a distribution to one or more transferee corporations, and the distributing corporation was wound up or all of the shares of its capital stock owned by each transferee corporation immediately before the distribution were redeemed or cancelled otherwise than on an exchange to which subsection 51(1), 85(1) or 86(1) applies; and (ii) on a permitted redemption in relation to the distribution or on the winding-up of the distributing corporation. Subsection 55(3.1) removes this exception in the cases it describes (ITA-55-3.1A to ITA-55-3.1D), notwithstanding s. 55(3).",
        conditions=[
            "the dividend was received in the course of a reorganization in which a distributing corporation made a distribution and was wound up, or the transferee corporations' shares in it were redeemed or cancelled otherwise than on a listed exchange",
            "the dividend was received on a permitted redemption in relation to the distribution or on the winding-up of the distributing corporation",
        ],
        overrides=[
            edge("exception", "55(2)", "Subsection 55(2) does not apply to any dividend received by a corporation", "para. (b) excepts a butterfly-reorganization dividend from s. 55(2)."),
        ],
        quote="if the dividend was received (i) in the course of a reorganization in which (A) a distributing corporation made a distribution to one or more transferee corporations",
        def_links=["ITA-55-1-DIST", "ITA-55-1-PR"],
    ),
    rule(
        "ITA-55-3.01A", "55(3.01)(a)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), an unrelated person means a person (other than the dividend recipient) to whom the dividend recipient is not related, or a partnership any member of which (other than the dividend recipient) is not related to the dividend recipient. 'Related persons' is encoded in the closure (ITA-251-2).",
        conditions=[
            "para. 55(3)(a) is being applied",
        ],
        overrides=[
            edge("exception", "55(3)(a)", "For the purposes of paragraph 55(3)(a), (a) an unrelated person means", "defines 'unrelated person' for para. 55(3)(a)."),
        ],
        quote="Interpretation for par. (3)(a) (3.01) For the purposes of paragraph 55(3)(a), (a) an unrelated person means a person (other than the dividend recipient) to whom the dividend recipient is not related",
        def_links=["ITA-251-2", "ITA-248-DIV", "ITA-55-2.1"],
    ),
    rule(
        "ITA-55-3.01B", "55(3.01)(b)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), a corporation that is formed by an amalgamation of two or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations.",
        conditions=[
            "para. 55(3)(a) is being applied and a corporation was formed by an amalgamation of two or more other corporations",
        ],
        overrides=[
            edge("exception", "55(3)(a)", "a corporation that is formed by an amalgamation of 2 or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations", "continuation deeming for para. 55(3)(a)."),
            edge("deeming", "amalgamated corporation as continuation of its predecessors for para. 55(3)(a) purposes", "a corporation that is formed by an amalgamation of 2 or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations", ""),
        ],
        quote="a corporation that is formed by an amalgamation of 2 or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations",
    ),
    rule(
        "ITA-55-3.01C", "55(3.01)(c)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), where there has been a winding-up of a corporation to which subsection 88(1) applies, the parent is deemed to be the same corporation as, and a continuation of, the subsidiary.",
        conditions=[
            "para. 55(3)(a) is being applied and there has been a winding-up of a corporation to which subsection 88(1) applies",
        ],
        overrides=[
            edge("exception", "55(3)(a)", "where there has been a winding-up of a corporation to which subsection 88(1) applies, the parent is deemed to be the same corporation as, and a continuation of, the subsidiary", "continuation deeming for para. 55(3)(a)."),
            edge("deeming", "parent as continuation of subsidiary on an s. 88(1) winding-up for para. 55(3)(a) purposes", "where there has been a winding-up of a corporation to which subsection 88(1) applies, the parent is deemed to be the same corporation as, and a continuation of, the subsidiary", ""),
        ],
        quote="where there has been a winding-up of a corporation to which subsection 88(1) applies, the parent is deemed to be the same corporation as, and a continuation of, the subsidiary",
    ),
    rule(
        "ITA-55-3.01D", "55(3.01)(d)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), proceeds of disposition are to be determined without reference to (i) subpara. (j)(i) of the definition proceeds of disposition in s. 54, and (ii) s. 93.",
        conditions=[
            "para. 55(3)(a) is being applied and proceeds of disposition are being determined",
        ],
        overrides=[
            edge("exception", "55(3)(a)", "proceeds of disposition are to be determined without reference to", "reading rule for proceeds of disposition under para. 55(3)(a); the s. 54 definition is encoded in ita-capital-gains-core (ITA-54-POD)."),
        ],
        quote="proceeds of disposition are to be determined without reference to (i) subparagraph (j)(i) of the definition proceeds of disposition in section 54",
    ),
    rule(
        "ITA-55-3.01E", "55(3.01)(e)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), notwithstanding any other provision of the Act, where a non-resident person disposes of a property in a taxation year and the gain or loss from the disposition is not included in computing the person's taxable income earned in Canada for the year, the person is deemed to have disposed of the property for proceeds of disposition that are less than its fair market value unless, under the income tax laws of the country in which the person is resident, the gain or loss is computed as if the property were disposed of for proceeds of disposition that are not less than its fair market value and the gain or loss so computed is recognized for the purposes of those laws. 'Non-resident' is encoded in the closure (ITA-248-NR).",
        conditions=[
            "a non-resident person disposed of a property in a taxation year and the gain or loss is not included in computing the person's taxable income earned in Canada for the year",
        ],
        overrides=[
            edge("exception", "55(3)(a)", "where a non-resident person disposes of a property in a taxation year", "deeming for para. 55(3)(a) proceeds comparisons."),
            edge("deeming", "non-resident person deemed to have disposed of property for proceeds less than fair market value", "the person is deemed to have disposed of the property for proceeds of disposition that are less than its fair market value", ""),
        ],
        quote="where a non-resident person disposes of a property in a taxation year and the gain or loss from the disposition is not included in computing the person’s taxable income earned in Canada for the year, the person is deemed to have disposed of the property for proceeds of disposition that are less than its fair market value",
        def_links=["ITA-248-NR", "ITA-249-TY"],
    ),
    rule(
        "ITA-55-3.01F", "55(3.01)(f)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), a significant increase in the total direct interest in a corporation that would, but for this paragraph, be described in subpara. 55(3)(a)(ii) is deemed not to be described in that subparagraph if the increase was the result of the issuance of shares of the capital stock of the corporation solely for money and the shares were redeemed, acquired or cancelled by the corporation before the dividend was received.",
        conditions=[
            "the significant increase resulted from an issuance of shares solely for money and the shares were redeemed, acquired or cancelled before the dividend was received",
        ],
        overrides=[
            edge("exception", "55(3)(a)", "is deemed not to be described in that subparagraph if the increase was the result of the issuance of shares", "carves the described increase out of subpara. 55(3)(a)(ii)."),
            edge("deeming", "significant increase from a money share issue deemed not described in subpara. 55(3)(a)(ii)", "is deemed not to be described in that subparagraph if the increase was the result of the issuance of shares", ""),
        ],
        quote="a significant increase in the total direct interest in a corporation that would, but for this paragraph, be described in subparagraph (3)(a)(ii) is deemed not to be described in that subparagraph",
        def_links=["ITA-248-DIV"],
    ),
    rule(
        "ITA-55-3.01G", "55(3.01)(g)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), a disposition of property that would, but for this paragraph, be described in subpara. 55(3)(a)(i), or a significant increase in the total direct interest in a corporation that would, but for this paragraph, be described in subpara. 55(3)(a)(ii), is deemed not to be described in those subparagraphs if (i) the dividend payer was related to the dividend recipient immediately before the dividend was received, (ii) the dividend payer did not, as part of the series that includes the receipt of the dividend, cease to be related to the dividend recipient, (iii) the disposition or increase occurred before the dividend was received, (iv) the disposition or increase was the result of the disposition of shares to, or the acquisition of shares of, a particular corporation, and (v) at the time the dividend was received, all the shares of the capital stock of the dividend recipient and the dividend payer were owned by the particular corporation, a corporation that controlled the particular corporation, a corporation controlled by the particular corporation, or any combination of those corporations.",
        conditions=[
            "the conditions in subparagraphs (i) to (v) of para. 55(3.01)(g) are all met",
        ],
        overrides=[
            edge("exception", "55(3)(a)", "is deemed not to be described in those subparagraphs if", "carves the described disposition or increase out of subparas. 55(3)(a)(i) and (ii)."),
            edge("deeming", "disposition or increase in the related-payer case deemed not described in subparas. 55(3)(a)(i) and (ii)", "is deemed not to be described in those subparagraphs if", ""),
        ],
        quote="a disposition of property that would, but for this paragraph, be described in subparagraph (3)(a)(i), or a significant increase in the total direct interest in a corporation that would, but for this paragraph, be described in subparagraph (3)(a)(ii), is deemed not to be described in those subparagraphs if",
        def_links=["ITA-251-2", "ITA-248-DIV", "ITA-55-2.1"],
    ),
    rule(
        "ITA-55-3.01H", "55(3.01)(h)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), a winding-up of a subsidiary wholly-owned corporation to which subsection 88(1) applies, or an amalgamation to which subsection 87(11) applies of a corporation with one or more subsidiary wholly-owned corporations, is deemed not to result in a significant increase in the total direct interest, or in the total of all direct interests, in the subsidiary or subsidiaries. 'Subsidiary wholly-owned corporation' is encoded in the closure (ITA-248-SWOC).",
        conditions=[
            "there is a winding-up of a subsidiary wholly-owned corporation to which subsection 88(1) applies, or an amalgamation to which subsection 87(11) applies of a corporation with one or more subsidiary wholly-owned corporations",
        ],
        overrides=[
            edge("exception", "55(3)(a)", "is deemed not to result in a significant increase in the total direct interest", "carves the described winding-up or amalgamation out of the significant-increase tests of para. 55(3)(a)."),
            edge("deeming", "s. 88(1) winding-up or s. 87(11) amalgamation deemed not to increase direct interests", "is deemed not to result in a significant increase in the total direct interest", ""),
        ],
        quote="a winding-up of a subsidiary wholly-owned corporation to which subsection 88(1) applies, or an amalgamation to which subsection 87(11) applies of a corporation with one or more subsidiary wholly-owned corporations, is deemed not to result in a significant increase in the total direct interest",
        def_links=["ITA-248-SWOC"],
    ),
    rule(
        "ITA-55-3.02", "55(3.02)", "55", "definition", ACT,
        "For the purposes of the definition distribution in subsection 55(1), where the transfer referred to in that definition is by a specified corporation to an acquiror described in the definition specified corporation in subsection 55(1), the references in the definition distribution to (a) 'each type of property' are read as 'property'; and (b) 'property of that type' are read as 'property'.",
        conditions=[
            "the transfer in the definition distribution is by a specified corporation to an acquiror described in the definition specified corporation",
        ],
        overrides=[
            edge("exception", "55(1)", "For the purposes of the definition distribution in subsection (1)", "reads down the type-of-property references in the definition distribution for a specified corporation's transfer to an acquiror."),
        ],
        quote="Distribution by a specified corporation (3.02) For the purposes of the definition distribution in subsection (1), where the transfer referred to in that definition is by a specified corporation to an acquiror described in the definition specified corporation in subsection (1), the references in the definition distribution to",
        def_links=["ITA-55-1-DIST", "ITA-55-1-SPECCORP"],
    ),
    rule(
        "ITA-55-3.1A", "55(3.1)(a)", "55", "definition", ACT,
        "Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for para. 55(3)(b), apply is not excluded from the application of subsection 55(2) where, in contemplation of and before a distribution (other than a distribution by a specified corporation) made in the course of the reorganization in which the dividend was received, property became property of the distributing corporation, a corporation controlled by it or a predecessor corporation of any such corporation otherwise than as a result of (i) an amalgamation of corporations each of which was related to the distributing corporation; (ii) an amalgamation of a predecessor corporation of the distributing corporation and one or more corporations controlled by that predecessor corporation; (iii) a reorganization in which a dividend was received to which subsection 55(2) would, but for para. 55(3)(b), apply; or (iv) a disposition of property by the distributing corporation, a corporation controlled by it or a predecessor corporation of any such corporation to a corporation controlled by the distributing corporation or a predecessor corporation of the distributing corporation, by a corporation controlled by the distributing corporation or by a predecessor corporation of the distributing corporation to the distributing corporation or predecessor corporation, or by the distributing corporation, a corporation controlled by it or a predecessor corporation of any such corporation for consideration consisting only of money or indebtedness that is not convertible into other property, or any combination thereof.",
        conditions=[
            "in contemplation of and before the distribution, property became property of the distributing corporation, a corporation controlled by it or a predecessor corporation, otherwise than as a result of one of the events in subparagraphs (i) to (iv)",
        ],
        overrides=[
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for paragraph 55(3)(b), apply", "para. (a) removes the para. (3)(b) exception for pre-distribution property stuffing outside the listed routes."),
        ],
        quote="Where paragraph (3)(b) not applicable (3.1) Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for paragraph 55(3)(b), apply is not excluded from the application of subsection 55(2)",
        def_links=["ITA-55-1-DIST", "ITA-55-1-SPECCORP", "ITA-251-2", "ITA-248-DIV"],
    ),
    rule(
        "ITA-55-3.1B", "55(3.1)(b)", "55", "definition", ACT,
        "Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for para. 55(3)(b), apply is not excluded from the application of subsection 55(2) where the dividend was received as part of a series of transactions or events in which (i) a person or partnership (the vendor) disposed of property that is a share of the capital stock of a distributing corporation that made a distribution as part of the series or of a transferee corporation in relation to the distributing corporation, or property 10% or more of the fair market value of which was, at any time during the series, derived from one or more such shares, the vendor (other than a qualified person in relation to the distribution) was, at any time during the series, a specified shareholder of the distributing corporation or of the transferee corporation, and the property or substituted property was acquired (otherwise than on a permitted acquisition, permitted exchange or permitted redemption in relation to the distribution) by a person (other than the vendor) who was not related to the vendor or, as part of the series, ceased to be related to the vendor, or by a partnership; (ii) control of a distributing corporation that made a distribution as part of the series or of a transferee corporation in relation to the distributing corporation was acquired (otherwise than as a result of a permitted acquisition, permitted exchange or permitted redemption in relation to the distribution) by any person or group of persons; or (iii) in contemplation of a distribution by a distributing corporation, a share of the capital stock of the distributing corporation was acquired (otherwise than on a permitted acquisition or permitted exchange in relation to the distribution or on an amalgamation of two or more predecessor corporations of the distributing corporation) by a transferee corporation in relation to the distributing corporation or a person or partnership with whom the transferee corporation did not deal at arm's length from a person to whom the acquiror was not related or from a partnership, by a person or any member of a group of persons who acquired control of the distributing corporation as part of the series, by a particular partnership an interest in which is held, directly or indirectly through one or more partnerships, by such a person, or by a person or partnership with whom such a person or particular partnership did not deal at arm's length. Paragraph 55(3.2) supplies the interpretation rules for this paragraph (ITA-55-3.2A to ITA-55-3.2H), and s. 55(3.3) and (3.4) adjust the specified shareholder tests (ITA-55-3.3, ITA-55-3.4).",
        conditions=[
            "one of the vendor disposition, control acquisition, or share acquisition events in subparagraphs (i) to (iii) occurred as part of the series",
        ],
        overrides=[
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for paragraph 55(3)(b), apply", "para. (b) removes the para. (3)(b) exception where a listed series event occurred."),
        ],
        quote="the dividend was received as part of a series of transactions or events in which (i) a person or partnership (referred to in this subparagraph as the “vendor”) disposed of property",
        amounts=[("derived FMV threshold percent", 10, 1)],
        def_links=["ITA-55-1-DIST", "ITA-55-1-QP", "ITA-55-1-PA", "ITA-55-1-PE", "ITA-55-1-PR", "ITA-248-SS", "ITA-251-1"],
    ),
    rule(
        "ITA-55-3.1C", "55(3.1)(c)", "55", "definition", ACT,
        "Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for para. 55(3)(b), apply is not excluded from the application of subsection 55(2) where the dividend was received by a transferee corporation from a distributing corporation that, immediately after the reorganization in the course of which a distribution was made and the dividend was received, was not related to the transferee corporation, and the total of all amounts each of which is the fair market value, at the time of acquisition, of a property that was acquired, as part of the series that includes the receipt of the dividend, by a person (other than the transferee corporation) who was not related to the transferee corporation or, as part of the series, ceased to be related to the transferee corporation, or by a partnership, otherwise than as a result of a disposition in the ordinary course of business or before the distribution for consideration consisting solely of money or indebtedness that is not convertible into other property or a combination of the two, on a permitted acquisition in relation to a distribution, or as a result of an amalgamation of two or more corporations that were related to each other immediately before the amalgamation, and that is a property (other than money, indebtedness that is not convertible into other property, a share of the capital stock of the transferee corporation and property more than 10% of the fair market value of which is attributable to one or more such shares) that was received by the transferee corporation on the distribution, more than 10% of the fair market value of which was, at any time after the distribution and before the end of the series, attributable to such distributed property, or to which the fair market value of such distributed property was wholly or partly attributable at any time during the series, is greater than 10% of the fair market value, at the time of the distribution, of all the property (other than money and indebtedness that is not convertible into other property) received by the transferee corporation on the distribution. Subsection 55(3.5) supplies the amalgamation continuation rule for this paragraph (ITA-55-3.5). The 10% comparisons are prose debt: the Expr type has no aggregate-total comparison over a series of properties.",
        conditions=[
            "the dividend was received by a transferee corporation from a distributing corporation not related to it immediately after the reorganization",
            "the described total of fair market values of property acquired by unrelated persons exceeds 10% of the fair market value of all property received by the transferee corporation on the distribution",
        ],
        overrides=[
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for paragraph 55(3)(b), apply", "para. (c) removes the para. (3)(b) exception where the 10% leakage test is met on the transferee side."),
        ],
        quote="the dividend was received by a transferee corporation from a distributing corporation that, immediately after the reorganization in the course of which a distribution was made and the dividend was received, was not related to the transferee corporation",
        amounts=[("leakage threshold percent", 10, 1)],
        def_links=["ITA-55-1-DIST", "ITA-55-1-PA", "ITA-251-2"],
    ),
    rule(
        "ITA-55-3.1D", "55(3.1)(d)", "55", "definition", ACT,
        "Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for para. 55(3)(b), apply is not excluded from the application of subsection 55(2) where the dividend was received by a distributing corporation that, immediately after the reorganization in the course of which a distribution was made and the dividend was received, was not related to the transferee corporation that paid the dividend, and the total of all amounts each of which is the fair market value, at the time of acquisition, of a property that was acquired, as part of the series that includes the receipt of the dividend, by a person (other than the distributing corporation) who was not related to the distributing corporation or, as part of the series, ceased to be related to the distributing corporation, or by a partnership, otherwise than as a result of a disposition in the ordinary course of business or before the distribution for consideration consisting solely of money or indebtedness that is not convertible into other property or a combination of the two, on a permitted acquisition in relation to a distribution, or as a result of an amalgamation of two or more corporations that were related to each other immediately before the amalgamation, and that is a property (other than money, indebtedness that is not convertible into other property, a share of the capital stock of the distributing corporation and property more than 10% of the fair market value of which is attributable to one or more such shares) that was owned by the distributing corporation immediately before the distribution and not disposed of by it on the distribution, more than 10% of the fair market value of which was, at any time after the distribution and before the end of the series, attributable to such retained property, or to which the fair market value of such retained property was wholly or partly attributable at any time during the series, is greater than 10% of the fair market value, at the time of the distribution, of all the property (other than money and indebtedness that is not convertible into other property) owned immediately before that time by the distributing corporation and not disposed of by it on the distribution. Subsection 55(3.5) supplies the amalgamation continuation rule for this paragraph (ITA-55-3.5). The 10% comparisons are prose debt, as in ITA-55-3.1C.",
        conditions=[
            "the dividend was received by a distributing corporation not related, immediately after the reorganization, to the transferee corporation that paid the dividend",
            "the described total of fair market values of property acquired by unrelated persons exceeds 10% of the fair market value of all property owned by the distributing corporation immediately before the distribution and not disposed of on it",
        ],
        overrides=[
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for paragraph 55(3)(b), apply", "para. (d) removes the para. (3)(b) exception where the 10% leakage test is met on the distributing side."),
        ],
        quote="the dividend was received by a distributing corporation that, immediately after the reorganization in the course of which a distribution was made and the dividend was received, was not related to the transferee corporation that paid the dividend",
        amounts=[("leakage threshold percent", 10, 1)],
        def_links=["ITA-55-1-DIST", "ITA-55-1-PA", "ITA-251-2"],
    ),
    rule(
        "ITA-55-3.2A", "55(3.2)(a)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), in determining whether the vendor referred to in subpara. 55(3.1)(b)(i) is at any time a specified shareholder of a transferee corporation or of a distributing corporation, the references in the definition specified shareholder in subsection 248(1) to 'taxpayer' are read as 'person or partnership'. 'Specified shareholder' is encoded in the closure (ITA-248-SS).",
        conditions=[
            "para. 55(3.1)(b) is being applied and a specified shareholder determination is being made for the vendor",
        ],
        overrides=[
            edge("exception", "55(3.1)(b)", "For the purpose of paragraph 55(3.1)(b)", "reading rule for the specified shareholder test under para. 55(3.1)(b)."),
        ],
        quote="Interpretation of paragraph (3.1)(b) (3.2) For the purpose of paragraph 55(3.1)(b), (a) in determining whether the vendor referred to in subparagraph 55(3.1)(b)(i) is at any time a specified shareholder of a transferee corporation or of a distributing corporation, the references in the definition specified shareholder in subsection 248(1) to “taxpayer” shall be read as “person or partnership”",
        def_links=["ITA-248-SS", "ITA-248-SH"],
    ),
    rule(
        "ITA-55-3.2B", "55(3.2)(b)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), a corporation that is formed by the amalgamation of two or more corporations (each a predecessor corporation) is deemed to be the same corporation as, and a continuation of, each of the predecessor corporations.",
        conditions=[
            "para. 55(3.1)(b) is being applied and a corporation was formed by an amalgamation of two or more corporations",
        ],
        overrides=[
            edge("exception", "55(3.1)(b)", "For the purpose of paragraph 55(3.1)(b)", "continuation deeming for para. 55(3.1)(b)."),
            edge("deeming", "amalgamated corporation as continuation of its predecessors for para. 55(3.1)(b) purposes", "a corporation that is formed by the amalgamation of 2 or more corporations (each of which is referred to in this paragraph as a “predecessor corporation”) shall be deemed to be the same corporation as, and a continuation of, each of the predecessor corporations", ""),
        ],
        quote="a corporation that is formed by the amalgamation of 2 or more corporations (each of which is referred to in this paragraph as a “predecessor corporation”) shall be deemed to be the same corporation as, and a continuation of, each of the predecessor corporations",
    ),
    rule(
        "ITA-55-3.2C", "55(3.2)(c)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), subject to para. 55(3.2)(d), each particular person who acquired a share of the capital stock of a distributing corporation in contemplation of a distribution by the distributing corporation is deemed, in respect of that acquisition, not to be related to the person from whom the particular person acquired the share unless (i) the particular person acquired all the shares of the capital stock of the distributing corporation that were owned, at any time during the course of the series that included the distribution and before the acquisition, by the other person, or (ii) immediately after the reorganization in the course of which the distribution was made, the particular person was related to the distributing corporation.",
        conditions=[
            "a particular person acquired a share of the capital stock of a distributing corporation in contemplation of a distribution and neither exception in subparagraph (i) or (ii) applies",
        ],
        overrides=[
            edge("exception", "55(3.1)(b)", "For the purpose of paragraph 55(3.1)(b)", "non-relation deeming for para. 55(3.1)(b)."),
            edge("deeming", "acquiror in contemplation of a distribution deemed not related to the transferor", "shall be deemed, in respect of that acquisition, not to be related to the person from whom the particular person acquired the share", ""),
        ],
        quote="each particular person who acquired a share of the capital stock of a distributing corporation in contemplation of a distribution by the distributing corporation shall be deemed, in respect of that acquisition, not to be related to the person from whom the particular person acquired the share",
        def_links=["ITA-55-1-DIST", "ITA-251-2"],
    ),
    rule(
        "ITA-55-3.2D", "55(3.2)(d)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), where a share is acquired by an individual from a personal trust in satisfaction of all or a part of the individual's capital interest in the trust, the individual is deemed, in respect of that acquisition, to be related to the trust. 'Personal trust' is encoded in the closure (ITA-248-PT).",
        conditions=[
            "a share is acquired by an individual from a personal trust in satisfaction of all or a part of the individual's capital interest in the trust",
        ],
        overrides=[
            edge("exception", "55(3.1)(b)", "For the purpose of paragraph 55(3.1)(b)", "relation deeming that qualifies para. 55(3.2)(c) for para. 55(3.1)(b)."),
            edge("deeming", "individual acquiring a share from a personal trust deemed related to the trust", "the individual shall be deemed, in respect of that acquisition, to be related to the trust", ""),
        ],
        quote="where a share is acquired by an individual from a personal trust in satisfaction of all or a part of the individual’s capital interest in the trust, the individual shall be deemed, in respect of that acquisition, to be related to the trust",
        def_links=["ITA-248-PT", "ITA-251-2"],
    ),
    rule(
        "ITA-55-3.2E", "55(3.2)(e)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), subject to para. 55(3.2)(f), where at any time a share of the capital stock of a corporation is redeemed or cancelled (otherwise than on an amalgamation where the only consideration received or receivable for the share by the shareholder on the amalgamation is a share of the capital stock of the corporation formed by the amalgamation), the corporation is deemed to have acquired the share at that time.",
        conditions=[
            "a share of the capital stock of a corporation is redeemed or cancelled otherwise than on the described amalgamation",
        ],
        overrides=[
            edge("exception", "55(3.1)(b)", "For the purpose of paragraph 55(3.1)(b)", "acquisition deeming for para. 55(3.1)(b), subject to para. (f)."),
            edge("deeming", "corporation deemed to have acquired its redeemed or cancelled share", "the corporation shall be deemed to have acquired the share at that time", ""),
        ],
        quote="where at any time a share of the capital stock of a corporation is redeemed or cancelled (otherwise than on an amalgamation where the only consideration received or receivable for the share by the shareholder on the amalgamation is a share of the capital stock of the corporation formed by the amalgamation), the corporation shall be deemed to have acquired the share at that time",
        def_links=["ITA-248-SH"],
    ),
    rule(
        "ITA-55-3.2F", "55(3.2)(f)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), where a share of the capital stock of a corporation is redeemed, acquired or cancelled by the corporation pursuant to the exercise of a statutory right of dissent by the holder of the share, the corporation is deemed not to have acquired the share.",
        conditions=[
            "a share is redeemed, acquired or cancelled by the corporation pursuant to the exercise of a statutory right of dissent by its holder",
        ],
        overrides=[
            edge("exception", "55(3.2)(e)", "For the purpose of paragraph 55(3.1)(b)", "carves the dissent case out of the para. (e) acquisition deeming."),
            edge("deeming", "corporation deemed not to have acquired a share redeemed on a statutory dissent right", "the corporation shall be deemed not to have acquired the share", ""),
        ],
        quote="where a share of the capital stock of a corporation is redeemed, acquired or cancelled by the corporation pursuant to the exercise of a statutory right of dissent by the holder of the share, the corporation shall be deemed not to have acquired the share",
    ),
    rule(
        "ITA-55-3.2G", "55(3.2)(g)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), control of a corporation is deemed not to have been acquired by a person or group of persons where it is so acquired solely because of (i) the incorporation of the corporation, or (ii) the acquisition by an individual of one or more shares for the sole purpose of qualifying as a director of the corporation.",
        conditions=[
            "control of a corporation was acquired solely because of its incorporation or an individual's acquisition of shares solely to qualify as a director",
        ],
        overrides=[
            edge("exception", "55(3.1)(b)", "For the purpose of paragraph 55(3.1)(b)", "non-acquisition deeming for the control test in para. 55(3.1)(b)."),
            edge("deeming", "control deemed not acquired where acquisition is solely by incorporation or director qualifying shares", "control of a corporation shall be deemed not to have been acquired by a person or group of persons", ""),
        ],
        quote="control of a corporation shall be deemed not to have been acquired by a person or group of persons where it is so acquired solely because of (i) the incorporation of the corporation",
    ),
    rule(
        "ITA-55-3.2H", "55(3.2)(h)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), in relation to a distribution, each corporation (other than a qualified person in relation to the distribution) that is a shareholder and a specified shareholder of the distributing corporation at any time during the course of a series of transactions or events, a part of which includes the distribution made by the distributing corporation, is deemed to be a transferee corporation in relation to the distributing corporation. The specified shareholder determination is read under s. 55(3.3) and (3.4) (ITA-55-3.3, ITA-55-3.4).",
        conditions=[
            "a corporation other than a qualified person is, at any time during the series that includes the distribution, a shareholder and a specified shareholder of the distributing corporation",
        ],
        overrides=[
            edge("exception", "55(3.1)(b)", "For the purpose of paragraph 55(3.1)(b)", "transferee deeming for para. 55(3.1)(b)."),
            edge("deeming", "shareholder corporation that is a specified shareholder deemed to be a transferee corporation", "is deemed to be a transferee corporation in relation to the distributing corporation", ""),
        ],
        quote="each corporation (other than a qualified person in relation to the distribution) that is a shareholder and a specified shareholder of the distributing corporation at any time during the course of a series of transactions or events, a part of which includes the distribution made by the distributing corporation, is deemed to be a transferee corporation in relation to the distributing corporation",
        def_links=["ITA-55-1-DIST", "ITA-55-1-QP", "ITA-248-SS", "ITA-248-SH"],
    ),
    rule(
        "ITA-55-3.3", "55(3.3)", "55", "definition", ACT,
        "In determining whether a person is a specified shareholder of a corporation for the purposes of subpara. 55(3.1)(b)(i) and para. 55(3.2)(h), the reference in the definition specified shareholder in subsection 248(1) to 'or of any other corporation that is related to the corporation' is read as 'or of any other corporation that is related to the corporation and that has a significant direct or indirect interest in any issued shares of the capital stock of the corporation'.",
        conditions=[
            "a specified shareholder determination is being made for the purposes of subpara. 55(3.1)(b)(i) or para. 55(3.2)(h)",
        ],
        overrides=[
            edge("exception", "55(3.1)(b)", "In determining whether a person is a specified shareholder of a corporation for the purposes of subparagraph 55(3.1)(b)(i) and paragraph 55(3.2)(h)", "narrows the related-corporation limb of the specified shareholder definition for those purposes."),
        ],
        quote="Interpretation of specified shareholder changed (3.3) In determining whether a person is a specified shareholder of a corporation",
        def_links=["ITA-248-SS", "ITA-248-SH"],
    ),
    rule(
        "ITA-55-3.4", "55(3.4)", "55", "definition", ACT,
        "In determining whether a person is a specified shareholder of a corporation for the purposes of the definition qualified person in subsection 55(1), subpara. 55(3.1)(b)(i) and para. 55(3.2)(h) as it applies for the purpose of subpara. 55(3.1)(b)(iii), the reference to 'not less than 10% of the issued shares of any class of the capital stock of the corporation' in the definition specified shareholder in subsection 248(1) is read as 'not less than 10% of the issued shares of any class of the capital stock of the corporation, other than shares of a specified class (within the meaning of subsection 55(1))'.",
        conditions=[
            "a specified shareholder determination is being made for one of the listed purposes",
        ],
        overrides=[
            edge("exception", "55(1)", "Specified shareholder exclusion (3.4)", "excludes shares of a specified class from the 10% specified shareholder test for the listed purposes."),
        ],
        quote="Specified shareholder exclusion (3.4) In determining whether a person is a specified shareholder of a corporation for the purposes of the definition qualified person in subsection (1), subparagraph (3.1)(b)(i) and paragraph (3.2)(h) as it applies for the purpose of subparagraph (3.1)(b)(iii), the reference to “not less than 10% of the issued shares of any class of the capital stock of the corporation” in the definition specified shareholder in subsection 248(1) is to be read as",
        amounts=[("specified shareholder threshold percent", 10, 1)],
        def_links=["ITA-248-SS", "ITA-55-1-SPECCLASS", "ITA-55-1-QP", "ITA-248-SH"],
    ),
    rule(
        "ITA-55-3.5", "55(3.5)", "55", "definition", ACT,
        "For the purposes of paras. 55(3.1)(c) and (d), a corporation formed by an amalgamation of two or more corporations (each a predecessor corporation) that were related to each other immediately before the amalgamation is deemed to be the same corporation as, and a continuation of, each of the predecessor corporations.",
        conditions=[
            "paras. 55(3.1)(c) or (d) are being applied and a corporation was formed by an amalgamation of two or more corporations that were related to each other immediately before the amalgamation",
        ],
        overrides=[
            edge("exception", "55(3.1)(c)", "Amalgamation of related corporations (3.5) For the purposes of paragraphs (3.1)(c) and (d)", "continuation deeming for paras. 55(3.1)(c) and (d)."),
            edge("exception", "55(3.1)(d)", "Amalgamation of related corporations (3.5) For the purposes of paragraphs (3.1)(c) and (d)", "continuation deeming for paras. 55(3.1)(c) and (d)."),
            edge("deeming", "amalgamated corporation as continuation of its related predecessors for paras. 55(3.1)(c) and (d)", "is deemed to be the same corporation as, and a continuation of, each of the predecessor corporations", ""),
        ],
        quote="Amalgamation of related corporations (3.5) For the purposes of paragraphs (3.1)(c) and (d), a corporation formed by an amalgamation of two or more corporations",
        def_links=["ITA-251-2"],
    ),
    rule(
        "ITA-55-4", "55(4)", "55", "definition", ACT,
        "For the purposes of s. 55, where it can reasonably be considered that one of the main purposes of one or more transactions or events was to cause two or more persons to be related to each other or to cause a corporation to control another corporation, so that subsection 55(2) would, but for this subsection, not apply to a dividend, those persons are deemed not to be related to each other or the corporation is deemed not to control the other corporation, as the case may be.",
        conditions=[
            "it can reasonably be considered that one of the main purposes of one or more transactions or events was to cause persons to be related, or a corporation to control another corporation, so that subsection 55(2) would otherwise not apply to a dividend",
        ],
        overrides=[
            edge("deeming", "persons deemed not related where relation was created to avoid s. 55(2)", "those persons shall be deemed not to be related to each other", "anti-avoidance deeming for the purposes of s. 55."),
            edge("deeming", "corporation deemed not to control another corporation where control was created to avoid s. 55(2)", "the corporation shall be deemed not to control the other corporation", "anti-avoidance deeming for the purposes of s. 55."),
        ],
        quote="Avoidance of subsection (2) (4) For the purposes of this section, where it can reasonably be considered that one of the main purposes of one or more transactions or events was to cause 2 or more persons to be related to each other",
        def_links=["ITA-251-2", "ITA-248-DIV"],
    ),
    rule(
        "ITA-55-5A", "55(5)(a)", "55", "definition", ACT,
        "For the purposes of s. 55, where a dividend referred to in subsection 55(2) was received by a corporation as part of a transaction or event or a series of transactions or events, the portion of a capital gain attributable to any income expected to be earned or realized by a corporation after the safe-income determination time for the transaction, event or series is deemed to be a portion of a capital gain attributable to anything other than income.",
        conditions=[
            "a dividend referred to in subsection 55(2) was received by a corporation as part of a transaction, event or series",
        ],
        overrides=[
            edge("deeming", "capital gain portion attributable to post-determination-time expected income deemed attributable to non-income", "is deemed to be a portion of a capital gain attributable to anything other than income", ""),
        ],
        quote="Applicable rules (5) For the purposes of this section, (a) where a dividend referred to in subsection 55(2) was received by a corporation as part of a transaction or event or a series of transactions or events, the portion of a capital gain attributable to any income expected to be earned or realized by a corporation after the safe-income determination time",
        def_links=["ITA-55-1-SIDT", "ITA-248-DIV"],
    ),
    rule(
        "ITA-55-5B", "55(5)(b)", "55", "definition", ACT,
        "For the purposes of s. 55, the income earned or realized by a corporation for a period throughout which it was resident in Canada and not a private corporation is deemed to be the total of (i) its income for the period otherwise determined on the assumption that no amounts were deductible by the corporation by reason of s. 37.1 of this Act or para. 20(1)(gg) of the Income Tax Act, chapter 148 of the Revised Statutes of Canada, 1952; (ii) the amount, if any, by which the amount by which the total of the capital gains of the corporation for the period exceeds the total of its taxable capital gains for the period exceeds the amount by which the total of its capital losses for the period exceeds the total of its allowable capital losses for the period; (iii) the total of all amounts each of which is an amount required to have been included under this subparagraph as it read in its application to a taxation year that ended before February 28, 2000; (iv) the amount, if any, by which one half of the total of amounts required by para. 14(1)(b) to be included for taxation years in the period ending after February 27, 2000 and before October 18, 2000 exceeds, where the corporation deducted an amount under subsection 20(4.2) for a bad debt year in that window or has an allowable capital loss for such a year because of subsection 20(4.3), the amount determined by the formula V + W (V being one half of the value determined for A under subsection 20(4.2) for the last such year in the period and W being one third of the value determined for B under that subsection for that year), and in any other case nil; and (v) the amount, if any, by which the total of amounts required by para. 14(1)(b) to be included for taxation years in the period ending after October 17, 2000 exceeds, where the corporation deducted an amount under subsection 20(4.2) for a bad debt year in that window or has an allowable capital loss for such a year because of subsection 20(4.3), the amount determined by the formula X + Y (X being the value determined for A under subsection 20(4.2) for the last such year in the period and Y being one third of the value determined for B under that subsection for that year), and in any other case nil. Prose formula debt: the deemed income is a five-part total with two windowed conditional branches (the V + W and X + Y formulas), which the Expr type cannot state; each branch formula is named in this statement. 'Private corporation' is encoded in ita-corp-basics (s. 89(1)); taxable capital gains and allowable capital losses are computed under ss. 38 to 40 (ita-capital-gains-core and ita-capital-gains-dispositions).",
        conditions=[
            "the income of a corporation is being determined for a period throughout which it was resident in Canada and not a private corporation",
        ],
        overrides=[
            edge("deeming", "income of a resident non-private corporation deemed to be the five-part total", "the income earned or realized by a corporation for a period throughout which it was resident in Canada and not a private corporation shall be deemed to be the total of", ""),
        ],
        quote="the income earned or realized by a corporation for a period throughout which it was resident in Canada and not a private corporation shall be deemed to be the total of",
        amounts=[("pre-October 2000 inclusion fraction", 1, 2), ("subsection 20(4.2) B fraction", 1, 3)],
        def_links=["ITA-248-AMT", "ITA-249-TY"],
    ),
    rule(
        "ITA-55-5C", "55(5)(c)", "55", "definition", ACT,
        "For the purposes of s. 55, the income earned or realized by a corporation for a period throughout which it was a private corporation is deemed to be its income for the period otherwise determined on the assumption that (i) no amounts were deductible by the corporation under s. 37.1 of this Act, as that section applies for taxation years that ended before 1995, or para. 20(1)(gg) of the Income Tax Act, chapter 148 of the Revised Statutes of Canada, 1952; and (ii) any amount deductible under s. 113 and included in the corporation's capital dividend account (as defined in subsection 89(1)) under para. (h) of that definition was not included in the corporation's income. 'Capital dividend account' is encoded in the closure (ITA-89-CDA).",
        conditions=[
            "the income of a corporation is being determined for a period throughout which it was a private corporation",
        ],
        overrides=[
            edge("deeming", "income of a private corporation deemed to be its income computed on the two stated assumptions", "the income earned or realized by a corporation for a period throughout which it was a private corporation is deemed to be its income for the period otherwise determined", ""),
        ],
        quote="the income earned or realized by a corporation for a period throughout which it was a private corporation is deemed to be its income for the period otherwise determined on the assumption that",
        def_links=["ITA-89-CDA"],
    ),
    rule(
        "ITA-55-5D", "55(5)(d)", "55", "definition", ACT,
        "For the purposes of s. 55, the income earned or realized by a corporation (the affiliate) for a period ending at a time when the affiliate was a foreign affiliate of another corporation is deemed to be the lesser of (i) the amount that would, if the Income Tax Regulations were read without reference to their subsection 5905(5.6), be the tax-free surplus balance (within the meaning of their subsection 5905(5.5)) of the affiliate in respect of the other corporation at that time, and (ii) the fair market value at that time of all the issued and outstanding shares of the capital stock of the affiliate. Formula: lesser(taxFreeSurplusBalance, affiliateShareFmv). 'Foreign affiliate' is encoded in ita-foreign-affiliates (ITA-95-1-FA, s. 95(1)).",
        conditions=[
            "the income of a corporation is being determined for a period ending at a time when it was a foreign affiliate of another corporation",
        ],
        overrides=[
            edge("deeming", "income of a foreign affiliate deemed to be the lesser of its tax-free surplus balance and its share fair market value", "the income earned or realized by a corporation (referred to in this paragraph as the “affiliate”) for a period ending at a time when the affiliate was a foreign affiliate of another corporation is deemed to be the lesser of", ""),
        ],
        quote="the income earned or realized by a corporation (referred to in this paragraph as the “affiliate”) for a period ending at a time when the affiliate was a foreign affiliate of another corporation is deemed to be the lesser of",
        formula={'lesser': [{'var': 'taxFreeSurplusBalance'}, {'var': 'affiliateShareFmv'}]},
        def_links=["ITA-248-AMT"],
    ),
    rule(
        "ITA-55-5E", "55(5)(e)", "55", "definition", ACT,
        "For the purposes of s. 55, in determining whether two or more persons are related to each other, in determining whether a person is at any time a specified shareholder of a corporation and in determining whether control of a corporation has been acquired by a person or group of persons, (i) a person is deemed to be dealing with another person at arm's length and not to be related to the other person if the person is the brother or sister of the other person, except where the dividend was received or paid, as part of a transaction or event or a series of transactions or events, by a corporation of which a share of the capital stock is a qualified small business corporation share or a share of the capital stock of a family farm or fishing corporation within the meaning of subsection 110.6(1); (ii) where at any time a person is related to each beneficiary (other than a registered charity) under a trust who is or may (otherwise than by reason of the death of another beneficiary under the trust) be entitled to share in the income or capital of the trust, the person and the trust are deemed to be related at that time to each other and, for this purpose, a person is deemed to be related to himself, herself or itself; (iii) a trust and a person are deemed not to be related to each other unless they are deemed by para. 55(3.2)(d) or subpara. 55(5)(e)(ii) to be related to each other or the person is a corporation that is controlled by the trust; and (iv) the Act is to be read without reference to subsection 251(3) and para. 251(5)(b). 'Qualified small business corporation share' and 'share of the capital stock of a family farm or fishing corporation' (s. 110.6(1)) and 'registered charity' (s. 248(1)) are encoded in the closure.",
        conditions=[
            "a relatedness, specified shareholder, or acquisition-of-control determination is being made for the purposes of s. 55",
        ],
        overrides=[
            edge("deeming", "siblings deemed to deal at arm's length and not to be related, outside the QSBC and family farm or fishing exception", "a person shall be deemed to be dealing with another person at arm’s length and not to be related to the other person if the person is the brother or sister of the other person", "subpara. (i)."),
            edge("deeming", "person related to every trust beneficiary deemed related to the trust", "the person and the trust shall be deemed to be related at that time to each other", "subpara. (ii)."),
            edge("deeming", "trust and person deemed not related except as provided", "a trust and a person shall be deemed not to be related to each other unless", "subpara. (iii)."),
        ],
        quote="in determining whether 2 or more persons are related to each other, in determining whether a person is at any time a specified shareholder of a corporation and in determining whether control of a corporation has been acquired by a person or group of persons, (i) a person shall be deemed to be dealing with another person at arm’s length",
        def_links=["ITA-110.6-QSBC", "ITA-110.6-FFFC", "ITA-248-RC", "ITA-248-SS", "ITA-251-2", "ITA-248-DIV", "ITA-248-SH"],
    ),
    rule(
        "ITA-55-5F", "55(5)(f)", "55", "definition", ACT,
        "For the purposes of s. 55, unless subsection 55(2.3) applies, if a corporation has received a dividend any portion of which is a taxable dividend (the taxable part), as part of a transaction or event or a series of transactions or events, (i) a portion of the dividend is deemed to be a separate taxable dividend equal to the lesser of the taxable part and the amount of the income earned or realized by any corporation, after 1971 and before the safe-income determination time for the transaction, event or series, that could reasonably be considered to contribute to the capital gain that could be realized on a disposition at fair market value, immediately before the dividend, of the share on which the dividend is received; and (ii) the amount, if any, by which the taxable part exceeds that portion is deemed to be a separate taxable dividend. Formula: lesser(taxablePart, safeIncomeAmount) for the subpara. (i) separate dividend.",
        conditions=[
            "subsection 55(2.3) does not apply and a corporation has received a dividend a portion of which is a taxable dividend, as part of a transaction, event or series",
        ],
        overrides=[
            edge("deeming", "portion of the dividend deemed to be a separate taxable dividend equal to the lesser of the taxable part and the safe-income amount", "a portion of the dividend is deemed to be a separate taxable dividend equal to the lesser of", "subpara. (i)."),
            edge("deeming", "excess of the taxable part over the subpara. (i) portion deemed to be a separate taxable dividend", "is deemed to be a separate taxable dividend", "subpara. (ii)."),
        ],
        quote="unless subsection (2.3) applies, if a corporation has received a dividend any portion of which is a taxable dividend (such a portion referred to as the taxable part in this paragraph), as part of a transaction or event or series of transactions or events (i) a portion of the dividend is deemed to be a separate taxable dividend equal to the lesser of",
        formula={'lesser': [{'var': 'taxablePart'}, {'var': 'safeIncomeAmount'}]},
        def_links=["ITA-55-1-SIDT", "ITA-89-TDIV", "ITA-248-AMT", "ITA-248-DIV"],
    ),
    rule(
        "ITA-55-6", "55(6)", "55", "definition", ACT,
        "A share (the reorganization share) is deemed, for the purposes of subsection 116(6) and the definition taxable Canadian property in subsection 248(1), to be listed on a designated stock exchange if (a) a dividend, to which subsection 55(2) does not apply because of para. 55(3)(b), is received in the course of a reorganization; (b) in contemplation of the reorganization, (i) the reorganization share is issued to a taxpayer by a public corporation in exchange for another share of that corporation (the old share) owned by the taxpayer, and (ii) the reorganization share is exchanged by the taxpayer for a share of another public corporation (the new share) in an exchange that would be a permitted exchange if the definition permitted exchange were read without reference to its para. (a) and subpara. (b)(ii); (c) immediately before the exchange, the old share is listed on a designated stock exchange and is not taxable Canadian property of the taxpayer; and (d) the new share is listed on a designated stock exchange. 'Taxable Canadian property' and 'designated stock exchange' (s. 248(1)) and 'public corporation' (s. 89(1)) are encoded in the closure.",
        conditions=[
            "the conditions in paras. (a) to (d) of subsection 55(6) are all met",
        ],
        overrides=[
            edge("deeming", "reorganization share deemed listed on a designated stock exchange for s. 116(6) and taxable Canadian property purposes", "is deemed, for the purposes of subsection 116(6) and the definition taxable Canadian property in subsection 248(1), to be listed on a designated stock exchange", ""),
        ],
        quote="Unlisted shares deemed listed (6) A share (in this subsection referred to as the “reorganization share”) is deemed, for the purposes of subsection 116(6) and the definition taxable Canadian property in subsection 248(1), to be listed on a designated stock exchange",
        def_links=["ITA-55-1-PE", "ITA-248-TCP", "ITA-248-DSE", "ITA-89-PUBCORP", "ITA-248-DIV"],
    ),
    rule(
        "ITA-248-AMT", "248(1)", "248", "definition", ACT,
        "In the Act, amount means money, rights or things expressed in terms of the amount of money or the value in terms of money of the right or thing, except that, notwithstanding para. (b) of the definition, where subsection 112(2.1), (2.2) or (2.4), s. 187.2 or 187.3 or subsection 258(3) or (5) applies to a stock dividend, the amount of the stock dividend is the greater of the amounts described in that exception, and otherwise, in the case of a stock dividend, the amount is as provided in para. (b) of the definition. Subsection 55(2.2) reads para. (b) differently for its purposes (ITA-55-2.2). Re-encoded as closure for this block.",
        conditions=[
            "an amount is being determined under the Act",
        ],
        quote="amount means money, rights or things expressed in terms of the amount of money or the value in terms of money of the right or thing",
        def_links=["ITA-248-SDIV", "ITA-89-PUC"],
    ),
    rule(
        "ITA-248-DIV", "248(1)", "248", "definition", ACT,
        "In the Act, dividend includes a stock dividend (other than a stock dividend that is paid to a corporation or to a mutual fund trust by a non-resident corporation). 'Stock dividend' and 'mutual fund trust' are encoded in the closure (ITA-248-SDIV, ITA-248-MFT); 'non-resident' is encoded in the closure (ITA-248-NR). Re-encoded as closure for this block.",
        conditions=[
            "a dividend is being identified under the Act",
        ],
        quote="dividend includes a stock dividend (other than a stock dividend that is paid to a corporation or to a mutual fund trust by a non-resident corporation",
        def_links=["ITA-248-SDIV", "ITA-248-MFT", "ITA-248-NR"],
    ),
    rule(
        "ITA-248-SDIV", "248(1)", "248", "definition", ACT,
        "In the Act, stock dividend includes any dividend (determined without reference to the definition dividend in this subsection) paid by a corporation to the extent that it is paid by the issuance of shares of any class of the capital stock of the corporation. Re-encoded as closure for this block.",
        conditions=[
            "a dividend is paid by the issuance of shares of any class of the capital stock of the paying corporation",
        ],
        quote="stock dividend includes any dividend (determined without reference to the definition dividend in this subsection) paid by a corporation to the extent that it is paid by the issuance of shares of any class of the capital stock of the corporation",
    ),
    rule(
        "ITA-248-SH", "248(1)", "248", "definition", ACT,
        "In the Act, shareholder includes a member or other person entitled to receive payment of a dividend. Re-encoded as closure for this block.",
        conditions=[
            "a shareholder is being identified under the Act",
        ],
        quote="shareholder includes a member or other person entitled to receive payment of a dividend",
        def_links=["ITA-248-DIV"],
    ),
    rule(
        "ITA-248-SS", "248(1)", "248", "definition", ACT,
        "In the Act, specified shareholder of a corporation in a taxation year means a taxpayer who owns, directly or indirectly, at any time in the year, not less than 10% of the issued shares of any class of the capital stock of the corporation or of any other corporation that is related to the corporation; and for the purposes of the definition, (a) a taxpayer is deemed to own each share of the capital stock of a corporation owned at that time by a person with whom the taxpayer does not deal at arm's length, (b) each beneficiary of a trust is deemed to own that proportion of the shares owned by the trust that the fair market value of the beneficiary's beneficial interest in the trust is of the fair market value of all beneficial interests in the trust, and the remaining deeming rules of the definition apply. Sections 55(3.2)(a), (3.3) and (3.4) read this definition differently for their purposes (ITA-55-3.2A, ITA-55-3.3, ITA-55-3.4). Re-encoded as closure for this block.",
        conditions=[
            "a taxpayer owns, directly or indirectly, at any time in the year, not less than 10% of the issued shares of any class of the capital stock of the corporation or of a related corporation",
        ],
        overrides=[
            edge("deeming", "taxpayer deemed to own shares owned by a non-arm's length person", "a taxpayer shall be deemed to own each share of the capital stock of a corporation owned at that time by a person with whom the taxpayer does not deal at arm’s length", "para. (a) of the definition."),
        ],
        quote="specified shareholder of a corporation in a taxation year means a taxpayer who owns, directly or indirectly, at any time in the year, not less than 10% of the issued shares of any class of the capital stock of the corporation",
        amounts=[("specified shareholder threshold percent", 10, 1)],
        def_links=["ITA-251-1", "ITA-251-2", "ITA-248-SH"],
    ),
    rule(
        "ITA-248-SWOC", "248(1)", "248", "definition", ACT,
        "In the Act, subsidiary wholly-owned corporation means a corporation all the issued share capital of which (except directors' qualifying shares) belongs to the corporation to which it is subsidiary. Re-encoded as closure for this block; the narrower s. 55 term 'specified wholly-owned corporation' is ITA-55-1-SWOC.",
        conditions=[
            "all the issued share capital of the corporation (except directors' qualifying shares) belongs to the corporation to which it is subsidiary",
        ],
        quote="subsidiary wholly-owned corporation means a corporation all the issued share capital of which (except directors’ qualifying shares) belongs to the corporation to which it is subsidiary",
    ),
    rule(
        "ITA-248-SCC", "248(1)", "248", "definition", ACT,
        "In the Act, subsidiary controlled corporation means a corporation more than 50% of the issued share capital of which (having full voting rights under all circumstances) belongs to the corporation to which it is subsidiary. Re-encoded as closure for this block.",
        conditions=[
            "more than 50% of the issued share capital of the corporation, having full voting rights under all circumstances, belongs to the corporation to which it is subsidiary",
        ],
        quote="subsidiary controlled corporation means a corporation more than 50% of the issued share capital of which",
        amounts=[("control share capital threshold percent", 50, 1)],
    ),
    rule(
        "ITA-248-DSE", "248(1)", "248", "definition", ACT,
        "In the Act, designated stock exchange means a stock exchange, or that part of a stock exchange, for which a designation by the Minister of Finance under s. 262 is in effect. Re-encoded as closure for this block.",
        conditions=[
            "a designation by the Minister of Finance under s. 262 is in effect for the stock exchange or part of it",
        ],
        quote="designated stock exchange means a stock exchange, or that part of a stock exchange, for which a designation by the Minister of Finance under section 262 is in effect",
    ),
    rule(
        "ITA-248-TCP", "248(1)", "248", "definition", ACT,
        "In the Act, taxable Canadian property of a taxpayer at any time in a taxation year means a property of the taxpayer that is (a) real or immovable property situated in Canada; (b) property used or held by the taxpayer in, property included in Class 14.1 of Schedule II to the Income Tax Regulations in respect of, or property described in an inventory of, a business carried on in Canada, other than the stated insurance and non-resident shipping and aircraft exceptions; (c) a share of the capital stock of a corporation (other than a mutual fund corporation) that is not listed on a designated stock exchange, an interest in a partnership, or an interest in a trust (other than a unit trust or an interest that is a specified interest in a trust), where the stated 60-month 50% derivation tests are met; (d) a share of the capital stock of a corporation that is listed on a designated stock exchange, or an interest in a partnership or trust described in para. (c), where the taxpayer, persons with whom the taxpayer did not deal at arm's length, or a combination of them owned 25% or more of the issued shares of any class of the corporation or of the interests, and the 60-month 50% derivation test is met; (e) property described by any of paras. (a) to (d) that was acquired by the taxpayer in exchange for the property in circumstances to which any of ss. 51, 85, 85.1, 86 and 87 applied; and the remaining paragraphs of the definition. Subsection 55(6) deems a reorganization share to be listed on a designated stock exchange for the purposes of this definition (ITA-55-6). The paragraph-level derivation tests are prose debt: they are totals over a 60-month window that the Expr type cannot state. Re-encoded as closure for this block.",
        conditions=[
            "the property falls within one of the paragraphs of the definition at that time",
        ],
        quote="taxable Canadian property of a taxpayer at any time in a taxation year means a property of the taxpayer that is (a) real or immovable property situated in Canada",
        def_links=["ITA-248-DSE", "ITA-248-MFC", "ITA-248-MFT", "ITA-248-NR"],
    ),
    rule(
        "ITA-248-CS", "248(1)", "248", "definition", ACT,
        "In the Act, common share means a share the holder of which is not precluded on the reduction or redemption of the capital stock from participating in the assets of the corporation beyond the amount paid up on that share plus a fixed premium and a defined rate of dividend. Re-encoded as closure for this block.",
        conditions=[
            "the holder of the share is not precluded on a reduction or redemption of the capital stock from participating in the corporation's assets beyond the amount paid up on the share plus a fixed premium and a defined rate of dividend",
        ],
        quote="common share means a share the holder of which is not precluded on the reduction or redemption of the capital stock from participating in the assets of the corporation beyond the amount paid up on that share",
        def_links=["ITA-248-DIV", "ITA-248-AMT"],
    ),
    rule(
        "ITA-248-GFS", "248(1)", "248", "definition", ACT,
        "In the Act, grandfathered share means (a) a share of the capital stock of a corporation issued after 8:00 p.m. Eastern Daylight Saving Time, June 18, 1987 pursuant to an agreement in writing entered into before that time; (b) a share of the capital stock of a corporation issued after that time and before 1988 as part of a distribution to the public made in accordance with the terms of a prospectus, preliminary prospectus, registration statement, offering memorandum or notice filed before that time with a public authority pursuant to the securities legislation of a province and, where required by that legislation, accepted for filing by that authority; and the remaining paragraphs of the definition. Re-encoded as closure for this block.",
        conditions=[
            "the share falls within one of the paragraphs of the definition",
        ],
        quote="grandfathered share means (a) a share of the capital stock of a corporation issued after 8:00 p.m. Eastern Daylight Saving Time, June 18, 1987",
        def_links=["ITA-248-DSE"],
    ),
    rule(
        "ITA-248-PT", "248(1)", "248", "definition", ACT,
        "In the Act, personal trust means a trust (other than a trust that is, or was at any time after 1999, a unit trust) that is (a) a graduated rate estate, or (b) a trust in which no beneficial interest was acquired for consideration payable directly or indirectly to the trust or to any person or partnership that has made a contribution to the trust by way of transfer, assignment or other disposition of property. 'Graduated rate estate' is encoded in the closure (ITA-248-GRE). Re-encoded as closure for this block.",
        conditions=[
            "the trust is not a unit trust and is a graduated rate estate, or no beneficial interest in it was acquired for consideration payable to the trust or a contributor",
        ],
        quote="personal trust means a trust (other than a trust that is, or was at any time after 1999, a unit trust) that is (a) a graduated rate estate",
        def_links=["ITA-248-GRE"],
    ),
    rule(
        "ITA-248-NR", "248(1)", "248", "definition", ACT,
        "In the Act, non-resident means not resident in Canada. Re-encoded as closure for this block.",
        conditions=[
            "the person is not resident in Canada",
        ],
        quote="non-resident means not resident in Canada",
    ),
    rule(
        "ITA-248-RC", "248(1)", "248", "definition", ACT,
        "In the Act, registered charity at any time means (a) a charitable organization, private foundation or public foundation, within the meanings assigned by subsection 149.1(1), that is resident in Canada and was either created or established in Canada; or (b) a branch, section, parish, congregation or other division of such an organization or foundation that receives donations on its own behalf and meets the remaining conditions of the definition. Re-encoded as closure for this block.",
        conditions=[
            "the organization or foundation is resident in Canada, was created or established in Canada, and is registered, or the entity is a qualifying division of one",
        ],
        quote="registered charity at any time means (a) a charitable organization, private foundation or public foundation, within the meanings assigned by subsection 149.1(1)",
        def_links=["ITA-248-NR"],
    ),
    rule(
        "ITA-248-GRE", "248(1)", "248", "definition", ACT,
        "In the Act, graduated rate estate, of an individual at any time, means the estate that arose on and as a consequence of the individual's death if (a) that time is no more than 36 months after the death, (b) the estate is at that time a testamentary trust, (c) the individual's Social Insurance Number (or acceptable substitute information) is provided in the estate's return of income under Part I for its first taxation year that ends after 2015, (d) the estate designates itself as the individual's graduated rate estate in that return, and (e) no other estate designates itself as the individual's graduated rate estate. Re-encoded as closure for this block.",
        conditions=[
            "the conditions in paras. (a) to (e) of the definition are met",
        ],
        quote="graduated rate estate , of an individual at any time, means the estate that arose on and as a consequence of the individual’s death if (a) that time is no more than 36 months after the death",
        amounts=[("graduated rate estate window in months", 36, 1)],
        def_links=["ITA-249-TY"],
    ),
    rule(
        "ITA-248-MFC", "248(1)", "248", "definition", ACT,
        "In the Act, mutual fund corporation has the meaning assigned by subsection 131(8). Re-encoded as closure for this block; the s. 131(8) meaning itself is a named gap, outside this block's closure.",
        conditions=[
            "the corporation has the meaning assigned by subsection 131(8)",
        ],
        quote="mutual fund corporation has the meaning assigned by subsection 131(8)",
    ),
    rule(
        "ITA-248-MFT", "248(1)", "248", "definition", ACT,
        "In the Act, mutual fund trust has the meaning assigned by subsection 132(6). Re-encoded as closure for this block; the s. 132(6) meaning itself is a named gap, outside this block's closure.",
        conditions=[
            "the trust has the meaning assigned by subsection 132(6)",
        ],
        quote="mutual fund trust has the meaning assigned by subsection 132(6)",
    ),
    rule(
        "ITA-89-TDIV", "89(1)", "89", "definition", ACT,
        "In the Act, taxable dividend means a dividend other than (a) a dividend in respect of which the corporation paying the dividend has elected in accordance with subsection 83(1) as it read prior to 1979 or in accordance with subsection 83(2), and (b) a qualifying dividend paid by a public corporation to shareholders of a prescribed class of tax-deferred preferred shares of the corporation within the meaning of the definition that follows it in subsection 89(1). Re-encoded as closure for this block.",
        conditions=[
            "the dividend is not a dividend described in para. (a) or (b) of the definition",
        ],
        quote="taxable dividend means a dividend other than (a) a dividend in respect of which the corporation paying the dividend has elected",
        def_links=["ITA-248-DIV", "ITA-89-PUBCORP", "ITA-248-SH"],
    ),
    rule(
        "ITA-89-PUC", "89(1)", "89", "definition", ACT,
        "In the Act, paid-up capital at any particular time means, (a) in respect of a share of any class of the capital stock of a corporation, the paid-up capital at that time in respect of the class of shares of the capital stock of the corporation to which that share belongs, computed in accordance with the provisions of the Act as they applied in respect of shares issued before that time and as otherwise described in the definition; and (b) in respect of a class of shares of the capital stock of a corporation, the paid-up capital in respect of that class at the particular time, computed as described in the definition, including the stated adjustments for shares issued on amalgamations, windings-up and other events. Several branches of the computation are expressed in the definition as the amount, if any, by which one stated total exceeds another. The computation detail is prose debt: the definition is a multi-branch historical computation that the Expr type cannot state. Re-encoded as closure for this block.",
        conditions=[
            "paid-up capital is being computed at a particular time in respect of a share or a class of shares",
        ],
        quote="paid-up capital at any particular time means, (a) in respect of a share of any class of the capital stock of a corporation",
        def_links=["ITA-248-AMT"],
    ),
    rule(
        "ITA-89-CDA", "89(1)", "89", "definition", ACT,
        "In the Act, capital dividend account of a corporation at any particular time means the amount, if any, by which the total of the amounts described in paras. (a) to (h) of the definition (including the non-taxable portion of capital gains net of capital losses, amounts received on life insurance policies, capital dividends received, and the other listed amounts) exceeds the total of the capital dividends paid and the other amounts described in the definition. Formula prose debt: the account is a running total of many components over the corporation's history, which the Expr type cannot state; the components are named in this statement. Re-encoded as closure for this block.",
        conditions=[
            "the capital dividend account is being computed at a particular time for a corporation",
        ],
        quote="capital dividend account of a corporation at any particular time means the amount, if any, by which the total of",
        def_links=["ITA-248-DIV", "ITA-89-PUC", "ITA-89-TDIV", "ITA-248-AMT", "ITA-248-MFC", "ITA-248-NR", "ITA-248-SH", "ITA-249-TY"],
    ),
    rule(
        "ITA-89-PUBCORP", "89(1)", "89", "definition", ACT,
        "In the Act, public corporation at any particular time means (a) a corporation that is resident in Canada at the particular time if at that time a class of shares of the capital stock of the corporation is listed on a designated stock exchange in Canada; (b) a corporation (other than a prescribed labour-sponsored venture capital corporation) that is resident in Canada at the particular time if, after June 18, 1971 and before the particular time, it elected in prescribed manner to be a public corporation and has not revoked the election or otherwise ceased to be one as described in the definition; and (c) a corporation that is resident in Canada at the particular time if it is designated by the Minister to be a public corporation as described in the definition. Re-encoded as closure for this block.",
        conditions=[
            "the corporation is resident in Canada at the particular time and falls within one of paras. (a) to (c) of the definition",
        ],
        quote="public corporation at any particular time means (a) a corporation that is resident in Canada at the particular time",
        def_links=["ITA-248-DSE", "ITA-248-SH", "ITA-249-TY"],
    ),
    rule(
        "ITA-66-FTS", "66(15)", "66", "definition", ACT,
        "In s. 66, flow-through share means a share (other than a prescribed share) of the capital stock of a principal-business corporation, or a right (other than a prescribed right) to acquire such a share, issued to a person under an agreement in writing made between the person and the corporation under which the corporation, for consideration that does not include property to be exchanged or transferred by the person under the agreement in circumstances to which any of ss. 51, 85, 85.1, 86 and 87 applies, agrees to incur Canadian exploration expense, Canadian development expense or other listed resource amounts in the stated period and to renounce such amounts to the person, as described in the definition. Re-encoded as closure for this block; 'principal-business corporation' in the same subsection is a named gap.",
        conditions=[
            "the share or right is issued by a principal-business corporation under a written agreement with the stated renunciation undertakings",
        ],
        quote="flow-through share means a share (other than a prescribed share) of the capital stock of a principal-business corporation",
        def_links=["ITA-248-AMT"],
    ),
    rule(
        "ITA-249-TY", "249(1)", "249", "definition", ACT,
        "In the Act, except as expressly otherwise provided, a taxation year is (a) in the case of a corporation or Canadian resident partnership, a fiscal period; (b) in the case of a graduated rate estate, the period for which the accounts of the estate are made up for purposes of assessment under the Act; and (c) in any other case, a calendar year. Re-encoded as closure for this block.",
        conditions=[
            "a taxation year is being determined for a corporation, a Canadian resident partnership, a graduated rate estate, or any other person",
        ],
        quote="a taxation year is (a) in the case of a corporation or Canadian resident partnership, a fiscal period",
        def_links=["ITA-248-GRE"],
    ),
    rule(
        "ITA-251-1", "251(1)", "251", "definition", ACT,
        "For the purposes of the Act, (a) related persons are deemed not to deal with each other at arm's length; (b) a taxpayer and a personal trust (other than a trust described in any of paras. (a) to (e.1) and (h) of the definition trust in subsection 108(1)) are deemed not to deal with each other at arm's length if the taxpayer, or any person not dealing at arm's length with the taxpayer, would be beneficially interested in the trust if subsection 248(25) were read without reference to subclauses 248(25)(b)(iii)(A)(II) to (IV); and (c) in any other case, it is a question of fact whether persons not related to each other are, at a particular time, dealing with each other at arm's length. Subsection 55(5)(e)(iv) reads the Act without reference to subsection 251(3) and para. 251(5)(b) for its purposes. Re-encoded as closure for this block.",
        conditions=[
            "an arm's length determination is being made between related persons, a taxpayer and a personal trust, or other persons",
        ],
        overrides=[
            edge("deeming", "related persons deemed not to deal with each other at arm's length", "related persons shall be deemed not to deal with each other at arm’s length", "para. (a)."),
            edge("deeming", "taxpayer and personal trust deemed not to deal with each other at arm's length", "are deemed not to deal with each other at arm’s length if the taxpayer", "para. (b), where the taxpayer or a non-arm's length person would be beneficially interested in the trust on the stated reading of subsection 248(25)."),
        ],
        quote="related persons shall be deemed not to deal with each other at arm’s length",
        def_links=["ITA-251-2", "ITA-248-PT"],
    ),
    rule(
        "ITA-251-2", "251(2)", "251", "definition", ACT,
        "For the purpose of the Act, related persons, or persons related to each other, are (a) individuals connected by blood relationship, marriage or common-law partnership or adoption; (b) a corporation and a person who controls the corporation, if it is controlled by one person, a person who is a member of a related group that controls the corporation, or any person related to such a person; and (c) any two corporations that are controlled by the same person or group of persons, or whose controllers are related as described in subparas. (c)(ii) to (vi) of the subsection. Subsections 251(3) and (3.1) deem further relations (ITA-251-3). Subsection 55(4) deems persons not to be related where relation was created to avoid s. 55(2) (ITA-55-4), and s. 55(5)(e) adjusts relatedness determinations for s. 55 (ITA-55-5E). Re-encoded as closure for this block.",
        conditions=[
            "a relatedness determination is being made under one of paras. (a) to (c) of subsection 251(2)",
        ],
        quote="related persons , or persons related to each other, are (a) individuals connected by blood relationship, marriage or common-law partnership or adoption",
        def_links=["ITA-251-1"],
    ),
    rule(
        "ITA-251-3", "251(3)", "251", "definition", ACT,
        "Where two corporations are related to the same corporation within the meaning of subsection 251(2), they are, for the purposes of subsections 251(1) and (2), deemed to be related to each other. Subsection 55(5)(e)(iv) reads the Act without reference to this subsection for the purposes of s. 55. Re-encoded as closure for this block.",
        conditions=[
            "two corporations are related to the same corporation within the meaning of subsection 251(2)",
        ],
        overrides=[
            edge("deeming", "two corporations related to the same corporation deemed related to each other", "they shall, for the purposes of subsections 251(1) and 251(2), be deemed to be related to each other", ""),
        ],
        quote="Corporations related through a third corporation (3) Where two corporations are related to the same corporation within the meaning of subsection 251(2)",
        def_links=["ITA-251-2"],
    ),
    rule(
        "ITA-110.6-QSBC", "110.6(1)", "110.6", "definition", ACT,
        "In s. 110.6, qualified small business corporation share of an individual (other than a trust that is not a personal trust) at any time (the determination time) means a share of the capital stock of a corporation that (a) at the determination time, is a share of the capital stock of a small business corporation owned by the individual, the individual's spouse or common-law partner or a partnership related to the individual; (b) throughout the 24 months immediately preceding the determination time, was not owned by anyone other than the individual or a person or partnership related to the individual; and (c) throughout that part of the 24 months immediately preceding the determination time during which the share was owned by the individual or a related person or partnership, meets the asset-use tests described in para. (c) of the definition, including the more-than-50% fair market value test for the corporation and any connected corporation. 'Small business corporation' in subsection 248(1) is a named gap in this closure. Re-encoded as closure for this block.",
        conditions=[
            "the conditions in paras. (a) to (c) of the definition are met at the determination time",
        ],
        overrides=[
            edge("deeming", "connected corporation deemed to own shares owned by corporations it controls for the QSBC asset test", "the other corporation shall be deemed to own the shares of the capital stock of any corporation", "the connected-corporation deeming inside para. (c) of the definition."),
            edge("deeming", "shares deemed owned by the connected corporation under the same deeming", "are deemed by this subparagraph to be owned by the other corporation", "the same para. (c) deeming, second occurrence."),
        ],
        quote="qualified small business corporation share of an individual (other than a trust that is not a personal trust) at any time (in this definition referred to as the “determination time”) means a share of the capital stock of a corporation that,",
        amounts=[("holding period in months", 24, 1), ("asset FMV threshold percent", 50, 1)],
        def_links=["ITA-248-PT", "ITA-251-2"],
    ),
    rule(
        "ITA-110.6-FFFC", "110.6(1)", "110.6", "definition", ACT,
        "In s. 110.6, share of the capital stock of a family farm or fishing corporation, of an individual (other than a trust that is not a personal trust) at any time, means a share of the capital stock of a corporation owned by the individual at that time if (a) throughout any 24-month period ending before that time, more than 50% of the fair market value of the property owned by the corporation was attributable to property used principally in the course of carrying on a farming or fishing business in Canada in which the individual, a beneficiary referred to in the definition, or a spouse or common-law partner, child or parent of the individual or of such a beneficiary was actively engaged on a regular and continuous basis, or to the other property described in para. (a); and (b) the remaining conditions of the definition are met. Re-encoded as closure for this block.",
        conditions=[
            "the conditions in paras. (a) and (b) of the definition are met",
        ],
        quote="share of the capital stock of a family farm or fishing corporation , of an individual (other than a trust that is not a personal trust) at any time, means a share of the capital stock of a corporation owned by the individual at that time",
        amounts=[("holding period in months", 24, 1), ("asset FMV threshold percent", 50, 1)],
        def_links=["ITA-248-PT"],
    ),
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


COMBOS = [
    ("ITA-55-2", "55(2.1)", "notwithstanding"),
    ("ITA-55-2.1", "55(2)", "subjectTo"),
    ("ITA-55-2.3", "55(2.4)", "subjectTo"),
    ("ITA-55-2.4", "55(2.3)", "subjectTo"),
    ("ITA-55-2.5", "55(2.1)", "exception"),
    ("ITA-55-3A", "55(2)", "exception"),
    ("ITA-55-3B", "55(2)", "exception"),
    ("ITA-55-3.01A", "55(3)(a)", "exception"),
    ("ITA-55-3.1A", "55(3)(b)", "notwithstanding"),
    ("ITA-55-3.2A", "55(3.1)(b)", "exception"),
    ("ITA-55-3.2F", "55(3.2)(e)", "exception"),
    ("ITA-55-3.3", "55(3.1)(b)", "exception"),
    ("ITA-55-3.5", "55(3.1)(c)", "exception"),
    ("ITA-55-3.5", "55(3.1)(d)", "exception"),
    ("ITA-55-3.02", "55(1)", "exception"),
]


EVALUATOR = r'''
/-- Whole dollars (or whole counts) as an amount, for golden cases. -/
def d (n : Int) : Amount := Amount.ofInt n

/-- A rule's formula, or zero where the rule does not compute. -/
def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit (d 0))

/-- s. 54 "exemption threshold": excess(etA, etB): the text's bare
    A - B, floored at nil by s. 257 in application. -/
def exemptionThreshold (a b : Amount) : Amount :=
  evalExpr [("etA", a), ("etB", b)] (ruleFormula rule_ITA_54_ET)

/-- s. 55(1) "distribution": distA x distRatio, distRatio = B/C
    supplied as one exact proportion. -/
def distributionAmount (a ratio : Amount) : Amount :=
  evalExpr [("distA", a), ("distRatio", ratio)] (ruleFormula rule_ITA_55_1_DIST)

/-- s. 55(1) "permitted exchange" subpara. (b)(iii):
    (peA x peRatio) + peD, peRatio = B/C supplied. -/
def permittedExchangeAmount (a ratio dAmt : Amount) : Amount :=
  evalExpr [("peA", a), ("peRatio", ratio), ("peD", dAmt)]
    (ruleFormula rule_ITA_55_1_PE)

/-- s. 55(2.2): the amount of a stock dividend under the read-in
    para. (b) of the s. 248(1) definition "amount":
    greater(pucIncrease, stockDivShareFmv). -/
def stockDividendAmount (puc fmv : Amount) : Amount :=
  evalExpr [("pucIncrease", puc), ("stockDivShareFmv", fmv)]
    (ruleFormula rule_ITA_55_2_2)

/-- s. 55(5)(d): lesser(taxFreeSurplusBalance, affiliateShareFmv). -/
def affiliateIncome (surplus fmv : Amount) : Amount :=
  evalExpr [("taxFreeSurplusBalance", surplus), ("affiliateShareFmv", fmv)]
    (ruleFormula rule_ITA_55_5D)

/-- s. 55(5)(f)(i): lesser(taxablePart, safeIncomeAmount). -/
def separateTaxableDividend (part safe : Amount) : Amount :=
  evalExpr [("taxablePart", part), ("safeIncomeAmount", safe)]
    (ruleFormula rule_ITA_55_5F)
'''

# Hand-worked fact patterns computed from the statutory text before
# drafting (golden cases G1 to G6).
GOLDEN = [
    # G1: s. 54 exemption threshold, A - B.
    ("golden_g1_threshold_positive",
     "amountEq (exemptionThreshold (d 100000) (d 30000)) (d 70000) = true"),
    ("golden_g1_threshold_zero_b",
     "amountEq (exemptionThreshold (d 45000) (d 0)) (d 45000) = true"),
    # G2: s. 55(1) distribution, A x B/C with B/C = 1/4.
    ("golden_g2_distribution_quarter",
     "amountEq (distributionAmount (d 100000) ⟨1, 4⟩) (d 25000) = true"),
    ("golden_g2_distribution_full",
     "amountEq (distributionAmount (d 80000) ⟨1, 1⟩) (d 80000) = true"),
    # G3: s. 55(1) permitted exchange (b)(iii), (A x B/C) + D.
    ("golden_g3_permitted_exchange",
     "amountEq (permittedExchangeAmount (d 80000) ⟨1, 2⟩ (d 10000)) (d 50000) = true"),
    # G4: s. 55(2.2) stock dividend amount, greater of the two limbs.
    ("golden_g4_stock_dividend_fmv_binds",
     "amountEq (stockDividendAmount (d 40000) (d 65000)) (d 65000) = true"),
    ("golden_g4_stock_dividend_puc_binds",
     "amountEq (stockDividendAmount (d 90000) (d 65000)) (d 90000) = true"),
    # G5: s. 55(5)(d) affiliate income, lesser of the two limbs.
    ("golden_g5_affiliate_surplus_binds",
     "amountEq (affiliateIncome (d 90000) (d 120000)) (d 90000) = true"),
    ("golden_g5_affiliate_fmv_binds",
     "amountEq (affiliateIncome (d 150000) (d 120000)) (d 120000) = true"),
    # G6: s. 55(5)(f)(i) separate taxable dividend, lesser of the two.
    ("golden_g6_separate_dividend_safe_income_binds",
     "amountEq (separateTaxableDividend (d 50000) (d 30000)) (d 30000) = true"),
    ("golden_g6_separate_dividend_part_binds",
     "amountEq (separateTaxableDividend (d 20000) (d 30000)) (d 20000) = true"),
]

INTERACTIONS = [
    ("combo_threshold_never_exceeds_a",
     "amountLe (exemptionThreshold (d 100000) (d 30000)) (d 100000) = true"),
    ("combo_separate_dividend_never_exceeds_taxable_part",
     "amountLe (separateTaxableDividend (d 50000) (d 30000)) (d 50000) = true"),
]


CGD_FACTS = {
    "acquisitionOnDistributionExchangeOrRedemption",
    "allShareCapitalBelongsToParent",
    "allSharesHeldByPublicCorpOrItsSwoc",
    "applying55_2StockDividendAmount",
    "applying55_2_1b_ii_A",
    "applying55_3_1b",
    "applying55_3_1cOrD",
    "applying55_3a",
    "computingCapitalDividendAccount",
    "computingPaidUpCapital",
    "computingThresholdAtParticularTime",
    "considerationIncludedCorpShares",
    "controlAcquiredSolelyByIncorporationOrDirectorQualifyingShares",
    "corpFormedByAmalgamation",
    "corpHas131_8MutualFundMeaning",
    "corpMeetsPublicCorporationTest",
    "corpReceivedDividendWithTaxablePart",
    "corpShareholderAndSpecifiedShareholderDuringSeries",
    "dealsAtArmsLengthThroughoutSeries",
    "determiningAmountUnderAct",
    "determiningArmsLength",
    "determiningRelatedPersons",
    "determiningSafeIncomeTimeForSeries",
    "determiningTaxationYear",
    "disposedAllOrSubstantiallyAllBusinessAssets",
    "dividendExceedsSafeIncomeAmount",
    "dividendFromUnrelatedDistributingCorp",
    "dividendInButterflyReorganization",
    "dividendNotWithinTaxableDividendExclusions",
    "dividendOn84_2Or3Redemption",
    "dividendOnPermittedRedemptionOrWindingUp",
    "dividendPaidByShareIssuance",
    "dividendRecipientCorpResidentInCanada",
    "dividendToUnrelatedDistributingCorp",
    "eachTransfereeReceivesProportionalTypeProperty",
    "entitledToDeduction112Or138",
    "entityMeetsRegisteredCharityTest",
    "exchangeUnder51_1Or86_1NoControlAcquired",
    "fffcShareConditionsMet",
    "graduatedRateEstateConditionsMet",
    "identifyingDividendUnderAct",
    "identifyingShareholderUnderAct",
    "incomePeriodForeignAffiliate",
    "incomePeriodPrivateCorp",
    "incomePeriodResidentNonPrivateCorp",
    "increaseFromMoneyShareIssueRedeemedBeforeDividend",
    "mainPurposeToCreateRelationOrControlToAvoid55_2",
    "ministerOfFinanceDesignationInEffect",
    "moreThan50PercentShareCapitalBelongsToParent",
    "noUnrelatedPersonEvents55_3a",
    "nonResidentGainNotInCanadianTaxableIncome",
    "ownsAtLeast10PercentOfClass",
    "participantExchangeInContemplationOfDistribution",
    "partnershipAssetTestMet",
    "personNotResidentInCanada",
    "propertyBecameDistributingCorpPropertyOutsideListedRoutes",
    "propertyIsCapitalProperty",
    "propertyIsShareTrustPartnershipOrOption",
    "propertyWithinTcpParagraphs",
    "purposeOrResultTest55_2_1bMet",
    "qsbcShareConditionsMet",
    "qualifiedPersonParasAToFMet",
    "recipientHoldsShareReceivingStockDividend",
    "redemptionDescribedInPermittedRedemptionParas",
    "relatednessDeterminationFor55",
    "s55_2AppliesUnder2_1",
    "s55_2DividendReceivedInSeries",
    "s55_2WouldApplyWithout2_1c",
    "s55_2_3Applies",
    "s55_2_4AppliesToStockDividend",
    "s55_3_01gConditionsMet",
    "s55_3_1bEventOccurs",
    "s55_6ParasAToDMet",
    "s88_1WindingUpOccurred",
    "s88_1WindingUpOr87_11AmalgamationOfSwoc",
    "shareAcquiredFromPersonalTrustForCapitalInterest",
    "shareAcquiredInContemplationOfDistributionNotExcepted",
    "shareIssuedUnderFlowThroughAgreement",
    "shareOrRightIsFlowThroughShare",
    "shareParticipatesBeyondPaidUpPlusPremium",
    "shareRedeemedOnStatutoryDissentRight",
    "shareRedeemedOrCancelledOutsideDescribedAmalgamation",
    "shareWithinGrandfatheredParagraphs",
    "specifiedClassParasAToDMet",
    "specifiedCorpParasAToDMet",
    "specifiedShareholderTestFor3_1bOr3_2h",
    "specifiedShareholderTestForQualifiedPersonOr3_1b",
    "stockDivFmvExceedsPucIncrease",
    "transferBySpecifiedCorpToAcquiror",
    "transferOfCorpPropertyToTransferees",
    "trustHas132_6MutualFundMeaning",
    "trustMeetsPersonalTrustTest",
    "twoCorpsRelatedToSameCorp",
    "unrelatedAcquisitionsExceed10PercentOfDistribution",
    "unrelatedAcquisitionsExceed10PercentOfRetainedProperty",
}


def cf(x):
    return {"hasFact": x}


def cand(a, b):
    return {"and": [a, b]}


def cor(a, b):
    return {"or": [a, b]}


def cnot(a):
    return {"not": a}


def call(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = cand(res, x)
    return res


def cany(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = cor(res, x)
    return res


def cond_repr(c):
    (k, v), = c.items()
    if k == "hasFact":
        return f'cf({json.dumps(v)})'
    if k == "not":
        return f"cnot({cond_repr(v)})"
    a, b = v
    fn = "cand" if k == "and" else "cor"
    return f"{fn}({cond_repr(a)}, {cond_repr(b)})"


# Stage 4a typed CgDefCond predicates for every conditional rule.
CGD_CONDS = {
    "ITA-54-ET": cand(cf("computingThresholdAtParticularTime"), cf("partnershipAssetTestMet")),
    "ITA-54-FTSCP": cor(cf("shareOrRightIsFlowThroughShare"), cf("partnershipAssetTestMet")),
    "ITA-54-FSD": cf("computingThresholdAtParticularTime"),
    "ITA-54-SP": cand(cf("propertyIsCapitalProperty"), cf("propertyIsShareTrustPartnershipOrOption")),
    "ITA-54.2": cand(cf("disposedAllOrSubstantiallyAllBusinessAssets"), cf("considerationIncludedCorpShares")),
    "ITA-55-1-DIST": cand(cf("transferOfCorpPropertyToTransferees"), cf("eachTransfereeReceivesProportionalTypeProperty")),
    "ITA-55-1-PA": cf("acquisitionOnDistributionExchangeOrRedemption"),
    "ITA-55-1-PE": cor(cf("exchangeUnder51_1Or86_1NoControlAcquired"), cf("participantExchangeInContemplationOfDistribution")),
    "ITA-55-1-PR": cf("redemptionDescribedInPermittedRedemptionParas"),
    "ITA-55-1-QP": cand(cf("dealsAtArmsLengthThroughoutSeries"), cf("qualifiedPersonParasAToFMet")),
    "ITA-55-1-SIDT": cf("determiningSafeIncomeTimeForSeries"),
    "ITA-55-1-SPECCLASS": cf("specifiedClassParasAToDMet"),
    "ITA-55-1-SPECCORP": cf("specifiedCorpParasAToDMet"),
    "ITA-55-1-SWOC": cf("allSharesHeldByPublicCorpOrItsSwoc"),
    "ITA-55-2": cf("s55_2AppliesUnder2_1"),
    "ITA-55-2.1": cand(cand(cand(cf("dividendRecipientCorpResidentInCanada"), cf("entitledToDeduction112Or138")), cf("purposeOrResultTest55_2_1bMet")), cf("dividendExceedsSafeIncomeAmount")),
    "ITA-55-2.2": cf("applying55_2StockDividendAmount"),
    "ITA-55-2.3": cf("s55_2_4AppliesToStockDividend"),
    "ITA-55-2.4": cand(cand(cf("recipientHoldsShareReceivingStockDividend"), cf("stockDivFmvExceedsPucIncrease")), cf("s55_2WouldApplyWithout2_1c")),
    "ITA-55-2.5": cf("applying55_2_1b_ii_A"),
    "ITA-55-3A": cand(cf("dividendOn84_2Or3Redemption"), cf("noUnrelatedPersonEvents55_3a")),
    "ITA-55-3B": cand(cf("dividendInButterflyReorganization"), cf("dividendOnPermittedRedemptionOrWindingUp")),
    "ITA-55-3.01A": cf("applying55_3a"),
    "ITA-55-3.01B": cand(cf("applying55_3a"), cf("corpFormedByAmalgamation")),
    "ITA-55-3.01C": cand(cf("applying55_3a"), cf("s88_1WindingUpOccurred")),
    "ITA-55-3.01D": cf("applying55_3a"),
    "ITA-55-3.01E": cf("nonResidentGainNotInCanadianTaxableIncome"),
    "ITA-55-3.01F": cf("increaseFromMoneyShareIssueRedeemedBeforeDividend"),
    "ITA-55-3.01G": cf("s55_3_01gConditionsMet"),
    "ITA-55-3.01H": cf("s88_1WindingUpOr87_11AmalgamationOfSwoc"),
    "ITA-55-3.02": cf("transferBySpecifiedCorpToAcquiror"),
    "ITA-55-3.1A": cf("propertyBecameDistributingCorpPropertyOutsideListedRoutes"),
    "ITA-55-3.1B": cf("s55_3_1bEventOccurs"),
    "ITA-55-3.1C": cand(cf("dividendFromUnrelatedDistributingCorp"), cf("unrelatedAcquisitionsExceed10PercentOfDistribution")),
    "ITA-55-3.1D": cand(cf("dividendToUnrelatedDistributingCorp"), cf("unrelatedAcquisitionsExceed10PercentOfRetainedProperty")),
    "ITA-55-3.2A": cf("applying55_3_1b"),
    "ITA-55-3.2B": cand(cf("applying55_3_1b"), cf("corpFormedByAmalgamation")),
    "ITA-55-3.2C": cf("shareAcquiredInContemplationOfDistributionNotExcepted"),
    "ITA-55-3.2D": cf("shareAcquiredFromPersonalTrustForCapitalInterest"),
    "ITA-55-3.2E": cf("shareRedeemedOrCancelledOutsideDescribedAmalgamation"),
    "ITA-55-3.2F": cf("shareRedeemedOnStatutoryDissentRight"),
    "ITA-55-3.2G": cf("controlAcquiredSolelyByIncorporationOrDirectorQualifyingShares"),
    "ITA-55-3.2H": cf("corpShareholderAndSpecifiedShareholderDuringSeries"),
    "ITA-55-3.3": cf("specifiedShareholderTestFor3_1bOr3_2h"),
    "ITA-55-3.4": cf("specifiedShareholderTestForQualifiedPersonOr3_1b"),
    "ITA-55-3.5": cand(cf("applying55_3_1cOrD"), cf("corpFormedByAmalgamation")),
    "ITA-55-4": cf("mainPurposeToCreateRelationOrControlToAvoid55_2"),
    "ITA-55-5A": cf("s55_2DividendReceivedInSeries"),
    "ITA-55-5B": cf("incomePeriodResidentNonPrivateCorp"),
    "ITA-55-5C": cf("incomePeriodPrivateCorp"),
    "ITA-55-5D": cf("incomePeriodForeignAffiliate"),
    "ITA-55-5E": cf("relatednessDeterminationFor55"),
    "ITA-55-5F": cand(cnot(cf("s55_2_3Applies")), cf("corpReceivedDividendWithTaxablePart")),
    "ITA-55-6": cf("s55_6ParasAToDMet"),
    "ITA-248-AMT": cf("determiningAmountUnderAct"),
    "ITA-248-DIV": cf("identifyingDividendUnderAct"),
    "ITA-248-SDIV": cf("dividendPaidByShareIssuance"),
    "ITA-248-SH": cf("identifyingShareholderUnderAct"),
    "ITA-248-SS": cf("ownsAtLeast10PercentOfClass"),
    "ITA-248-SWOC": cf("allShareCapitalBelongsToParent"),
    "ITA-248-SCC": cf("moreThan50PercentShareCapitalBelongsToParent"),
    "ITA-248-DSE": cf("ministerOfFinanceDesignationInEffect"),
    "ITA-248-TCP": cf("propertyWithinTcpParagraphs"),
    "ITA-248-CS": cf("shareParticipatesBeyondPaidUpPlusPremium"),
    "ITA-248-GFS": cf("shareWithinGrandfatheredParagraphs"),
    "ITA-248-PT": cf("trustMeetsPersonalTrustTest"),
    "ITA-248-NR": cf("personNotResidentInCanada"),
    "ITA-248-RC": cf("entityMeetsRegisteredCharityTest"),
    "ITA-248-GRE": cf("graduatedRateEstateConditionsMet"),
    "ITA-248-MFC": cf("corpHas131_8MutualFundMeaning"),
    "ITA-248-MFT": cf("trustHas132_6MutualFundMeaning"),
    "ITA-89-TDIV": cf("dividendNotWithinTaxableDividendExclusions"),
    "ITA-89-PUC": cf("computingPaidUpCapital"),
    "ITA-89-CDA": cf("computingCapitalDividendAccount"),
    "ITA-89-PUBCORP": cf("corpMeetsPublicCorporationTest"),
    "ITA-66-FTS": cf("shareIssuedUnderFlowThroughAgreement"),
    "ITA-249-TY": cf("determiningTaxationYear"),
    "ITA-251-1": cf("determiningArmsLength"),
    "ITA-251-2": cf("determiningRelatedPersons"),
    "ITA-251-3": cf("twoCorpsRelatedToSameCorp"),
    "ITA-110.6-QSBC": cf("qsbcShareConditionsMet"),
    "ITA-110.6-FFFC": cf("fffcShareConditionsMet"),
}


COND_CASES = [
    ("cond_ita_54_et_true", "evalRuleCgDefCond rule_ITA_54_ET { facts := [.computingThresholdAtParticularTime, .partnershipAssetTestMet] } = true"),
    ("cond_ita_54_et_false", "evalRuleCgDefCond rule_ITA_54_ET { facts := [] } = false"),
    ("cond_ita_54_ftscp_true", "evalRuleCgDefCond rule_ITA_54_FTSCP { facts := [.partnershipAssetTestMet] } = true"),
    ("cond_ita_54_ftscp_false", "evalRuleCgDefCond rule_ITA_54_FTSCP { facts := [] } = false"),
    ("cond_ita_54_fsd_true", "evalRuleCgDefCond rule_ITA_54_FSD { facts := [.computingThresholdAtParticularTime] } = true"),
    ("cond_ita_54_fsd_false", "evalRuleCgDefCond rule_ITA_54_FSD { facts := [] } = false"),
    ("cond_ita_54_sp_true", "evalRuleCgDefCond rule_ITA_54_SP { facts := [.propertyIsCapitalProperty, .propertyIsShareTrustPartnershipOrOption] } = true"),
    ("cond_ita_54_sp_false", "evalRuleCgDefCond rule_ITA_54_SP { facts := [] } = false"),
    ("cond_ita_54_2_true", "evalRuleCgDefCond rule_ITA_54_2 { facts := [.considerationIncludedCorpShares, .disposedAllOrSubstantiallyAllBusinessAssets] } = true"),
    ("cond_ita_54_2_false", "evalRuleCgDefCond rule_ITA_54_2 { facts := [] } = false"),
    ("cond_ita_55_1_dist_true", "evalRuleCgDefCond rule_ITA_55_1_DIST { facts := [.eachTransfereeReceivesProportionalTypeProperty, .transferOfCorpPropertyToTransferees] } = true"),
    ("cond_ita_55_1_dist_false", "evalRuleCgDefCond rule_ITA_55_1_DIST { facts := [] } = false"),
    ("cond_ita_55_1_pa_true", "evalRuleCgDefCond rule_ITA_55_1_PA { facts := [.acquisitionOnDistributionExchangeOrRedemption] } = true"),
    ("cond_ita_55_1_pa_false", "evalRuleCgDefCond rule_ITA_55_1_PA { facts := [] } = false"),
    ("cond_ita_55_1_pe_true", "evalRuleCgDefCond rule_ITA_55_1_PE { facts := [.exchangeUnder51_1Or86_1NoControlAcquired] } = true"),
    ("cond_ita_55_1_pe_false", "evalRuleCgDefCond rule_ITA_55_1_PE { facts := [] } = false"),
    ("cond_ita_55_1_pr_true", "evalRuleCgDefCond rule_ITA_55_1_PR { facts := [.redemptionDescribedInPermittedRedemptionParas] } = true"),
    ("cond_ita_55_1_pr_false", "evalRuleCgDefCond rule_ITA_55_1_PR { facts := [] } = false"),
    ("cond_ita_55_1_qp_true", "evalRuleCgDefCond rule_ITA_55_1_QP { facts := [.dealsAtArmsLengthThroughoutSeries, .qualifiedPersonParasAToFMet] } = true"),
    ("cond_ita_55_1_qp_false", "evalRuleCgDefCond rule_ITA_55_1_QP { facts := [] } = false"),
    ("cond_ita_55_1_sidt_true", "evalRuleCgDefCond rule_ITA_55_1_SIDT { facts := [.determiningSafeIncomeTimeForSeries] } = true"),
    ("cond_ita_55_1_sidt_false", "evalRuleCgDefCond rule_ITA_55_1_SIDT { facts := [] } = false"),
    ("cond_ita_55_1_specclass_true", "evalRuleCgDefCond rule_ITA_55_1_SPECCLASS { facts := [.specifiedClassParasAToDMet] } = true"),
    ("cond_ita_55_1_specclass_false", "evalRuleCgDefCond rule_ITA_55_1_SPECCLASS { facts := [] } = false"),
    ("cond_ita_55_1_speccorp_true", "evalRuleCgDefCond rule_ITA_55_1_SPECCORP { facts := [.specifiedCorpParasAToDMet] } = true"),
    ("cond_ita_55_1_speccorp_false", "evalRuleCgDefCond rule_ITA_55_1_SPECCORP { facts := [] } = false"),
    ("cond_ita_55_1_swoc_true", "evalRuleCgDefCond rule_ITA_55_1_SWOC { facts := [.allSharesHeldByPublicCorpOrItsSwoc] } = true"),
    ("cond_ita_55_1_swoc_false", "evalRuleCgDefCond rule_ITA_55_1_SWOC { facts := [] } = false"),
    ("cond_ita_55_2_true", "evalRuleCgDefCond rule_ITA_55_2 { facts := [.s55_2AppliesUnder2_1] } = true"),
    ("cond_ita_55_2_false", "evalRuleCgDefCond rule_ITA_55_2 { facts := [] } = false"),
    ("cond_ita_55_2_1_true", "evalRuleCgDefCond rule_ITA_55_2_1 { facts := [.dividendExceedsSafeIncomeAmount, .dividendRecipientCorpResidentInCanada, .entitledToDeduction112Or138, .purposeOrResultTest55_2_1bMet] } = true"),
    ("cond_ita_55_2_1_false", "evalRuleCgDefCond rule_ITA_55_2_1 { facts := [] } = false"),
    ("cond_ita_55_2_2_true", "evalRuleCgDefCond rule_ITA_55_2_2 { facts := [.applying55_2StockDividendAmount] } = true"),
    ("cond_ita_55_2_2_false", "evalRuleCgDefCond rule_ITA_55_2_2 { facts := [] } = false"),
    ("cond_ita_55_2_3_true", "evalRuleCgDefCond rule_ITA_55_2_3 { facts := [.s55_2_4AppliesToStockDividend] } = true"),
    ("cond_ita_55_2_3_false", "evalRuleCgDefCond rule_ITA_55_2_3 { facts := [] } = false"),
    ("cond_ita_55_2_4_true", "evalRuleCgDefCond rule_ITA_55_2_4 { facts := [.recipientHoldsShareReceivingStockDividend, .s55_2WouldApplyWithout2_1c, .stockDivFmvExceedsPucIncrease] } = true"),
    ("cond_ita_55_2_4_false", "evalRuleCgDefCond rule_ITA_55_2_4 { facts := [] } = false"),
    ("cond_ita_55_2_5_true", "evalRuleCgDefCond rule_ITA_55_2_5 { facts := [.applying55_2_1b_ii_A] } = true"),
    ("cond_ita_55_2_5_false", "evalRuleCgDefCond rule_ITA_55_2_5 { facts := [] } = false"),
    ("cond_ita_55_3a_true", "evalRuleCgDefCond rule_ITA_55_3A { facts := [.dividendOn84_2Or3Redemption, .noUnrelatedPersonEvents55_3a] } = true"),
    ("cond_ita_55_3a_false", "evalRuleCgDefCond rule_ITA_55_3A { facts := [] } = false"),
    ("cond_ita_55_3b_true", "evalRuleCgDefCond rule_ITA_55_3B { facts := [.dividendInButterflyReorganization, .dividendOnPermittedRedemptionOrWindingUp] } = true"),
    ("cond_ita_55_3b_false", "evalRuleCgDefCond rule_ITA_55_3B { facts := [] } = false"),
    ("cond_ita_55_3_01a_true", "evalRuleCgDefCond rule_ITA_55_3_01A { facts := [.applying55_3a] } = true"),
    ("cond_ita_55_3_01a_false", "evalRuleCgDefCond rule_ITA_55_3_01A { facts := [] } = false"),
    ("cond_ita_55_3_01b_true", "evalRuleCgDefCond rule_ITA_55_3_01B { facts := [.applying55_3a, .corpFormedByAmalgamation] } = true"),
    ("cond_ita_55_3_01b_false", "evalRuleCgDefCond rule_ITA_55_3_01B { facts := [] } = false"),
    ("cond_ita_55_3_01c_true", "evalRuleCgDefCond rule_ITA_55_3_01C { facts := [.applying55_3a, .s88_1WindingUpOccurred] } = true"),
    ("cond_ita_55_3_01c_false", "evalRuleCgDefCond rule_ITA_55_3_01C { facts := [] } = false"),
    ("cond_ita_55_3_01d_true", "evalRuleCgDefCond rule_ITA_55_3_01D { facts := [.applying55_3a] } = true"),
    ("cond_ita_55_3_01d_false", "evalRuleCgDefCond rule_ITA_55_3_01D { facts := [] } = false"),
    ("cond_ita_55_3_01e_true", "evalRuleCgDefCond rule_ITA_55_3_01E { facts := [.nonResidentGainNotInCanadianTaxableIncome] } = true"),
    ("cond_ita_55_3_01e_false", "evalRuleCgDefCond rule_ITA_55_3_01E { facts := [] } = false"),
    ("cond_ita_55_3_01f_true", "evalRuleCgDefCond rule_ITA_55_3_01F { facts := [.increaseFromMoneyShareIssueRedeemedBeforeDividend] } = true"),
    ("cond_ita_55_3_01f_false", "evalRuleCgDefCond rule_ITA_55_3_01F { facts := [] } = false"),
    ("cond_ita_55_3_01g_true", "evalRuleCgDefCond rule_ITA_55_3_01G { facts := [.s55_3_01gConditionsMet] } = true"),
    ("cond_ita_55_3_01g_false", "evalRuleCgDefCond rule_ITA_55_3_01G { facts := [] } = false"),
    ("cond_ita_55_3_01h_true", "evalRuleCgDefCond rule_ITA_55_3_01H { facts := [.s88_1WindingUpOr87_11AmalgamationOfSwoc] } = true"),
    ("cond_ita_55_3_01h_false", "evalRuleCgDefCond rule_ITA_55_3_01H { facts := [] } = false"),
    ("cond_ita_55_3_02_true", "evalRuleCgDefCond rule_ITA_55_3_02 { facts := [.transferBySpecifiedCorpToAcquiror] } = true"),
    ("cond_ita_55_3_02_false", "evalRuleCgDefCond rule_ITA_55_3_02 { facts := [] } = false"),
    ("cond_ita_55_3_1a_true", "evalRuleCgDefCond rule_ITA_55_3_1A { facts := [.propertyBecameDistributingCorpPropertyOutsideListedRoutes] } = true"),
    ("cond_ita_55_3_1a_false", "evalRuleCgDefCond rule_ITA_55_3_1A { facts := [] } = false"),
    ("cond_ita_55_3_1b_true", "evalRuleCgDefCond rule_ITA_55_3_1B { facts := [.s55_3_1bEventOccurs] } = true"),
    ("cond_ita_55_3_1b_false", "evalRuleCgDefCond rule_ITA_55_3_1B { facts := [] } = false"),
    ("cond_ita_55_3_1c_true", "evalRuleCgDefCond rule_ITA_55_3_1C { facts := [.dividendFromUnrelatedDistributingCorp, .unrelatedAcquisitionsExceed10PercentOfDistribution] } = true"),
    ("cond_ita_55_3_1c_false", "evalRuleCgDefCond rule_ITA_55_3_1C { facts := [] } = false"),
    ("cond_ita_55_3_1d_true", "evalRuleCgDefCond rule_ITA_55_3_1D { facts := [.dividendToUnrelatedDistributingCorp, .unrelatedAcquisitionsExceed10PercentOfRetainedProperty] } = true"),
    ("cond_ita_55_3_1d_false", "evalRuleCgDefCond rule_ITA_55_3_1D { facts := [] } = false"),
    ("cond_ita_55_3_2a_true", "evalRuleCgDefCond rule_ITA_55_3_2A { facts := [.applying55_3_1b] } = true"),
    ("cond_ita_55_3_2a_false", "evalRuleCgDefCond rule_ITA_55_3_2A { facts := [] } = false"),
    ("cond_ita_55_3_2b_true", "evalRuleCgDefCond rule_ITA_55_3_2B { facts := [.applying55_3_1b, .corpFormedByAmalgamation] } = true"),
    ("cond_ita_55_3_2b_false", "evalRuleCgDefCond rule_ITA_55_3_2B { facts := [] } = false"),
    ("cond_ita_55_3_2c_true", "evalRuleCgDefCond rule_ITA_55_3_2C { facts := [.shareAcquiredInContemplationOfDistributionNotExcepted] } = true"),
    ("cond_ita_55_3_2c_false", "evalRuleCgDefCond rule_ITA_55_3_2C { facts := [] } = false"),
    ("cond_ita_55_3_2d_true", "evalRuleCgDefCond rule_ITA_55_3_2D { facts := [.shareAcquiredFromPersonalTrustForCapitalInterest] } = true"),
    ("cond_ita_55_3_2d_false", "evalRuleCgDefCond rule_ITA_55_3_2D { facts := [] } = false"),
    ("cond_ita_55_3_2e_true", "evalRuleCgDefCond rule_ITA_55_3_2E { facts := [.shareRedeemedOrCancelledOutsideDescribedAmalgamation] } = true"),
    ("cond_ita_55_3_2e_false", "evalRuleCgDefCond rule_ITA_55_3_2E { facts := [] } = false"),
    ("cond_ita_55_3_2f_true", "evalRuleCgDefCond rule_ITA_55_3_2F { facts := [.shareRedeemedOnStatutoryDissentRight] } = true"),
    ("cond_ita_55_3_2f_false", "evalRuleCgDefCond rule_ITA_55_3_2F { facts := [] } = false"),
    ("cond_ita_55_3_2g_true", "evalRuleCgDefCond rule_ITA_55_3_2G { facts := [.controlAcquiredSolelyByIncorporationOrDirectorQualifyingShares] } = true"),
    ("cond_ita_55_3_2g_false", "evalRuleCgDefCond rule_ITA_55_3_2G { facts := [] } = false"),
    ("cond_ita_55_3_2h_true", "evalRuleCgDefCond rule_ITA_55_3_2H { facts := [.corpShareholderAndSpecifiedShareholderDuringSeries] } = true"),
    ("cond_ita_55_3_2h_false", "evalRuleCgDefCond rule_ITA_55_3_2H { facts := [] } = false"),
    ("cond_ita_55_3_3_true", "evalRuleCgDefCond rule_ITA_55_3_3 { facts := [.specifiedShareholderTestFor3_1bOr3_2h] } = true"),
    ("cond_ita_55_3_3_false", "evalRuleCgDefCond rule_ITA_55_3_3 { facts := [] } = false"),
    ("cond_ita_55_3_4_true", "evalRuleCgDefCond rule_ITA_55_3_4 { facts := [.specifiedShareholderTestForQualifiedPersonOr3_1b] } = true"),
    ("cond_ita_55_3_4_false", "evalRuleCgDefCond rule_ITA_55_3_4 { facts := [] } = false"),
    ("cond_ita_55_3_5_true", "evalRuleCgDefCond rule_ITA_55_3_5 { facts := [.applying55_3_1cOrD, .corpFormedByAmalgamation] } = true"),
    ("cond_ita_55_3_5_false", "evalRuleCgDefCond rule_ITA_55_3_5 { facts := [] } = false"),
    ("cond_ita_55_4_true", "evalRuleCgDefCond rule_ITA_55_4 { facts := [.mainPurposeToCreateRelationOrControlToAvoid55_2] } = true"),
    ("cond_ita_55_4_false", "evalRuleCgDefCond rule_ITA_55_4 { facts := [] } = false"),
    ("cond_ita_55_5a_true", "evalRuleCgDefCond rule_ITA_55_5A { facts := [.s55_2DividendReceivedInSeries] } = true"),
    ("cond_ita_55_5a_false", "evalRuleCgDefCond rule_ITA_55_5A { facts := [] } = false"),
    ("cond_ita_55_5b_true", "evalRuleCgDefCond rule_ITA_55_5B { facts := [.incomePeriodResidentNonPrivateCorp] } = true"),
    ("cond_ita_55_5b_false", "evalRuleCgDefCond rule_ITA_55_5B { facts := [] } = false"),
    ("cond_ita_55_5c_true", "evalRuleCgDefCond rule_ITA_55_5C { facts := [.incomePeriodPrivateCorp] } = true"),
    ("cond_ita_55_5c_false", "evalRuleCgDefCond rule_ITA_55_5C { facts := [] } = false"),
    ("cond_ita_55_5d_true", "evalRuleCgDefCond rule_ITA_55_5D { facts := [.incomePeriodForeignAffiliate] } = true"),
    ("cond_ita_55_5d_false", "evalRuleCgDefCond rule_ITA_55_5D { facts := [] } = false"),
    ("cond_ita_55_5e_true", "evalRuleCgDefCond rule_ITA_55_5E { facts := [.relatednessDeterminationFor55] } = true"),
    ("cond_ita_55_5e_false", "evalRuleCgDefCond rule_ITA_55_5E { facts := [] } = false"),
    ("cond_ita_55_5f_true", "evalRuleCgDefCond rule_ITA_55_5F { facts := [.corpReceivedDividendWithTaxablePart] } = true"),
    ("cond_ita_55_5f_false", "evalRuleCgDefCond rule_ITA_55_5F { facts := [] } = false"),
    ("cond_ita_55_6_true", "evalRuleCgDefCond rule_ITA_55_6 { facts := [.s55_6ParasAToDMet] } = true"),
    ("cond_ita_55_6_false", "evalRuleCgDefCond rule_ITA_55_6 { facts := [] } = false"),
    ("cond_ita_248_amt_true", "evalRuleCgDefCond rule_ITA_248_AMT { facts := [.determiningAmountUnderAct] } = true"),
    ("cond_ita_248_amt_false", "evalRuleCgDefCond rule_ITA_248_AMT { facts := [] } = false"),
    ("cond_ita_248_div_true", "evalRuleCgDefCond rule_ITA_248_DIV { facts := [.identifyingDividendUnderAct] } = true"),
    ("cond_ita_248_div_false", "evalRuleCgDefCond rule_ITA_248_DIV { facts := [] } = false"),
    ("cond_ita_248_sdiv_true", "evalRuleCgDefCond rule_ITA_248_SDIV { facts := [.dividendPaidByShareIssuance] } = true"),
    ("cond_ita_248_sdiv_false", "evalRuleCgDefCond rule_ITA_248_SDIV { facts := [] } = false"),
    ("cond_ita_248_sh_true", "evalRuleCgDefCond rule_ITA_248_SH { facts := [.identifyingShareholderUnderAct] } = true"),
    ("cond_ita_248_sh_false", "evalRuleCgDefCond rule_ITA_248_SH { facts := [] } = false"),
    ("cond_ita_248_ss_true", "evalRuleCgDefCond rule_ITA_248_SS { facts := [.ownsAtLeast10PercentOfClass] } = true"),
    ("cond_ita_248_ss_false", "evalRuleCgDefCond rule_ITA_248_SS { facts := [] } = false"),
    ("cond_ita_248_swoc_true", "evalRuleCgDefCond rule_ITA_248_SWOC { facts := [.allShareCapitalBelongsToParent] } = true"),
    ("cond_ita_248_swoc_false", "evalRuleCgDefCond rule_ITA_248_SWOC { facts := [] } = false"),
    ("cond_ita_248_scc_true", "evalRuleCgDefCond rule_ITA_248_SCC { facts := [.moreThan50PercentShareCapitalBelongsToParent] } = true"),
    ("cond_ita_248_scc_false", "evalRuleCgDefCond rule_ITA_248_SCC { facts := [] } = false"),
    ("cond_ita_248_dse_true", "evalRuleCgDefCond rule_ITA_248_DSE { facts := [.ministerOfFinanceDesignationInEffect] } = true"),
    ("cond_ita_248_dse_false", "evalRuleCgDefCond rule_ITA_248_DSE { facts := [] } = false"),
    ("cond_ita_248_tcp_true", "evalRuleCgDefCond rule_ITA_248_TCP { facts := [.propertyWithinTcpParagraphs] } = true"),
    ("cond_ita_248_tcp_false", "evalRuleCgDefCond rule_ITA_248_TCP { facts := [] } = false"),
    ("cond_ita_248_cs_true", "evalRuleCgDefCond rule_ITA_248_CS { facts := [.shareParticipatesBeyondPaidUpPlusPremium] } = true"),
    ("cond_ita_248_cs_false", "evalRuleCgDefCond rule_ITA_248_CS { facts := [] } = false"),
    ("cond_ita_248_gfs_true", "evalRuleCgDefCond rule_ITA_248_GFS { facts := [.shareWithinGrandfatheredParagraphs] } = true"),
    ("cond_ita_248_gfs_false", "evalRuleCgDefCond rule_ITA_248_GFS { facts := [] } = false"),
    ("cond_ita_248_pt_true", "evalRuleCgDefCond rule_ITA_248_PT { facts := [.trustMeetsPersonalTrustTest] } = true"),
    ("cond_ita_248_pt_false", "evalRuleCgDefCond rule_ITA_248_PT { facts := [] } = false"),
    ("cond_ita_248_nr_true", "evalRuleCgDefCond rule_ITA_248_NR { facts := [.personNotResidentInCanada] } = true"),
    ("cond_ita_248_nr_false", "evalRuleCgDefCond rule_ITA_248_NR { facts := [] } = false"),
    ("cond_ita_248_rc_true", "evalRuleCgDefCond rule_ITA_248_RC { facts := [.entityMeetsRegisteredCharityTest] } = true"),
    ("cond_ita_248_rc_false", "evalRuleCgDefCond rule_ITA_248_RC { facts := [] } = false"),
    ("cond_ita_248_gre_true", "evalRuleCgDefCond rule_ITA_248_GRE { facts := [.graduatedRateEstateConditionsMet] } = true"),
    ("cond_ita_248_gre_false", "evalRuleCgDefCond rule_ITA_248_GRE { facts := [] } = false"),
    ("cond_ita_248_mfc_true", "evalRuleCgDefCond rule_ITA_248_MFC { facts := [.corpHas131_8MutualFundMeaning] } = true"),
    ("cond_ita_248_mfc_false", "evalRuleCgDefCond rule_ITA_248_MFC { facts := [] } = false"),
    ("cond_ita_248_mft_true", "evalRuleCgDefCond rule_ITA_248_MFT { facts := [.trustHas132_6MutualFundMeaning] } = true"),
    ("cond_ita_248_mft_false", "evalRuleCgDefCond rule_ITA_248_MFT { facts := [] } = false"),
    ("cond_ita_89_tdiv_true", "evalRuleCgDefCond rule_ITA_89_TDIV { facts := [.dividendNotWithinTaxableDividendExclusions] } = true"),
    ("cond_ita_89_tdiv_false", "evalRuleCgDefCond rule_ITA_89_TDIV { facts := [] } = false"),
    ("cond_ita_89_puc_true", "evalRuleCgDefCond rule_ITA_89_PUC { facts := [.computingPaidUpCapital] } = true"),
    ("cond_ita_89_puc_false", "evalRuleCgDefCond rule_ITA_89_PUC { facts := [] } = false"),
    ("cond_ita_89_cda_true", "evalRuleCgDefCond rule_ITA_89_CDA { facts := [.computingCapitalDividendAccount] } = true"),
    ("cond_ita_89_cda_false", "evalRuleCgDefCond rule_ITA_89_CDA { facts := [] } = false"),
    ("cond_ita_89_pubcorp_true", "evalRuleCgDefCond rule_ITA_89_PUBCORP { facts := [.corpMeetsPublicCorporationTest] } = true"),
    ("cond_ita_89_pubcorp_false", "evalRuleCgDefCond rule_ITA_89_PUBCORP { facts := [] } = false"),
    ("cond_ita_66_fts_true", "evalRuleCgDefCond rule_ITA_66_FTS { facts := [.shareIssuedUnderFlowThroughAgreement] } = true"),
    ("cond_ita_66_fts_false", "evalRuleCgDefCond rule_ITA_66_FTS { facts := [] } = false"),
    ("cond_ita_249_ty_true", "evalRuleCgDefCond rule_ITA_249_TY { facts := [.determiningTaxationYear] } = true"),
    ("cond_ita_249_ty_false", "evalRuleCgDefCond rule_ITA_249_TY { facts := [] } = false"),
    ("cond_ita_251_1_true", "evalRuleCgDefCond rule_ITA_251_1 { facts := [.determiningArmsLength] } = true"),
    ("cond_ita_251_1_false", "evalRuleCgDefCond rule_ITA_251_1 { facts := [] } = false"),
    ("cond_ita_251_2_true", "evalRuleCgDefCond rule_ITA_251_2 { facts := [.determiningRelatedPersons] } = true"),
    ("cond_ita_251_2_false", "evalRuleCgDefCond rule_ITA_251_2 { facts := [] } = false"),
    ("cond_ita_251_3_true", "evalRuleCgDefCond rule_ITA_251_3 { facts := [.twoCorpsRelatedToSameCorp] } = true"),
    ("cond_ita_251_3_false", "evalRuleCgDefCond rule_ITA_251_3 { facts := [] } = false"),
    ("cond_ita_110_6_qsbc_true", "evalRuleCgDefCond rule_ITA_110_6_QSBC { facts := [.qsbcShareConditionsMet] } = true"),
    ("cond_ita_110_6_qsbc_false", "evalRuleCgDefCond rule_ITA_110_6_QSBC { facts := [] } = false"),
    ("cond_ita_110_6_fffc_true", "evalRuleCgDefCond rule_ITA_110_6_FFFC { facts := [.fffcShareConditionsMet] } = true"),
    ("cond_ita_110_6_fffc_false", "evalRuleCgDefCond rule_ITA_110_6_FFFC { facts := [] } = false"),
]


def render_cgd_cond(c):
    (k, v), = c.items()
    if k == "hasFact":
        return f"CgDefCond.hasFact .{v}"
    if k == "not":
        return f"CgDefCond.not ({render_cgd_cond(v)})"
    a, b = v
    return f"CgDefCond.{k} ({render_cgd_cond(a)}) ({render_cgd_cond(b)})"


def check_cgd_cond(c, rid, failures):
    if not isinstance(c, dict) or len(c) != 1:
        failures.append(f"{rid}: malformed cgDefCond node {c!r}")
        return
    (k, v), = c.items()
    if k == "hasFact":
        if v not in CGD_FACTS:
            failures.append(f"{rid}: unknown CgDefFact {v!r}")
    elif k == "not":
        check_cgd_cond(v, rid, failures)
    elif k in ("and", "or"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_cgd_cond(v[0], rid, failures)
        check_cgd_cond(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown cgDefCond node {k!r}")


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Income Tax Act (I-3.3): rules block ita-capital-gains-definitions, Capital gains: remaining definitions, s. 54.2 and s. 55",
        "-- (Subdivision c in part: the s. 54 definitions not in ita-capital-gains-core, s. 54.2, s. 55, plus re-encoded closure definitions from ss. 66(15), 89(1), 110.6(1), 248(1), 249(1) and 251).",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 8192",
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
        if r.get("cgDefCond") is not None:
            lines.append(f"    defLinks := [{links}],")
            lines.append(f"    cgDefCond := some ({render_cgd_cond(r['cgDefCond'])}) }}")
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
        "rules.all (fun r => r.conditions.isEmpty || r.cgDefCond.isSome) = true := by decide"
    )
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
        if r["formula"] is not None:
            check_expr(r["formula"], r["id"], failures)
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")
        cc = CGD_CONDS.get(r["id"])
        r["cgDefCond"] = cc
        if cc is not None:
            check_cgd_cond(cc, r["id"], failures)
        elif r["conditions"]:
            failures.append(f"{r['id']}: conditional rule missing cgDefCond")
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
    formulas = sum(1 for r in rules if r["formula"] is not None)
    lifted = sum(1 for r in rules if r.get("cgDefCond") is not None)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions, {formulas} formulas), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {len(COMBOS)} combination theorems, "
        f"{lifted} lifted conditions ({len(COND_CASES)} cond cases + coverage theorem)"
    )
    print("all quote, override-words, section, and cgDefCond checks pass")


if __name__ == "__main__":
    main()
