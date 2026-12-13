#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
"""Rules block cpp-survivor-death-amounts: Canada Pension Plan (C-8),
Part II, the amounts sub-block of cpp-survivor-death: the death
benefit (s. 57), the survivor's pension and its combination with a
retirement or disability pension (s. 58), the retirement pension
adjustment when the survivor's pension is reduced (s. 46(5)), and the
floor on a reinstated disability pension and survivor's pension
(s. 70.1(9)). Second sub-block of Steward's split on claim issue
#943; claimed as issue #1007 (no sizing trigger).

Statement hash: stmt-13410e81 (the cpp-survivor-death brief hash, from
claim issue #943, as carried by cpp-survivor-death-entitlement and
cpp-survivor-death-payment).
Claim issue: #1007.

Typed formulas: every provision that computes an amount carries one,
over the core expression language (lit, var, add, sub, mul, rate,
lesser, greater, excess). Inputs that other provisions compute (the
Pension Index ratios, average and additional monthly pensionable
earnings, the Maximum Pensionable Earnings Average, the survivor's own
retirement and disability portions, and the provincial plan amounts)
are variables, named in each rule's statement. Prose formula debt:
s. 57(3) (division by a variable, which the expression language lacks).
The phrase "an amount that, when added to X, is equal to Y" is
encoded as the excess of Y over X (s. 58(2)(a) to (d), (6), (6.2), (8)
and (8.1)), on the reading that an amount payable is not negative; the
text has no express floor words, and the comparator check records it.
Prose conditions in `conditions` are recorded as marked debt under
Design Plan v2.

Marked gaps (definition closure): encoded in-block: the flat rate
benefit (s. 58(1.1)), the contributor's retirement pension for the
death benefit (s. 57(2)), average monthly pensionable earnings for it
(s. 57(3)), the contributor's base, first and second additional
portions (s. 58(3) to (3.6)), and when a survivor first becomes
qualified (s. 58(9)). Relied on by reference (landed blocks):
contributor, contributory period, pensionable earnings and Year's
Maximum Pensionable Earnings (cpp-contributions); retirement pension
amounts, s. 46(1) to (4), s. 48, ss. 48.1 and 48.2, s. 51 and the
Maximum Pensionable Earnings Average (cpp-retirement); disability
pension amounts under s. 56 and s. 70.1(7) (cpp-disability); the
survivor's pension and death benefit entitlements under s. 44(1)
(cpp-survivor-death-entitlement); provincial pension plan (CPP-3-PPP).
Named gaps: survivor, survivor with dependent children, disabled
(s. 42); the Pension Index and s. 45(2) adjustment (ss. 43 and 45,
where not encoded); agreements under s. 80; the division of
unadjusted pensionable earnings and s. 55(7), s. 55.2(9) (ss. 55 to
55.3, cpp-adjustments-admin); former s. 43.1(2)(a), R.S.C. 1970,
c. C-5; and the Canada Pension Plan Regulations (prescribed
circumstances).

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links, amounts and formula
variables, and renders CaLaw/Rules/CppSurvivorDeathAmounts.lean and
results/cpp-survivor-death-amounts-rules.json.

Run: python3 tools/rules_cpp-survivor-death-amounts.py
Then: lake env lean CaLaw/Rules/CppSurvivorDeathAmounts.lean
"""

import html
import json
import os
import re
import sys
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "C-8"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CppSurvivorDeathAmounts.lean")
JSON_OUT = os.path.join(ROOT, "results", "cpp-survivor-death-amounts-rules.json")


def E(kind, target, words, note=""):
    """An override edge; targetEncoded is computed by main()."""
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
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



