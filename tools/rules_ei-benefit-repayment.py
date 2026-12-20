#!/usr/bin/env python3
# Drafter: Anthropic Claude (Claude Code, Opus 5.5)
# Reader: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
# Drafting family: Google Gemini (Stage 4 condition lift, Claim #1170, Google Gemini 4 Neon)
# Reading family: Anthropic Claude (independent cross-family review of Stage 4 condition lift, Claude Code CLI, Fable 5.2)
"""Rules block ei-benefit-repayment: Employment Insurance Act (E-5.6),
Part VII (ss. 144 to 152), benefit repayment: the year-end repayment of
regular benefits by a claimant whose income for the taxation year
exceeds 1.25 times the maximum yearly insurable earnings (s. 145), the
return and estimate (ss. 146 and 147), administration by the Minister
of National Revenue and the Income Tax Act provisions applied with
modifications (ss. 148 and 149), recovery as a debt (s. 150),
communication of information (s. 151) and regulations (s. 152).
First sub-block of Steward's split of ei-admin-repayment on claim
issue #1023 (the remainder: ei-admin-reconsideration, ss. 111 to 125,
and ei-admin-enforcement, ss. 126 to 143, registered unclaimed).

Statement hash: stmt-55cbac08 (the ei-admin-repayment hash, from claim
issue #1023, as recorded on the earlier claims #161 and #163).
Claim issue: #1023.

Typed formulas: s. 145(1) carries one, over the core expression
language: 30% of the lesser of the benefits counted and the excess of
income over 1.25 times the maximum yearly insurable earnings. Its
inputs (income under s. 144, the benefits paid in the year other than
special benefits and Part VII.1 benefits, and the maximum yearly
insurable earnings under s. 4) are variables, named in the rule's
statement. Prose conditions in `conditions` are recorded as marked
debt under Design Plan v2.

Marked gaps (definition closure): encoded in-block: the s. 144
definitions (benefit repayment, benefits, income, Minister, person,
taxation year). Relied on by reference (landed blocks): special
benefits (EI-2-SPECIAL), Commission (EI-2-COMMISSION), and the Part VII
exclusion from overpayment of benefits (EI-2-OVERPAY), all in
ei-premiums-earnings. Named gaps: claimant and regular benefits
(s. 2(1)); the maximum yearly insurable earnings (s. 4); benefits under
Part VII.1 (ei-self-employed-fishing); s. 43 (repayment of
overpayments); and the Income Tax Act terms and provisions the Part
uses or applies (income, taxation year, person, filing-due date, return
of income under Part I, ss. 56, 60, 79, 150 to 167, Division J of
Part I, ss. 220 to 229, 239, 241, 243, 244 and 248), named, not
encoded.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links, amounts and formula
variables, and renders CaLaw/Rules/EiBenefitRepayment.lean and
results/ei-benefit-repayment-rules.json.

Run: python3 tools/rules_ei-benefit-repayment.py
Then: lake env lean CaLaw/Rules/EiBenefitRepayment.lean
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
CHAPTER = "E-5.6"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EiBenefitRepayment.lean")
JSON_OUT = os.path.join(ROOT, "results", "ei-benefit-repayment-rules.json")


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
    {'id': 'EIA-144-BR',
     'provision': '144',
     'section': '144',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In Part VII, a benefit repayment is an amount determined under s. 145.',
     'conditions': [],
     'overrides': [],
     'quote': 'benefit repayment means an amount determined under section 145;',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'EIA-144-BENEFITS',
     'provision': '144',
     'section': '144',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In Part VII, benefits means benefits under the Employment Insurance Act, read '
                  'without reference to Part VII (benefits are determined without regard to Part VII, '
                  'so they are not reduced by any benefit repayment).',
     'conditions': [],
     'overrides': [],
     'quote': 'benefits means benefits under this Act, read without reference to this Part;',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'EIA-144-INCOME',
     'provision': '144',
     'section': '144',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': "In Part VII, a person's income for a period is the amount that would be their "
                  'income for the period under the Income Tax Act if no amount were (a) deductible '
                  'under ITA paragraphs 60(v.1), (w), (y) and (z), (b) included in respect of a gain '
                  'from a disposition of property to which ITA s. 79 applies, or (c) included under '
                  'ITA paragraph 56(1)(q.1) or subsection 56(6). These are computation assumptions '
                  '(income is computed as if no such amount were deductible or included), not '
                  'conditions on when the definition applies. The Income Tax Act computation is a '
                  'named gap.',
     'conditions': [],
     'overrides': [],
     'quote': 'income of a person for a period means the amount that would be their income for the '
              'period determined under the Income Tax Act if no amount were (a) deductible under '
              'paragraphs 60(v.1), (w), (y) and (z) of that Act, (b) included in respect of a gain '
              'from a disposition of property to which section 79 of that Act applies, or (c) included '
              'under paragraph 56(1)(q.1) or subsection 56(6) of that Act;',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-PERSON']},
    {'id': 'EIA-144-MINISTER',
     'provision': '144',
     'section': '144',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In Part VII, the Minister is the Minister of National Revenue (not the Minister of '
                  'Employment and Social Development who is the Minister elsewhere in the Act).',
     'conditions': [],
     'overrides': [],
     'quote': 'Minister means the Minister of National Revenue;',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'EIA-144-PERSON',
     'provision': '144',
     'section': '144',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In Part VII, person has the meaning given in s. 248(1) of the Income Tax Act (a '
                  'named gap).',
     'conditions': [],
     'overrides': [],
     'quote': 'person has the meaning given that term in subsection 248(1) of the Income Tax Act',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'EIA-144-TY',
     'provision': '144',
     'section': '144',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In Part VII, a taxation year is a taxation year within the meaning of the Income '
                  'Tax Act (a named gap; for an individual, the calendar year).',
     'conditions': [],
     'overrides': [],
     'quote': 'taxation year means a taxation year within the meaning of the Income Tax Act',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'EIA-145-1',
     'provision': '145(1)',
     'section': '145',
     'kind': 'duty',
     'actor': 'the claimant',
     'statement': 'A claimant whose income for a taxation year exceeds 1.25 times the maximum yearly '
                  'insurable earnings shall repay to the Receiver General 30% of the lesser of (a) the '
                  'total benefits paid to the claimant in the taxation year, other than special '
                  "benefits and benefits under Part VII.1, and (b) the amount by which the claimant's "
                  'income for the year exceeds 1.25 times the maximum yearly insurable earnings. The '
                  'formula gives the repayment from three inputs: totalBenefitsCounted (the benefits '
                  'in (a)), income (s. 144) and maximumYearlyInsurableEarnings (s. 4, a named gap). At '
                  'or below the threshold the subsection does not apply and the formula gives nil too. '
                  's. 145(2) displaces this rule for a claimant paid regular benefits for less than '
                  'one week in the ten years before the year (the exception edge on EIA-145-2). Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ["the claimant's income for the taxation year exceeds 1.25 times the maximum yearly "
                    'insurable earnings'],
     'overrides': [],
     'quote': 'If a claimant’s income for a taxation year exceeds 1.25 times the maximum yearly '
              'insurable earnings, the claimant shall repay to the Receiver General 30% of the lesser '
              'of (a) the total benefits, other than special benefits and benefits under Part VII.1, '
              'paid to the claimant in the taxation year, and (b) the amount by which the claimant’s '
              'income for the taxation year exceeds 1.25 times the maximum yearly insurable earnings.',
     'formula': {'rate': ['30/100',
                          {'lesser': [{'var': 'totalBenefitsCounted'},
                                      {'excess': [{'var': 'income'},
                                                  {'rate': ['125/100',
                                                            {'var': 'maximumYearlyInsurableEarnings'}]}]}]}]},
     'amounts': [['income threshold, multiple of the maximum yearly insurable earnings, times',
                  125,
                  100],
                 ['repayment rate, %', 30, 100]],
     'defLinks': ['EIA-144-INCOME', 'EIA-144-TY', 'EIA-144-BENEFITS']},
    {'id': 'EIA-145-2',
     'provision': '145(2)',
     'section': '145',
     'kind': 'exemption',
     'actor': 'the Act',
     'statement': 'Subsection 145(1) does not apply to a claimant who was paid regular benefits for '
                  'less than one week in the ten years before the taxation year (regular benefits for '
                  'weeks beginning before 30 June 1996 are not counted, s. 145(3); repayments do not '
                  'change the count, s. 145(5)). The link to EIA-145-3 records the s. 145(3) counting '
                  'rule, not a defined term. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the claimant was paid regular benefits for less than one week in the ten years '
                    'before the taxation year'],
     'overrides': [{'kind': 'exception',
                    'target': '145(1)',
                    'targetEncoded': False,
                    'words': 'Subsection (1) does not apply',
                    'note': ''}],
     'quote': 'Subsection (1) does not apply in respect of a claimant who was paid regular benefits '
              'for less than one week in the ten years before the taxation year referred to in that '
              'subsection.',
     'formula': None,
     'amounts': [['regular benefits paid for less than, week', 1, 1],
                 ['look-back period, years', 10, 1]],
     'defLinks': ['EIA-145-3', 'EIA-144-TY']},
    {'id': 'EIA-145-3',
     'provision': '145(3)',
     'section': '145',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'When applying s. 145(2), regular benefits paid for weeks beginning before 30 June '
                  '1996 are not taken into account. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the regular benefits were paid for weeks beginning before June 30, 1996'],
     'overrides': [],
     'quote': 'Regular benefits paid for weeks beginning before June 30, 1996 shall not be taken into '
              'account when applying subsection (2).',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'EIA-145-4-A',
     'provision': '145(4)(a)',
     'section': '145',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'Where the claimant dies after October in the taxation year and before May in the '
                  'next year, the benefit repayment must be made within six months after the day of '
                  'death. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the claimant dies after October in the year and before May in the next year'],
     'overrides': [],
     'quote': 'A repayment must be made (a) in the case of a claimant who dies after October in the '
              'year and before May in the next year, within six months after the day of death;',
     'formula': None,
     'amounts': [['time to repay after death, months', 6, 1]],
     'defLinks': []},
    {'id': 'EIA-145-4-B',
     'provision': '145(4)(b)',
     'section': '145',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In any other case, the benefit repayment must be made on or before 30 April in the '
                  'year after the taxation year. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the claimant did not die after October in the year and before May in the next '
                    'year'],
     'overrides': [],
     'quote': '(b) in any other case, on or before April 30 in the next year.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'EIA-145-5',
     'provision': '145(5)',
     'section': '145',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For greater certainty, repayments under s. 145 do not affect the determination '
                  'under s. 145(2) of the regular benefits paid to a claimant (a repaid week still '
                  'counts as a week of regular benefits paid).',
     'conditions': [],
     'overrides': [{'kind': 'forGreaterCertainty',
                    'target': '145(2)',
                    'targetEncoded': False,
                    'words': 'For greater certainty',
                    'note': ''}],
     'quote': 'For greater certainty, repayments under this section do not affect the determination '
              'under subsection (2) of regular benefits paid to a claimant.',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-BR']},
    {'id': 'EIA-146-A',
     'provision': '146(a)',
     'section': '146',
     'kind': 'duty',
     'actor': "the claimant's legal representative",
     'statement': 'Where a claimant is required to make a benefit repayment for a taxation year and '
                  "dies after 31 October in the year and before 1 May in the next year, the claimant's "
                  'legal representative shall file, within six months after the day of death and '
                  'without notice or demand, a return in the form and with the information the '
                  "Minister authorizes, as part of the claimant's return of income under Part I of the "
                  'Income Tax Act. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the claimant is required to make a benefit repayment for the taxation year',
                    'the claimant dies after October 31 in the year and before May 1 in the next year'],
     'overrides': [],
     'quote': 'If a claimant is required to make a benefit repayment for a taxation year, a return in '
              'a form, and containing information, authorized by the Minister shall, without notice or '
              'demand, be filed with the Minister as part of the claimant’s return of income under '
              'Part I of the Income Tax Act , (a) in the case of a claimant who dies after October 31 '
              'in the year and before May 1 in the next year, by the claimant’s legal representative '
              'within six months after the day of death;',
     'formula': None,
     'amounts': [['time to file after death, months', 6, 1]],
     'defLinks': ['EIA-144-BR', 'EIA-144-TY', 'EIA-144-MINISTER']},
    {'id': 'EIA-146-B',
     'provision': '146(b)',
     'section': '146',
     'kind': 'duty',
     'actor': 'the claimant',
     'statement': 'In the case of any other claimant required to make a benefit repayment, the '
                  'claimant shall file with the Minister, without notice or demand, on or before the '
                  "claimant's filing-due date for the year (ITA s. 248(1)), a return in the form and "
                  'with the information the Minister authorizes, as part of their return of income '
                  'under Part I of the Income Tax Act (the s. 146 opening words, quoted on EIA-146-A); '
                  'if for any reason the claimant is unable to, their guardian, curator, tutor, '
                  'committee or other legal representative shall file it. Prose conditions marked debt '
                  '(Design Plan v2).',
     'conditions': ['the claimant is required to make a benefit repayment for the taxation year',
                    'paragraph 146(a) does not apply to the claimant',
                    'for the alternative filer (guardian, curator, tutor, committee or other legal '
                    'representative): the claimant is for any reason unable to file the return'],
     'overrides': [],
     'quote': '(b) in the case of any other claimant, on or before the claimant’s filing-due date (as '
              'defined in subsection 248(1) of the Income Tax Act ) for the year, by that claimant or, '
              'if for any reason the claimant is unable to file the return, by their guardian, '
              'curator, tutor, committee or other legal representative; or',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-BR', 'EIA-144-TY', 'EIA-144-MINISTER']},
    {'id': 'EIA-146-C',
     'provision': '146(c)',
     'section': '146',
     'kind': 'duty',
     'actor': "the person named in the Minister's notice",
     'statement': 'If the claimant or their legal representative has not filed the return, the person '
                  'the Minister requires by notice in writing to file it shall file it with the '
                  'Minister, in the form and with the information the Minister authorizes, as part of '
                  "the claimant's return of income under Part I of the Income Tax Act (the s. 146 "
                  'opening words, quoted on EIA-146-A), within the reasonable time the notice '
                  'specifies. Prose conditions marked debt (Design Plan v2).',
     'conditions': ['the claimant is required to make a benefit repayment for the taxation year',
                    'the claimant or their legal representative has not filed the return',
                    'the Minister has required the person by notice in writing to file the return'],
     'overrides': [],
     'quote': '(c) if the claimant or their legal representative has not filed the return, by such '
              'person as is required by notice in writing from the Minister to file the return, within '
              'such reasonable time as the notice specifies.',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-BR', 'EIA-144-TY', 'EIA-144-MINISTER', 'EIA-144-PERSON']},
    {'id': 'EIA-147',
     'provision': '147',
     'section': '147',
     'kind': 'duty',
     'actor': 'the claimant or other person required by s. 146 to file a return',
     'statement': 'Every claimant or other person required by s. 146 to file a return shall, in the '
                  'return, estimate the amount of benefit repayment payable by them. Prose conditions '
                  'marked debt (Design Plan v2).',
     'conditions': ['the claimant or other person is required by section 146 to file a return'],
     'overrides': [],
     'quote': 'Every claimant or other person required by section 146 to file a return shall, in the '
              'return, estimate the amount of benefit repayment payable by them.',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-BR', 'EIA-144-PERSON']},
    {'id': 'EIA-148',
     'provision': '148',
     'section': '148',
     'kind': 'duty',
     'actor': 'the Minister',
     'statement': 'The Minister of National Revenue shall administer and enforce Part VII.',
     'conditions': [],
     'overrides': [],
     'quote': 'The Minister shall administer and enforce the provisions of this Part.',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-MINISTER']},
    {'id': 'EIA-149',
     'provision': '149',
     'section': '149',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'For Part VII, the listed Income Tax Act provisions apply with such modifications as '
                  'the circumstances require: ss. 150(2) and (3); s. 152 except s. 152(1.1) to (1.3) '
                  'and (6); s. 158; s. 159(1) to (3); s. 160 except s. 160(1)(d), and s. 160.1; s. '
                  '161(1) and (11); ss. 162 to 167; Division J of Part I; ss. 220 to 226; s. 227(10); '
                  'ss. 229, 239, 243 and 244; and s. 248(7) and (11). In applying them, "Act" reads as '
                  '"Part VII of the Employment Insurance Act", "person" and "taxpayer" as "claimant", '
                  '"tax" and "taxes" as "benefit repayment", "under this Part" as "under Part VII of '
                  'the Employment Insurance Act", and ITA s. 163(2)(a) reads as the benefit repayment '
                  'payable for the year as determined under s. 145. The Income Tax Act provisions are '
                  'named gaps. Kind definition under the house convention for scope and application '
                  'provisions (an applicationGate reading is also possible).',
     'conditions': [],
     'overrides': [{'kind': 'deeming',
                    'target': 'Income Tax Act provisions applied by s. 149',
                    'targetEncoded': False,
                    'words': '“Act” shall be read as “Part VII of the Employment Insurance Act ”',
                    'note': 'Paragraphs (a) to (d) are word substitutions in the applied Income Tax '
                            'Act provisions, one edge each.'},
                   {'kind': 'deeming',
                    'target': 'Income Tax Act provisions applied by s. 149',
                    'targetEncoded': False,
                    'words': '“person” and “taxpayer” shall be read as “claimant”',
                    'note': ''},
                   {'kind': 'deeming',
                    'target': 'Income Tax Act provisions applied by s. 149',
                    'targetEncoded': False,
                    'words': '“tax” and “taxes” shall be read as “benefit repayment”',
                    'note': ''},
                   {'kind': 'deeming',
                    'target': 'Income Tax Act provisions applied by s. 149',
                    'targetEncoded': False,
                    'words': '“under this Part” shall be read as “under Part VII of the Employment '
                             'Insurance Act ”',
                    'note': ''},
                   {'kind': 'deeming',
                    'target': 'Income Tax Act s. 163(2)(a)',
                    'targetEncoded': False,
                    'words': 'paragraph 163(2)(a) of the Income Tax Act shall be read as follows',
                    'note': 'Paragraph (e): the read-as text of the gross negligence penalty base.'}],
     'quote': 'For the purposes of this Part, subsections 150(2) and (3), section 152 (except '
              'subsections 152(1.1) to (1.3) and (6)), section 158, subsections 159(1) to (3), '
              'sections 160 (except paragraph 160(1)(d)) and 160.1, subsections 161(1) and (11), '
              'sections 162 to 167, Division J of Part I, sections 220 to 226, subsection 227(10), '
              'sections 229, 239, 243 and 244 and subsections 248(7) and (11) of the Income Tax Act '
              'apply, with such modifications as the circumstances require, except that, in the '
              'application of those provisions, (a) “Act” shall be read as “Part VII of the Employment '
              'Insurance Act ”; (b) “person” and “taxpayer” shall be read as “claimant”; (c) “tax” and '
              '“taxes” shall be read as “benefit repayment”; (d) “under this Part” shall be read as '
              '“under Part VII of the Employment Insurance Act ”; and (e) paragraph 163(2)(a) of the '
              'Income Tax Act shall be read as follows: “(a) the benefit repayment payable by him for '
              'the year as determined under section 145 of the Employment Insurance Act ;”.',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-BR']},
    {'id': 'EIA-150',
     'provision': '150',
     'section': '150',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'All benefit repayments, interest, penalties and other amounts payable by a claimant '
                  'under Part VII, and under the Income Tax Act provisions as they apply for Part VII, '
                  'are debts due to Her Majesty, recoverable in the Federal Court or any other court '
                  'of competent jurisdiction or in any other manner the Income Tax Act provides.',
     'conditions': [],
     'overrides': [],
     'quote': 'All benefit repayments, interest, penalties and other amounts payable by a claimant '
              'under this Part and under the provisions of the Income Tax Act as they apply for the '
              'purposes of this Part are debts due to Her Majesty and recoverable in the Federal Court '
              'or any other court of competent jurisdiction or in any other manner provided by the '
              'Income Tax Act .',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-BR']},
    {'id': 'EIA-151-1',
     'provision': '151(1)',
     'section': '151',
     'kind': 'permission',
     'actor': 'the Minister',
     'statement': 'Notwithstanding s. 241(1) of the Income Tax Act, the Minister may communicate, or '
                  'allow to be communicated, to the Commission or a person it authorizes, information '
                  'obtained under the Income Tax Act that is necessary for the administration and '
                  'enforcement of Part VII and s. 43 of the Employment Insurance Act. Prose conditions '
                  'marked debt (Design Plan v2).',
     'conditions': ['the information was obtained under the Income Tax Act',
                    'the information is necessary for the administration and enforcement of Part VII '
                    'and section 43 of the Employment Insurance Act',
                    'the recipient is the Commission or a person authorized by the Commission'],
     'overrides': [{'kind': 'notwithstanding',
                    'target': 'Income Tax Act s. 241(1)',
                    'targetEncoded': False,
                    'words': 'Notwithstanding subsection 241(1) of the Income Tax Act',
                    'note': 'The ITA confidentiality rule, outside this Act.'}],
     'quote': 'Notwithstanding subsection 241(1) of the Income Tax Act , the Minister may communicate, '
              'or allow to be communicated, to the Commission, or a person authorized by the '
              'Commission, such information obtained under that Act as is necessary for the '
              'administration and enforcement of this Part and section 43 of this Act.',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-MINISTER', 'EIA-144-PERSON']},
    {'id': 'EIA-151-2',
     'provision': '151(2)',
     'section': '151',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'In relation to information obtained under s. 151(1), a person authorized by the '
                  'Commission is an official or authorized person within the meaning of s. 241(10) of '
                  'the Income Tax Act and is subject to ss. 239(2.2) and 241(1) and (2) of that Act '
                  '(the ITA confidentiality rules and offence). Prose conditions marked debt (Design '
                  'Plan v2).',
     'conditions': ['the information was obtained under subsection 151(1)',
                    'the person is authorized by the Commission'],
     'overrides': [{'kind': 'deeming',
                    'target': 'official or authorized person within the meaning of Income Tax Act s. '
                              '241(10)',
                    'targetEncoded': False,
                    'words': 'a person authorized by the Commission is an official or authorized '
                             'person within the meaning of subsection 241(10) of the Income Tax Act',
                    'note': 'FR: « est réputée être un fonctionnaire ou une personne autorisée », an '
                            'express deeming. The words "is subject to" that follow subject the person '
                            'to ITA ss. 239(2.2) and 241(1) and (2); they are not an override of '
                            'another rule.'}],
     'quote': 'In relation to any information obtained under subsection (1), a person authorized by '
              'the Commission is an official or authorized person within the meaning of subsection '
              '241(10) of the Income Tax Act and is subject to subsections 239(2.2) and 241(1) and (2) '
              'of that Act.',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-PERSON']},
    {'id': 'EIA-152',
     'provision': '152',
     'section': '152',
     'kind': 'power',
     'actor': 'the Minister',
     'statement': 'The Minister of National Revenue may, with the approval of the Governor in Council, '
                  'make regulations (a) prescribing anything that Part VII says is to be prescribed, '
                  'and (b) generally, to carry out the purposes and provisions of Part VII. Prose '
                  'conditions marked debt (Design Plan v2).',
     'conditions': ['the Governor in Council approves the regulations'],
     'overrides': [],
     'quote': 'The Minister may, with the approval of the Governor in Council, make regulations (a) '
              'prescribing anything that by this Part is to be prescribed; and (b) generally, to carry '
              'out the purposes and provisions of this Part.',
     'formula': None,
     'amounts': [],
     'defLinks': ['EIA-144-MINISTER']},
]


DATA = D1

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("EIA-145-2", "145(1)", "exception"),
    ("EIA-145-5", "145(2)", "forGreaterCertainty"),
]

MYIE = {"maximumYearlyInsurableEarnings": "60000"}

# Pre-drafting golden cases, fixed from the provision text before the
# rule data was written (13 Dec 2026; see the block's golden.md and claim
# #1023): (theorem name, rule id, inputs, expected value). The tool
# checks each in exact arithmetic, and the slice proves each by decide.
GOLDEN_VALUES = [
    ("golden_145_1_benefits_bind", "EIA-145-1",
     dict(MYIE, income="100000", totalBenefitsCounted="10000"), "3000"),
    ("golden_145_1_excess_binds", "EIA-145-1",
     dict(MYIE, income="80000", totalBenefitsCounted="10000"), "1500"),
    ("golden_145_1_under_threshold", "EIA-145-1",
     dict(MYIE, income="70000", totalBenefitsCounted="10000"), "0"),
    ("golden_145_1_at_threshold", "EIA-145-1",
     dict(MYIE, income="75000", totalBenefitsCounted="10000"), "0"),
    ("golden_145_1_odd_myie", "EIA-145-1",
     {"maximumYearlyInsurableEarnings": "63200", "income": "85000",
      "totalBenefitsCounted": "12000"}, "1800"),
    ("golden_145_1_cents", "EIA-145-1",
     dict(MYIE, income="150003/2", totalBenefitsCounted="500"), "9/20"),
    ("golden_145_1_no_benefits_counted", "EIA-145-1",
     dict(MYIE, income="120000", totalBenefitsCounted="0"), "0"),
    # W1: income $90,000, MYIE $60,000, regular benefits $8,000 (the $5,000
    # maternity benefits are special benefits and are not counted).
    ("fact_w1_repayment", "EIA-145-1",
     dict(MYIE, income="90000", totalBenefitsCounted="8000"), "2400"),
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
    # W2: a claimant paid regular benefits for less than one week in the
    # ten years before the year: s. 145(2) displaces s. 145(1); s. 145(3)
    # feeds s. 145(2); on a death between November and April the
    # repayment and the return each run six months from the death.
    ("fact_w2_first_time_claimant",
     '(edgeExists rules "EIA-145-2" "145(1)" .exception && '
     'rule_EIA_145_2.kind == .exemption && '
     'rule_EIA_145_2.defLinks.contains "EIA-145-3" && '
     'rule_EIA_145_4_A.amounts.length == 1 && '
     'rule_EIA_146_A.actor == "the claimant\'s legal representative") = true'),
    # Structure: s. 152 is the Minister's regulation power with no formula;
    # s. 151(1) overrides the Income Tax Act confidentiality rule (a target
    # outside the slice, so not encoded); s. 145(1) is the only formula.
    ("golden_structure",
     '(rule_EIA_152.kind == .power && rule_EIA_152.actor == "the Minister" && '
     'rule_EIA_152.formula.isNone && '
     'rule_EIA_151_1.overrides.all (fun o => !o.targetEncoded) && '
     'rule_EIA_145_1.formula.isSome && rule_EIA_145_1.kind == .duty && '
     '(rules.filter (·.formula.isSome)).length == 1) = true'),
]

EVALUATOR = """/-! ## Evaluation of the typed formula -/

