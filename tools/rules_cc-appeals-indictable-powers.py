#!/usr/bin/env python3
# Drafting family: Anthropic Claude (Claude Code, Opus 5.5)
# Reading family: Anthropic Claude (fresh same-family second reading; same
# family as the drafter, so the reading stands as a second reading
# and earns no cross-family credit)
"""Rules block cc-appeals-indictable-powers: Criminal Code (C-46),
Part XXI, ss. 686 to 690: the court of appeal's powers on an appeal
against conviction or an unfit or not-criminally-responsible verdict,
including the curative provisos (s. 686(1) to (3)), on an appeal from an
acquittal (s. 686(4)), the mode of a new trial after a Part XIX trial and
re-election (s. 686(5) to (5.2)), unfit verdicts and additional orders
(s. 686(6) to (8)), sentence appeals (s. 687), the appellant's presence
and written argument (s. 688), and restitution and forfeiture orders
pending appeal (s. 689). Section 690 and s. 686(1)(e) are repealed. Child
3 of the split approved on claim issue #1218; claimed as issue #1379.

Statement hash: stmt-e0f39e28 (the hash in Steward's split decision on
claim issue #1218, under which this child was claimed).
Claim issue: #1379.

Source: Justice Canada laws-lois-xml commit
855cdfc65207a6906c414e09a77d7f93267c5356, eng/acts/C-46.xml and
fra/lois/C-46.xml (lims:pit-date 2026-07-18, current-date 2026-07-21).

No typed formulas: no provision computes an amount. Prose conditions in
`conditions` are recorded as marked debt under Design Plan v2.

Definition closure: no term is defined inside ss. 686 to 690. Relied on
by reference: the s. 673 definitions of court of appeal, indictment,
sentence and trial court (cc-appeals-indictable-rights, CC-673-1A to
CC-673-1E); the s. 2 terms prosecutor, counsel and provincial court
judge; unfit to stand trial and the not-criminally-responsible verdict
(s. 2 and Part XX.1, with s. 672.45); special verdict; Part XIX trials and
s. 553; re-election under ss. 561(5) and 561.1; and the orders of
ss. 164.2, 462.37, 738 and 739. Named gaps: unreasonable verdict,
miscarriage of justice, substantial wrong, prejudice, fitness of
sentence, sentence fixed by law, what justice requires, rules of court,
and anything that lives in case law.

This tool is the checker and renderer. It checks sections, verbatim
quotes, override words, definition links and amounts, and renders
CaLaw/Rules/CcAppealsIndictablePowers.lean and
results/cc-appeals-indictable-powers-rules.json.

Run: python3 tools/rules_cc-appeals-indictable-powers.py
Then: lake env lean CaLaw/Rules/CcAppealsIndictablePowers.lean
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
CHAPTER = "C-46"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CcAppealsIndictablePowers.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-appeals-indictable-powers-rules.json")


# Definitions relied on from landed blocks, checked against their results
# files and resolved in the slice by importing their modules.
EXTERNAL_DEFINITIONS = {
    "cc-appeals-indictable-rights": {
        "CC-673-1A": "CaLaw.Rules.CcAppealsIndictableRights.rule_CC_673_1A",
        "CC-673-1B": "CaLaw.Rules.CcAppealsIndictableRights.rule_CC_673_1B",
        "CC-673-1C": "CaLaw.Rules.CcAppealsIndictableRights.rule_CC_673_1C",
        "CC-673-1D": "CaLaw.Rules.CcAppealsIndictableRights.rule_CC_673_1D",
        "CC-673-1E": "CaLaw.Rules.CcAppealsIndictableRights.rule_CC_673_1E",
    },
    "cc-appeals-supreme-court": {
        "CC-2-PROSECUTOR": "CaLaw.Rules.CcAppealsSupremeCourt.rule_CC_2_PROSECUTOR",
        "CC-2-PROVINCIAL-COURT-JUDGE": "CaLaw.Rules.CcAppealsSupremeCourt.rule_CC_2_PROVINCIAL_COURT_JUDGE",
        "CC-2-UNFIT-TO-STAND-TRIAL": "CaLaw.Rules.CcAppealsSupremeCourt.rule_CC_2_UNFIT_TO_STAND_TRIAL",
        "CC-2-MENTAL-DISORDER": "CaLaw.Rules.CcAppealsSupremeCourt.rule_CC_2_MENTAL_DISORDER",
    },
    "cc-foundations-general": {
        "CC-2-AG": "CaLaw.Rules.FoundationsGeneral.rule_CC_2_AG",
        "CC-2-PROP": "CaLaw.Rules.FoundationsGeneral.rule_CC_2_PROP",
    },
}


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
    {'id': 'CC-686-1-a-i',
     'provision': '686(1)(a)(i)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'On the hearing of an appeal against a conviction or against a verdict that the '
                  'appellant is unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may allow the appeal where it is of the '
                  'opinion that the verdict should be set aside on the ground that it is unreasonable '
                  'or cannot be supported by the evidence.',
     'conditions': ['the court of appeal is hearing an appeal against a conviction or against a '
                    'verdict that the appellant is unfit to stand trial or not criminally responsible '
                    'on account of mental disorder',
                    'the court of appeal is of the opinion that the verdict should be set aside on the '
                    'ground that it is unreasonable or cannot be supported by the evidence'],
     'overrides': [],
     'quote': 'On the hearing of an appeal against a conviction or against a verdict that the '
              'appellant is unfit to stand trial or not criminally responsible on account of mental '
              'disorder, the court of appeal (a) may allow the appeal where it is of the opinion that '
              '(i) the verdict should be set aside on the ground that it is unreasonable or cannot be '
              'supported by the evidence,',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-2-UNFIT-TO-STAND-TRIAL', 'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-1-a-ii',
     'provision': '686(1)(a)(ii)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'On the hearing of an appeal against a conviction or against a verdict that the '
                  'appellant is unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may allow the appeal where it is of the '
                  'opinion that the judgment of the trial court should be set aside on the ground of a '
                  'wrong decision on a question of law.',
     'conditions': ['the court of appeal is hearing an appeal against a conviction or against a '
                    'verdict that the appellant is unfit to stand trial or not criminally responsible '
                    'on account of mental disorder',
                    'the court of appeal is of the opinion that the judgment of the trial court should '
                    'be set aside on the ground of a wrong decision on a question of law'],
     'overrides': [],
     'quote': 'On the hearing of an appeal against a conviction or against a verdict that the '
              'appellant is unfit to stand trial or not criminally responsible on account of mental '
              'disorder, the court of appeal (a) may allow the appeal where it is of the opinion that '
              '(i) the verdict should be set aside on the ground that it is unreasonable or cannot be '
              'supported by the evidence, (ii) the judgment of the trial court should be set aside on '
              'the ground of a wrong decision on a question of law, or',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1E', 'CC-2-UNFIT-TO-STAND-TRIAL', 'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-1-a-iii',
     'provision': '686(1)(a)(iii)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'On the hearing of an appeal against a conviction or against a verdict that the '
                  'appellant is unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may allow the appeal where it is of the '
                  'opinion that on any ground there was a miscarriage of justice.',
     'conditions': ['the court of appeal is hearing an appeal against a conviction or against a '
                    'verdict that the appellant is unfit to stand trial or not criminally responsible '
                    'on account of mental disorder',
                    'the court of appeal is of the opinion that on any ground there was a miscarriage '
                    'of justice'],
     'overrides': [],
     'quote': 'On the hearing of an appeal against a conviction or against a verdict that the '
              'appellant is unfit to stand trial or not criminally responsible on account of mental '
              'disorder, the court of appeal (a) may allow the appeal where it is of the opinion that '
              '(i) the verdict should be set aside on the ground that it is unreasonable or cannot be '
              'supported by the evidence, (ii) the judgment of the trial court should be set aside on '
              'the ground of a wrong decision on a question of law, or (iii) on any ground there was a '
              'miscarriage of justice;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1E', 'CC-2-UNFIT-TO-STAND-TRIAL', 'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-1-b-i',
     'provision': '686(1)(b)(i)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'On the hearing of an appeal against a conviction or against a verdict that the '
                  'appellant is unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may dismiss the appeal where it is of the '
                  'opinion that the appellant, although not properly convicted on a count or part of '
                  'the indictment, was properly convicted on another count or part of the indictment.',
     'conditions': ['the court of appeal is hearing an appeal against a conviction or against a '
                    'verdict that the appellant is unfit to stand trial or not criminally responsible '
                    'on account of mental disorder',
                    'the court of appeal is of the opinion that the appellant, although not properly '
                    'convicted on a count or part of the indictment, was properly convicted on another '
                    'count or part of the indictment'],
     'overrides': [],
     'quote': 'On the hearing of an appeal against a conviction or against a verdict that the '
              'appellant is unfit to stand trial or not criminally responsible on account of mental '
              'disorder, the court of appeal (a) may allow the appeal where it is of the opinion that '
              '(i) the verdict should be set aside on the ground that it is unreasonable or cannot be '
              'supported by the evidence, (ii) the judgment of the trial court should be set aside on '
              'the ground of a wrong decision on a question of law, or (iii) on any ground there was a '
              'miscarriage of justice; (b) may dismiss the appeal where (i) the court is of the '
              'opinion that the appellant, although he was not properly convicted on a count or part '
              'of the indictment, was properly convicted on another count or part of the indictment,',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A',
                  'CC-673-1B',
                  'CC-673-1E',
                  'CC-2-UNFIT-TO-STAND-TRIAL',
                  'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-1-b-ii',
     'provision': '686(1)(b)(ii)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'On the hearing of an appeal against a conviction or against a verdict that the '
                  'appellant is unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may dismiss the appeal where the appeal is not '
                  'decided in favour of the appellant on any ground mentioned in s. 686(1)(a).',
     'conditions': ['the court of appeal is hearing an appeal against a conviction or against a '
                    'verdict that the appellant is unfit to stand trial or not criminally responsible '
                    'on account of mental disorder',
                    'the appeal is not decided in favour of the appellant on any ground mentioned in '
                    's. 686(1)(a)'],
     'overrides': [],
     'quote': 'On the hearing of an appeal against a conviction or against a verdict that the '
              'appellant is unfit to stand trial or not criminally responsible on account of mental '
              'disorder, the court of appeal (a) may allow the appeal where it is of the opinion that '
              '(i) the verdict should be set aside on the ground that it is unreasonable or cannot be '
              'supported by the evidence, (ii) the judgment of the trial court should be set aside on '
              'the ground of a wrong decision on a question of law, or (iii) on any ground there was a '
              'miscarriage of justice; (b) may dismiss the appeal where (i) the court is of the '
              'opinion that the appellant, although he was not properly convicted on a count or part '
              'of the indictment, was properly convicted on another count or part of the indictment, '
              '(ii) the appeal is not decided in favour of the appellant on any ground mentioned in '
              'paragraph (a),',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A',
                  'CC-673-1B',
                  'CC-673-1E',
                  'CC-2-UNFIT-TO-STAND-TRIAL',
                  'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-1-b-iii',
     'provision': '686(1)(b)(iii)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'On the hearing of an appeal against a conviction or against a verdict that the '
                  'appellant is unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may dismiss the appeal where, notwithstanding '
                  'that it is of the opinion that on a ground mentioned in s. 686(1)(a)(ii) the appeal '
                  'might be decided in favour of the appellant, it is of the opinion that no '
                  'substantial wrong or miscarriage of justice has occurred.',
     'conditions': ['the court of appeal is hearing an appeal against a conviction or against a '
                    'verdict that the appellant is unfit to stand trial or not criminally responsible '
                    'on account of mental disorder',
                    'the court of appeal is of the opinion that no substantial wrong or miscarriage of '
                    'justice has occurred'],
     'overrides': [{'kind': 'notwithstanding',
                    'target': '686(1)(a)(ii)',
                    'targetEncoded': False,
                    'words': 'notwithstanding that the court is of the opinion that on any ground '
                             'mentioned in subparagraph (a)(ii) the appeal might be decided in favour '
                             'of the appellant',
                    'note': 'The curative proviso: a question-of-law error does not require the appeal '
                            'to be allowed.'}],
     'quote': 'On the hearing of an appeal against a conviction or against a verdict that the '
              'appellant is unfit to stand trial or not criminally responsible on account of mental '
              'disorder, the court of appeal (a) may allow the appeal where it is of the opinion that '
              '(i) the verdict should be set aside on the ground that it is unreasonable or cannot be '
              'supported by the evidence, (ii) the judgment of the trial court should be set aside on '
              'the ground of a wrong decision on a question of law, or (iii) on any ground there was a '
              'miscarriage of justice; (b) may dismiss the appeal where (i) the court is of the '
              'opinion that the appellant, although he was not properly convicted on a count or part '
              'of the indictment, was properly convicted on another count or part of the indictment, '
              '(ii) the appeal is not decided in favour of the appellant on any ground mentioned in '
              'paragraph (a), (iii) notwithstanding that the court is of the opinion that on any '
              'ground mentioned in subparagraph (a)(ii) the appeal might be decided in favour of the '
              'appellant, it is of the opinion that no substantial wrong or miscarriage of justice has '
              'occurred, or',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A',
                  'CC-673-1B',
                  'CC-673-1E',
                  'CC-2-UNFIT-TO-STAND-TRIAL',
                  'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-1-b-iv',
     'provision': '686(1)(b)(iv)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'On the hearing of an appeal against a conviction or against a verdict that the '
                  'appellant is unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may dismiss the appeal where, notwithstanding '
                  'any procedural irregularity at trial, the trial court had jurisdiction over the '
                  'class of offence of which the appellant was convicted and the court of appeal is of '
                  'the opinion that the appellant suffered no prejudice thereby.',
     'conditions': ['the court of appeal is hearing an appeal against a conviction or against a '
                    'verdict that the appellant is unfit to stand trial or not criminally responsible '
                    'on account of mental disorder',
                    'the trial court had jurisdiction over the class of offence of which the appellant '
                    'was convicted',
                    'the court of appeal is of the opinion that the appellant suffered no prejudice '
                    'from the procedural irregularity'],
     'overrides': [{'kind': 'notwithstanding',
                    'target': 'procedural irregularity at trial',
                    'targetEncoded': False,
                    'words': 'notwithstanding any procedural irregularity at trial',
                    'note': 'A procedural irregularity does not require the appeal to be allowed if '
                            'the conditions are met.'}],
     'quote': 'On the hearing of an appeal against a conviction or against a verdict that the '
              'appellant is unfit to stand trial or not criminally responsible on account of mental '
              'disorder, the court of appeal (a) may allow the appeal where it is of the opinion that '
              '(i) the verdict should be set aside on the ground that it is unreasonable or cannot be '
              'supported by the evidence, (ii) the judgment of the trial court should be set aside on '
              'the ground of a wrong decision on a question of law, or (iii) on any ground there was a '
              'miscarriage of justice; (b) may dismiss the appeal where (i) the court is of the '
              'opinion that the appellant, although he was not properly convicted on a count or part '
              'of the indictment, was properly convicted on another count or part of the indictment, '
              '(ii) the appeal is not decided in favour of the appellant on any ground mentioned in '
              'paragraph (a), (iii) notwithstanding that the court is of the opinion that on any '
              'ground mentioned in subparagraph (a)(ii) the appeal might be decided in favour of the '
              'appellant, it is of the opinion that no substantial wrong or miscarriage of justice has '
              'occurred, or (iv) notwithstanding any procedural irregularity at trial, the trial court '
              'had jurisdiction over the class of offence of which the appellant was convicted and the '
              'court of appeal is of the opinion that the appellant suffered no prejudice thereby;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A',
                  'CC-673-1B',
                  'CC-673-1E',
                  'CC-2-UNFIT-TO-STAND-TRIAL',
                  'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-1-c',
     'provision': '686(1)(c)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'On the hearing of an appeal against a conviction or against a verdict that the '
                  'appellant is unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, where the court of appeal is of the opinion that the trial court '
                  'arrived at a wrong conclusion respecting the effect of a special verdict, it may '
                  'refuse to allow the appeal, may order the conclusion to be recorded that appears to '
                  'it to be required by the verdict, and may pass a sentence that is warranted in law '
                  'in substitution for the sentence passed by the trial court.',
     'conditions': ['the court of appeal is hearing an appeal against a conviction or against a '
                    'verdict that the appellant is unfit to stand trial or not criminally responsible '
                    'on account of mental disorder',
                    'the court of appeal is of the opinion that the trial court arrived at a wrong '
                    'conclusion respecting the effect of a special verdict'],
     'overrides': [],
     'quote': 'On the hearing of an appeal against a conviction or against a verdict that the '
              'appellant is unfit to stand trial or not criminally responsible on account of mental '
              'disorder, the court of appeal (a) may allow the appeal where it is of the opinion that '
              '(i) the verdict should be set aside on the ground that it is unreasonable or cannot be '
              'supported by the evidence, (ii) the judgment of the trial court should be set aside on '
              'the ground of a wrong decision on a question of law, or (iii) on any ground there was a '
              'miscarriage of justice; (b) may dismiss the appeal where (i) the court is of the '
              'opinion that the appellant, although he was not properly convicted on a count or part '
              'of the indictment, was properly convicted on another count or part of the indictment, '
              '(ii) the appeal is not decided in favour of the appellant on any ground mentioned in '
              'paragraph (a), (iii) notwithstanding that the court is of the opinion that on any '
              'ground mentioned in subparagraph (a)(ii) the appeal might be decided in favour of the '
              'appellant, it is of the opinion that no substantial wrong or miscarriage of justice has '
              'occurred, or (iv) notwithstanding any procedural irregularity at trial, the trial court '
              'had jurisdiction over the class of offence of which the appellant was convicted and the '
              'court of appeal is of the opinion that the appellant suffered no prejudice thereby; (c) '
              'may refuse to allow the appeal where it is of the opinion that the trial court arrived '
              'at a wrong conclusion respecting the effect of a special verdict, may order the '
              'conclusion to be recorded that appears to the court to be required by the verdict and '
              'may pass a sentence that is warranted in law in substitution for the sentence passed by '
              'the trial court; or',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A',
                  'CC-673-1B',
                  'CC-673-1D',
                  'CC-673-1E',
                  'CC-2-UNFIT-TO-STAND-TRIAL',
                  'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-1-d',
     'provision': '686(1)(d)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'On the hearing of an appeal against a conviction or against a verdict that the '
                  'appellant is unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may set aside a conviction and find the '
                  'appellant unfit to stand trial or not criminally responsible on account of mental '
                  'disorder, and may exercise any of the powers of the trial court conferred by or '
                  'referred to in s. 672.45 in any manner deemed appropriate to the court of appeal in '
                  'the circumstances.',
     'conditions': ['the court of appeal is hearing an appeal against a conviction or against a '
                    'verdict that the appellant is unfit to stand trial or not criminally responsible '
                    'on account of mental disorder'],
     'overrides': [],
     'quote': 'On the hearing of an appeal against a conviction or against a verdict that the '
              'appellant is unfit to stand trial or not criminally responsible on account of mental '
              'disorder, the court of appeal (a) may allow the appeal where it is of the opinion that '
              '(i) the verdict should be set aside on the ground that it is unreasonable or cannot be '
              'supported by the evidence, (ii) the judgment of the trial court should be set aside on '
              'the ground of a wrong decision on a question of law, or (iii) on any ground there was a '
              'miscarriage of justice; (b) may dismiss the appeal where (i) the court is of the '
              'opinion that the appellant, although he was not properly convicted on a count or part '
              'of the indictment, was properly convicted on another count or part of the indictment, '
              '(ii) the appeal is not decided in favour of the appellant on any ground mentioned in '
              'paragraph (a), (iii) notwithstanding that the court is of the opinion that on any '
              'ground mentioned in subparagraph (a)(ii) the appeal might be decided in favour of the '
              'appellant, it is of the opinion that no substantial wrong or miscarriage of justice has '
              'occurred, or (iv) notwithstanding any procedural irregularity at trial, the trial court '
              'had jurisdiction over the class of offence of which the appellant was convicted and the '
              'court of appeal is of the opinion that the appellant suffered no prejudice thereby; (c) '
              'may refuse to allow the appeal where it is of the opinion that the trial court arrived '
              'at a wrong conclusion respecting the effect of a special verdict, may order the '
              'conclusion to be recorded that appears to the court to be required by the verdict and '
              'may pass a sentence that is warranted in law in substitution for the sentence passed by '
              'the trial court; or (d) may set aside a conviction and find the appellant unfit to '
              'stand trial or not criminally responsible on account of mental disorder and may '
              'exercise any of the powers of the trial court conferred by or referred to in section '
              '672.45 in any manner deemed appropriate to the court of appeal in the circumstances.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A',
                  'CC-673-1B',
                  'CC-673-1D',
                  'CC-673-1E',
                  'CC-2-UNFIT-TO-STAND-TRIAL',
                  'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-2',
     'provision': '686(2)',
     'section': '686',
     'kind': 'duty',
     'actor': 'the court of appeal',
     'statement': 'Where a court of appeal allows an appeal under s. 686(1)(a), it must quash the '
                  'conviction and either direct a judgment or verdict of acquittal to be entered or '
                  'order a new trial.',
     'conditions': ['the court of appeal allows an appeal under s. 686(1)(a)'],
     'overrides': [],
     'quote': 'Where a court of appeal allows an appeal under paragraph (1)(a), it shall quash the '
              'conviction and (a) direct a judgment or verdict of acquittal to be entered; or (b) '
              'order a new trial.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A']},
    {'id': 'CC-686-3',
     'provision': '686(3)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'Where a court of appeal dismisses an appeal under s. 686(1)(b)(i), it may '
                  'substitute the verdict that in its opinion should have been found and either affirm '
                  'the sentence passed by the trial court or impose a sentence that is warranted in '
                  'law or remit the matter to the trial court and direct the trial court to impose a '
                  'sentence that is warranted in law.',
     'conditions': ['the court of appeal dismisses an appeal under s. 686(1)(b)(i)'],
     'overrides': [],
     'quote': 'Where a court of appeal dismisses an appeal under subparagraph (1)(b)(i), it may '
              'substitute the verdict that in its opinion should have been found and (a) affirm the '
              'sentence passed by the trial court; or (b) impose a sentence that is warranted in law '
              'or remit the matter to the trial court and direct the trial court to impose a sentence '
              'that is warranted in law.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1D', 'CC-673-1E']},
    {'id': 'CC-686-4-a',
     'provision': '686(4)(a)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'If an appeal is from an acquittal or from a verdict that the appellant or '
                  'respondent was unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may dismiss the appeal.',
     'conditions': ['the appeal is from an acquittal or from a verdict that the appellant or '
                    'respondent was unfit to stand trial or not criminally responsible on account of '
                    'mental disorder'],
     'overrides': [],
     'quote': 'If an appeal is from an acquittal or verdict that the appellant or respondent was unfit '
              'to stand trial or not criminally responsible on account of mental disorder, the court '
              'of appeal may (a) dismiss the appeal;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-2-UNFIT-TO-STAND-TRIAL', 'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-4-b-i',
     'provision': '686(4)(b)(i)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'If an appeal is from an acquittal or from a verdict that the appellant or '
                  'respondent was unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, the court of appeal may allow the appeal, set aside the verdict '
                  'and order a new trial.',
     'conditions': ['the appeal is from an acquittal or from a verdict that the appellant or '
                    'respondent was unfit to stand trial or not criminally responsible on account of '
                    'mental disorder'],
     'overrides': [],
     'quote': 'If an appeal is from an acquittal or verdict that the appellant or respondent was unfit '
              'to stand trial or not criminally responsible on account of mental disorder, the court '
              'of appeal may (a) dismiss the appeal; or (b) allow the appeal, set aside the verdict '
              'and (i) order a new trial, or',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-2-UNFIT-TO-STAND-TRIAL', 'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-4-b-ii',
     'provision': '686(4)(b)(ii)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'If an appeal is from an acquittal or from a verdict that the appellant or '
                  'respondent was unfit to stand trial or not criminally responsible on account of '
                  'mental disorder, and the verdict is not that of a court composed of a judge and '
                  'jury, the court of appeal may allow the appeal, set aside the verdict, enter a '
                  'verdict of guilty with respect to the offence of which, in its opinion, the accused '
                  'should have been found guilty but for the error in law, and either pass a sentence '
                  'that is warranted in law or remit the matter to the trial court and direct it to '
                  'impose a sentence that is warranted in law. The French text has no equivalent of '
                  '"but for the error in law" (it says only the offence of which, in the court\'s '
                  'opinion, the accused should have been found guilty); the rule keeps the English '
                  'limit as the narrower meaning both texts share.',
     'conditions': ['the appeal is from an acquittal or from a verdict that the appellant or '
                    'respondent was unfit to stand trial or not criminally responsible on account of '
                    'mental disorder',
                    'the verdict is not that of a court composed of a judge and jury',
                    'in the opinion of the court of appeal the accused should have been found guilty '
                    'of the offence but for the error in law (the English; the French has no "but for '
                    'the error in law")'],
     'overrides': [{'kind': 'exception',
                    'target': 'verdict of a court composed of a judge and jury',
                    'targetEncoded': False,
                    'words': 'except where the verdict is that of a court composed of a judge and jury',
                    'note': 'A jury verdict cannot be replaced by a verdict of guilty on appeal.'}],
     'quote': 'If an appeal is from an acquittal or verdict that the appellant or respondent was unfit '
              'to stand trial or not criminally responsible on account of mental disorder, the court '
              'of appeal may (a) dismiss the appeal; or (b) allow the appeal, set aside the verdict '
              'and (i) order a new trial, or (ii) except where the verdict is that of a court composed '
              'of a judge and jury, enter a verdict of guilty with respect to the offence of which, in '
              'its opinion, the accused should have been found guilty but for the error in law, and '
              'pass a sentence that is warranted in law, or remit the matter to the trial court and '
              'direct the trial court to impose a sentence that is warranted in law.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A',
                  'CC-673-1D',
                  'CC-673-1E',
                  'CC-2-UNFIT-TO-STAND-TRIAL',
                  'CC-2-MENTAL-DISORDER']},
    {'id': 'CC-686-5-a',
     'provision': '686(5)(a)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If an appeal is taken in respect of proceedings under Part XIX and the court of '
                  'appeal orders a new trial under Part XXI, and the accused in the notice of appeal '
                  'or notice of application for leave to appeal requested that the new trial, if '
                  'ordered, be held before a court composed of a judge and jury, the new trial is held '
                  'accordingly.',
     'conditions': ['an appeal is taken in respect of proceedings under Part XIX',
                    'the court of appeal orders a new trial under Part XXI',
                    'the accused, in the notice of appeal or notice of application for leave to '
                    'appeal, requested that the new trial, if ordered, be held before a court composed '
                    'of a judge and jury'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '686(5.01)(a)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': 'The Nunavut rules govern when the Court of Appeal of Nunavut orders the '
                            'new trial (error patterns 48 and 52: the chapeau reaches every paragraph; '
                            'one edge per encoded (5.01) paragraph).'},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(b)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(c)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(d)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''}],
     'quote': 'Subject to subsection (5.01), if an appeal is taken in respect of proceedings under '
              'Part XIX and the court of appeal orders a new trial under this Part, the following '
              'provisions apply: (a) if the accused, in his notice of appeal or notice of application '
              'for leave to appeal, requested that the new trial, if ordered, should be held before a '
              'court composed of a judge and jury, the new trial shall be held accordingly;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A']},
    {'id': 'CC-686-5-b',
     'provision': '686(5)(b)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If an appeal is taken in respect of proceedings under Part XIX and the court of '
                  'appeal orders a new trial under Part XXI, and the accused did not request in the '
                  'notice of appeal or notice of application for leave to appeal that the new trial be '
                  'held before a court composed of a judge and jury, the new trial is, without further '
                  'election by the accused, held before a judge or provincial court judge, as the case '
                  'may be, acting under Part XIX, other than the one who tried the accused in the '
                  'first instance, unless the court of appeal directs that it be held before the judge '
                  'or provincial court judge who tried the accused in the first instance.',
     'conditions': ['an appeal is taken in respect of proceedings under Part XIX',
                    'the court of appeal orders a new trial under Part XXI',
                    'the accused, in the notice of appeal or notice of application for leave to '
                    'appeal, did not request that the new trial, if ordered, be held before a court '
                    'composed of a judge and jury',
                    'the court of appeal has not directed that the new trial be held before the judge '
                    'or provincial court judge who tried the accused in the first instance'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '686(5.01)(a)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': 'The Nunavut rules govern when the Court of Appeal of Nunavut orders the '
                            'new trial (error patterns 48 and 52: the chapeau reaches every paragraph; '
                            'one edge per encoded (5.01) paragraph).'},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(b)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(c)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(d)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''}],
     'quote': 'Subject to subsection (5.01), if an appeal is taken in respect of proceedings under '
              'Part XIX and the court of appeal orders a new trial under this Part, the following '
              'provisions apply: (a) if the accused, in his notice of appeal or notice of application '
              'for leave to appeal, requested that the new trial, if ordered, should be held before a '
              'court composed of a judge and jury, the new trial shall be held accordingly; (b) if the '
              'accused, in his notice of appeal or notice of application for leave to appeal, did not '
              'request that the new trial, if ordered, should be held before a court composed of a '
              'judge and jury, the new trial shall, without further election by the accused, be held '
              'before a judge or provincial court judge, as the case may be, acting under Part XIX, '
              'other than a judge or provincial court judge who tried the accused in the first '
              'instance, unless the court of appeal directs that the new trial be held before the '
              'judge or provincial court judge who tried the accused in the first instance;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-2-PROVINCIAL-COURT-JUDGE']},
    {'id': 'CC-686-5-c',
     'provision': '686(5)(c)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If an appeal is taken in respect of proceedings under Part XIX and the court of '
                  'appeal orders that the new trial be held before a court composed of a judge and '
                  'jury, the new trial is commenced by an indictment in writing setting forth the '
                  'offence in respect of which the new trial was ordered.',
     'conditions': ['an appeal is taken in respect of proceedings under Part XIX',
                    'the court of appeal orders a new trial under Part XXI',
                    'the court of appeal orders that the new trial be held before a court composed of '
                    'a judge and jury'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '686(5.01)(a)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': 'The Nunavut rules govern when the Court of Appeal of Nunavut orders the '
                            'new trial (error patterns 48 and 52: the chapeau reaches every paragraph; '
                            'one edge per encoded (5.01) paragraph).'},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(b)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(c)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(d)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''}],
     'quote': 'Subject to subsection (5.01), if an appeal is taken in respect of proceedings under '
              'Part XIX and the court of appeal orders a new trial under this Part, the following '
              'provisions apply: (a) if the accused, in his notice of appeal or notice of application '
              'for leave to appeal, requested that the new trial, if ordered, should be held before a '
              'court composed of a judge and jury, the new trial shall be held accordingly; (b) if the '
              'accused, in his notice of appeal or notice of application for leave to appeal, did not '
              'request that the new trial, if ordered, should be held before a court composed of a '
              'judge and jury, the new trial shall, without further election by the accused, be held '
              'before a judge or provincial court judge, as the case may be, acting under Part XIX, '
              'other than a judge or provincial court judge who tried the accused in the first '
              'instance, unless the court of appeal directs that the new trial be held before the '
              'judge or provincial court judge who tried the accused in the first instance; (c) if the '
              'court of appeal orders that the new trial shall be held before a court composed of a '
              'judge and jury, the new trial shall be commenced by an indictment in writing setting '
              'forth the offence in respect of which the new trial was ordered; and',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1B', 'CC-2-PROVINCIAL-COURT-JUDGE']},
    {'id': 'CC-686-5-d',
     'provision': '686(5)(d)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If an appeal is taken in respect of proceedings under Part XIX and the court of '
                  'appeal orders a new trial under Part XXI, and the conviction appealed against was '
                  'for an offence mentioned in s. 553 and was made by a provincial court judge, the '
                  'new trial is held, notwithstanding s. 686(5)(a), before a provincial court judge '
                  'acting under Part XIX other than the one who tried the accused in the first '
                  'instance, unless the court of appeal directs that it be held before the provincial '
                  'court judge who tried the accused in the first instance.',
     'conditions': ['an appeal is taken in respect of proceedings under Part XIX',
                    'the court of appeal orders a new trial under Part XXI',
                    'the conviction against which the accused appealed was for an offence mentioned in '
                    's. 553',
                    'the conviction was made by a provincial court judge',
                    'the court of appeal has not directed that the new trial be held before the '
                    'provincial court judge who tried the accused in the first instance'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '686(5.01)(a)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': 'The Nunavut rules govern when the Court of Appeal of Nunavut orders the '
                            'new trial (error patterns 48 and 52: the chapeau reaches every paragraph; '
                            'one edge per encoded (5.01) paragraph).'},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(b)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(c)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''},
                   {'kind': 'subjectTo',
                    'target': '686(5.01)(d)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.01)',
                    'note': ''},
                   {'kind': 'notwithstanding',
                    'target': '686(5)(a)',
                    'targetEncoded': False,
                    'words': 'notwithstanding paragraph (a)',
                    'note': 'A jury request does not change the mode for a s. 553 offence tried by a '
                            'provincial court judge.'}],
     'quote': 'Subject to subsection (5.01), if an appeal is taken in respect of proceedings under '
              'Part XIX and the court of appeal orders a new trial under this Part, the following '
              'provisions apply: (a) if the accused, in his notice of appeal or notice of application '
              'for leave to appeal, requested that the new trial, if ordered, should be held before a '
              'court composed of a judge and jury, the new trial shall be held accordingly; (b) if the '
              'accused, in his notice of appeal or notice of application for leave to appeal, did not '
              'request that the new trial, if ordered, should be held before a court composed of a '
              'judge and jury, the new trial shall, without further election by the accused, be held '
              'before a judge or provincial court judge, as the case may be, acting under Part XIX, '
              'other than a judge or provincial court judge who tried the accused in the first '
              'instance, unless the court of appeal directs that the new trial be held before the '
              'judge or provincial court judge who tried the accused in the first instance; (c) if the '
              'court of appeal orders that the new trial shall be held before a court composed of a '
              'judge and jury, the new trial shall be commenced by an indictment in writing setting '
              'forth the offence in respect of which the new trial was ordered; and (d) '
              'notwithstanding paragraph (a), if the conviction against which the accused appealed was '
              'for an offence mentioned in section 553 and was made by a provincial court judge, the '
              'new trial shall be held before a provincial court judge acting under Part XIX, other '
              'than the provincial court judge who tried the accused in the first instance, unless the '
              'court of appeal directs that the new trial be held before the provincial court judge '
              'who tried the accused in the first instance.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1B', 'CC-2-PROVINCIAL-COURT-JUDGE']},
    {'id': 'CC-686-5.01-a',
     'provision': '686(5.01)(a)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If an appeal is taken in respect of proceedings under Part XIX and the Court of '
                  'Appeal of Nunavut orders a new trial under Part XXI, and the accused in the notice '
                  'of appeal or notice of application for leave to appeal requested that the new '
                  'trial, if ordered, be held before a court composed of a judge and jury, the new '
                  'trial is held accordingly.',
     'conditions': ['an appeal is taken in respect of proceedings under Part XIX',
                    'the Court of Appeal of Nunavut orders a new trial under Part XXI',
                    'the accused, in the notice of appeal or notice of application for leave to '
                    'appeal, requested that the new trial, if ordered, be held before a court composed '
                    'of a judge and jury'],
     'overrides': [],
     'quote': 'If an appeal is taken in respect of proceedings under Part XIX and the Court of Appeal '
              'of Nunavut orders a new trial under Part XXI, the following provisions apply: (a) if '
              'the accused, in the notice of appeal or notice of application for leave to appeal, '
              'requested that the new trial, if ordered, should be held before a court composed of a '
              'judge and jury, the new trial shall be held accordingly;',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-686-5.01-b',
     'provision': '686(5.01)(b)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If an appeal is taken in respect of proceedings under Part XIX and the Court of '
                  'Appeal of Nunavut orders a new trial under Part XXI, and the accused did not '
                  'request in the notice of appeal or notice of application for leave to appeal that '
                  'the new trial be held before a court composed of a judge and jury, the new trial '
                  'is, without further election by the accused and without a preliminary inquiry, held '
                  'before a judge acting under Part XIX other than a judge who tried the accused in '
                  'the first instance, unless the Court of Appeal of Nunavut directs that it be held '
                  'before the judge who tried the accused in the first instance. The French text says '
                  'only "sauf ordonnance contraire de la cour d\'appel" (unless the court of appeal '
                  'orders otherwise); the rule keeps the English direction to the original judge as '
                  'the narrower meaning both texts share.',
     'conditions': ['an appeal is taken in respect of proceedings under Part XIX',
                    'the Court of Appeal of Nunavut orders a new trial under Part XXI',
                    'the accused, in the notice of appeal or notice of application for leave to '
                    'appeal, did not request that the new trial, if ordered, be held before a court '
                    'composed of a judge and jury',
                    'the Court of Appeal of Nunavut has not directed that the new trial be held before '
                    'the judge who tried the accused in the first instance (the English; the French '
                    'says only unless the court of appeal orders otherwise)'],
     'overrides': [],
     'quote': 'If an appeal is taken in respect of proceedings under Part XIX and the Court of Appeal '
              'of Nunavut orders a new trial under Part XXI, the following provisions apply: (a) if '
              'the accused, in the notice of appeal or notice of application for leave to appeal, '
              'requested that the new trial, if ordered, should be held before a court composed of a '
              'judge and jury, the new trial shall be held accordingly; (b) if the accused, in the '
              'notice of appeal or notice of application for leave to appeal, did not request that the '
              'new trial, if ordered, should be held before a court composed of a judge and jury, the '
              'new trial shall, without further election by the accused, and without a preliminary '
              'inquiry, be held before a judge, acting under Part XIX, other than a judge who tried '
              'the accused in the first instance, unless the Court of Appeal of Nunavut directs that '
              'the new trial be held before the judge who tried the accused in the first instance;',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-686-5.01-c',
     'provision': '686(5.01)(c)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If an appeal is taken in respect of proceedings under Part XIX and the Court of '
                  'Appeal of Nunavut orders that the new trial be held before a court composed of a '
                  'judge and jury, the new trial is commenced by an indictment in writing setting '
                  'forth the offence in respect of which the new trial was ordered.',
     'conditions': ['an appeal is taken in respect of proceedings under Part XIX',
                    'the Court of Appeal of Nunavut orders a new trial under Part XXI',
                    'the Court of Appeal of Nunavut orders that the new trial be held before a court '
                    'composed of a judge and jury'],
     'overrides': [],
     'quote': 'If an appeal is taken in respect of proceedings under Part XIX and the Court of Appeal '
              'of Nunavut orders a new trial under Part XXI, the following provisions apply: (a) if '
              'the accused, in the notice of appeal or notice of application for leave to appeal, '
              'requested that the new trial, if ordered, should be held before a court composed of a '
              'judge and jury, the new trial shall be held accordingly; (b) if the accused, in the '
              'notice of appeal or notice of application for leave to appeal, did not request that the '
              'new trial, if ordered, should be held before a court composed of a judge and jury, the '
              'new trial shall, without further election by the accused, and without a preliminary '
              'inquiry, be held before a judge, acting under Part XIX, other than a judge who tried '
              'the accused in the first instance, unless the Court of Appeal of Nunavut directs that '
              'the new trial be held before the judge who tried the accused in the first instance; (c) '
              'if the Court of Appeal of Nunavut orders that the new trial shall be held before a '
              'court composed of a judge and jury, the new trial shall be commenced by an indictment '
              'in writing setting forth the offence in respect of which the new trial was ordered; and',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1B']},
    {'id': 'CC-686-5.01-d',
     'provision': '686(5.01)(d)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If an appeal is taken in respect of proceedings under Part XIX and the Court of '
                  'Appeal of Nunavut orders a new trial under Part XXI, and the conviction appealed '
                  'against was for an indictable offence mentioned in s. 553, the new trial is held, '
                  'despite s. 686(5.01)(a), before a judge acting under Part XIX other than the judge '
                  'who tried the accused in the first instance, unless the Court of Appeal of Nunavut '
                  'directs that it be held before the judge who tried the accused in the first '
                  'instance. The French text says only "sauf ordonnance contraire de la Cour d\'appel" '
                  '(unless the Court of Appeal orders otherwise); the rule keeps the English direction '
                  'to the original judge as the narrower meaning both texts share.',
     'conditions': ['an appeal is taken in respect of proceedings under Part XIX',
                    'the Court of Appeal of Nunavut orders a new trial under Part XXI',
                    'the conviction against which the accused appealed was for an indictable offence '
                    'mentioned in s. 553',
                    'the Court of Appeal of Nunavut has not directed that the new trial be held before '
                    'the judge who tried the accused in the first instance (the English; the French '
                    'says only unless the court of appeal orders otherwise)'],
     'overrides': [{'kind': 'notwithstanding',
                    'target': '686(5.01)(a)',
                    'targetEncoded': False,
                    'words': 'despite paragraph (a)',
                    'note': 'A jury request does not change the mode for a s. 553 offence.'}],
     'quote': 'If an appeal is taken in respect of proceedings under Part XIX and the Court of Appeal '
              'of Nunavut orders a new trial under Part XXI, the following provisions apply: (a) if '
              'the accused, in the notice of appeal or notice of application for leave to appeal, '
              'requested that the new trial, if ordered, should be held before a court composed of a '
              'judge and jury, the new trial shall be held accordingly; (b) if the accused, in the '
              'notice of appeal or notice of application for leave to appeal, did not request that the '
              'new trial, if ordered, should be held before a court composed of a judge and jury, the '
              'new trial shall, without further election by the accused, and without a preliminary '
              'inquiry, be held before a judge, acting under Part XIX, other than a judge who tried '
              'the accused in the first instance, unless the Court of Appeal of Nunavut directs that '
              'the new trial be held before the judge who tried the accused in the first instance; (c) '
              'if the Court of Appeal of Nunavut orders that the new trial shall be held before a '
              'court composed of a judge and jury, the new trial shall be commenced by an indictment '
              'in writing setting forth the offence in respect of which the new trial was ordered; and '
              '(d) despite paragraph (a), if the conviction against which the accused appealed was for '
              'an indictable offence mentioned in section 553, the new trial shall be held before a '
              'judge acting under Part XIX, other than the judge who tried the accused in the first '
              'instance, unless the Court of Appeal of Nunavut directs that the new trial be held '
              'before the judge who tried the accused in the first instance.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1B']},
    {'id': 'CC-686-5.1-a',
     'provision': '686(5.1)(a)',
     'section': '686',
     'kind': 'permission',
     'actor': 'the accused',
     'statement': 'If a new trial ordered by the court of appeal is to be held before a court composed '
                  'of a judge and jury, the accused may, with the consent of the prosecutor, elect to '
                  'have the trial heard before a judge without a jury or a provincial court judge.',
     'conditions': ['a new trial ordered by the court of appeal is to be held before a court composed '
                    'of a judge and jury',
                    'the prosecutor consents'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '686(5.2)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.2)',
                    'note': 'The Nunavut re-election rule governs in Nunavut (error pattern 48).'}],
     'quote': 'Subject to subsection (5.2), if a new trial ordered by the court of appeal is to be '
              'held before a court composed of a judge and jury, (a) the accused may, with the consent '
              'of the prosecutor, elect to have the trial heard before a judge without a jury or a '
              'provincial court judge;',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-2-PROSECUTOR', 'CC-2-PROVINCIAL-COURT-JUDGE']},
    {'id': 'CC-686-5.1-b',
     'provision': '686(5.1)(b)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'An election under s. 686(5.1)(a) is deemed to be a re-election within the meaning '
                  'of s. 561(5).',
     'conditions': ['the accused elects under s. 686(5.1)(a)'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '686(5.2)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.2)',
                    'note': 'The Nunavut re-election rule governs in Nunavut (error pattern 48).'},
                   {'kind': 'deeming',
                    'target': 'an election under s. 686(5.1)(a), treated as a re-election within the '
                              'meaning of s. 561(5)',
                    'targetEncoded': False,
                    'words': 'the election shall be deemed to be a re-election',
                    'note': 'The election is treated as a re-election.'}],
     'quote': 'the election shall be deemed to be a re-election within the meaning of subsection '
              '561(5);',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-686-5.1-c',
     'provision': '686(5.1)(c)',
     'section': '686',
     'kind': 'applicationGate',
     'actor': 'the Act',
     'statement': 'Section 561(5) applies, with such modifications as the circumstances require, to an '
                  'election under s. 686(5.1)(a).',
     'conditions': ['the accused elects under s. 686(5.1)(a)'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '686(5.2)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (5.2)',
                    'note': 'The Nunavut re-election rule governs in Nunavut (error pattern 48).'},
                   {'kind': 'subjectTo',
                    'target': '561(5)',
                    'targetEncoded': False,
                    'words': 'subsection 561(5) applies',
                    'note': 'Borrowed re-election procedure (Part XIX), applied with modifications.'}],
     'quote': 'subsection 561(5) applies, with such modifications as the circumstances require, to the '
              'election.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-686-5.2-ELECT',
     'provision': '686(5.2)',
     'section': '686',
     'kind': 'permission',
     'actor': 'the accused',
     'statement': 'If a new trial ordered by the Court of Appeal of Nunavut is to be held before a '
                  'court composed of a judge and jury, the accused may, with the consent of the '
                  'prosecutor, elect to have the trial heard before a judge without a jury.',
     'conditions': ['a new trial ordered by the Court of Appeal of Nunavut is to be held before a '
                    'court composed of a judge and jury',
                    'the prosecutor consents'],
     'overrides': [],
     'quote': 'If a new trial ordered by the Court of Appeal of Nunavut is to be held before a court '
              'composed of a judge and jury, the accused may, with the consent of the prosecutor, '
              'elect to have the trial heard before a judge without a jury.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-2-PROSECUTOR']},
    {'id': 'CC-686-5.2-DEEM',
     'provision': '686(5.2)',
     'section': '686',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'An election under s. 686(5.2) is deemed to be a re-election within the meaning of '
                  's. 561.1(1).',
     'conditions': ['the accused elects under s. 686(5.2)'],
     'overrides': [{'kind': 'deeming',
                    'target': 'an election under s. 686(5.2), treated as a re-election within the '
                              'meaning of s. 561.1(1)',
                    'targetEncoded': False,
                    'words': 'The election shall be deemed to be a re-election',
                    'note': 'The election is treated as a re-election.'}],
     'quote': 'The election shall be deemed to be a re-election within the meaning of subsection '
              '561.1(1)',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-686-5.2-APPLY',
     'provision': '686(5.2)',
     'section': '686',
     'kind': 'applicationGate',
     'actor': 'the Act',
     'statement': 'Section 561.1(6) applies, with any modifications that the circumstances require, to '
                  'an election under s. 686(5.2).',
     'conditions': ['the accused elects under s. 686(5.2)'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '561.1(6)',
                    'targetEncoded': False,
                    'words': 'subsection 561.1(6) applies',
                    'note': 'Borrowed re-election procedure (Part XIX), applied with modifications.'}],
     'quote': 'subsection 561.1(6) applies, with any modifications that the circumstances require, to '
              'the election.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-686-6',
     'provision': '686(6)',
     'section': '686',
     'kind': 'duty',
     'actor': 'the court of appeal',
     'statement': 'Where a court of appeal allows an appeal against a verdict that the accused is '
                  'unfit to stand trial, it must, subject to s. 686(7), order a new trial.',
     'conditions': ['the court of appeal allows an appeal against a verdict that the accused is unfit '
                    'to stand trial'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '686(7)',
                    'targetEncoded': False,
                    'words': 'subject to subsection (7)',
                    'note': "Where the unfit verdict came after the close of the Crown's case, the "
                            'court may direct an acquittal instead.'}],
     'quote': 'Where a court of appeal allows an appeal against a verdict that the accused is unfit to '
              'stand trial, it shall, subject to subsection (7), order a new trial.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-2-UNFIT-TO-STAND-TRIAL']},
    {'id': 'CC-686-7',
     'provision': '686(7)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'Where the verdict that the accused is unfit to stand trial was returned after the '
                  'close of the case for the prosecution, the court of appeal may, notwithstanding '
                  'that the verdict is proper, if it is of the opinion that the accused should have '
                  'been acquitted at the close of the case for the prosecution, allow the appeal, set '
                  'aside the verdict and direct a judgment or verdict of acquittal to be entered.',
     'conditions': ['the verdict that the accused is unfit to stand trial was returned after the close '
                    'of the case for the prosecution',
                    'the court of appeal is of the opinion that the accused should have been acquitted '
                    'at the close of the case for the prosecution'],
     'overrides': [{'kind': 'notwithstanding',
                    'target': 'the propriety of the verdict that the accused is unfit to stand trial',
                    'targetEncoded': False,
                    'words': 'notwithstanding that the verdict is proper',
                    'note': 'A proper unfit verdict does not prevent an acquittal.'}],
     'quote': 'Where the verdict that the accused is unfit to stand trial was returned after the close '
              'of the case for the prosecution, the court of appeal may, notwithstanding that the '
              'verdict is proper, if it is of the opinion that the accused should have been acquitted '
              'at the close of the case for the prosecution, allow the appeal, set aside the verdict '
              'and direct a judgment or verdict of acquittal to be entered.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-2-UNFIT-TO-STAND-TRIAL']},
    {'id': 'CC-686-8',
     'provision': '686(8)',
     'section': '686',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'Where a court of appeal exercises any of the powers conferred by s. 686(2), (4), '
                  '(6) or (7), it may make any order, in addition, that justice requires.',
     'conditions': ['the court of appeal exercises a power conferred by s. 686(2), (4), (6) or (7)'],
     'overrides': [],
     'quote': 'Where a court of appeal exercises any of the powers conferred by subsection (2), (4), '
              '(6) or (7), it may make any order, in addition, that justice requires.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A']},
    {'id': 'CC-687-1',
     'provision': '687(1)',
     'section': '687',
     'kind': 'duty',
     'actor': 'the court of appeal',
     'statement': 'Where an appeal is taken against sentence, the court of appeal must, unless the '
                  'sentence is one fixed by law, consider the fitness of the sentence appealed '
                  'against.',
     'conditions': ['an appeal is taken against sentence', 'the sentence is not one fixed by law'],
     'overrides': [],
     'quote': 'Where an appeal is taken against sentence, the court of appeal shall, unless the '
              'sentence is one fixed by law, consider the fitness of the sentence appealed against',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1D']},
    {'id': 'CC-687-1-a',
     'provision': '687(1)(a)',
     'section': '687',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'Where an appeal is taken against sentence, the court of appeal may, on such '
                  'evidence, if any, as it thinks fit to require or to receive, vary the sentence '
                  'within the limits prescribed by law for the offence of which the accused was '
                  'convicted.',
     'conditions': ['an appeal is taken against sentence',
                    'the varied sentence is within the limits prescribed by law for the offence of '
                    'which the accused was convicted'],
     'overrides': [],
     'quote': 'Where an appeal is taken against sentence, the court of appeal shall, unless the '
              'sentence is one fixed by law, consider the fitness of the sentence appealed against, '
              'and may on such evidence, if any, as it thinks fit to require or to receive, (a) vary '
              'the sentence within the limits prescribed by law for the offence of which the accused '
              'was convicted; or',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1D']},
    {'id': 'CC-687-1-b',
     'provision': '687(1)(b)',
     'section': '687',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'Where an appeal is taken against sentence, the court of appeal may, on such '
                  'evidence, if any, as it thinks fit to require or to receive, dismiss the appeal.',
     'conditions': ['an appeal is taken against sentence'],
     'overrides': [],
     'quote': 'Where an appeal is taken against sentence, the court of appeal shall, unless the '
              'sentence is one fixed by law, consider the fitness of the sentence appealed against, '
              'and may on such evidence, if any, as it thinks fit to require or to receive, (a) vary '
              'the sentence within the limits prescribed by law for the offence of which the accused '
              'was convicted; or (b) dismiss the appeal.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1D']},
    {'id': 'CC-687-2',
     'provision': '687(2)',
     'section': '687',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'A judgment of a court of appeal that varies the sentence of an accused who was '
                  'convicted has the same force and effect as if it were a sentence passed by the '
                  'trial court.',
     'conditions': ['the judgment of the court of appeal varies the sentence of an accused who was '
                    'convicted'],
     'overrides': [{'kind': 'deeming',
                    'target': 'a sentence varied on appeal, treated as a sentence passed by the trial '
                              'court',
                    'targetEncoded': False,
                    'words': 'as if it were a sentence passed by the trial court',
                    'note': 'The varied sentence operates as a trial-court sentence.'}],
     'quote': 'A judgment of a court of appeal that varies the sentence of an accused who was '
              'convicted has the same force and effect as if it were a sentence passed by the trial '
              'court.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1D', 'CC-673-1E']},
    {'id': 'CC-688-1',
     'provision': '688(1)',
     'section': '688',
     'kind': 'permission',
     'actor': 'an appellant who is in custody',
     'statement': 'An appellant who is in custody is entitled, if the appellant wishes, to be present '
                  'at the hearing of the appeal. Under s. 688(2)(a), an appellant who is represented '
                  'by counsel is not so entitled where the appeal is on a ground involving a question '
                  'of law alone, unless rules of court provide that the appellant is entitled to be '
                  'present or the court of appeal or a judge of that court gives the appellant leave '
                  'to be present.',
     'conditions': ['the appellant is in custody',
                    'the appellant wishes to be present',
                    'the appellant is not represented by counsel, or the appeal is not on a ground '
                    'involving a question of law alone, or rules of court provide that the appellant '
                    'is entitled to be present, or the court of appeal or a judge of that court has '
                    'given the appellant leave to be present'],
     'overrides': [{'kind': 'subjectTo',
                    'target': '688(2)(a)',
                    'targetEncoded': False,
                    'words': 'Subject to subsection (2)',
                    'note': 'The text cites subsection (2) as a whole. Of its paragraphs, only (a) '
                            'limits the hearing of the appeal, the one proceeding s. 688(1) covers; '
                            '(b) and (c) concern other proceedings. The rules-of-court and leave '
                            "qualifications of s. 688(2) are in this rule's conditions."}],
     'quote': 'Subject to subsection (2), an appellant who is in custody is entitled, if he desires, '
              'to be present at the hearing of the appeal.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-688-2-a',
     'provision': '688(2)(a)',
     'section': '688',
     'kind': 'exemption',
     'actor': 'an appellant who is in custody and who is represented by counsel',
     'statement': 'An appellant who is in custody and is represented by counsel is not entitled to be '
                  'present at the hearing of the appeal where the appeal is on a ground involving a '
                  'question of law alone, unless rules of court provide that the appellant is entitled '
                  'to be present or the court of appeal or a judge of that court gives the appellant '
                  'leave to be present.',
     'conditions': ['the appellant is in custody and is represented by counsel',
                    'the proceeding is the hearing of the appeal',
                    'the appeal is on a ground involving a question of law alone',
                    'rules of court do not provide that the appellant is entitled to be present',
                    'the court of appeal or a judge of that court has not given the appellant leave to '
                    'be present'],
     'overrides': [{'kind': 'exception',
                    'target': '688(1)',
                    'targetEncoded': False,
                    'words': 'is not entitled to be present',
                    'note': 'Cuts back the s. 688(1) entitlement.'}],
     'quote': 'An appellant who is in custody and who is represented by counsel is not entitled to be '
              'present (a) at the hearing of the appeal, where the appeal is on a ground involving a '
              'question of law alone, (b) on an application for leave to appeal, or (c) on any '
              'proceedings that are preliminary or incidental to an appeal, unless rules of court '
              'provide that he is entitled to be present or the court of appeal or a judge thereof '
              'gives him leave to be present.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A']},
    {'id': 'CC-688-2-b',
     'provision': '688(2)(b)',
     'section': '688',
     'kind': 'exemption',
     'actor': 'an appellant who is in custody and who is represented by counsel',
     'statement': 'An appellant who is in custody and is represented by counsel is not entitled to be '
                  'present on an application for leave to appeal, unless rules of court provide that '
                  'the appellant is entitled to be present or the court of appeal or a judge of that '
                  'court gives the appellant leave to be present.',
     'conditions': ['the appellant is in custody and is represented by counsel',
                    'the proceeding is an application for leave to appeal',
                    'rules of court do not provide that the appellant is entitled to be present',
                    'the court of appeal or a judge of that court has not given the appellant leave to '
                    'be present'],
     'overrides': [],
     'quote': 'An appellant who is in custody and who is represented by counsel is not entitled to be '
              'present (a) at the hearing of the appeal, where the appeal is on a ground involving a '
              'question of law alone, (b) on an application for leave to appeal, or (c) on any '
              'proceedings that are preliminary or incidental to an appeal, unless rules of court '
              'provide that he is entitled to be present or the court of appeal or a judge thereof '
              'gives him leave to be present.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A']},
    {'id': 'CC-688-2-c',
     'provision': '688(2)(c)',
     'section': '688',
     'kind': 'exemption',
     'actor': 'an appellant who is in custody and who is represented by counsel',
     'statement': 'An appellant who is in custody and is represented by counsel is not entitled to be '
                  'present on any proceedings that are preliminary or incidental to an appeal, unless '
                  'rules of court provide that the appellant is entitled to be present or the court of '
                  'appeal or a judge of that court gives the appellant leave to be present.',
     'conditions': ['the appellant is in custody and is represented by counsel',
                    'the proceedings are preliminary or incidental to an appeal',
                    'rules of court do not provide that the appellant is entitled to be present',
                    'the court of appeal or a judge of that court has not given the appellant leave to '
                    'be present'],
     'overrides': [],
     'quote': 'An appellant who is in custody and who is represented by counsel is not entitled to be '
              'present (a) at the hearing of the appeal, where the appeal is on a ground involving a '
              'question of law alone, (b) on an application for leave to appeal, or (c) on any '
              'proceedings that are preliminary or incidental to an appeal, unless rules of court '
              'provide that he is entitled to be present or the court of appeal or a judge thereof '
              'gives him leave to be present.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A']},
    {'id': 'CC-688-2-LEAVE',
     'provision': '688(2)',
     'section': '688',
     'kind': 'power',
     'actor': 'the court of appeal or a judge of that court',
     'statement': 'The court of appeal or a judge of that court may give an appellant who is in '
                  'custody and is represented by counsel leave to be present at a proceeding listed in '
                  's. 688(2).',
     'conditions': ['the appellant is in custody and is represented by counsel',
                    'the proceeding is the hearing of an appeal on a ground involving a question of '
                    'law alone, an application for leave to appeal, or proceedings preliminary or '
                    'incidental to an appeal'],
     'overrides': [],
     'quote': 'An appellant who is in custody and who is represented by counsel is not entitled to be '
              'present (a) at the hearing of the appeal, where the appeal is on a ground involving a '
              'question of law alone, (b) on an application for leave to appeal, or (c) on any '
              'proceedings that are preliminary or incidental to an appeal, unless rules of court '
              'provide that he is entitled to be present or the court of appeal or a judge thereof '
              'gives him leave to be present.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A']},
    {'id': 'CC-688-2.1-a',
     'provision': '688(2.1)(a)',
     'section': '688',
     'kind': 'power',
     'actor': 'the court',
     'statement': 'In the case of an appellant who is in custody and is entitled to be present at any '
                  'proceedings on an appeal, the court may order that, instead of appearing in person '
                  'at an application for leave to appeal or at any proceedings preliminary or '
                  'incidental to an appeal, the appellant appear by audioconference or '
                  'videoconference, if the technological means is satisfactory to the court.',
     'conditions': ['the appellant is in custody and is entitled to be present at the proceedings on '
                    'the appeal',
                    'the proceeding is an application for leave to appeal or proceedings preliminary '
                    'or incidental to an appeal',
                    'the technological means is satisfactory to the court'],
     'overrides': [],
     'quote': 'In the case of an appellant who is in custody and who is entitled to be present at any '
              'proceedings on an appeal, the court may order that, instead of the appellant appearing '
              'in person, (a) at an application for leave to appeal or at any proceedings that are '
              'preliminary or incidental to an appeal, the appellant appear by audioconference or '
              'videoconference, if the technological means is satisfactory to the court; and',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-688-2.1-b',
     'provision': '688(2.1)(b)',
     'section': '688',
     'kind': 'power',
     'actor': 'the court',
     'statement': 'In the case of an appellant who is in custody and is entitled to be present at any '
                  'proceedings on an appeal, the court may order that, instead of appearing in person '
                  'at the hearing of the appeal, the appellant appear by closed-circuit television or '
                  'videoconference, if the appellant has access to legal advice.',
     'conditions': ['the appellant is in custody and is entitled to be present at the proceedings on '
                    'the appeal',
                    'the proceeding is the hearing of the appeal',
                    'the appellant has access to legal advice'],
     'overrides': [],
     'quote': 'In the case of an appellant who is in custody and who is entitled to be present at any '
              'proceedings on an appeal, the court may order that, instead of the appellant appearing '
              'in person, (a) at an application for leave to appeal or at any proceedings that are '
              'preliminary or incidental to an appeal, the appellant appear by audioconference or '
              'videoconference, if the technological means is satisfactory to the court; and (b) at '
              'the hearing of the appeal, if the appellant has access to legal advice, they appear by '
              'closed-circuit television or videoconference.',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-688-3-a',
     'provision': '688(3)',
     'section': '688',
     'kind': 'permission',
     'actor': 'an appellant',
     'statement': "An appellant may present the appellant's case on appeal and argument in writing "
                  'instead of orally.',
     'conditions': [],
     'overrides': [],
     'quote': 'An appellant may present his case on appeal and his argument in writing instead of '
              'orally',
     'formula': None,
     'amounts': [],
     'defLinks': []},
    {'id': 'CC-688-3-b',
     'provision': '688(3)',
     'section': '688',
     'kind': 'duty',
     'actor': 'the court of appeal',
     'statement': 'The court of appeal must consider any case or argument that an appellant presents '
                  'in writing under s. 688(3).',
     'conditions': ['the appellant presents the case on appeal or argument in writing instead of '
                    'orally'],
     'overrides': [],
     'quote': 'and the court of appeal shall consider any case of argument so presented.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A']},
    {'id': 'CC-688-4',
     'provision': '688(4)',
     'section': '688',
     'kind': 'saving',
     'actor': 'the Act',
     'statement': "Section 688(4) preserves a court of appeal's power to impose sentence, including "
                  'under ss. 686(1)(c), 686(3)(b), 686(4)(b)(ii) and 687(1)(a): the court may exercise '
                  'it even though the appellant is not present.',
     'conditions': ['the court of appeal is exercising its power to impose sentence',
                    'the appellant is not present'],
     'overrides': [{'kind': 'exception',
                    'target': '686(1)(c)',
                    'targetEncoded': False,
                    'words': 'may exercise its power to impose sentence notwithstanding that the '
                             'appellant is not present',
                    'note': 'Preserves this power to impose sentence: the court of appeal may exercise '
                            'it even though the appellant is not present. The same holds for each '
                            'sentencing power listed on the edges below.'},
                   {'kind': 'exception',
                    'target': '686(3)',
                    'targetEncoded': False,
                    'words': 'may exercise its power to impose sentence notwithstanding that the '
                             'appellant is not present',
                    'note': 's. 686(3)(b), on substituting a verdict.'},
                   {'kind': 'exception',
                    'target': '686(4)(b)(ii)',
                    'targetEncoded': False,
                    'words': 'may exercise its power to impose sentence notwithstanding that the '
                             'appellant is not present',
                    'note': 'On the literal text: s. 686(4) appeals are usually brought against the '
                            'accused as respondent, and s. 688(4) speaks of the appellant.'},
                   {'kind': 'exception',
                    'target': '687(1)(a)',
                    'targetEncoded': False,
                    'words': 'may exercise its power to impose sentence notwithstanding that the '
                             'appellant is not present',
                    'note': 'Varying a sentence on a sentence appeal.'}],
     'quote': 'A court of appeal may exercise its power to impose sentence notwithstanding that the '
              'appellant is not present.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1D']},
    {'id': 'CC-689-1-a',
     'provision': '689(1)(a)',
     'section': '689',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If the trial court makes an order for compensation or for the restitution of '
                  'property under s. 738 or 739 or an order of forfeiture of property under s. '
                  '164.2(1) or 462.37(1) or (2.01), the operation of the order is suspended until the '
                  'expiration of the period prescribed by rules of court for giving notice of appeal '
                  'or notice of application for leave to appeal, unless the accused waives an appeal.',
     'conditions': ['the trial court makes an order for compensation or for the restitution of '
                    'property under s. 738 or 739, or an order of forfeiture of property under s. '
                    '164.2(1) or 462.37(1) or (2.01)',
                    'the accused has not waived an appeal'],
     'overrides': [],
     'quote': 'If the trial court makes an order for compensation or for the restitution of property '
              'under section 738 or 739 or an order of forfeiture of property under subsection '
              '164.2(1) or 462.37(1) or (2.01), the operation of the order is suspended (a) until the '
              'expiration of the period prescribed by rules of court for the giving of notice of '
              'appeal or of notice of application for leave to appeal, unless the accused waives an '
              'appeal; and',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1E', 'CC-2-PROP']},
    {'id': 'CC-689-1-b',
     'provision': '689(1)(b)',
     'section': '689',
     'kind': 'definition',
     'actor': 'the Act',
     'statement': 'If the trial court makes an order for compensation or for the restitution of '
                  'property under s. 738 or 739 or an order of forfeiture of property under s. '
                  '164.2(1) or 462.37(1) or (2.01), and an appeal is taken or an application for leave '
                  'to appeal is made, the operation of the order is suspended until the appeal or '
                  'application has been determined.',
     'conditions': ['the trial court makes an order for compensation or for the restitution of '
                    'property under s. 738 or 739, or an order of forfeiture of property under s. '
                    '164.2(1) or 462.37(1) or (2.01)',
                    'an appeal is taken or an application for leave to appeal is made'],
     'overrides': [],
     'quote': 'If the trial court makes an order for compensation or for the restitution of property '
              'under section 738 or 739 or an order of forfeiture of property under subsection '
              '164.2(1) or 462.37(1) or (2.01), the operation of the order is suspended (a) until the '
              'expiration of the period prescribed by rules of court for the giving of notice of '
              'appeal or of notice of application for leave to appeal, unless the accused waives an '
              'appeal; and (b) until the appeal or application for leave to appeal has been '
              'determined, where an appeal is taken or application for leave to appeal is made.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1E', 'CC-2-PROP']},
    {'id': 'CC-689-2',
     'provision': '689(2)',
     'section': '689',
     'kind': 'power',
     'actor': 'the court of appeal',
     'statement': 'The court of appeal may by order annul or vary an order made by the trial court '
                  'with respect to compensation or the restitution of property, within the limits '
                  'prescribed by the provision under which the trial court made the order, whether or '
                  'not the conviction is quashed.',
     'conditions': ['the trial court made an order with respect to compensation or the restitution of '
                    'property'],
     'overrides': [],
     'quote': 'The court of appeal may by order annul or vary an order made by the trial court with '
              'respect to compensation or the restitution of property within the limits prescribed by '
              'the provision under which the order was made by the trial court, whether or not the '
              'conviction is quashed.',
     'formula': None,
     'amounts': [],
     'defLinks': ['CC-673-1A', 'CC-673-1E', 'CC-2-PROP']},
]


DATA = D1

# Edge-existence combination theorems (rule id, target, kind).
COMBOS = [
    ("CC-686-1-b-iii", "686(1)(a)(ii)", "notwithstanding"),
    ("CC-686-5-d", "686(5)(a)", "notwithstanding"),
    ("CC-686-5.01-d", "686(5.01)(a)", "notwithstanding"),
    ("CC-686-6", "686(7)", "subjectTo"),
    ("CC-688-2-a", "688(1)", "exception"),
    ("CC-688-1", "688(2)(a)", "subjectTo"),
    ("CC-688-4", "687(1)(a)", "exception"),
]

# No provision computes an amount: no value cases.
GOLDEN_VALUES = []

# Pre-drafting golden cases fixed from the provision text before the
# rule data was written (17 Dec 2026; see the block's golden.md and
# claim #1379).
GOLDEN = [
    # G1: three grounds to allow, each with the chapeau; quash and choose.
    ("golden_686_allow_and_quash",
     '([rule_CC_686_1_a_i, rule_CC_686_1_a_ii, rule_CC_686_1_a_iii].all (fun r => r.kind == .power && '
     'r.conditions.contains "the court of appeal is hearing an appeal against a conviction or against a verdict that the appellant is unfit to stand trial or not criminally responsible on account of mental disorder") && '
     'rule_CC_686_2.kind == .duty && rule_CC_686_2.conditions.contains "the court of appeal allows an appeal under s. 686(1)(a)") = true'),
    # G2: the curative provisos.
    ("golden_686_curative_provisos",
     '(edgeExists rules "CC-686-1-b-iii" "686(1)(a)(ii)" .notwithstanding && '
     'rule_CC_686_1_b_iv.overrides.any (·.kind == .notwithstanding) && '
     'rule_CC_686_1_b_iv.conditions.length == 3 && '
     '[rule_CC_686_1_b_i, rule_CC_686_1_b_ii, rule_CC_686_1_b_iii, rule_CC_686_1_b_iv].all (·.kind == .power)) = true'),
    # G3: Crown appeals; the jury exception on (4)(b)(ii) only.
    ("golden_686_4_crown_appeals",
     '([rule_CC_686_4_a, rule_CC_686_4_b_i, rule_CC_686_4_b_ii].all (·.kind == .power) && '
     'rule_CC_686_4_b_ii.overrides.any (·.kind == .exception) && '
     'rule_CC_686_4_b_ii.conditions.contains "the verdict is not that of a court composed of a judge and jury" && '
     'rule_CC_686_4_b_i.overrides.isEmpty && rule_CC_686_4_a.overrides.isEmpty) = true'),
    # G4: every s. 686(5) branch subject to (5.01); (d) branches override (a).
    ("golden_686_5_new_trial_mode",
     '(["CC-686-5-a", "CC-686-5-b", "CC-686-5-c", "CC-686-5-d"].all (fun i => '
     '["686(5.01)(a)", "686(5.01)(b)", "686(5.01)(c)", "686(5.01)(d)"].all (fun t => edgeExists rules i t .subjectTo)) && '
     'edgeExists rules "CC-686-5-d" "686(5)(a)" .notwithstanding && '
     'edgeExists rules "CC-686-5.01-d" "686(5.01)(a)" .notwithstanding && '
     '(rules.filter (fun r => r.provision.length > 9 && r.provision.take 9 == "686(5.01)")).length == 4) = true'),
    # G5: re-election: a permission, a deeming, a gate, for each regime.
    ("golden_686_reelection",
     '(rule_CC_686_5_1_a.kind == .permission && rule_CC_686_5_2_ELECT.kind == .permission && '
     'rule_CC_686_5_1_b.overrides.any (·.kind == .deeming) && rule_CC_686_5_2_DEEM.overrides.any (·.kind == .deeming) && '
     'rule_CC_686_5_1_c.kind == .applicationGate && rule_CC_686_5_2_APPLY.kind == .applicationGate && '
     'edgeExists rules "CC-686-5.1-c" "561(5)" .subjectTo && edgeExists rules "CC-686-5.2-APPLY" "561.1(6)" .subjectTo) = true'),
    # G6: unfit verdicts.
    ("golden_686_6_7_unfit",
     '(rule_CC_686_6.kind == .duty && edgeExists rules "CC-686-6" "686(7)" .subjectTo && '
     'rule_CC_686_7.kind == .power && rule_CC_686_7.overrides.any (·.kind == .notwithstanding) && '
     'rule_CC_686_8.kind == .power) = true'),
    # G7: sentence appeals.
    ("golden_687_sentence_appeals",
     '(rule_CC_687_1.kind == .duty && rule_CC_687_1.conditions.contains "the sentence is not one fixed by law" && '
     '[rule_CC_687_1_a, rule_CC_687_1_b].all (fun r => r.kind == .power && !(r.conditions.contains "the sentence is not one fixed by law")) && '
     'rule_CC_687_2.kind == .definition && rule_CC_687_2.overrides.any (·.kind == .deeming)) = true'),
    # G8: presence and argument.
    ("golden_688_presence",
     '(rule_CC_688_1.kind == .permission && edgeExists rules "CC-688-1" "688(2)(a)" .subjectTo && rule_CC_688_1.overrides.length == 1 && '
     'edgeExists rules "CC-688-2-a" "688(1)" .exception && '
     '[rule_CC_688_2_b, rule_CC_688_2_c].all (fun r => r.kind == .exemption && r.overrides.isEmpty && '
     'r.conditions.contains "the court of appeal or a judge of that court has not given the appellant leave to be present") && '
     'rule_CC_688_2_LEAVE.kind == .power && rule_CC_688_3_a.kind == .permission && rule_CC_688_3_b.kind == .duty && '
     'rule_CC_688_4.kind == .saving && (["686(1)(c)", "686(3)", "686(4)(b)(ii)", "687(1)(a)"].all (fun t => edgeExists rules "CC-688-4" t .exception))) = true'),
    # G9: restitution and forfeiture pending appeal.
    ("golden_689_suspension",
     '(rule_CC_689_1_a.kind == .definition && rule_CC_689_1_b.kind == .definition && '
     'rule_CC_689_1_a.conditions.contains "the accused has not waived an appeal" && rule_CC_689_2.kind == .power) = true'),
    # No amounts or formulas; repealed s. 690 has no rule.
    ("golden_no_amounts_no_formulas",
     '(rules.all (fun r => r.formula.isNone && r.amounts.isEmpty) && '
     '!(rules.any (fun r => r.sectionLabel == "690"))) = true'),
    # W1: error of law, no substantial wrong; or allow, quash, and add orders.
    ("fact_w1_curative_or_quash",
     '(edgeExists rules "CC-686-1-b-iii" "686(1)(a)(ii)" .notwithstanding && rule_CC_686_2.kind == .duty && '
     'rule_CC_686_8.conditions.contains "the court of appeal exercises a power conferred by s. 686(2), (4), (6) or (7)") = true'),
    # W2: s. 553 offence before a provincial court judge; restitution stays suspended.
    ("fact_w2_s553_new_trial_and_restitution",
     '(rule_CC_686_5_d.conditions.contains "the conviction was made by a provincial court judge" && '
     'edgeExists rules "CC-686-5-d" "686(5)(a)" .notwithstanding && '
     'rule_CC_689_1_b.conditions.contains "an appeal is taken or an application for leave to appeal is made") = true'),
]

EVALUATOR = """/-! ## Golden cases and worked fact patterns (kernel-checked by decide) -/
"""


# Numbers the statute spells out in words, for the amounts check.
NUMBER_WORDS = {1: "one", 2: "two", 5: "five", 8: "eight", 10: "ten", 14: "fourteen"}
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


def render(rules, labels, definition_ids, path, ext=None):
    ext = ext or {}
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-appeals-indictable-powers.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-appeals-indictable-powers "
        "(Part XXI, ss. 686 to 690)."
    )
    lines.append("import CaLaw.Rules")
    for mod in sorted({binding.rsplit(".", 1)[0] for bindings in ext.values() for binding in bindings.values()}):
        lines.append(f"import {mod}")
    lines.append("")
    lines.append("set_option maxRecDepth 16384")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.CcAppealsIndictablePowers")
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
        f"[{', '.join([binding + '.id' for bindings in ext.values() for binding in bindings.values()] + [lean_str(x) for x in definition_ids])}]"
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
    lines.append("end CaLaw.Rules.CcAppealsIndictablePowers")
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
    ext = globals().get("EXTERNAL_DEFINITIONS", {})
    for block, bindings in ext.items():
        # Each borrowed definition must be a landed definition rule of the
        # named block; the slice imports that block's module and lists the
        # binding's id, so the kernel checks the link too.
        with open(os.path.join(ROOT, "results", f"{block}-rules.json"), encoding="utf-8") as fh:
            landed = json.load(fh)
        present = {x["id"] for x in landed if x["kind"] == "definition"}
        missing = sorted(set(bindings) - present)
        if missing:
            failures.append(f"{block}: missing definitions {missing}")
    link_ids = definition_ids + [i for bindings in ext.values() for i in bindings]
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
            if link not in link_ids:
                failures.append(
                    f"{r['id']}: defLink {link} is not an encoded "
                    f"definition rule (in-block or listed in EXTERNAL_DEFINITIONS)"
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
            elif unit in ("times", "years", "preceding years", "number", "months", "week", "hours", "year"):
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
    render(rules, labels, definition_ids, SLICE, ext)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
    total_edges = sum(len(r["overrides"]) for r in rules)
    encoded_edges = sum(
        1 for r in rules for o in r["overrides"] if o["targetEncoded"]
    )
    unencoded_edges = total_edges - encoded_edges
    print(
        f"{CHAPTER} cc-appeals-indictable-powers: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"{sum(1 for r in rules if r['formula'] is not None)} typed formulas, "
        f"rendered CcAppealsIndictablePowers.lean"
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