D1 = [
    {'id': 'CPP-46-5',
     'provision': '46(5)',
     'section': '46',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Where a person receives both a retirement pension and a survivor's pension under "
                  "the Act and the survivor's pension is reduced from its full amount under s. 58(2), "
                  'any downward adjustment factor under s. 46(3), (3.1) or (4) applies not to the '
                  'whole basic monthly retirement pension but only to the amount remaining after '
                  "subtracting the survivor's pension reduction multiplied by the ratio of the Pension "
                  'Index for the year the retirement pension started to the Pension Index for the year '
                  'of the reduction, unless an agreement under s. 80 provides otherwise. The formula '
                  'gives that remaining amount, the base the adjustment factor is applied to, floored '
                  'at zero ("the amount remaining when"). Prose conditions marked debt (Design Plan '
                  'v2).',
     'conditions': ["the person receives a retirement pension and a survivor's pension under this Act",
                    "the survivor's pension is at that time reduced from its full amount under "
                    'subsection 58(2)',
                    'a downward adjustment factor results at that time from subsection 46(3), (3.1) or '
                    '(4)',
                    'no agreement under section 80 provides otherwise'],
     'overrides': [{'kind': 'exception',
                    'target': '80',
                    'targetEncoded': False,
                    'words': 'Unless otherwise provided by an agreement under section 80',
                    'note': 'An agreement under s. 80 (a provincial pension plan agreement, outside '
                            'this block) may displace this rule.'}],
     'quote': 'Unless otherwise provided by an agreement under section 80, if a person receives a '
              'retirement pension under this Act and a survivor’s pension under this Act and the '
              'survivor’s pension is at any time reduced from its full amount under subsection 58(2), '
              'any downward adjustment factor resulting from the application of subsection (3), (3.1) '
              'or (4) at that time shall not be applied to the whole of the basic monthly amount of '
              'the retirement pension calculated in accordance with subsection (1) or (2), as the case '
              'may be, but only to the amount remaining when that basic monthly amount is reduced by '
              'the product obtained by multiplying (a) the amount by which the survivor’s pension has '
              'been reduced by (b) the ratio that the Pension Index for the year in which the '
              'retirement pension first commenced to be payable bears to the Pension Index for the '
              'year in which the survivor’s pension is reduced.',
     'formula': {'excess': [{'var': 'basicMonthlyRetirementPension'},
                            {'mul': [{'var': 'survivorPensionReduction'},
                                     {'var': 'pensionIndexRatioStartToReduction'}]}]},
     'amounts': [],
     'defLinks': ['CPP-58-2-A', 'CPP-58-2-B', 'CPP-58-2-C', 'CPP-58-2-D']},
    {'id': 'CPP-57-1-A',
     'provision': '57(1)(a)',
     'section': '57',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Where the contributor dies before 1 January 2019, the death benefit payable to the '
                  'estate or succession is a lump sum equal to the lesser of six times the '
                  "contributor's retirement pension calculated under s. 57(2) and ten per cent of the "
                  "Year's Maximum Pensionable Earnings for the year of death. For deaths after 31 "
                  'December 1997, s. 57(1.1) caps it at $2,500 (CPP-57-1.1). Prose conditions marked '
                  'debt (Design Plan v2).',
     'conditions': ['a death benefit is payable to the estate or succession of the contributor',
                    "the contributor's death occurs before January 1, 2019"],
     'overrides': [],
     'quote': 'A death benefit payable to the estate or succession of a contributor is a lump sum '
              'amount equal to (a) if the contributor’s death occurs before January 1, 2019, the '
              'lesser of (i) six times the amount of the contributor’s retirement pension, calculated '
              'as provided in subsection (2), and (ii) ten per cent of the Year’s Maximum Pensionable '
              'Earnings for the year in which the contributor died; or',
     'formula': {'lesser': [{'mul': [{'lit': '6'}, {'var': 'contributorRetirementPension57_2'}]},
                            {'rate': ['10/100', {'var': 'ympeYearOfDeath'}]}]},
     'amounts': [['multiple of the retirement pension, times', 6, 1],
                 ['share of the YMPE, per cent', 10, 100]],
     'defLinks': ['CPP-57-2-A', 'CPP-57-2-B', 'CPP-57-2-C-i', 'CPP-57-2-C-ii']},
    {'id': 'CPP-57-1-B',
     'provision': '57(1)(b)',
     'section': '57',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Where the contributor dies after 31 December 2018, the death benefit payable to the '
                  'estate or succession is a lump sum of $2,500, unless s. 57(1.2) gives $5,000. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['a death benefit is payable to the estate or succession of the contributor',
                    "the contributor's death occurs after December 31, 2018"],
     'overrides': [],
     'quote': '(b) if the contributor’s death occurs after December 31, 2018, $2,500.',
     'formula': {'lit': '2500'},
     'amounts': [['lump sum for deaths after 2018, $', 2500, 1]],
     'defLinks': []},
    {'id': 'CPP-57-1.1',
     'provision': '57(1.1)',
     'section': '57',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Despite s. 57(1)(a), where the contributor's death occurs after 31 December 1997, "
                  'the lump sum under s. 57(1)(a) shall not exceed $2,500. The formula caps the s. '
                  '57(1)(a) amount at $2,500. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the death benefit is calculated under paragraph 57(1)(a)',
                    "the contributor's death occurs after December 31, 1997"],
     'overrides': [{'kind': 'notwithstanding',
                    'target': '57(1)(a)',
                    'targetEncoded': False,
                    'words': 'Despite paragraph 57(1)(a)',
                    'note': ''}],
     'quote': 'Despite paragraph 57(1)(a), when the contributor’s death occurs after December 31, '
              '1997, the lump sum referred to in that paragraph shall not exceed $2,500.',
     'formula': {'lesser': [{'var': 'deathBenefit57_1_a'}, {'lit': '2500'}]},
     'amounts': [['maximum lump sum for deaths after 1997, $', 2500, 1]],
     'defLinks': []},
    {'id': 'CPP-57-1.2',
     'provision': '57(1.2)',
     'section': '57',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Despite s. 57(1), the death benefit payable to the estate or succession is a lump '
                  'sum of $5,000 where the contributor dies after 31 December 2024, a death benefit is '
                  'payable under s. 44(1)(c), the contributor received no retirement or disability '
                  "pension under the Act or a provincial pension plan, and no survivor's pension is "
                  'payable under s. 44(1)(d) because of the death. Prose conditions marked debt '
                  '(Design Plan v2).',
     'conditions': ["the contributor's death occurs after December 31, 2024",
                    "a death benefit is payable to the contributor's estate or succession under "
                    'paragraph 44(1)(c)',
                    'the contributor has not received a retirement pension or a disability pension '
                    'under this Act or under a provincial pension plan',
                    "no survivor's pension is payable under paragraph 44(1)(d) as a result of the "
                    "contributor's death"],
     'overrides': [{'kind': 'notwithstanding',
                    'target': '57(1)(a)',
                    'targetEncoded': False,
                    'words': 'Despite subsection (1)',
                    'note': ''},
                   {'kind': 'notwithstanding',
                    'target': '57(1)(b)',
                    'targetEncoded': False,
                    'words': 'Despite subsection (1)',
                    'note': ''}],
     'quote': 'Despite subsection (1), a death benefit payable to the estate or succession of a '
              'contributor is a lump sum amount equal to $5,000 if (a) the contributor’s death occurs '
              'after December 31, 2024; (b) a death benefit is payable to the contributor’s estate or '
              'succession under paragraph 44(1)(c); (c) the contributor has not received a retirement '
              'pension or a disability pension under this Act or under a provincial pension plan; and '
              '(d) no survivor’s pension is payable under paragraph 44(1)(d) as a result of the '
              'contributor’s death.',
     'formula': {'lit': '5000'},
     'amounts': [['additional-case lump sum, $', 5000, 1]],
     'defLinks': []},
    {'id': 'CPP-57-2-A',
     'provision': '57(2)(a)',
     'section': '57',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For s. 57(1)(a), where the contributor died before 1 January 1987 with a retirement '
                  "pension payable for the month of death, the contributor's retirement pension is "
                  "that month's pension; where the contributory period ended before January 1976 it is "
                  'multiplied by the ratio of the basic number of contributory months to the months in '
                  "the contributory period. The formula multiplies the month's pension by that ratio, "
                  'which is 1 when the period did not end before January 1976. Prose conditions marked '
                  'debt (Design Plan v2).',
     'conditions': ['the contributor died before January 1, 1987',
                    'a retirement pension was payable to the contributor for the month in which the '
                    'contributor died',
                    "the ratio applies only where the contributor's contributory period ended before "
                    'January 1976; otherwise it is 1'],
     'overrides': [],
     'quote': '(a) in the case of a contributor who died before January 1, 1987 and to whom a '
              'retirement pension was payable for the month in which he died, the amount of such '
              'pension for that month, but where that contributor’s contributory period ended before '
              'January 1976, the amount is the amount of the retirement pension payable for the month '
              'in which he died multiplied by the ratio that the basic number of contributory months '
              'bears to the number of months in the contributor’s contributory period;',
     'formula': {'mul': [{'var': 'retirementPensionForMonthOfDeath'},
                         {'var': 'contributoryMonthsRatio'}]},
     'amounts': [],
     'defLinks': []},
    {'id': 'CPP-57-2-B',
     'provision': '57(2)(b)',
     'section': '57',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For s. 57(1)(a), where the contributor died before 1 January 1987 with no '
                  "retirement pension payable for the month of death, the contributor's retirement "
                  'pension is twenty-five per cent of average monthly pensionable earnings calculated '
                  'under ss. 46 to 53, with ss. 46(3) to (6) and 47 not applying, s. 48(1) read as '
                  'total pensionable earnings divided by the months in the contributory period, and s. '
                  '51 read by reference to the year of death. Prose conditions marked debt (Design '
                  'Plan v2).',
     'conditions': ['the contributor died before January 1, 1987',
                    'no retirement pension was payable to the contributor for the month in which the '
                    'contributor died',
                    'average monthly pensionable earnings are calculated under sections 46 to 53 as '
                    'modified by subparagraphs 57(2)(b)(i) to (iii)'],
     'overrides': [{'kind': 'exception',
                    'target': '46(3)',
                    'targetEncoded': False,
                    'words': 'subsections 46(3) to (6) and section 47 are not applicable',
                    'note': 'The s. 57(2)(b) calculation is made without the s. 46(3) to (6) '
                            'adjustments and s. 47 (outside this block except s. 46(5)).'},
                   {'kind': 'exception',
                    'target': '46(3.1)',
                    'targetEncoded': False,
                    'words': 'subsections 46(3) to (6) and section 47 are not applicable',
                    'note': ''},
                   {'kind': 'exception',
                    'target': '46(4)',
                    'targetEncoded': False,
                    'words': 'subsections 46(3) to (6) and section 47 are not applicable',
                    'note': ''},
                   {'kind': 'exception',
                    'target': '46(5)',
                    'targetEncoded': False,
                    'words': 'subsections 46(3) to (6) and section 47 are not applicable',
                    'note': 'Encoded here as CPP-46-5.'},
                   {'kind': 'exception',
                    'target': '46(6)',
                    'targetEncoded': False,
                    'words': 'subsections 46(3) to (6) and section 47 are not applicable',
                    'note': ''},
                   {'kind': 'exception',
                    'target': '47',
                    'targetEncoded': False,
                    'words': 'subsections 46(3) to (6) and section 47 are not applicable',
                    'note': ''},
                   {'kind': 'deeming',
                    'target': '48(1)',
                    'targetEncoded': False,
                    'words': 'subsection 48(1) shall be read as follows',
                    'note': 'Subparagraph (ii) supplies read-as wording for s. 48(1) in this '
                            'calculation.'},
                   {'kind': 'deeming',
                    'target': '51',
                    'targetEncoded': False,
                    'words': 'section 51 shall be read as though for the reference therein',
                    'note': 'Subparagraph (iii): s. 51 read by reference to the year of death.'},
                   {'kind': 'subjectTo',
                    'target': '48(2)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections (2), (3) and (4)',
                    'note': 'Inside the read-as text of s. 48(1) that s. 57(2)(b)(ii) supplies: the '
                            'modified s. 48(1) stays subject to s. 48(2) to (4), outside this block.'},
                   {'kind': 'subjectTo',
                    'target': '48(3)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections (2), (3) and (4)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '48(4)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections (2), (3) and (4)',
                    'note': ''}],
     'quote': '(b) in the case of a contributor who died before January 1, 1987 and to whom no '
              'retirement pension was payable for the month in which he died, an amount equal to '
              'twenty-five per cent of his average monthly pensionable earnings, calculated as '
              'provided in sections 46 to 53 except that, in making that calculation, (i) subsections '
              '46(3) to (6) and section 47 are not applicable, (ii) subsection 48(1) shall be read as '
              'follows: “48 (1) Subject to subsections (2), (3) and (4), the average monthly '
              'pensionable earnings of a contributor are an amount calculated by dividing his total '
              'pensionable earnings by the total number of months in his contributory period.”, and '
              '(iii) section 51 shall be read as though for the reference therein to the year in which '
              'a benefit becomes payable to the contributor there were substituted a reference to the '
              'year in which the contributor died; and',
     'formula': {'rate': ['25/100', {'var': 'averageMonthlyPensionableEarnings'}]},
     'amounts': [['share of average monthly pensionable earnings, per cent', 25, 100]],
     'defLinks': []},
    {'id': 'CPP-57-2-C-i',
     'provision': '57(2)(c)(i)',
     'section': '57',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For s. 57(1)(a), where the contributor died on or after 1 January 1987 with no '
                  "retirement pension payable for the month of death, the contributor's retirement "
                  'pension is twenty-five per cent of average monthly pensionable earnings calculated '
                  'under s. 57(3). Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the contributor died on or after January 1, 1987',
                    'a retirement pension was not payable for the month in which the contributor died'],
     'overrides': [],
     'quote': '(c) in the case of a contributor who died on or after January 1, 1987, (i) where a '
              'retirement pension was not payable for the month in which the contributor died, an '
              'amount equal to twenty-five per cent of his average monthly pensionable earnings, '
              'calculated as provided in subsection (3), or',
     'formula': {'rate': ['25/100', {'var': 'averageMonthlyPensionableEarnings'}]},
     'amounts': [['share of average monthly pensionable earnings, per cent', 25, 100]],
     'defLinks': ['CPP-57-3']},
    {'id': 'CPP-57-2-C-ii',
     'provision': '57(2)(c)(ii)',
     'section': '57',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For s. 57(1)(a), where the contributor died on or after 1 January 1987 with a '
                  "retirement pension payable for the month of death, the contributor's retirement "
                  'pension is twenty-five per cent of average monthly pensionable earnings under s. '
                  '57(3), multiplied by the ratio of the Pension Index for the year of that month to '
                  'the Pension Index for the year the retirement pension first became payable (for a '
                  'pension first payable before 1974, the earlier Index is taken without the 1.02 '
                  'limitation of former s. 43.1(2)(a), R.S.C. 1970, c. C-5). Prose conditions marked '
                  'debt (Design Plan v2).',
     'conditions': ['the contributor died on or after January 1, 1987',
                    'a retirement pension was payable for the month in which the contributor died',
                    'where the retirement pension first became payable before 1974, the Pension Index '
                    "for that year is taken as if not limited to 1.02 times the preceding year's"],
     'overrides': [],
     'quote': '(ii) where a retirement pension was payable for the month in which the contributor '
              'died, the product obtained by multiplying (A) an amount equal to twenty-five per cent '
              'of his average monthly pensionable earnings, calculated as provided in subsection (3), '
              'by (B) the ratio that the Pension Index for the year that includes that month bears to '
              'the Pension Index for the year in which the retirement pension first became payable, '
              'calculated, where the year in which the retirement pension first became payable was '
              'prior to 1974, as if the Pension Index for that year had not been subject to the '
              'limitation referred to in paragraph 43.1(2)(a) of the Canada Pension Plan , chapter C-5 '
              'of the Revised Statutes of Canada, 1970, of 1.02 times the Pension Index for the '
              'preceding year.',
     'formula': {'mul': [{'rate': ['25/100', {'var': 'averageMonthlyPensionableEarnings'}]},
                         {'var': 'pensionIndexRatioDeathToStart'}]},
     'amounts': [['share of average monthly pensionable earnings, per cent', 25, 100],
                 ['former Pension Index limitation, times', 102, 100]],
     'defLinks': ['CPP-57-3']},
    {'id': 'CPP-57-3',
     'provision': '57(3)',
     'section': '57',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Subject to s. 48(2), (3) and (4), for s. 57(2)(c) the contributor's average monthly "
                  'pensionable earnings are total pensionable earnings divided by the greater of the '
                  'months in the contributory period and thirty-six, with s. 51 applying, read by '
                  'reference to the year of death where no retirement pension was payable for the '
                  'month of death. Prose formula debt: the core expression language has no division by '
                  'a variable, so the quotient is not typed. Prose conditions marked debt (Design Plan '
                  'v2).',
     'conditions': ['the divisor is the total number of months in the contributory period or '
                    'thirty-six, whichever is greater',
                    'where a retirement pension was payable for the month of death, section 51 applies',
                    'where no retirement pension was payable for the month of death, section 51 '
                    'applies read by reference to the year of death'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '48(2)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections 48(2), (3) and (4)',
                    'note': 'Drop-out rules, outside this block (cpp-retirement and '
                            'cpp-adjustments-admin).'},
                   {'kind': 'subjectTo',
                    'target': '48(3)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections 48(2), (3) and (4)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '48(4)',
                    'targetEncoded': False,
                    'words': 'Subject to subsections 48(2), (3) and (4)',
                    'note': ''}],
     'quote': 'Subject to subsections 48(2), (3) and (4), the average monthly pensionable earnings of '
              'a contributor is an amount calculated by dividing his total pensionable earnings by the '
              'total number of months in his contributory period or by thirty-six, whichever is '
              'greater, and (a) in the case of a contributor to whom a retirement pension was payable '
              'for the month in which he died, section 51 applies; or (b) in the case of a contributor '
              'to whom no retirement pension was payable for the month in which he died, section 51 '
              'applies but the reference therein to the year in which a benefit becomes payable to the '
              'contributor shall be read as a reference to the year in which the contributor died.',
     'formula': None,
     'amounts': [['minimum divisor, number', 36, 1]],
     'defLinks': []},
    {'id': 'CPP-58-1-A',
     'provision': '58(1)(a)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Subject to s. 58, for a month before January 2019, the basic monthly survivor's "
                  'pension of a survivor under 65 to whom no retirement pension is payable under the '
                  'Act or a provincial pension plan is the flat rate benefit (s. 58(1.1)) plus 37.5% '
                  "of the contributor's retirement pension (the aggregate of the s. 58(3), (3.1) and "
                  "(3.4) portions), reduced by 1/120 for each month by which the survivor's age at the "
                  "contributor's death was under forty-five years (unless the survivor was a survivor "
                  'with dependent children at the death, or is disabled), and reduced the same way, at '
                  'the age then reached, when the survivor later ceases to be a survivor with '
                  'dependent children (not then disabled) or ceases to be disabled (not then a '
                  'survivor with dependent children). The reduction words continue paragraph (a) '
                  'itself (a ContinuedParagraph in the XML, after subparagraph (ii) and before (iii) '
                  'and (iv)), so the encoding reduces the whole basic monthly amount, flat rate '
                  'included. The formula takes monthsUnder45 as the total of the months counted by '
                  'each reduction that applies ("and reduced"), zero where none applies: the '
                  'cumulative reading, chosen over reading the later reduction as displacing the '
                  'first. A single reduction (for example on ceasing to be a survivor with dependent '
                  'children before age 35) or the two reductions together can pass 120 months; the '
                  'reduced amount is floored at zero, on the reading that a reduction cannot take the '
                  'amount below nil (the text has no express floor words). Prose conditions marked '
                  'debt (Design Plan v2).',
     'conditions': ['the survivor has not reached 65 years of age',
                    'no retirement pension is payable to the survivor under this Act or a provincial '
                    'pension plan',
                    'the month is before January 2019',
                    'monthsUnder45 is the total of the months counted by each reduction that applies: '
                    "the months by which the survivor's age was less than forty-five years at the "
                    "contributor's death, unless the survivor was then a survivor with dependent "
                    'children or is disabled; and, on later ceasing to be a survivor with dependent '
                    'children (and not then disabled) or ceasing to be disabled (and not then a '
                    "survivor with dependent children), the months by which the survivor's age at that "
                    'time is less than forty-five years'],
     'overrides': [{'kind': 'subjectTo',
                    'target': 'this section',
                    'targetEncoded': False,
                    'words': 'Subject to this section',
                    'note': 'Yields to the rest of s. 58, including the combined-benefit rules in s. '
                            '58(2), (6) to (8.1).'}],
     'quote': '(1) Subject to this section, a survivor’s pension payable to the survivor of a '
              'contributor is a basic monthly amount as follows: (a) in the case of a survivor who has '
              'not reached 65 years of age and to whom no retirement pension is payable under this Act '
              'or a provincial pension plan, for any month before January 2019, a basic monthly amount '
              'consisting of (i) a flat rate benefit, calculated as provided in subsection (1.1), and '
              '(ii) 37.5% of the amount of the contributor’s retirement pension, which amount is '
              'calculated as the aggregate of (A) the amount calculated as provided in subsection (3), '
              '(B) the amount calculated as provided in subsection (3.1), and (C) the amount '
              'calculated as provided in subsection (3.4), reduced, unless the survivor was at the '
              'time of the death of the contributor a survivor with dependent children or unless he is '
              'disabled, by 1/120 for each month by which the age of the survivor at the time of the '
              'death of the contributor is less than forty-five years, and reduced, if at any time '
              'after the death of the contributor the survivor ceases to be (iii) a survivor with '
              'dependent children and is not at that time disabled, or (iv) disabled and is not at '
              'that time a survivor with dependent children, by 1/120 for each month by which the age '
              'of the survivor at that time is less than forty-five years;',
     'formula': {'excess': [{'add': [{'var': 'flatRateBenefit'},
                                     {'rate': ['375/1000',
                                               {'add': [{'add': [{'var': 'portionBase'},
                                                                 {'var': 'portionFirstAdditional'}]},
                                                        {'var': 'portionSecondAdditional'}]}]}]},
                            {'mul': [{'rate': ['1/120',
                                               {'add': [{'var': 'flatRateBenefit'},
                                                        {'rate': ['375/1000',
                                                                  {'add': [{'add': [{'var': 'portionBase'},
                                                                                    {'var': 'portionFirstAdditional'}]},
                                                                           {'var': 'portionSecondAdditional'}]}]}]}]},
                                     {'var': 'monthsUnder45'}]}]},
     'amounts': [['age, years', 65, 1],
                 ['earnings-related share, %', 375, 1000],
                 ['reduction per month, fraction', 1, 120],
                 ['age line in words, years', 45, 1]],
     'defLinks': ['CPP-58-1.1-A', 'CPP-58-1.1-B', 'CPP-58-3', 'CPP-58-3.1', 'CPP-58-3.4']},
    {'id': 'CPP-58-1-A.1',
     'provision': '58(1)(a.1)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Subject to s. 58, for a month after December 2018, the basic monthly survivor's "
                  'pension of a survivor under 65 to whom no retirement pension is payable under the '
                  'Act or a provincial pension plan is the flat rate benefit plus 37.5% of the '
                  "aggregate of the s. 58(3), (3.1) and (3.4) portions of the contributor's retirement "
                  'pension, with no age reduction. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the survivor has not reached 65 years of age',
                    'no retirement pension is payable to the survivor under this Act or a provincial '
                    'pension plan',
                    'the month is after December 2018'],
     'overrides': [{'kind': 'subjectTo',
                    'target': 'this section',
                    'targetEncoded': False,
                    'words': 'Subject to this section',
                    'note': 'The lead-in of s. 58(1) governs each paragraph.'}],
     'quote': '(a.1) in the case of a survivor who has not reached 65 years of age and to whom no '
              'retirement pension is payable under this Act or a provincial pension plan, for any '
              'month after December 2018, a basic monthly amount consisting of (i) a flat rate '
              'benefit, calculated as provided in subsection (1.1), and (ii) 37.5% of the amount of '
              'the contributor’s retirement pension, which amount is calculated as the aggregate of '
              '(A) the amount calculated as provided in subsection (3), (B) the amount calculated as '
              'provided in subsection (3.1), and (C) the amount calculated as provided in subsection '
              '(3.4); and',
     'formula': {'add': [{'var': 'flatRateBenefit'},
                         {'rate': ['375/1000',
                                   {'add': [{'add': [{'var': 'portionBase'},
                                                     {'var': 'portionFirstAdditional'}]},
                                            {'var': 'portionSecondAdditional'}]}]}]},
     'amounts': [['age, years', 65, 1], ['earnings-related share, %', 375, 1000]],
     'defLinks': ['CPP-58-1.1-A', 'CPP-58-1.1-B', 'CPP-58-3', 'CPP-58-3.1', 'CPP-58-3.4']},
    {'id': 'CPP-58-1-B',
     'provision': '58(1)(b)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Subject to s. 58, the basic monthly survivor's pension of a survivor who has "
                  'reached 65 and to whom no retirement pension is payable under the Act or a '
                  'provincial pension plan is 60% of the aggregate of the s. 58(3), (3.1) and (3.4) '
                  "portions of the contributor's retirement pension. Prose conditions marked debt "
                  '(Design Plan v2).',
     'conditions': ['the survivor has reached 65 years of age',
                    'no retirement pension is payable to the survivor under this Act or a provincial '
                    'pension plan'],
     'overrides': [{'kind': 'subjectTo',
                    'target': 'this section',
                    'targetEncoded': False,
                    'words': 'Subject to this section',
                    'note': 'The lead-in of s. 58(1) governs each paragraph.'}],
     'quote': '(b) in the case of a survivor who has reached 65 years of age and to whom no retirement '
              'pension is payable under this Act or a provincial pension plan, a basic monthly amount '
              'equal to 60% of the amount of the contributor’s retirement pension, which amount is '
              'calculated as the aggregate of (i) the amount calculated as provided in subsection (3), '
              '(ii) the amount calculated as provided in subsection (3.1), and (iii) the amount '
              'calculated as provided in subsection (3.4).',
     'formula': {'rate': ['60/100',
                          {'add': [{'add': [{'var': 'portionBase'}, {'var': 'portionFirstAdditional'}]},
                                   {'var': 'portionSecondAdditional'}]}]},
     'amounts': [['age, years', 65, 1], ["share of the contributor's pension, %", 60, 100]],
     'defLinks': ['CPP-58-3', 'CPP-58-3.1', 'CPP-58-3.4']},
    {'id': 'CPP-58-1.1-A',
     'provision': '58(1.1)(a)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'The flat rate benefit referred to in s. 58(1)(a)(i) and (a.1)(i) is, in 1986, '
                  'ninety-one dollars and six cents.',
     'conditions': ['the year is 1986'],
     'overrides': [],
     'quote': '(1.1) The amount of the flat rate benefit referred to in subparagraphs (1)(a)(i) and '
              '(a.1)(i) is (a) in the year 1986, ninety-one dollars and six cents; or',
     'formula': {'lit': '9106/100'},
     'amounts': [['1986 flat rate benefit, dollars in words', 9106, 100]],
     'defLinks': []},
    {'id': 'CPP-58-1.1-B',
     'provision': '58(1.1)(b)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In 1987 or a later year, the flat rate benefit is the flat rate benefit that would '
                  'have been payable for a month in the preceding year, multiplied by the ratio of the '
                  'Pension Index for the year in which the flat rate benefit commences to be payable '
                  'to the Pension Index for the preceding year. Prose conditions marked debt (Design '
                  'Plan v2).',
     'conditions': ['the year is 1987 or a subsequent year'],
     'overrides': [],
     'quote': '(b) in the year 1987 or any subsequent year, an amount calculated by multiplying (i) '
              'the amount of the flat rate benefit that would have been payable for a month in the '
              'year preceding that year by (ii) the ratio that the Pension Index for the year in which '
              'the flat rate benefit commences to be payable bears to the Pension Index for the year '
              'preceding that year.',
     'formula': {'mul': [{'var': 'priorYearFlatRateBenefit'},
                         {'var': 'pensionIndexRatioToPrecedingYear'}]},
     'amounts': [],
     'defLinks': []},
    {'id': 'CPP-58-2-A',
     'provision': '58(2)(a)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Where a survivor's pension under the Act and a retirement pension under the Act or "
                  'a provincial pension plan are both payable to a survivor under 65 whose retirement '
                  "pension commences after 31 December 1997, the basic monthly survivor's pension is "
                  'the aggregate of: (i) the flat rate benefit (or, if a post-retirement disability '
                  'benefit is payable, the greater of the two) plus the lesser of C - D on the base '
                  'portion (C is 37.5% of the s. 58(3) portion, D the lesser of 40% of C and 40% of '
                  "the survivor's own base portion under s. 46(1)(a)) and the amount that brings the "
                  "survivor's own base portion up to a benefit of 25% of 1/12 of the survivor's "
                  'Maximum Pensionable Earnings Average; (ii) C - D on the first additional portion '
                  '(s. 58(3.1); s. 46(1)(b)); and (iii) C - D on the second additional portion (s. '
                  "58(3.4); s. 46(1)(c)). The survivor's own portions are taken without s. 46(3) to "
                  '(6) (or (3.1) to (6)) and adjusted under s. 45(2); the Maximum Pensionable Earnings '
                  'Average is for the later of the year the survivor first became qualified (s. 58(9)) '
                  'and the year the retirement pension commenced, adjusted under s. 45(2). The '
                  "post-retirement disability benefit input is zero where none is payable. The text's "
                  '"an amount that, when added to" X "is equal to" Y is encoded as the excess of Y '
                  'over X (nil where X is the larger), on the reading that an amount payable is not '
                  'negative; the text has no express floor words. Prose conditions marked debt (Design '
                  'Plan v2).',
     'conditions': ["a survivor's pension under this Act and a retirement pension under this Act or a "
                    'provincial pension plan are payable to the survivor',
                    'the survivor has not reached sixty-five years of age',
                    "the survivor's retirement pension commences to be payable after December 31, 1997",
                    'postRetirementDisabilityBenefit is zero unless a post-retirement disability '
                    'benefit is payable to the survivor',
                    "the survivor's own portions are calculated under paragraphs 46(1)(a), (b) and (c) "
                    'without regard to subsections 46(3) to (6) or (3.1) to (6), and adjusted in '
                    'accordance with subsection 45(2)'],
     'overrides': [],
     'quote': '(2) Where a survivor’s pension under this Act and a retirement pension under this Act '
              'or under a provincial pension plan are payable to the survivor of a contributor, the '
              'basic monthly amount of the survivor’s pension payable to the survivor is (a) in the '
              'case of a survivor who has not reached sixty-five years of age and whose retirement '
              'pension commences to be payable after December 31, 1997, the aggregate of (i) the '
              'aggregate of (A) a flat rate benefit, calculated as provided in subsection (1.1), or, '
              'if a post-retirement disability benefit is payable to the survivor, the greater of (I) '
              'the flat rate benefit, and (II) the post-retirement disability benefit, and (B) the '
              'lesser of (I) the amount determined by the formula C – D where C is 37.5% of the amount '
              'of the portion of the contributor’s retirement pension, which amount is calculated as '
              'provided in subsection (3), and D is the lesser of (1) 40% of C, and (2) 40% of the '
              'amount of the portion of the survivor’s retirement pension, which amount is calculated '
              'as provided in paragraph 46(1)(a), without regard to subsections 46(3) to (6), and '
              'adjusted in accordance with subsection 45(2), and (II) an amount that, when added to '
              'the amount of the portion of the survivor’s retirement pension that is calculated as '
              'provided in paragraph 46(1)(a), without regard to subsections 46(3) to (6), and '
              'adjusted in accordance with subsection 45(2), is equal to the amount of a benefit of '
              '25% of 1/12 of the survivor’s Maximum Pensionable Earnings Average for the later of the '
              'year in which the survivor first became qualified to receive the survivor’s pension and '
              'the year in which the survivor’s retirement pension commenced to be payable, adjusted '
              'in accordance with subsection 45(2) as if the benefit had commenced to be payable in '
              'the later of the year in which the survivor first became qualified to receive the '
              'survivor’s pension and the year in which the survivor’s retirement pension commenced to '
              'be payable, (ii) the amount determined by the formula C – D where C is 37.5% of the '
              'amount of the portion of the contributor’s retirement pension, which amount is '
              'calculated as provided in subsection (3.1), and D is the lesser of (1) 40% of C, and '
              '(2) 40% of the amount of the portion of the survivor’s retirement pension, which amount '
              'is calculated as provided in paragraph 46(1)(b), without regard to subsections 46(3.1) '
              'to (6), and adjusted in accordance with subsection 45(2), and (iii) the amount '
              'determined by the formula C – D where C is 37.5% of the amount of the portion of the '
              'contributor’s retirement pension, which amount is calculated as provided in subsection '
              '(3.4), and D is the lesser of (1) 40% of C, and (2) 40% of the amount of the portion of '
              'the survivor’s retirement pension, which amount is calculated as provided in paragraph '
              '46(1)(c), without regard to subsections 46(3.1) to (6) and adjusted in accordance with '
              'subsection 45(2);',
     'formula': {'add': [{'add': [{'add': [{'greater': [{'var': 'flatRateBenefit'},
                                                        {'var': 'postRetirementDisabilityBenefit'}]},
                                           {'lesser': [{'sub': [{'rate': ['375/1000',
                                                                          {'var': 'portionBase'}]},
                                                                {'lesser': [{'rate': ['40/100',
                                                                                      {'rate': ['375/1000',
                                                                                                {'var': 'portionBase'}]}]},
                                                                            {'rate': ['40/100',
                                                                                      {'var': 'survivorOwnBasePortion'}]}]}]},
                                                       {'excess': [{'rate': ['25/100',
                                                                             {'rate': ['1/12',
                                                                                       {'var': 'survivorMpeaIndexed'}]}]},
                                                                   {'var': 'survivorOwnBasePortion'}]}]}]},
                                  {'sub': [{'rate': ['375/1000', {'var': 'portionFirstAdditional'}]},
                                           {'lesser': [{'rate': ['40/100',
                                                                 {'rate': ['375/1000',
                                                                           {'var': 'portionFirstAdditional'}]}]},
                                                       {'rate': ['40/100',
                                                                 {'var': 'survivorOwnFirstAdditionalPortion'}]}]}]}]},
                         {'sub': [{'rate': ['375/1000', {'var': 'portionSecondAdditional'}]},
                                  {'lesser': [{'rate': ['40/100',
                                                        {'rate': ['375/1000',
                                                                  {'var': 'portionSecondAdditional'}]}]},
                                              {'rate': ['40/100',
                                                        {'var': 'survivorOwnSecondAdditionalPortion'}]}]}]}]},
     'amounts': [['age in words, years', 65, 1],
                 ["share of the contributor's portion, %", 375, 1000],
                 ['reduction cap, %', 40, 100],
                 ['benefit rate, %', 25, 100],
                 ['monthly fraction, fraction', 1, 12]],
     'defLinks': ['CPP-58-9', 'CPP-58-1.1-A', 'CPP-58-1.1-B', 'CPP-58-3', 'CPP-58-3.1', 'CPP-58-3.4']},
    {'id': 'CPP-58-2-B',
     'provision': '58(2)(b)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Where both pensions are payable to a survivor under 65 whose retirement pension '
                  "commences before 1 January 1998, the basic monthly survivor's pension is the flat "
                  'rate benefit plus the lesser of 37.5% of the s. 58(3) portion and the amount that '
                  "brings the survivor's retirement pension (without s. 46(3) to (6), adjusted under "
                  "s. 45(2)) up to a benefit of 25% of 1/12 of the average of the Year's Maximum "
                  'Pensionable Earnings for the later of the year the survivor first became qualified '
                  'and the year the retirement pension commenced and the two preceding years, adjusted '
                  'under s. 45(2). The text\'s "an amount that, when added to" X "is equal to" Y is '
                  'encoded as the excess of Y over X (nil where X is the larger), on the reading that '
                  'an amount payable is not negative; the text has no express floor words. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ["a survivor's pension under this Act and a retirement pension under this Act or a "
                    'provincial pension plan are payable to the survivor',
                    'the survivor has not reached sixty-five years of age',
                    "the survivor's retirement pension commences to be payable before January 1, 1998"],
     'overrides': [],
     'quote': '(b) in the case of a survivor who has not reached sixty-five years of age and whose '
              'retirement pension commences to be payable before January 1, 1998, the aggregate of (i) '
              'a flat rate benefit, calculated as provided in subsection (1.1), and (ii) the lesser of '
              '(A) 37.5% of the amount of the contributor’s retirement pension, calculated as provided '
              'in subsection (3), and (B) an amount that, when added to the survivor’s retirement '
              'pension (calculated without regard to subsections 46(3) to (6) but in accordance with '
              'subsection 45(2)), is equal to the amount of a benefit of 25% of 1/12 of the average of '
              'the Year’s Maximum Pensionable Earnings for the later of the year in which the survivor '
              'first became qualified to receive the survivor’s pension and the year in which the '
              'survivor’s retirement pension commenced to be payable, and for each of the two '
              'preceding years, adjusted in accordance with subsection 45(2) as if the benefit had '
              'commenced to be payable in the later of the year in which the survivor first became '
              'qualified to receive the survivor’s pension and the year in which the survivor’s '
              'retirement pension commenced to be payable; or',
     'formula': {'add': [{'var': 'flatRateBenefit'},
                         {'lesser': [{'rate': ['375/1000', {'var': 'portionBase'}]},
                                     {'excess': [{'rate': ['25/100',
                                                           {'rate': ['1/12',
                                                                     {'var': 'ympeThreeYearAverageIndexed'}]}]},
                                                 {'var': 'survivorRetirementPension'}]}]}]},
     'amounts': [['preceding years in words, preceding years', 2, 1],
                 ['age in words, years', 65, 1],
                 ["share of the contributor's portion, %", 375, 1000],
                 ['benefit rate, %', 25, 100],
                 ['monthly fraction, fraction', 1, 12]],
     'defLinks': ['CPP-58-9', 'CPP-58-1.1-A', 'CPP-58-1.1-B', 'CPP-58-3']},
    {'id': 'CPP-58-2-C',
     'provision': '58(2)(c)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Where both pensions are payable to a survivor who has reached 65, was born after 31 '
                  'December 1932 and whose retirement pension commences after 31 December 1997, the '
                  "basic monthly survivor's pension is the aggregate of: (i) the lesser of A - B on "
                  'the base portion (A is 60% of the s. 58(3) portion, B the lesser of 40% of A and '
                  "40% of the survivor's own base portion) and the amount that brings the survivor's "
                  "own base portion up to a benefit of 25% of 1/12 of the survivor's Maximum "
                  'Pensionable Earnings Average; (ii) A - B on the first additional portion; and (iii) '
                  "A - B on the second additional portion, the survivor's own portions and the average "
                  'taken as in s. 58(2)(a). The text\'s "an amount that, when added to" X "is equal '
                  'to" Y is encoded as the excess of Y over X (nil where X is the larger), on the '
                  'reading that an amount payable is not negative; the text has no express floor '
                  'words. Prose conditions marked debt (Design Plan v2).',
     'conditions': ["a survivor's pension under this Act and a retirement pension under this Act or a "
                    'provincial pension plan are payable to the survivor',
                    'the survivor has reached 65 years of age',
                    'the survivor was born after December 31, 1932',
                    "the survivor's retirement pension commences to be payable after December 31, "
                    '1997'],
     'overrides': [],
     'quote': '(c) in the case of a survivor who has reached 65 years of age and who was born after '
              'December 31, 1932 and whose retirement pension commences to be payable after December '
              '31, 1997, the aggregate of (i) the lesser of (A) the amount determined by the formula A '
              '– B where A is 60% of the amount of the portion of the contributor’s retirement '
              'pension, which amount is calculated as provided in subsection (3), and B is the lesser '
              'of (I) 40% of A, and (II) 40% of the amount of the portion of the survivor’s retirement '
              'pension, which amount is calculated as provided in paragraph 46(1)(a), without regard '
              'to subsections 46(3) to (6), and adjusted in accordance with subsection 45(2), and (B) '
              'an amount that, when added to the amount of the portion of the survivor’s retirement '
              'pension that is calculated as provided in paragraph 46(1)(a), without regard to '
              'subsections 46(3) to (6), and adjusted in accordance with subsection 45(2), is equal to '
              'the amount of a benefit of 25% of 1/12 of the survivor’s Maximum Pensionable Earnings '
              'Average for the later of the year in which the survivor first became qualified to '
              'receive the survivor’s pension and the year in which the survivor’s retirement pension '
              'commenced to be payable, adjusted in accordance with subsection 45(2) as if the benefit '
              'had commenced to be payable in the later of the year in which the survivor first became '
              'qualified to receive the survivor’s pension and the year in which the survivor’s '
              'retirement pension commenced to be payable, (ii) the amount determined by the formula A '
              '– B where A is 60% of the amount of the portion of the contributor’s retirement '
              'pension, which amount is calculated as provided in subsection (3.1), and B is the '
              'lesser of (I) 40% of A, and (II) 40% of the amount of the portion of the survivor’s '
              'retirement pension, which amount is calculated as provided in paragraph 46(1)(b), '
              'without regard to subsections 46(3.1) to (6), and adjusted in accordance with '
              'subsection 45(2), and (iii) the amount determined by the formula A – B where A is 60% '
              'of the amount of the portion of the contributor’s retirement pension, which amount is '
              'calculated as provided in subsection (3.4), and B is the lesser of (I) 40% of A, and '
              '(II) 40% of the amount of the portion of the survivor’s retirement pension, which '
              'amount is calculated as provided in paragraph 46(1)(c), without regard to subsections '
              '46(3.1) to (6), and adjusted in accordance with subsection 45(2); or',
     'formula': {'add': [{'add': [{'lesser': [{'sub': [{'rate': ['60/100', {'var': 'portionBase'}]},
                                                       {'lesser': [{'rate': ['40/100',
                                                                             {'rate': ['60/100',
                                                                                       {'var': 'portionBase'}]}]},
                                                                   {'rate': ['40/100',
                                                                             {'var': 'survivorOwnBasePortion'}]}]}]},
                                              {'excess': [{'rate': ['25/100',
                                                                    {'rate': ['1/12',
                                                                              {'var': 'survivorMpeaIndexed'}]}]},
                                                          {'var': 'survivorOwnBasePortion'}]}]},
                                  {'sub': [{'rate': ['60/100', {'var': 'portionFirstAdditional'}]},
                                           {'lesser': [{'rate': ['40/100',
                                                                 {'rate': ['60/100',
                                                                           {'var': 'portionFirstAdditional'}]}]},
                                                       {'rate': ['40/100',
                                                                 {'var': 'survivorOwnFirstAdditionalPortion'}]}]}]}]},
                         {'sub': [{'rate': ['60/100', {'var': 'portionSecondAdditional'}]},
                                  {'lesser': [{'rate': ['40/100',
                                                        {'rate': ['60/100',
                                                                  {'var': 'portionSecondAdditional'}]}]},
                                              {'rate': ['40/100',
                                                        {'var': 'survivorOwnSecondAdditionalPortion'}]}]}]}]},
     'amounts': [['age, years', 65, 1],
                 ["share of the contributor's portion, %", 60, 100],
                 ['reduction cap, %', 40, 100],
                 ['benefit rate, %', 25, 100],
                 ['monthly fraction, fraction', 1, 12]],
     'defLinks': ['CPP-58-9', 'CPP-58-3', 'CPP-58-3.1', 'CPP-58-3.4']},
    {'id': 'CPP-58-2-D',
     'provision': '58(2)(d)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "In any other case where both pensions are payable, the basic monthly survivor's "
                  'pension is the aggregate of the lesser of 60% of the s. 58(3) portion and the '
                  "amount that brings the survivor's own base portion up to a benefit of 25% of 1/12 "
                  "of the average of the Year's Maximum Pensionable Earnings for the later of the year "
                  'the survivor first became qualified and the year the retirement pension commenced '
                  'and the two preceding years; 60% of the s. 58(3.1) portion; and 60% of the s. '
                  '58(3.4) portion. The text\'s "an amount that, when added to" X "is equal to" Y is '
                  'encoded as the excess of Y over X (nil where X is the larger), on the reading that '
                  'an amount payable is not negative; the text has no express floor words. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ["a survivor's pension under this Act and a retirement pension under this Act or a "
                    'provincial pension plan are payable to the survivor',
                    'none of paragraphs 58(2)(a) to (c) applies',
                    "the survivor's own base portion is calculated under paragraph 46(1)(a) without "
                    'regard to subsections 46(3) to (6), and adjusted in accordance with subsection '
                    '45(2)'],
     'overrides': [],
     'quote': '(d) in any other case, the aggregate of (i) the lesser of (A) 60% of the amount of the '
              'portion of the contributor’s retirement pension, which amount is calculated as provided '
              'in subsection (3), and (B) an amount that, when added to the amount of the portion of '
              'the survivor’s retirement pension that is calculated as provided in paragraph 46(1)(a), '
              'without regard to subsections 46(3) to (6), and adjusted in accordance with subsection '
              '45(2), is equal to the amount of a benefit of 25% of 1/12 of the average of the Year’s '
              'Maximum Pensionable Earnings for the later of the year in which the survivor first '
              'became qualified to receive the survivor’s pension and the year in which the survivor’s '
              'retirement pension commenced to be payable, and for each of the two preceding years, '
              'adjusted in accordance with subsection 45(2) as if the benefit had commenced to be '
              'payable in the later of the year in which the survivor first became qualified to '
              'receive the survivor’s pension and the year in which the survivor’s retirement pension '
              'commenced to be payable, (ii) 60% of the amount of the portion of the contributor’s '
              'retirement pension, which amount is calculated as provided in subsection (3.1), and '
              '(iii) 60% of the amount of the portion of the contributor’s retirement pension, which '
              'amount is calculated as provided in subsection (3.4).',
     'formula': {'add': [{'add': [{'lesser': [{'rate': ['60/100', {'var': 'portionBase'}]},
                                              {'excess': [{'rate': ['25/100',
                                                                    {'rate': ['1/12',
                                                                              {'var': 'ympeThreeYearAverageIndexed'}]}]},
                                                          {'var': 'survivorOwnBasePortion'}]}]},
                                  {'rate': ['60/100', {'var': 'portionFirstAdditional'}]}]},
                         {'rate': ['60/100', {'var': 'portionSecondAdditional'}]}]},
     'amounts': [['preceding years in words, preceding years', 2, 1],
                 ["share of the contributor's portion, %", 60, 100],
                 ['benefit rate, %', 25, 100],
                 ['monthly fraction, fraction', 1, 12]],
     'defLinks': ['CPP-58-9', 'CPP-58-3', 'CPP-58-3.1', 'CPP-58-3.4']},
    {'id': 'CPP-58-3',
     'provision': '58(3)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "The portion of the contributor's retirement pension used for s. 58(1) and (2) is "
                  'the amount under s. 57(2)(a), (b) or (c), multiplied, for months commencing with '
                  'the month in which one of the events in paragraphs (a) to (e) occurs (a disability '
                  "arising after the death; the survivor reaching 65; the survivor's pension or the "
                  "survivor's retirement pension commencing, whichever is the later; the pension "
                  'becoming payable in other circumstances; or an adjustment after a division of '
                  'unadjusted pensionable earnings), by the ratio of the Pension Index for the year '
                  'including that month to the Pension Index for the year the contributor died (s. '
                  '58(4) for deaths before 1974). Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the month is a month commencing with the month in which one of the events in '
                    'paragraphs 58(3)(a) to (e) occurred',
                    'the ratio is the Pension Index for the year that includes that month over the '
                    'Pension Index for the year in which the contributor died'],
     'overrides': [],
     'quote': '(3) The amount of the portion of the contributor’s retirement pension that is to be '
              'used for the purposes of subsections (1) and (2) is an amount calculated as provided in '
              'paragraph 57(2)(a), (b) or (c), multiplied, for the purpose of calculating the monthly '
              'amount of the survivor’s pension for months commencing with the month in which (a) a '
              'survivor’s pension became payable to the survivor by reason of a disability that began '
              'after the death of the contributor, (b) the survivor reached sixty-five years of age, '
              'not having reached that age at the time of the death of the contributor, (c) the '
              'survivor’s pension under this Act or the survivor’s retirement pension under this Act '
              'or a provincial pension plan commenced to be payable, whichever is the later, (d) a '
              'survivor’s pension became payable to the survivor under this Act in circumstances other '
              'than those described in paragraph (a), (b) or (c), or (e) the survivor has had an '
              'adjustment to the survivor’s retirement pension pursuant to subsection 55(7) or 55.2(9) '
              'following a division of unadjusted pensionable earnings, by the ratio that the Pension '
              'Index for the year that includes that month bears to the Pension Index for the year in '
              'which the contributor died.',
     'formula': {'mul': [{'var': 'contributorRetirementPension57_2'},
                         {'var': 'pensionIndexRatioMonthToDeath'}]},
     'amounts': [['age in words, years', 65, 1]],
     'defLinks': ['CPP-57-2-A', 'CPP-57-2-B', 'CPP-57-2-C-i', 'CPP-57-2-C-ii', 'CPP-58-4']},
    {'id': 'CPP-58-3.1',
     'provision': '58(3.1)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "The first additional portion of the contributor's retirement pension used for s. "
                  '58(1) and (2) is the s. 58(3.2) amount, multiplied, for months from the month of an '
                  'event in s. 58(3)(a) to (e), by the ratio of the Pension Index for the year '
                  'including that month to the Pension Index for the year the contributor died. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['the month is a month commencing with the month in which one of the events in '
                    'paragraphs 58(3)(a) to (e) occurred'],
     'overrides': [],
     'quote': '(3.1) The amount of the portion of the contributor’s retirement pension that is to be '
              'used for the purposes of subsections (1) and (2) is an amount calculated as provided in '
              'subsection (3.2), multiplied, for the purpose of calculating the monthly amount of the '
              'survivor’s pension for months commencing with the month in which one of the events '
              'described in paragraphs 3(a) to (e) has occurred, by the ratio that the Pension Index '
              'for the year that includes that month bears to the Pension Index for the year in which '
              'the contributor died.',
     'formula': {'mul': [{'var': 'amount58_3_2'}, {'var': 'pensionIndexRatioMonthToDeath'}]},
     'amounts': [],
     'defLinks': ['CPP-58-3.2-A', 'CPP-58-3.2-B']},
    {'id': 'CPP-58-3.2-A',
     'provision': '58(3.2)(a)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For s. 58(3.1), where no retirement pension was payable for the month the '
                  "contributor died, the amount is 8.33% of the contributor's first additional monthly "
                  'pensionable earnings (s. 58(3.3)). Prose conditions marked debt (Design Plan v2).',
     'conditions': ['a retirement pension was not payable for the month in which the contributor died'],
     'overrides': [],
     'quote': '(3.2) The amount to be calculated for the purpose of subsection (3.1) is equal to (a) '
              'if a retirement pension was not payable for the month in which the contributor died, an '
              'amount equal to 8.33% of their first additional monthly pensionable earnings, or',
     'formula': {'rate': ['833/10000', {'var': 'firstAdditionalMonthlyPensionableEarnings'}]},
     'amounts': [['first additional rate, %', 833, 10000]],
     'defLinks': ['CPP-58-3.3']},
    {'id': 'CPP-58-3.2-B',
     'provision': '58(3.2)(b)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For s. 58(3.1), where a retirement pension was payable for the month the '
                  'contributor died, the amount is 8.33% of the first additional monthly pensionable '
                  'earnings multiplied by the ratio of the Pension Index for the year including that '
                  'month to the Pension Index for the year the retirement pension first became '
                  'payable. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['a retirement pension was payable for the month in which the contributor died'],
     'overrides': [],
     'quote': '(b) if a retirement pension was payable for the month in which the contributor died, an '
              'amount equal to the product obtained by multiplying (i) an amount equal to 8.33% of '
              'their first additional monthly pensionable earnings, by (ii) the ratio that the Pension '
              'Index for the year that includes that month bears to the Pension Index for the year in '
              'which the retirement pension first became payable.',
     'formula': {'mul': [{'rate': ['833/10000', {'var': 'firstAdditionalMonthlyPensionableEarnings'}]},
                         {'var': 'pensionIndexRatioDeathToStart'}]},
     'amounts': [['first additional rate, %', 833, 10000]],
     'defLinks': ['CPP-58-3.3']},
    {'id': 'CPP-58-3.3',
     'provision': '58(3.3)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "For s. 58(3.2), the contributor's first additional monthly pensionable earnings are "
                  'calculated under s. 48.1, with s. 51 applying, read by reference to the year of '
                  'death where no retirement pension was payable for the month of death. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['where a retirement pension was payable for the month of death, section 51 applies',
                    'where none was payable, section 51 applies read by reference to the year in which '
                    'the contributor died'],
     'overrides': [],
     'quote': '(3.3) For the purpose of subsection (3.2), the first additional monthly pensionable '
              'earnings of a contributor are an amount calculated as provided in section 48.1, and (a) '
              'in the case of a contributor to whom a retirement pension was payable for the month in '
              'which they died, section 51 applies; or (b) in the case of a contributor to whom no '
              'retirement pension was payable for the month in which they died, section 51 applies but '
              'the reference in that section to the year in which a benefit becomes payable to the '
              'contributor is to be read as a reference to the year in which the contributor died.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CPP-58-3.4',
     'provision': '58(3.4)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "The second additional portion of the contributor's retirement pension used for s. "
                  '58(1) and (2) is the s. 58(3.5) amount, multiplied, for months from the month of an '
                  'event in s. 58(3)(a) to (e), by the ratio of the Pension Index for the year '
                  'including that month to the Pension Index for the year the contributor died. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['the month is a month commencing with the month in which one of the events in '
                    'paragraphs 58(3)(a) to (e) occurred'],
     'overrides': [],
     'quote': '(3.4) The amount of the portion of the contributor’s retirement pension that is to be '
              'used for the purposes of subsections (1) and (2) is an amount calculated as provided in '
              'subsection (3.5), multiplied, for the purpose of calculating the monthly amount of the '
              'survivor’s pension for months commencing with the month in which one of the events '
              'described in paragraphs 3(a) to (e) has occurred, by the ratio that the Pension Index '
              'for the year that includes that month bears to the Pension Index for the year in which '
              'the contributor died.',
     'formula': {'mul': [{'var': 'amount58_3_5'}, {'var': 'pensionIndexRatioMonthToDeath'}]},
     'amounts': [],
     'defLinks': ['CPP-58-3.5-A', 'CPP-58-3.5-B']},
    {'id': 'CPP-58-3.5-A',
     'provision': '58(3.5)(a)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For s. 58(3.4), where no retirement pension was payable for the month the '
                  "contributor died, the amount is 33.33% of the contributor's second additional "
                  'monthly pensionable earnings (s. 58(3.6)). Prose conditions marked debt (Design '
                  'Plan v2).',
     'conditions': ['a retirement pension was not payable for the month in which the contributor died'],
     'overrides': [],
     'quote': '(3.5) The amount that is to be calculated for the purpose of subsection (3.4) is equal '
              'to (a) if a retirement pension was not payable for the month in which the contributor '
              'died, an amount equal to 33.33% of their second additional monthly pensionable '
              'earnings, or',
     'formula': {'rate': ['3333/10000', {'var': 'secondAdditionalMonthlyPensionableEarnings'}]},
     'amounts': [['second additional rate, %', 3333, 10000]],
     'defLinks': ['CPP-58-3.6']},
    {'id': 'CPP-58-3.5-B',
     'provision': '58(3.5)(b)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For s. 58(3.4), where a retirement pension was payable for the month the '
                  'contributor died, the amount is 33.33% of the second additional monthly pensionable '
                  'earnings multiplied by the ratio of the Pension Index for the year including that '
                  'month to the Pension Index for the year the retirement pension first became '
                  'payable. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['a retirement pension was payable for the month in which the contributor died'],
     'overrides': [],
     'quote': '(b) if a retirement pension was payable for the month in which the contributor died, an '
              'amount equal to the product obtained by multiplying (i) an amount equal to 33.33% of '
              'their second additional monthly pensionable earnings, by (ii) the ratio that the '
              'Pension Index for the year that includes that month bears to the Pension Index for the '
              'year in which the retirement pension first became payable.',
     'formula': {'mul': [{'rate': ['3333/10000',
                                   {'var': 'secondAdditionalMonthlyPensionableEarnings'}]},
                         {'var': 'pensionIndexRatioDeathToStart'}]},
     'amounts': [['second additional rate, %', 3333, 10000]],
     'defLinks': ['CPP-58-3.6']},
    {'id': 'CPP-58-3.6',
     'provision': '58(3.6)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "For s. 58(3.5), the contributor's second additional monthly pensionable earnings "
                  'are calculated under s. 48.2, with s. 51 applying, read by reference to the year of '
                  'death where no retirement pension was payable for the month of death. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['where a retirement pension was payable for the month of death, section 51 applies',
                    'where none was payable, section 51 applies read by reference to the year in which '
                    'the contributor died'],
     'overrides': [],
     'quote': '(3.6) For the purpose of subsection (3.5), the second additional monthly pensionable '
              'earnings of a contributor are an amount calculated as provided in section 48.2, and (a) '
              'in the case of a contributor to whom a retirement pension was payable for the month in '
              'which they died, section 51 applies; or (b) in the case of a contributor to whom no '
              'retirement pension was payable for the month in which they died, section 51 applies but '
              'the reference in that section to the year in which a benefit becomes payable to the '
              'contributor is to be read as a reference to the year in which the contributor died.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CPP-58-4',
     'provision': '58(4)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "For a survivor's pension under s. 58(3) commencing with a month in a year after "
                  '1973 for a contributor who died before 1974, the Pension Index ratio is calculated '
                  'as if the Pension Index for the year of death had not been limited to 1.02 times '
                  "the preceding year's Index under former s. 43.1(2)(a), R.S.C. 1970, c. C-5. Prose "
                  'conditions marked debt (Design Plan v2).',
     'conditions': ["the survivor's pension commences with a month in a year after 1973",
                    'the contributor died prior to 1974'],
     'overrides': [],
     'quote': '(4) For the purpose of calculating the monthly amount of a survivor’s pension under '
              'subsection (3) in a case where the survivor’s pension commences with a month in a year '
              'after 1973 and is in respect of a contributor who died prior to 1974, the ratio '
              'referred to in that subsection shall be calculated as if the Pension Index for the year '
              'in which the contributor died had not been subject to the limitation referred to in '
              'paragraph 43.1(2)(a) of the Canada Pension Plan , chapter C-5 of the Revised Statutes '
              'of Canada, 1970, of 1.02 times the Pension Index for the preceding year.',
     'formula': None,
     'amounts': [['former Pension Index limitation, times', 102, 100]],
     'defLinks': []},
    {'id': 'CPP-58-5',
     'provision': '58(5)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "For s. 58(2), the survivor's monthly retirement pension is calculated without "
                  'regard to any provision of the provincial pension plan that reduces the pensions of '
                  'contributors who have reached sixty-five or bars their payment by reason of '
                  'employment earnings.',
     'conditions': ['the calculation is for subsection 58(2)',
                    "the survivor's retirement pension is payable under a provincial pension plan"],
     'overrides': [],
     'quote': '(5) For the purposes of subsection (2), the monthly amount of the retirement pension '
              'payable to the survivor of a contributor shall be calculated without regard to any '
              'provision of the provincial pension plan referred to in that subsection that reduces '
              'the pensions of contributors who have reached sixty-five years of age or precludes the '
              'payment of pensions to those contributors by reason of their employment earnings.',
     'formula': None,
     'amounts': [['age in words, years', 65, 1]],
     'defLinks': []},
    {'id': 'CPP-58-6',
     'provision': '58(6)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Subject to s. 58(6.1), where a survivor's pension and a disability pension under "
                  "the Act are both payable to a survivor and either the contributor's death or the "
                  "survivor's deemed disability date is after 31 December 1997, the disability pension "
                  "is the amount that, added to the survivor's pension for a month in the later of the "
                  'years the two pensions commenced, equals the aggregate of: (a) the greater of the '
                  "two flat rate benefits, plus the lesser of [the greater of the survivor's base "
                  'earnings-related part (s. 58(1)(a)(ii) or (a.1)(ii) with only clause (A)) and the '
                  'disability base part (s. 56(1)(b) with only (i)), plus 60% of the lesser] and 75% '
                  "of a benefit of 25% of 1/12 of the survivor's Maximum Pensionable Earnings Average; "
                  '(b) the same greater-plus-60%-of-lesser on the first additional parts; and (c) the '
                  'same on the second additional parts. The text\'s "an amount that, when added to" X '
                  '"is equal to" Y is encoded as the excess of Y over X (nil where X is the larger), '
                  'on the reading that an amount payable is not negative; the text has no express '
                  'floor words. Prose conditions marked debt (Design Plan v2).',
     'conditions': ["a survivor's pension under this Act and a disability pension under this Act are "
                    'payable to the survivor',
                    'the date of death of the contributor or the date on which the survivor is deemed '
                    'to have become disabled is after December 31, 1997',
                    "survivorPension is the survivor's pension for a month in the year in which the "
                    "survivor's pension or the disability pension commenced to be payable, whichever "
                    'is the later',
                    'the Maximum Pensionable Earnings Average is for the later of the year the '
                    'survivor first became qualified and the year the disability pension commenced, '
                    'adjusted in accordance with subsection 45(2)'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '58(6.1)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (6.1)',
                    'note': ''}],
     'quote': '(6) Subject to subsection (6.1), where a survivor’s pension under this Act and a '
              'disability pension under this Act are payable to the survivor of a contributor and '
              'either the date of death of the contributor or the date on which the survivor is deemed '
              'to have become disabled for the purposes of this Act is after December 31, 1997, the '
              'amount of the disability pension is an amount that, when added to the amount of the '
              'survivor’s pension for a month in the year in which the survivor’s pension or the '
              'disability pension commenced to be payable, whichever is the later, equals the '
              'aggregate of (a) the aggregate of (i) the greater of (A) the flat rate benefit payable '
              'under subparagraph (1)(a)(i) or (a.1)(i), and (B) the flat rate benefit payable under '
              'paragraph 56(1)(a), and (ii) the lesser of (A) the aggregate of (I) the greater of 1 '
              'the amount that would have been payable under subparagraph (1)(a)(ii) or (a.1)(ii) if '
              'the amounts referred to in clauses (1)(a)(ii)(B) and (C) or (a.1)(ii)(B) and (C) had '
              'not been included in the calculation made under that subparagraph, and 2 the amount '
              'that would have been payable under paragraph 56(1)(b) if the amounts referred to in '
              'subparagraphs 56(1)(b)(ii) and (iii) had not been included in the calculation made '
              'under that paragraph, and (II) 60% of the lesser of the amount described in '
              'sub-subclause (I)(1) and the amount described in sub-subclause (I)(2), and (B) 75% of '
              'the amount of a benefit of 25% of 1/12 of the survivor’s Maximum Pensionable Earnings '
              'Average for the later of the year in which the survivor first became qualified to '
              'receive the survivor’s pension and the year in which the survivor’s disability pension '
              'commenced to be payable, adjusted in accordance with subsection 45(2) as if the benefit '
              'had commenced to be payable in the later of the year in which the survivor first became '
              'qualified to receive the survivor’s pension and the year in which the survivor’s '
              'disability pension commenced to be payable, (b) the aggregate of (i) the greater of (A) '
              'the amount that would have been payable under subparagraph (1)(a)(ii) or (a.1)(ii) if '
              'the amounts referred to in clauses (1)(a)(ii)(A) and (C) or (a.1)(ii)(A) and (C) had '
              'not been included in the calculation made under that subparagraph, and (B) the amount '
              'that would have been payable under paragraph 56(1)(b) if the amounts referred to in '
              'subparagraphs 56(1)(b)(i) and (iii) had not been included in the calculation made under '
              'that paragraph, and (ii) 60% of the lesser of the amount described in subclause (A) and '
              'the amount described in subclause (B), and (c) the aggregate of (i) the greater of (A) '
              'the amount that would have been payable under subparagraph (1)(a)(ii) or (a.1)(ii) if '
              'the amounts referred to in clauses (1)(a)(ii)(A) and (B) or (a.1)(ii)(A) and (B) had '
              'not been included in the calculation made under that subparagraph, and (B) the amount '
              'that would have been payable under paragraph 56(1)(b) if the amounts referred to in '
              'subparagraphs 56(1)(b)(i) and (ii) had not been included in the calculation made under '
              'that paragraph, and (ii) 60% of the lesser of the amount described in subclause (A) and '
              'the amount described in subclause (B).',
     'formula': {'excess': [{'add': [{'add': [{'add': [{'greater': [{'var': 'flatRateBenefit'},
                                                                    {'var': 'disabilityFlatRate'}]},
                                                       {'lesser': [{'add': [{'greater': [{'var': 'survivorEarningsBase'},
                                                                                         {'var': 'disabilityBase'}]},
                                                                            {'rate': ['60/100',
                                                                                      {'lesser': [{'var': 'survivorEarningsBase'},
                                                                                                  {'var': 'disabilityBase'}]}]}]},
                                                                   {'rate': ['75/100',
                                                                             {'rate': ['25/100',
                                                                                       {'rate': ['1/12',
                                                                                                 {'var': 'survivorMpeaIndexed'}]}]}]}]}]},
                                              {'add': [{'greater': [{'var': 'survivorEarningsFirstAdditional'},
                                                                    {'var': 'disabilityFirstAdditional'}]},
                                                       {'rate': ['60/100',
                                                                 {'lesser': [{'var': 'survivorEarningsFirstAdditional'},
                                                                             {'var': 'disabilityFirstAdditional'}]}]}]}]},
                                     {'add': [{'greater': [{'var': 'survivorEarningsSecondAdditional'},
                                                           {'var': 'disabilitySecondAdditional'}]},
                                              {'rate': ['60/100',
                                                        {'lesser': [{'var': 'survivorEarningsSecondAdditional'},
                                                                    {'var': 'disabilitySecondAdditional'}]}]}]}]},
                            {'var': 'survivorPension'}]},
     'amounts': [['combined share of the lesser part, %', 60, 100],
                 ['benefit share, %', 75, 100],
                 ['benefit rate, %', 25, 100],
                 ['monthly fraction, fraction', 1, 12]],
     'defLinks': ['CPP-58-9', 'CPP-58-1.1-A', 'CPP-58-1.1-B', 'CPP-58-1-A', 'CPP-58-1-A.1']},
    {'id': 'CPP-58-6.1',
     'provision': '58(6.1)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Where s. 58(6) applies and the survivor's pension and the disability pension "
                  'together are less than the disability pension that would be payable if no '
                  "survivor's pension were payable, the disability pension is that stand-alone "
                  "disability pension less the survivor's pension (marginal note: Saving; the relation "
                  "to s. 58(6) is carried by CPP-58-6's subjectTo edge). Prose conditions marked debt "
                  '(Design Plan v2).',
     'conditions': ['subsection 58(6) applies',
                    "the aggregate of the survivor's pension and the disability pension is less than "
                    "the disability pension that would be payable if the survivor's pension were not "
                    'payable'],
     'overrides': [],
     'quote': '(6.1) Where subsection (6) applies and the aggregate amount of the survivor’s pension '
              'and the disability pension are less than the amount of the disability pension that '
              'would be payable if the survivor’s pension were not payable, the amount of the '
              'disability pension is the amount that results when (a) the amount of the survivor’s '
              'pension is subtracted from (b) the amount of the disability pension that would be '
              'payable if the survivor’s pension were not payable.',
     'formula': {'sub': [{'var': 'disabilityPensionAlone'}, {'var': 'survivorPension'}]},
     'amounts': [],
     'defLinks': []},
    {'id': 'CPP-58-6.2',
     'provision': '58(6.2)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Where a survivor's pension and a disability pension under the Act are both payable "
                  'and s. 58(6) does not apply, the disability pension is the amount that, added to '
                  "the survivor's pension for a month in the later of the years the two pensions "
                  'commenced, equals the greater of the two flat rate benefits plus the lesser of the '
                  'aggregate of the s. 58(1)(a)(ii) or (a.1)(ii) amount and the s. 56(1)(b) amount and '
                  "a benefit of 25% of 1/12 of the average of the Year's Maximum Pensionable Earnings "
                  'for the later of the year the survivor first became qualified and the year the '
                  'disability pension commenced and the two preceding years, adjusted under s. 45(2). '
                  'The text\'s "an amount that, when added to" X "is equal to" Y is encoded as the '
                  'excess of Y over X (nil where X is the larger), on the reading that an amount '
                  'payable is not negative; the text has no express floor words. Prose conditions '
                  'marked debt (Design Plan v2).',
     'conditions': ["a survivor's pension under this Act and a disability pension under this Act are "
                    'payable to the survivor',
                    'subsection 58(6) does not apply'],
     'overrides': [{'kind': 'exception',
                    'target': '58(6)',
                    'targetEncoded': False,
                    'words': 'subsection (6) does not apply',
                    'note': 'Applies only where s. 58(6) does not.'}],
     'quote': '(6.2) Where a survivor’s pension under this Act and a disability pension under this Act '
              'are payable to the survivor of a contributor and subsection (6) does not apply, the '
              'amount of the disability pension is an amount that, when added to the amount of the '
              'survivor’s pension for a month in the year in which the survivor’s pension or the '
              'disability pension commenced to be payable, whichever is the later, equals the '
              'aggregate of (a) the greater of (i) the flat rate benefit payable under subparagraph '
              '(1)(a)(i) or (a.1)(i), and (ii) the flat rate benefit payable under paragraph 56(1)(a), '
              'and (b) the lesser of (i) the aggregate of the amounts payable under subparagraph '
              '(1)(a)(ii) or (a.1)(ii) and paragraph 56(1)(b), and (ii) the amount of a benefit of 25% '
              'of 1/12 of the average of the Year’s Maximum Pensionable Earnings for the later of the '
              'year in which the survivor first became qualified to receive the survivor’s pension and '
              'the year in which the survivor’s disability pension commenced to be payable, and for '
              'each of the two preceding years, adjusted in accordance with subsection 45(2) as if the '
              'benefit had commenced to be payable in the later of the year in which the survivor '
              'first became qualified to receive the survivor’s pension and the year in which the '
              'survivor’s disability pension commenced to be payable.',
     'formula': {'excess': [{'add': [{'greater': [{'var': 'flatRateBenefit'},
                                                  {'var': 'disabilityFlatRate'}]},
                                     {'lesser': [{'add': [{'var': 'survivorEarningsTotal'},
                                                          {'var': 'disabilityEarningsTotal'}]},
                                                 {'rate': ['25/100',
                                                           {'rate': ['1/12',
                                                                     {'var': 'ympeThreeYearAverageIndexed'}]}]}]}]},
                            {'var': 'survivorPension'}]},
     'amounts': [['preceding years in words, preceding years', 2, 1],
                 ['benefit rate, %', 25, 100],
                 ['monthly fraction, fraction', 1, 12]],
     'defLinks': ['CPP-58-9', 'CPP-58-1.1-A', 'CPP-58-1.1-B', 'CPP-58-1-A', 'CPP-58-1-A.1']},
    {'id': 'CPP-58-7',
     'provision': '58(7)',
     'section': '58',
     'kind': 'power',
     'actor': 'the Minister',
     'statement': 'Notwithstanding s. 58(6), the Minister may, in prescribed circumstances, on the '
                  "applicant's written request and where in the Minister's opinion it would be to the "
                  "applicant's advantage, pay the full disability pension and calculate the survivor's "
                  'pension in a manner similar to s. 58(6), but the two pensions together may never '
                  'exceed what they would have been under s. 58(6). No typed formula: the text fixes '
                  'the computation only as "similar to" s. 58(6), so it stays in prose (prose formula '
                  'debt). Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the circumstances are prescribed',
                    'the applicant makes a written request',
                    "in the Minister's opinion it would be to the applicant's advantage",
                    'the aggregate of the two pensions does not exceed what it would have been had '
                    'subsection 58(6) applied'],
     'overrides': [{'kind': 'notwithstanding',
                    'target': '58(6)',
                    'targetEncoded': False,
                    'words': 'Notwithstanding subsection (6)',
                    'note': ''}],
     'quote': '(7) Notwithstanding subsection (6), the Minister may, in prescribed circumstances and '
              'on the written request of the applicant, if in the Minister’s opinion it would be to '
              'the applicant’s advantage, pay the applicant the full amount of the disability pension '
              'and calculate the amount of the applicant’s survivor’s pension in a manner similar to '
              'that set out in subsection (6) for the calculation of the disability pension, but in no '
              'case may the aggregate of the two pensions exceed what it would have been had '
              'subsection (6) applied.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CPP-58-8',
     'provision': '58(8)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Except as an agreement under s. 80 provides, where a survivor's pension under the "
                  'Act and a disability pension under a provincial pension plan are both payable and '
                  "either the contributor's death or the survivor's deemed disability date under the "
                  "provincial plan is after 31 December 1997, the survivor's pension is the amount "
                  'that, added to the provincial disability pension for a month in the later of the '
                  'years the two pensions commenced, equals the aggregate computed as in s. 58(6), '
                  'with the provincial flat rate benefit and the base, first additional and second '
                  "additional portions of the contributor's retirement pension payable under the "
                  "provincial plan in respect of disability in place of the s. 56 amounts. The text's "
                  '"an amount that, when added to" X "is equal to" Y is encoded as the excess of Y '
                  'over X (nil where X is the larger), on the reading that an amount payable is not '
                  'negative; the text has no express floor words. Prose conditions marked debt (Design '
                  'Plan v2).',
     'conditions': ["a survivor's pension under this Act and a disability pension under a provincial "
                    'pension plan are payable to the survivor',
                    'the date of death of the contributor or the date on which the survivor is deemed '
                    'disabled for the provincial plan is after December 31, 1997',
                    'no agreement under section 80 provides otherwise'],
     'overrides': [{'kind': 'exception',
                    'target': '80',
                    'targetEncoded': False,
                    'words': 'Except where otherwise provided by an agreement under section 80',
                    'note': ''}],
     'quote': '(8) Except where otherwise provided by an agreement under section 80, where a '
              'survivor’s pension under this Act and a disability pension under a provincial pension '
              'plan are payable to the survivor of a contributor and either the date of death of the '
              'contributor or the date on which the survivor is deemed to have become disabled for the '
              'purposes of a provincial pension plan is after December 31, 1997, the amount of the '
              'survivor’s pension is an amount that, when added to the amount of the disability '
              'pension for a month in the year in which the survivor’s pension or the disability '
              'pension commenced to be payable, whichever is the later, equals the aggregate of (a) '
              'the aggregate of (i) the greater of (A) the flat rate benefit payable under '
              'subparagraph (1)(a)(i) or (a.1)(i), and (B) the flat rate benefit payable under the '
              'provincial pension plan in respect of disability, and (ii) the lesser of (A) the '
              'aggregate of (I) the greater of 1 the amount that would have been payable under '
              'subparagraph (1)(a)(ii) or (a.1)(ii), as the case may be, if the amounts referred to in '
              'clauses (1)(a)(ii)(B) and (C) or (a.1)(ii)(B) and (C), as the case may be, had not been '
              'included in the calculation made under that subparagraph, and 2 the base portion of the '
              'contributor’s retirement pension payable to the survivor under the provincial pension '
              'plan in respect of disability, and (II) 60% of the lesser of the amount described in '
              'subclause (I)(1) and the amount described in subclause (I)(2), and (B) 75% of the '
              'amount of a benefit of 25% of 1/12 of the survivor’s Maximum Pensionable Earnings '
              'Average for the later of the year in which the survivor first became qualified to '
              'receive the survivor’s pension and the year in which the survivor’s disability pension '
              'commenced to be payable, adjusted in accordance with subsection 45(2) as if the benefit '
              'had commenced to be payable in the later of the year in which the survivor first became '
              'qualified to receive the survivor’s pension and the year in which the survivor’s '
              'disability pension commenced to be payable, (b) the aggregate of (i) the greater of (A) '
              'the amount that would have been payable under subparagraph (1)(a)(ii) or (a.1)(ii), as '
              'the case may be, if the amounts referred to in clauses (1)(a)(ii)(A) and (C) or '
              '(a.1)(ii)(A) and (C), as the case may be, had not been included in the calculation made '
              'under that subparagraph, and (B) the first additional portion of the contributor’s '
              'retirement pension payable to the survivor under the provincial pension plan in respect '
              'of disability, and (ii) 60% of the lesser of the amount described in subclause (A) and '
              'the amount described in subclause (B), and (c) the aggregate of (i) the greater of (A) '
              'the amount that would have been payable under subparagraph (1)(a)(ii) or (a.1)(ii), as '
              'the case may be, if the amounts referred to in clauses (1)(a)(ii)(A) and (B) or '
              '(a.1)(ii)(A) and (B), as the case may be, had not been included in the calculation made '
              'under that subparagraph, and (B) the second additional portion of the contributor’s '
              'retirement pension payable to the survivor under the provincial pension plan in respect '
              'of disability, and (ii) 60% of the lesser of the amount described in subclause (A) and '
              'the amount described in subclause (B).',
     'formula': {'excess': [{'add': [{'add': [{'add': [{'greater': [{'var': 'flatRateBenefit'},
                                                                    {'var': 'provincialFlatRate'}]},
                                                       {'lesser': [{'add': [{'greater': [{'var': 'survivorEarningsBase'},
                                                                                         {'var': 'provincialBasePortion'}]},
                                                                            {'rate': ['60/100',
                                                                                      {'lesser': [{'var': 'survivorEarningsBase'},
                                                                                                  {'var': 'provincialBasePortion'}]}]}]},
                                                                   {'rate': ['75/100',
                                                                             {'rate': ['25/100',
                                                                                       {'rate': ['1/12',
                                                                                                 {'var': 'survivorMpeaIndexed'}]}]}]}]}]},
                                              {'add': [{'greater': [{'var': 'survivorEarningsFirstAdditional'},
                                                                    {'var': 'provincialFirstAdditionalPortion'}]},
                                                       {'rate': ['60/100',
                                                                 {'lesser': [{'var': 'survivorEarningsFirstAdditional'},
                                                                             {'var': 'provincialFirstAdditionalPortion'}]}]}]}]},
                                     {'add': [{'greater': [{'var': 'survivorEarningsSecondAdditional'},
                                                           {'var': 'provincialSecondAdditionalPortion'}]},
                                              {'rate': ['60/100',
                                                        {'lesser': [{'var': 'survivorEarningsSecondAdditional'},
                                                                    {'var': 'provincialSecondAdditionalPortion'}]}]}]}]},
                            {'var': 'provincialDisabilityPension'}]},
     'amounts': [['combined share of the lesser part, %', 60, 100],
                 ['benefit share, %', 75, 100],
                 ['benefit rate, %', 25, 100],
                 ['monthly fraction, fraction', 1, 12]],
     'defLinks': ['CPP-58-9', 'CPP-58-1.1-A', 'CPP-58-1.1-B', 'CPP-58-1-A', 'CPP-58-1-A.1']},
    {'id': 'CPP-58-8.1',
     'provision': '58(8.1)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "Except as an agreement under s. 80 provides, where a survivor's pension under the "
                  'Act and a provincial disability pension are both payable and s. 58(8) does not '
                  "apply, the survivor's pension is the amount that, added to the provincial "
                  "disability pension for a month in the year in which the survivor's pension or the "
                  'disability pension commenced to be payable, whichever is the later, equals the '
                  'greater of the two flat rate benefits plus the lesser of the aggregate of the s. '
                  "58(1)(a)(ii) or (a.1)(ii) amounts and the provincial portion of the contributor's "
                  "retirement pension, and a benefit of 25% of 1/12 of the average of the Year's "
                  'Maximum Pensionable Earnings for the later of the year the survivor first became '
                  'qualified and the year the disability pension commenced and the two preceding '
                  'years, adjusted under s. 45(2). The text\'s "an amount that, when added to" X "is '
                  'equal to" Y is encoded as the excess of Y over X (nil where X is the larger), on '
                  'the reading that an amount payable is not negative; the text has no express floor '
                  'words. Prose conditions marked debt (Design Plan v2).',
     'conditions': ["a survivor's pension under this Act and a disability pension under a provincial "
                    'pension plan are payable to the survivor',
                    'subsection 58(8) does not apply',
                    'no agreement under section 80 provides otherwise'],
     'overrides': [{'kind': 'exception',
                    'target': '80',
                    'targetEncoded': False,
                    'words': 'Except where otherwise provided by an agreement under section 80',
                    'note': ''},
                   {'kind': 'exception',
                    'target': '58(8)',
                    'targetEncoded': False,
                    'words': 'subsection (8) does not apply',
                    'note': 'Applies only where s. 58(8) does not.'}],
     'quote': '(8.1) Except where otherwise provided by an agreement under section 80, where a '
              'survivor’s pension under this Act and a disability pension under a provincial pension '
              'plan are payable to the survivor of a contributor and subsection (8) does not apply, '
              'the amount of the survivor’s pension is an amount that, when added to the amount of the '
              'disability pension for a month in the year in which the survivor’s pension or the '
              'disability pension commenced to be payable, whichever is the later, equals the '
              'aggregate of (a) the greater of (i) the flat rate benefit payable under subparagraph '
              '(1)(a)(i) or (a.1)(i), and (ii) the flat rate benefit payable under the provincial '
              'pension plan in respect of disability, and (b) the lesser of (i) the aggregate of (A) '
              'the amounts payable under subparagraph (1)(a)(ii) or (a.1)(ii), and (B) the portion of '
              'the contributor’s retirement pension payable to the survivor under the provincial '
              'pension plan in respect of disability, and (ii) the amount of a benefit of 25% of 1/12 '
              'of the average of the Year’s Maximum Pensionable Earnings for the later of the year in '
              'which the survivor first became qualified to receive the survivor’s pension and the '
              'year in which the survivor’s disability pension commenced to be payable, and for each '
              'of the two preceding years, adjusted in accordance with subsection 45(2) as if the '
              'benefit had commenced to be payable in the later of the year in which the survivor '
              'first became qualified to receive the survivor’s pension and the year in which the '
              'survivor’s disability pension commenced to be payable.',
     'formula': {'excess': [{'add': [{'greater': [{'var': 'flatRateBenefit'},
                                                  {'var': 'provincialFlatRate'}]},
                                     {'lesser': [{'add': [{'var': 'survivorEarningsTotal'},
                                                          {'var': 'provincialPortion'}]},
                                                 {'rate': ['25/100',
                                                           {'rate': ['1/12',
                                                                     {'var': 'ympeThreeYearAverageIndexed'}]}]}]}]},
                            {'var': 'provincialDisabilityPension'}]},
     'amounts': [['preceding years in words, preceding years', 2, 1],
                 ['benefit rate, %', 25, 100],
                 ['monthly fraction, fraction', 1, 12]],
     'defLinks': ['CPP-58-9', 'CPP-58-1.1-A', 'CPP-58-1.1-B', 'CPP-58-1-A', 'CPP-58-1-A.1']},
    {'id': 'CPP-58-9',
     'provision': '58(9)',
     'section': '58',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "For s. 58, a survivor first becomes qualified to receive a survivor's pension in "
                  'the month following the month in which the survivor first met the criteria of s. '
                  '44(1) for that pension.',
     'conditions': [],
     'overrides': [],
     'quote': '(9) For the purposes of this section, a survivor first becomes qualified to receive a '
              'survivor’s pension in the month following the month in which the survivor first met the '
              'criteria of subsection 44(1) in relation to that pension.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CPP-70.1-9',
     'provision': '70.1(9)',
     'section': '70.1',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Despite s. 70.1(7) and subject to any division of unadjusted pensionable earnings '
                  'under ss. 55 to 55.3, the basic monthly amount of a reinstated disability pension, '
                  "and the monthly survivor's pension payable to that person, are never less than the "
                  'amount payable for the month before the month the disability pension ceased, each '
                  'pension measured against its own earlier amount, adjusted annually under s. 45(2). '
                  'The formula is the greater of the amount otherwise computed and that indexed '
                  'earlier amount. Prose conditions marked debt (Design Plan v2).',
     'conditions': ["the person's disability pension is reinstated",
                    'the floor is the amount payable for the month immediately preceding the month in '
                    'which the pension ceased to be payable, adjusted annually in accordance with '
                    'subsection 45(2)'],
     'overrides': [{'kind': 'notwithstanding',
                    'target': '70.1(7)',
                    'targetEncoded': False,
                    'words': 'Despite subsection (7)',
                    'note': 'Section 70.1(7) is in cpp-disability (outside this block).'},
                   {'kind': 'subjectTo',
                    'target': '55 to 55.3',
                    'targetEncoded': False,
                    'words': 'subject to any division of unadjusted pensionable earnings under '
                             'sections 55 to 55.3',
                    'note': 'Credit splitting, cpp-adjustments-admin (outside this block).'}],
     'quote': '(9) Despite subsection (7) and subject to any division of unadjusted pensionable '
              'earnings under sections 55 to 55.3, the basic monthly amount of a disability pension '
              'that is reinstated, and the monthly amount of any survivor’s pension under this Act '
              'that is payable to the person whose disability pension is reinstated, shall not be less '
              'than the amount that was payable for the month immediately preceding the month in which '
              'the pension ceased to be payable, adjusted annually in accordance with subsection '
              '45(2).',
     'formula': {'greater': [{'var': 'amountOtherwiseComputed'}, {'var': 'priorAmountIndexed'}]},
     'amounts': [],
     'defLinks': []},
]