/-- The value of a rule's typed formula under an environment (zero for
    a rule with no formula). -/
def ev (r : Rule) (env : List (String × Amount)) : Amount :=
  evalExpr env (r.formula.getD (.lit ⟨0, 1⟩))

/-- s. 145(1): the benefit repayment for a taxation year, from the
    benefits counted, the income and the maximum yearly insurable
    earnings. -/
def repayment (benefits income myie : Amount) : Amount :=
  ev rule_EIA_145_1 [("totalBenefitsCounted", benefits), ("income", income),
    ("maximumYearlyInsurableEarnings", myie)]

/-! ## Golden cases and worked fact patterns (kernel-checked by decide) -/
"""


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {1: "one", 6: "six", 10: "ten"}
# Amounts the statute prints only in words, by value.
PRINTED_IN_WORDS = {}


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


EI_BR_CONDS = {
    'EIA-145-1': 'EiBrCond.incomeExceeds125PctMyie',
    'EIA-145-2': 'EiBrCond.prior10YrRegularWeeksLt1',
    'EIA-145-3': 'EiBrCond.atom .regularBenefitsBeforeJune30_1996',
    'EIA-145-4-A': 'EiBrCond.atom .diedAfterOctBeforeMayNextYear',
    'EIA-145-4-B': 'EiBrCond.not (EiBrCond.atom .diedAfterOctBeforeMayNextYear)',
    'EIA-146-A': 'EiBrCond.and (EiBrCond.atom .requiredToMakeBenefitRepayment) (EiBrCond.atom .diedAfterOctBeforeMayNextYear)',
    'EIA-146-B': 'EiBrCond.and (EiBrCond.atom .requiredToMakeBenefitRepayment) (EiBrCond.and (EiBrCond.not (EiBrCond.atom .diedAfterOctBeforeMayNextYear)) (EiBrCond.or (EiBrCond.not (EiBrCond.atom .filerIsAlternativeLegalRep)) (EiBrCond.atom .claimantUnableToFile)))',
    'EIA-146-C': 'EiBrCond.and (EiBrCond.atom .requiredToMakeBenefitRepayment) (EiBrCond.and (EiBrCond.not (EiBrCond.atom .claimantOrRepFiledReturn)) (EiBrCond.atom .ministerRequiredByWrittenNotice))',
    'EIA-147': 'EiBrCond.or (EiBrCond.or (EiBrCond.and (EiBrCond.atom .requiredToMakeBenefitRepayment) (EiBrCond.atom .diedAfterOctBeforeMayNextYear)) (EiBrCond.and (EiBrCond.atom .requiredToMakeBenefitRepayment) (EiBrCond.and (EiBrCond.not (EiBrCond.atom .diedAfterOctBeforeMayNextYear)) (EiBrCond.or (EiBrCond.not (EiBrCond.atom .filerIsAlternativeLegalRep)) (EiBrCond.atom .claimantUnableToFile))))) (EiBrCond.and (EiBrCond.atom .requiredToMakeBenefitRepayment) (EiBrCond.and (EiBrCond.not (EiBrCond.atom .claimantOrRepFiledReturn)) (EiBrCond.atom .ministerRequiredByWrittenNotice)))',
    'EIA-151-1': 'EiBrCond.and (EiBrCond.atom .obtainedUnderITA) (EiBrCond.and (EiBrCond.atom .necessaryForPartVIIAndS43) (EiBrCond.atom .recipientIsCommissionOrAuthorized))',
    'EIA-151-2': 'EiBrCond.and (EiBrCond.atom .obtainedUnderS151_1) (EiBrCond.atom .personAuthorizedByCommission)',
    'EIA-152': 'EiBrCond.atom .governorInCouncilApprovesRegulations',
}

def render_lift_theorems():
    out = [
        "",
        "-- Stage 4 Logic Lift (Claim #1170): all 12 conditional rules lifted into EiBrCond",
        "theorem all_conditional_rules_lifted : (rules.all fun r => r.conditions.isEmpty || r.eiBrCond.isSome) = true := by decide",
        "",
        "theorem lift_EIA_145_1_pos_1 : evalRuleEiBrCond rule_EIA_145_1 { income := 75001, maxYearlyInsurableEarnings := 60000 } = true := by decide",
        "theorem lift_EIA_145_1_neg_1 : evalRuleEiBrCond rule_EIA_145_1 { income := 75000, maxYearlyInsurableEarnings := 60000 } = false := by decide",
        "theorem lift_EIA_145_2_pos_1 : evalRuleEiBrCond rule_EIA_145_2 {} = true := by decide",
        "theorem lift_EIA_145_2_neg_1 : evalRuleEiBrCond rule_EIA_145_2 { prior10YrRegularBenefitWeeks := 1 } = false := by decide",
        "theorem lift_EIA_145_3_pos_1 : evalRuleEiBrCond rule_EIA_145_3 { facts := [.regularBenefitsBeforeJune30_1996] } = true := by decide",
        "theorem lift_EIA_145_3_neg_1 : evalRuleEiBrCond rule_EIA_145_3 {} = false := by decide",
        "theorem lift_EIA_145_4_A_pos_1 : evalRuleEiBrCond rule_EIA_145_4_A { facts := [.diedAfterOctBeforeMayNextYear] } = true := by decide",
        "theorem lift_EIA_145_4_A_neg_1 : evalRuleEiBrCond rule_EIA_145_4_A {} = false := by decide",
        "theorem lift_EIA_145_4_B_pos_1 : evalRuleEiBrCond rule_EIA_145_4_B {} = true := by decide",
        "theorem lift_EIA_145_4_B_neg_1 : evalRuleEiBrCond rule_EIA_145_4_B { facts := [.diedAfterOctBeforeMayNextYear] } = false := by decide",
        "theorem lift_EIA_146_A_pos_1 : evalRuleEiBrCond rule_EIA_146_A { facts := [.diedAfterOctBeforeMayNextYear, .requiredToMakeBenefitRepayment] } = true := by decide",
        "theorem lift_EIA_146_A_neg_1 : evalRuleEiBrCond rule_EIA_146_A {} = false := by decide",
        "theorem lift_EIA_146_A_neg_2 : evalRuleEiBrCond rule_EIA_146_A { facts := [.requiredToMakeBenefitRepayment] } = false := by decide",
        "theorem lift_EIA_146_A_neg_3 : evalRuleEiBrCond rule_EIA_146_A { facts := [.diedAfterOctBeforeMayNextYear] } = false := by decide",
        "theorem lift_EIA_146_B_pos_1 : evalRuleEiBrCond rule_EIA_146_B { facts := [.requiredToMakeBenefitRepayment] } = true := by decide",
        "theorem lift_EIA_146_B_neg_1 : evalRuleEiBrCond rule_EIA_146_B {} = false := by decide",
        "theorem lift_EIA_146_B_neg_2 : evalRuleEiBrCond rule_EIA_146_B { facts := [.filerIsAlternativeLegalRep, .requiredToMakeBenefitRepayment] } = false := by decide",
        "theorem lift_EIA_146_B_neg_3 : evalRuleEiBrCond rule_EIA_146_B { facts := [.diedAfterOctBeforeMayNextYear, .requiredToMakeBenefitRepayment] } = false := by decide",
        "theorem lift_EIA_146_B_pos_2 : evalRuleEiBrCond rule_EIA_146_B { facts := [.claimantUnableToFile, .filerIsAlternativeLegalRep, .requiredToMakeBenefitRepayment] } = true := by decide",
        "theorem lift_EIA_146_C_pos_1 : evalRuleEiBrCond rule_EIA_146_C { facts := [.ministerRequiredByWrittenNotice, .requiredToMakeBenefitRepayment] } = true := by decide",
        "theorem lift_EIA_146_C_neg_1 : evalRuleEiBrCond rule_EIA_146_C {} = false := by decide",
        "theorem lift_EIA_146_C_neg_2 : evalRuleEiBrCond rule_EIA_146_C { facts := [.claimantOrRepFiledReturn, .ministerRequiredByWrittenNotice, .requiredToMakeBenefitRepayment] } = false := by decide",
        "theorem lift_EIA_146_C_neg_3 : evalRuleEiBrCond rule_EIA_146_C { facts := [.requiredToMakeBenefitRepayment] } = false := by decide",
        "theorem lift_EIA_146_C_neg_4 : evalRuleEiBrCond rule_EIA_146_C { facts := [.ministerRequiredByWrittenNotice] } = false := by decide",
        "theorem lift_EIA_147_pos_1 : evalRuleEiBrCond rule_EIA_147 { facts := [.requiredToMakeBenefitRepayment] } = true := by decide",
        "theorem lift_EIA_147_neg_1 : evalRuleEiBrCond rule_EIA_147 {} = false := by decide",
        "theorem lift_EIA_147_neg_2 : evalRuleEiBrCond rule_EIA_147 { facts := [.claimantOrRepFiledReturn, .filerIsAlternativeLegalRep, .ministerRequiredByWrittenNotice, .requiredToMakeBenefitRepayment] } = false := by decide",
        "theorem lift_EIA_147_pos_2 : evalRuleEiBrCond rule_EIA_147 { facts := [.filerIsAlternativeLegalRep, .ministerRequiredByWrittenNotice, .requiredToMakeBenefitRepayment] } = true := by decide",
        "theorem lift_EIA_147_pos_3 : evalRuleEiBrCond rule_EIA_147 { facts := [.diedAfterOctBeforeMayNextYear, .requiredToMakeBenefitRepayment] } = true := by decide",
        "theorem lift_EIA_147_neg_3 : evalRuleEiBrCond rule_EIA_147 { facts := [.diedAfterOctBeforeMayNextYear, .ministerRequiredByWrittenNotice] } = false := by decide",
        "theorem lift_EIA_147_neg_4 : evalRuleEiBrCond rule_EIA_147 { facts := [.filerIsAlternativeLegalRep, .requiredToMakeBenefitRepayment] } = false := by decide",
        "theorem lift_EIA_147_pos_4 : evalRuleEiBrCond rule_EIA_147 { facts := [.claimantUnableToFile, .filerIsAlternativeLegalRep, .requiredToMakeBenefitRepayment] } = true := by decide",
        "theorem lift_EIA_151_1_pos_1 : evalRuleEiBrCond rule_EIA_151_1 { facts := [.necessaryForPartVIIAndS43, .obtainedUnderITA, .recipientIsCommissionOrAuthorized] } = true := by decide",
        "theorem lift_EIA_151_1_neg_1 : evalRuleEiBrCond rule_EIA_151_1 {} = false := by decide",
        "theorem lift_EIA_151_1_neg_2 : evalRuleEiBrCond rule_EIA_151_1 { facts := [.obtainedUnderITA, .recipientIsCommissionOrAuthorized] } = false := by decide",
        "theorem lift_EIA_151_1_neg_3 : evalRuleEiBrCond rule_EIA_151_1 { facts := [.necessaryForPartVIIAndS43, .recipientIsCommissionOrAuthorized] } = false := by decide",
        "theorem lift_EIA_151_1_neg_4 : evalRuleEiBrCond rule_EIA_151_1 { facts := [.necessaryForPartVIIAndS43, .obtainedUnderITA] } = false := by decide",
        "theorem lift_EIA_151_2_pos_1 : evalRuleEiBrCond rule_EIA_151_2 { facts := [.obtainedUnderS151_1, .personAuthorizedByCommission] } = true := by decide",
        "theorem lift_EIA_151_2_neg_1 : evalRuleEiBrCond rule_EIA_151_2 {} = false := by decide",
        "theorem lift_EIA_151_2_neg_2 : evalRuleEiBrCond rule_EIA_151_2 { facts := [.personAuthorizedByCommission] } = false := by decide",
        "theorem lift_EIA_151_2_neg_3 : evalRuleEiBrCond rule_EIA_151_2 { facts := [.obtainedUnderS151_1] } = false := by decide",
        "theorem lift_EIA_152_pos_1 : evalRuleEiBrCond rule_EIA_152 { facts := [.governorInCouncilApprovesRegulations] } = true := by decide",
        "theorem lift_EIA_152_neg_1 : evalRuleEiBrCond rule_EIA_152 {} = false := by decide",
        "",
        "-- Structural and boundary theorems",
        "theorem s145_1_clawback_boundaries : (evalRuleEiBrCond rule_EIA_145_1 { income := 74999, maxYearlyInsurableEarnings := 60000 } == false) && (evalRuleEiBrCond rule_EIA_145_1 { income := 75000, maxYearlyInsurableEarnings := 60000 } == false) && (evalRuleEiBrCond rule_EIA_145_1 { income := 75001, maxYearlyInsurableEarnings := 60000 } == true) && (evalRuleEiBrCond rule_EIA_145_1 { income := 100000, maxYearlyInsurableEarnings := 60000 } == true) && (evalRuleEiBrCond rule_EIA_145_1 { income := 79001, maxYearlyInsurableEarnings := 63201 } == false) && (evalRuleEiBrCond rule_EIA_145_1 { income := 79002, maxYearlyInsurableEarnings := 63201 } == true) = true := by decide",
        "theorem s145_2_one_week_boundaries : (evalRuleEiBrCond rule_EIA_145_2 { prior10YrRegularBenefitWeeks := 0 } == true) && (evalRuleEiBrCond rule_EIA_145_2 { prior10YrRegularBenefitWeeks := 1 } == false) && (evalRuleEiBrCond rule_EIA_145_2 { prior10YrRegularBenefitWeeks := 2 } == false) = true := by decide",
        "theorem s145_4_partition (c : EiBrCase) : evalRuleEiBrCond rule_EIA_145_4_A c = !(evalRuleEiBrCond rule_EIA_145_4_B c) := by simp [evalRuleEiBrCond, rule_EIA_145_4_A, rule_EIA_145_4_B, evalEiBrCond]",
        "theorem s146_ab_disjoint (c : EiBrCase) : (evalRuleEiBrCond rule_EIA_146_A c && evalRuleEiBrCond rule_EIA_146_B c) = false := by simp only [evalRuleEiBrCond, rule_EIA_146_A, rule_EIA_146_B, evalEiBrCond]; cases c.facts.contains .diedAfterOctBeforeMayNextYear <;> simp",
        "theorem s146_b_alternative_rep_requires_inability (c : EiBrCase) (hAlt : c.facts.contains .filerIsAlternativeLegalRep = true) (hAble : c.facts.contains .claimantUnableToFile = false) : evalRuleEiBrCond rule_EIA_146_B c = false := by simp only [evalRuleEiBrCond, rule_EIA_146_B, evalEiBrCond, hAlt, hAble]; simp",
        "theorem s146_iff_s147 (c : EiBrCase) : evalRuleEiBrCond rule_EIA_147 c = (evalRuleEiBrCond rule_EIA_146_A c || evalRuleEiBrCond rule_EIA_146_B c || evalRuleEiBrCond rule_EIA_146_C c) := by simp only [evalRuleEiBrCond, rule_EIA_147, rule_EIA_146_A, rule_EIA_146_B, rule_EIA_146_C, evalEiBrCond]",
        "theorem s146_requires_repayment (c : EiBrCase) (hNo : c.facts.contains .requiredToMakeBenefitRepayment = false) : evalRuleEiBrCond rule_EIA_147 c = false := by simp only [evalRuleEiBrCond, rule_EIA_147, evalEiBrCond, hNo]; simp",
    ]
    return out

def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_ei-benefit-repayment.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Employment Insurance Act (E-5.6): rules block ei-benefit-repayment "
        "(Part VII, ss. 144 to 152)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 16384")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.EiBenefitRepayment")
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
        if r["id"] in EI_BR_CONDS:
            lines.append(f"    defLinks := [{links}],")
            lines.append(f"    eiBrCond := some ({EI_BR_CONDS[r['id']]}) }}")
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
    lines.append(EVALUATOR)
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.extend(render_lift_theorems())
    lines.append("")
    lines.append("end CaLaw.Rules.EiBenefitRepayment")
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
            # "years", "months" or "week" in figures or words, "number" alone, and "dollars in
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
            elif unit in ("times", "years", "preceding years", "number", "months", "week"):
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
        f"{CHAPTER} ei-benefit-repayment: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{sum(1 for r in rules if r['formula'] is not None)} typed formulas, "
        f"rendered EiBenefitRepayment.lean"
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