DATA = D1

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CPP-57-1.1", "57(1)(a)", "notwithstanding"),
    ("CPP-57-1.2", "57(1)(a)", "notwithstanding"),
    ("CPP-57-1.2", "57(1)(b)", "notwithstanding"),
    ("CPP-58-6", "58(6.1)", "subjectTo"),
    ("CPP-58-7", "58(6)", "notwithstanding"),
    ("CPP-57-2-B", "46(5)", "exception"),
    ("CPP-58-6.2", "58(6)", "exception"),
    ("CPP-58-8.1", "58(8)", "exception"),
]

P3 = {"portionBase": "800", "portionFirstAdditional": "40",
      "portionSecondAdditional": "10"}
OWN = {"survivorOwnBasePortion": "700",
       "survivorOwnFirstAdditionalPortion": "30",
       "survivorOwnSecondAdditionalPortion": "5"}
SURV_EARN = {"survivorEarningsBase": "300",
             "survivorEarningsFirstAdditional": "15",
             "survivorEarningsSecondAdditional": "15/4"}

# Pre-drafting golden cases, fixed from the provision text before the
# rule data was written (13 Dec 2026; see the block's golden.md and claim
# #1007): (theorem name, rule id, inputs, expected value). The tool
# checks each in exact arithmetic, and the slice proves each by decide.
GOLDEN_VALUES = [
    ("golden_57_1_2_five_thousand", "CPP-57-1.2", {}, "5000"),
    ("golden_57_1_b_after_2018", "CPP-57-1-B", {}, "2500"),
    ("golden_57_1_a_ten_percent_ympe", "CPP-57-1-A",
     {"contributorRetirementPension57_2": "600", "ympeYearOfDeath": "34900"}, "3490"),
    ("golden_57_1_a_six_times", "CPP-57-1-A",
     {"contributorRetirementPension57_2": "700", "ympeYearOfDeath": "47200"}, "4200"),
    ("golden_57_1_1_cap", "CPP-57-1.1", {"deathBenefit57_1_a": "4200"}, "2500"),
    ("golden_57_1_1_under_cap", "CPP-57-1.1", {"deathBenefit57_1_a": "2000"}, "2000"),
    ("golden_57_2_c_ii_indexed", "CPP-57-2-C-ii",
     {"averageMonthlyPensionableEarnings": "3000", "pensionIndexRatioDeathToStart": "6/5"}, "900"),
    ("golden_58_1_a1_under_65", "CPP-58-1-A.1", dict(P3, flatRateBenefit="200"), "2075/4"),
    ("golden_58_1_a_age_reduction", "CPP-58-1-A",
     {"flatRateBenefit": "150", "portionBase": "800", "monthsUnder45": "60"}, "225"),
    ("golden_58_1_a_reduction_floored", "CPP-58-1-A",
     {"flatRateBenefit": "200", "portionBase": "1000", "monthsUnder45": "204"}, "0"),
    ("golden_58_1_a_no_reduction", "CPP-58-1-A",
     {"flatRateBenefit": "150", "portionBase": "800", "monthsUnder45": "0"}, "450"),
    ("golden_58_1_b_65_or_over", "CPP-58-1-B", P3, "510"),
    ("golden_58_2_d_capped_by_sixty_percent", "CPP-58-2-D",
     dict(P3, survivorOwnBasePortion="700", ympeThreeYearAverageIndexed="60000"), "510"),
    ("golden_58_2_d_capped_by_top_up", "CPP-58-2-D",
     dict(P3, survivorOwnBasePortion="1000", ympeThreeYearAverageIndexed="60000"), "280"),
    ("golden_58_2_c_combined_65", "CPP-58-2-C",
     dict(P3, **OWN, survivorMpeaIndexed="60000"), "1532/5"),
    ("golden_58_2_a_combined_under_65", "CPP-58-2-A",
     dict(P3, **OWN, survivorMpeaIndexed="60000", flatRateBenefit="200"), "1565/4"),
    ("golden_58_2_a_with_prdb", "CPP-58-2-A",
     dict(P3, **OWN, survivorMpeaIndexed="60000", flatRateBenefit="200",
          postRetirementDisabilityBenefit="250"), "1765/4"),
    ("golden_58_2_b_pre_1998", "CPP-58-2-B",
     {"flatRateBenefit": "150", "portionBase": "800", "survivorRetirementPension": "500",
      "ympeThreeYearAverageIndexed": "36000"}, "400"),
    ("golden_58_2_b_top_up_nil", "CPP-58-2-B",
     {"flatRateBenefit": "150", "portionBase": "800", "survivorRetirementPension": "1000",
      "ympeThreeYearAverageIndexed": "36000"}, "150"),
    ("golden_58_3_indexed_portion", "CPP-58-3",
     {"contributorRetirementPension57_2": "800", "pensionIndexRatioMonthToDeath": "11/10"}, "880"),
    ("golden_58_3_2_a_first_additional", "CPP-58-3.2-A",
     {"firstAdditionalMonthlyPensionableEarnings": "600"}, "4998/100"),
    ("golden_58_3_5_a_second_additional", "CPP-58-3.5-A",
     {"secondAdditionalMonthlyPensionableEarnings": "30"}, "9999/1000"),
    ("golden_58_6_disability_with_survivor", "CPP-58-6",
     dict(SURV_EARN, flatRateBenefit="200", disabilityFlatRate="500", disabilityBase="600",
          disabilityFirstAdditional="50", disabilitySecondAdditional="20",
          survivorMpeaIndexed="60000", survivorPension="2075/4"), "1685/2"),
    ("golden_58_6_1_saving", "CPP-58-6.1",
     {"disabilityPensionAlone": "1500", "survivorPension": "2075/4"}, "3925/4"),
    ("golden_58_6_2_other_case", "CPP-58-6.2",
     {"flatRateBenefit": "200", "disabilityFlatRate": "500", "survivorEarningsTotal": "1275/4",
      "disabilityEarningsTotal": "670", "ympeThreeYearAverageIndexed": "36000",
      "survivorPension": "2075/4"}, "2925/4"),
    ("golden_58_8_provincial_disability", "CPP-58-8",
     dict(SURV_EARN, flatRateBenefit="200", provincialFlatRate="500", provincialBasePortion="600",
          provincialFirstAdditionalPortion="50", provincialSecondAdditionalPortion="20",
          survivorMpeaIndexed="60000", provincialDisabilityPension="1170"), "765/4"),
    ("golden_58_8_1_provincial_other_case", "CPP-58-8.1",
     {"flatRateBenefit": "200", "provincialFlatRate": "500", "survivorEarningsTotal": "1275/4",
      "provincialPortion": "670", "ympeThreeYearAverageIndexed": "36000",
      "provincialDisabilityPension": "1170"}, "80"),
    ("golden_70_1_9_floor_applies", "CPP-70.1-9",
     {"amountOtherwiseComputed": "800", "priorAmountIndexed": "850"}, "850"),
    ("golden_70_1_9_floor_not_needed", "CPP-70.1-9",
     {"amountOtherwiseComputed": "900", "priorAmountIndexed": "850"}, "900"),
    ("golden_46_5_adjustment_base", "CPP-46-5",
     {"basicMonthlyRetirementPension": "1000", "survivorPensionReduction": "100",
      "pensionIndexRatioStartToReduction": "9/10"}, "910"),
    ("golden_58_1_1_b_indexed_flat_rate", "CPP-58-1.1-B",
     {"priorYearFlatRateBenefit": "200", "pensionIndexRatioToPrecedingYear": "103/100"}, "206"),
    ("golden_58_1_1_a_1986", "CPP-58-1.1-A", {}, "9106/100"),
    # W1, step by step (the chained theorem below proves the whole chain).
    ("fact_w1_57_2_c_i", "CPP-57-2-C-i", {"averageMonthlyPensionableEarnings": "3200"}, "800"),
    ("fact_w1_58_3_2_a", "CPP-58-3.2-A", {"firstAdditionalMonthlyPensionableEarnings": "480"}, "39984/1000"),
    ("fact_w1_58_3_5_a", "CPP-58-3.5-A", {"secondAdditionalMonthlyPensionableEarnings": "30"}, "9999/1000"),
    ("fact_w1_58_1_a1", "CPP-58-1-A.1",
     {"flatRateBenefit": "200", "portionBase": "800", "portionFirstAdditional": "39984/1000",
      "portionSecondAdditional": "9999/1000"}, "518743625/1000000"),
]


def _lean_amount(x):
    from fractions import Fraction as _F
    f = _F(x)
    return f"⟨{f.numerator}, {f.denominator}⟩"


def _lean_name(rid):
    return "rule_" + rid.replace("-", "_").replace(".", "_")


GOLDEN = [
    (name,
     f"amountEq (ev {_lean_name(rid)} ["
     + ", ".join(f'("{k}", {_lean_amount(v)})' for k, v in env.items())
     + f"]) {_lean_amount(want)} = true")
    for name, rid, env, want in GOLDEN_VALUES
] + [
    # W1 chained: the s. 57(2)(c)(i) amount feeds s. 58(3), the s. 58(3.2)
    # and (3.5) amounts feed s. 58(3.1) and (3.4) (ratios 1), and the
    # three portions feed s. 58(1)(a.1).
    ("fact_w1_chained_survivor_pension",
     'amountEq (ev rule_CPP_58_1_A_1 [("flatRateBenefit", ⟨200, 1⟩), '
     '("portionBase", ev rule_CPP_58_3 [("contributorRetirementPension57_2", '
     'ev rule_CPP_57_2_C_i [("averageMonthlyPensionableEarnings", ⟨3200, 1⟩)]), '
     '("pensionIndexRatioMonthToDeath", ⟨1, 1⟩)]), '
     '("portionFirstAdditional", ev rule_CPP_58_3_1 [("amount58_3_2", '
     'ev rule_CPP_58_3_2_A [("firstAdditionalMonthlyPensionableEarnings", ⟨480, 1⟩)]), '
     '("pensionIndexRatioMonthToDeath", ⟨1, 1⟩)]), '
     '("portionSecondAdditional", ev rule_CPP_58_3_4 [("amount58_3_5", '
     'ev rule_CPP_58_3_5_A [("secondAdditionalMonthlyPensionableEarnings", ⟨30, 1⟩)]), '
     '("pensionIndexRatioMonthToDeath", ⟨1, 1⟩)])]) ⟨518743625, 1000000⟩ = true'),
    # W1 death benefit: a survivor's pension is payable, so s. 57(1.2) does
    # not apply and s. 57(1)(b) gives $2,500; s. 57(1.2) displaces both
    # paragraphs of s. 57(1) where its conditions hold.
    ("fact_w1_death_benefit_edges",
     '(amountEq (ev rule_CPP_57_1_B []) ⟨2500, 1⟩ && '
     'edgeExists rules "CPP-57-1.2" "57(1)(b)" .notwithstanding && '
     'rule_CPP_57_1_2.conditions.length == 4) = true'),
    # Structure: s. 58(7) is the Minister's power over s. 58(6); s. 58(3) and
    # (3.1)/(3.4) feed s. 58(1) and (2); s. 57(3) is prose formula debt.
    ("golden_structure",
     '(rule_CPP_58_7.kind == .power && rule_CPP_58_7.actor == "the Minister" && '
     'rule_CPP_58_7.formula.isNone && rule_CPP_57_3.formula.isNone && '
     'rule_CPP_58_2_D.defLinks.contains "CPP-58-3" && '
     'rule_CPP_58_2_D.defLinks.contains "CPP-58-9" && '
     'rule_CPP_58_6.overrides.all (·.targetEncoded)) = true'),
]

EVALUATOR = """/-! ## Evaluation of the typed formulas -/

/-- The value of a rule's typed formula under an environment (zero for
    a rule with no formula). -/
def ev (r : Rule) (env : List (String × Amount)) : Amount :=
  evalExpr env (r.formula.getD (.lit ⟨0, 1⟩))

/-- s. 57(1)(a): the lesser of six times the pension and 10% of the YMPE. -/
def deathBenefitBefore2019 (pension ympe : Amount) : Amount :=
  ev rule_CPP_57_1_A [("contributorRetirementPension57_2", pension), ("ympeYearOfDeath", ympe)]

/-- s. 57(1.1): the s. 57(1)(a) amount capped at $2,500. -/
def deathBenefitCapped (b : Amount) : Amount :=
  ev rule_CPP_57_1_1 [("deathBenefit57_1_a", b)]

/-- s. 58(1)(a.1): survivor under 65, months after December 2018. -/
def survivorUnder65 (flat base first second : Amount) : Amount :=
  ev rule_CPP_58_1_A_1 [("flatRateBenefit", flat), ("portionBase", base),
    ("portionFirstAdditional", first), ("portionSecondAdditional", second)]

/-- s. 58(1)(b): survivor 65 or over with no retirement pension. -/
def survivor65 (base first second : Amount) : Amount :=
  ev rule_CPP_58_1_B [("portionBase", base), ("portionFirstAdditional", first),
    ("portionSecondAdditional", second)]

/-- s. 58(6): the disability pension where a survivor's pension is also payable. -/
def disabilityWithSurvivor (env : List (String × Amount)) : Amount :=
  ev rule_CPP_58_6 env

/-- s. 58(6.2), (8) and (8.1), likewise. -/
def disabilityOtherCase (env : List (String × Amount)) : Amount := ev rule_CPP_58_6_2 env
def survivorWithProvincial (env : List (String × Amount)) : Amount := ev rule_CPP_58_8 env
def survivorWithProvincialOther (env : List (String × Amount)) : Amount := ev rule_CPP_58_8_1 env

/-- s. 58(2)(b) and (d): the top-up is the excess of the benefit over the
    survivor's own pension. -/
def combinedPre1998 (flat base own avg : Amount) : Amount :=
  ev rule_CPP_58_2_B [("flatRateBenefit", flat), ("portionBase", base),
    ("survivorRetirementPension", own), ("ympeThreeYearAverageIndexed", avg)]

/-- s. 70.1(9): the floor on a reinstated pension. -/
def reinstatedAmount (computed prior : Amount) : Amount :=
  ev rule_CPP_70_1_9 [("amountOtherwiseComputed", computed), ("priorAmountIndexed", prior)]

/-! ## Golden cases and worked fact patterns (kernel-checked by decide) -/
"""


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {2: "two", 6: "six", 10: "ten", 25: "twenty-five", 36: "thirty-six",
                45: "forty-five", 65: "sixty-five"}
# Amounts the statute prints only in words, by value.
PRINTED_IN_WORDS = {Fraction(9106, 100): "ninety-one dollars and six cents"}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    """First top-level Section element per label, in document order
    (the body section; schedules come later in the file). Nested
    Section elements (text the Act quotes as read-as wording, as in
    s. 57(2)(b)(ii)) stay inside their enclosing section."""
    xml = open(path, encoding="utf-8").read()
    out = {}
    depth = 0
    start = None
    for m in re.finditer(r"<Section[ >]|</Section>", xml):
        if m.group(0).startswith("</"):
            depth -= 1
            if depth == 0 and start is not None:
                body = xml[start:m.start()]
                body = body[body.index(">") + 1:]
                lm = re.search(r"<Label>([^<]+)</Label>", body)
                if lm:
                    label = lm.group(1).strip()
                    if label not in out:
                        out[label] = strip_tags(body)
                start = None
        else:
            if depth == 0:
                start = m.start()
            depth += 1
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def parse_rat(x):
    """A literal or rate as the data writes it ("60/100" stays 60/100)."""
    if "/" in x:
        n, d = x.split("/", 1)
        return int(n), int(d)
    return int(x), 1


def render_expr(e):
    (op, args), = e.items()
    if op == "var":
        return f".var {lean_str(args)}"
    if op == "lit":
        n, d = parse_rat(args)
        return f".lit ⟨{n}, {d}⟩"
    if op == "rate":
        n, d = parse_rat(args[0])
        return f".rate ⟨{n}, {d}⟩ ({render_expr(args[1])})"
    if op in ("add", "sub", "mul", "excess", "lesser", "greater"):
        return f".{op} ({render_expr(args[0])}) ({render_expr(args[1])})"
    raise ValueError(f"unknown expression {e}")


def expr_vars(e, acc):
    (op, args), = e.items()
    if op == "var":
        acc.add(args)
    elif op == "rate":
        expr_vars(args[1], acc)
    elif op != "lit":
        expr_vars(args[0], acc)
        expr_vars(args[1], acc)
    return acc


def eval_expr(e, env):
    """Exact evaluation, as the core's evalExpr does it (an unbound
    variable is zero)."""
    (op, args), = e.items()
    if op == "var":
        return env.get(args, Fraction(0))
    if op == "lit":
        return Fraction(args)
    if op == "rate":
        return Fraction(args[0]) * eval_expr(args[1], env)
    a, b = eval_expr(args[0], env), eval_expr(args[1], env)
    return {"add": a + b, "sub": a - b, "mul": a * b, "lesser": min(a, b),
            "greater": max(a, b), "excess": max(Fraction(0), a - b)}[op]


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cpp-survivor-death-amounts.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Canada Pension Plan (C-8): rules block cpp-survivor-death-amounts "
        "(ss. 46(5), 57, 58 and 70.1(9))."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 16384")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.CppSurvivorDeathAmounts")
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
        if r["formula"] is None:
            lines.append("    formula := none,")
        else:
            lines.append(f"    formula := some ({render_expr(r['formula'])}),")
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
    lines.append(EVALUATOR)
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.CppSurvivorDeathAmounts")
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
            # Every recorded amount (label, numerator, denominator) must be
            # printed in the rule's quote in the form its unit names (the
            # unit is the label's text after the last comma): "%" as a
            # percentage ("37.5%"), "per cent" in figures or words ("ten per
            # cent"), "$" as dollars ("$2,500"), "fraction" as n/d
            # ("1/120"), "times" as a multiple ("six times", "1.02 times"),
            # "years" in figures or words, "number" alone, and "dollars in
            # words" as the statute spells it.
            unit = a[0].rsplit(", ", 1)[-1]
            v = Fraction(a[1], a[2])
            def num(x):
                if x.denominator == 1:
                    return f"{x.numerator:,}"
                return f"{float(x):.10g}"
            forms = []
            if unit == "%":
                forms.append(num(v * 100) + "%")
            elif unit == "per cent":
                forms.append(num(v * 100) + " per cent")
                if (v * 100) in NUMBER_WORDS:
                    forms.append(NUMBER_WORDS[int(v * 100)] + " per cent")
            elif unit == "$":
                forms.append("$" + num(v))
            elif unit == "fraction":
                forms.append(f"{a[1]}/{a[2]}")
            elif unit in ("times", "years", "preceding years", "number"):
                tail_ = "" if unit == "number" else " " + unit
                forms.append(num(v) + tail_)
                if v in NUMBER_WORDS:
                    forms.append(NUMBER_WORDS[int(v)] + tail_)
            elif unit == "dollars in words":
                if v in PRINTED_IN_WORDS:
                    forms.append(PRINTED_IN_WORDS[v])
            if not forms or not any(f in r["quote"] for f in forms):
                failures.append(
                    f"{r['id']}: amount {a[0]!r} ({a[1]}/{a[2]}) is not "
                    f"printed in the quote as any of {forms!r}"
                )
        if r["formula"] is not None:
            try:
                render_expr(r["formula"])
            except (ValueError, KeyError) as exc:
                failures.append(f"{r['id']}: bad formula: {exc}")
    for name, rid, env, want in GOLDEN_VALUES:
        r = next(x for x in rules if x["id"] == rid)
        got = eval_expr(r["formula"], {k: Fraction(v) for k, v in env.items()})
        if got != Fraction(want):
            failures.append(
                f"golden {name}: {rid} evaluates to {got}, expected {want}"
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
        f"{CHAPTER} cpp-survivor-death-amounts: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{sum(1 for r in rules if r['formula'] is not None)} typed formulas, "
        f"rendered CppSurvivorDeathAmounts.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, defLink, amount, formula and "
        "golden-value checks pass"
    )


if __name__ == "__main__":
    main()
