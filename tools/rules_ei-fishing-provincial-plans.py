#!/usr/bin/env python3
"""Rules layer: Employment Insurance Act (E-5.6), block
ei-fishing-provincial-plans: Part VIII (s. 153, self-employed
persons engaged in fishing) and Part VIII.2 (s. 153.2,
provincial plans).

Block id: ei-fishing-provincial-plans. Claim issue #1081.
Statement hash: stmt-34f24673.

This block depends on ei-self-employed-benefits (landed as
PR #1064): the s. 152.01(1) definition of "self-employed
person" (rule EIA-152.01-SEP in that block) and the Part VII.1
benefit machinery are used here and are not written again.
Sections 153.1 and 153.3 sit between the two Parts in the Act
and are outside this block's scope.

Source: E-5.6.xml (EN and FR), lims:pit-date 2026-06-18,
laws-lois-xml commit 855cdfc.

Golden expectations, fixed from the statute before the draft:
1. s. 153(3): the Minister tables the fishing regulations
   within three sitting days after they are made (amount 3,
   kind duty, actor the Minister, linked to the s. 153(9)
   definition of sitting day).
2. s. 153(4): the regulations come into force on the 10th
   sitting day after tabling, and a repeal motion needs not
   fewer than 30 members' signatures (amounts 10 and 30, in
   that order).
3. s. 153(5): a filed motion is considered within five
   sitting days (amount 5). s. 153(6): debate is not more
   than four hours (amount 4).
4. s. 153(9) is the block's one local definition rule, and
   the sitting-day rules link to it.
5. Both regulation powers (ss. 153(1) and 153.2(1)) carry a
   notwithstanding edge, and no override edge in the block is
   marked encoded (both targets are the Act at large).
6. s. 153.2(1) and (2) are powers of the Commission; the
   original drafting run expected 11 rules.

Design Plan v2: neither Part states an arithmetic formula
the Expr type can carry: the numbers in ss. 153 and 153.2
are sitting-day deadlines, a signature count and a debate
length, carried in amounts. Lift #1197 types the four
rule-level gates in FISHING_CONDS. Substantive limits and
parliamentary procedure remain in the existing prose and are
accounted for by rule in the lift's second-reading report.
The regulations the two powers
authorize are a named gap, as are s. 69(2) (Part III) and
the provincial laws and agreements s. 153.2 works from.

Run: python3 tools/rules_ei-fishing-provincial-plans.py
Then: lake build CaLaw (the slice is imported by CaLaw.lean)

Drafter: Anthropic Claude, Muse Spark.
Reader: Anthropic Claude, Muse Spark (separate
second-reading pass, same family, filed openly as a second
reading).
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "E-5.6"
BLOCK = "ei-fishing-provincial-plans"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EiFishingProvincialPlans.lean")
NAMESPACE = "CaLaw.Rules.EiFishingProvincialPlans"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = set()

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def edge(kind, target, words, note=""):
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


def rule(rid, provision, section, kind, actor, statement, quote, *,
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
        "quote": quote,
        "formula": formula,
        "amounts": [list(a) for a in amounts],
        "defLinks": list(def_links),
    }


COMM = "the Commission"
ACT = "the Act"
DEBT = " (prose conditions marked debt)"

DATA = [
    # =====================================================================
    # SECTION 153: SELF-EMPLOYED PERSONS ENGAGED IN FISHING (PART VIII)
    # =====================================================================
    rule(
        "EIA-153-1", "153(1)", "153", "power", COMM,
        "Fishing scheme regulation power: notwithstanding "
        "anything in this Act, the Commission may, with the "
        "approval of the Governor in Council, make the "
        "regulations it deems necessary for establishing and "
        "operating an employment insurance scheme for "
        "self-employed persons engaged in fishing, including "
        "regulations (a) including as a self-employed person "
        "engaged in fishing any person engaged in an activity "
        "or occupation related to or incidental to fishing, "
        "and (b) including as an employer of such a person any "
        "person with whom the person enters into a contractual "
        "or other commercial relationship in respect of the "
        "fishing occupation" + DEBT + ".",
        "the Commission may, with the approval of the Governor "
        "in Council, make such regulations as it deems "
        "necessary respecting the establishment and operation "
        "of a scheme of employment insurance for self-employed "
        "persons engaged in fishing",
        conditions=[
            "The regulations are approved by the Governor in Council",
        ],
        overrides=[
            edge("notwithstanding", "this Act",
                 "Notwithstanding anything in this Act",
                 "The fishing scheme power operates despite the "
                 "rest of the Act; the target is the Act at "
                 "large and is not an encoded provision."),
        ],
    ),
    rule(
        "EIA-153-2", "153(2)", "153", "definition", ACT,
        "Scheme may differ: the scheme the regulations "
        "establish may, on any matter, be different from the "
        "provisions of this Act that relate to that matter.",
        "The scheme established by the regulations may, with "
        "respect to any matter, be different from the "
        "provisions of this Act relating to that matter",
        def_links=[],
    ),
    rule(
        "EIA-153-3", "153(3)", "153", "duty", "the Minister",
        "Tabling: the Minister shall table the fishing "
        "regulations in the House of Commons within three "
        "sitting days after the day on which they are made.",
        "The Minister shall table the regulations in the House "
        "of Commons within three sitting days after the day "
        "on which they are made",
        amounts=[("three sitting days to table the regulations", 3, 1)],
        def_links=["EIA-153-9"],
    ),
    rule(
        "EIA-153-4", "153(4)", "153", "definition", ACT,
        "Coming into force and repeal motion: the regulations "
        "come into force on the 10th sitting day after the day "
        "they are tabled, or on any later day the regulations "
        "specify, unless a motion to repeal them, signed by "
        "not fewer than 30 members of the House of Commons, is "
        "filed with the Speaker before the 10th sitting day.",
        "The regulations come into force on the 10th sitting "
        "day after the day on which they are tabled, or on any "
        "later day specified in the regulations, unless a "
        "motion to repeal them, signed by not fewer than 30 "
        "members of the House of Commons, is filed with the "
        "Speaker of the House of Commons before the 10th "
        "sitting day",
        amounts=[
            ("10th sitting day after tabling, coming into force", 10, 1),
            ("30 members, minimum signatures on a repeal motion", 30, 1),
        ],
        def_links=["EIA-153-9"],
    ),
    rule(
        "EIA-153-5", "153(5)", "153", "duty", "the House of Commons",
        "Consideration of a repeal motion: a motion filed in "
        "accordance with subsection (4) shall be taken up and "
        "considered by the House of Commons within five "
        "sitting days after the day on which it is filed.",
        "it shall be taken up and considered by the House of "
        "Commons within five sitting days after the day on "
        "which it is filed",
        amounts=[("five sitting days to consider a repeal motion", 5, 1)],
        def_links=["EIA-153-9", "EIA-153-4"],
    ),
    rule(
        "EIA-153-6", "153(6)", "153", "duty", "the House of Commons",
        "The House of Commons must take up the repeal motion after "
        "the ordinary hour of daily adjournment for a period of no "
        "more than four hours.",
        "The motion shall be taken up after the ordinary hour "
        "of daily adjournment, for a period of not more than four hours",
        amounts=[("four hours, maximum debate on a repeal motion", 4, 1)],
        def_links=["EIA-153-4"],
    ),
    rule(
        "EIA-153-6-SPEAKER", "153(6)", "153", "duty",
        "the Speaker of the House of Commons",
        "At the end of the debate on the repeal motion, the Speaker "
        "must put every question necessary to dispose of the motion "
        "without delay or further debate or amendment" + DEBT + ".",
        "at the end of the debate the Speaker of the House of Commons "
        "shall, without delay or further debate or amendment, put every "
        "question necessary for the disposition of the motion",
        conditions=["The debate on the repeal motion has ended"],
        def_links=["EIA-153-4"],
    ),
    rule(
        "EIA-153-7", "153(7)", "153", "definition", ACT,
        "Adoption or defeat: if the motion is adopted, the "
        "regulations are repealed; if the motion is defeated, "
        "the regulations come into force on the day after the "
        "defeat or on any later day the regulations specify.",
        "If the motion is adopted, the regulations are "
        "repealed, and if the motion is defeated, the "
        "regulations come into force on the day after the day "
        "on which the motion is defeated or on any later day "
        "specified in the regulations",
        def_links=["EIA-153-4"],
    ),
    rule(
        "EIA-153-8", "153(8)", "153", "definition", ACT,
        "Prorogation or dissolution: the regulations are "
        "repealed if Parliament is prorogued or dissolved "
        "before the motion is disposed of or, if no motion "
        "has been filed, before the end of the period "
        "mentioned in subsection (4). The French text states the two "
        "deadlines without expressly limiting the second to cases where "
        "no motion has been filed. The English qualifier makes explicit "
        "which deadline applies when a motion is pending.",
        "The regulations are repealed if Parliament is "
        "prorogued or dissolved before the motion is disposed "
        "of or, if no motion has been filed, before the end "
        "of the period mentioned in subsection (4)",
        def_links=["EIA-153-4"],
    ),
    rule(
        "EIA-153-9", "153(9)", "153", "definition", ACT,
        "“sitting day”, for this section, means a day on which "
        "the House of Commons is sitting.",
        "sitting day means a day on which the House of "
        "Commons is sitting",
    ),
    # =====================================================================
    # SECTION 153.2: PROVINCIAL PLANS (PART VIII.2)
    # =====================================================================
    rule(
        "EIA-153.2-1", "153.2(1)", "153.2", "power", COMM,
        "Provincial plan regulation power: despite any other "
        "provision of this Act, if the Government of Canada "
        "has entered into an agreement with a province in "
        "respect of a provincial law that has the effect of "
        "reducing or eliminating special benefits, or "
        "benefits under Part VII.1, payable as described in "
        "subsection 69(2), the Commission may, with the "
        "approval of the Governor in Council, make the "
        "regulations it considers necessary to implement the "
        "agreement and take the provincial law's application "
        "or effect into account, including regulations "
        "(a) respecting the manner in which and the extent to "
        "which any provision of this Act or the regulations "
        "applies, and (b) adapting any such provision. "
        "Subsection 69(2) sits in Part III and is a named "
        "gap; the Part VII.1 benefits are encoded in the "
        "ei-self-employed-benefits block" + DEBT + ".",
        "the Commission may, with the approval of the Governor "
        "in Council, for the purposes of implementing the "
        "agreement and taking into account the application or "
        "effect of the provincial law, make any regulations "
        "that it considers necessary, including regulations "
        "(a) respecting the manner in which and the extent to "
        "which any provision of this Act or the regulations "
        "applies; and (b) adapting any provision of this Act "
        "or the regulations",
        conditions=[
            "The Government of Canada has entered into an "
            "agreement with a province in respect of a "
            "provincial law",
            "The provincial law has the effect of reducing or "
            "eliminating special benefits, or benefits under "
            "Part VII.1, payable as described in subsection 69(2)",
            "The regulations are approved by the Governor in Council",
        ],
        overrides=[
            edge("notwithstanding", "any other provisions of this Act",
                 "Despite any other provisions of this Act",
                 "The provincial plan power operates despite "
                 "the rest of the Act; the target is the Act at "
                 "large and is not an encoded provision."),
        ],
    ),
    rule(
        "EIA-153.2-2", "153.2(2)", "153.2", "power", COMM,
        "Content of provincial plan regulations: the "
        "regulations may provide for (a) financial adjustments "
        "and the crediting or charging of their amounts to "
        "the Employment Insurance Operating Account, including "
        "refunds of overpayments of employees' premiums and "
        "Part VII.1 premiums, adjustment payments between the "
        "province and the Government of Canada on premiums, "
        "and provincial reimbursement of benefits Canada paid "
        "under an administrative agreement; (b) the exchange "
        "of information obtained under the provincial law or "
        "this Act; and (c) the administration of benefits "
        "payable under this Act to persons employed or "
        "residing in the province, or who claimed under the "
        "provincial law, or to self-employed persons "
        "within the meaning of subsection 152.01(1) who work or "
        "reside in the province or claimed under the provincial law. "
        "For those persons, the regulations may increase or decrease "
        "the amount of benefits payable and the number of weeks for "
        "which benefits may be paid to or in respect of them. The "
        "incorporated definition is EIA-152.01-SEP in "
        "ei-self-employed-benefits. The English text lists the populations "
        "in parallel. The French includes self-employed persons in a "
        "single clause. Both require the applicable work, residence or "
        "claim connection to the province" + DEBT + ".",
        "The regulations may provide for (a) the making of "
        "any financial adjustments and for the crediting or "
        "charging of the amount of any of those adjustments "
        "to the Employment Insurance Operating Account",
        conditions=[
            "The regulations are made under subsection 153.2(1)",
        ],
    ),
]

COMBOS = [
    ("EIA-153-1", "this Act", "notwithstanding"),
    ("EIA-153.2-1", "any other provisions of this Act", "notwithstanding"),
]

# Lift claim #1197. Drafter: OpenAI Codex (GPT-6).
# Reader: a separate OpenAI Codex (GPT-6) run, same-family second reading.
FISHING_CONDS = {
    "EIA-153-1": ["governorInCouncilApproved"],
    "EIA-153-6-SPEAKER": ["repealDebateEnded"],
    "EIA-153.2-1": [
        "canadaAgreedWithProvinceOnLaw",
        "provincialLawReducesOrEliminatesBenefitsUnder69_2",
        "governorInCouncilApproved",
    ],
    "EIA-153.2-2": ["regulationsMadeUnder153_2_1"],
}

GOLDEN = [
    ("golden_fp1_tabling_three_sitting_days",
     '(rule_EIA_153_3.kind == .duty && rule_EIA_153_3.actor == "the Minister" && '
     'rule_EIA_153_3.amounts.map (·.2) = [⟨3, 1⟩] && '
     'rule_EIA_153_3.defLinks == ["EIA-153-9"]) = true'),
    ("golden_fp2_in_force_tenth_day_thirty_signatures",
     '(rule_EIA_153_4.amounts.map (·.2) = [⟨10, 1⟩, ⟨30, 1⟩] && '
     'rule_EIA_153_4.defLinks == ["EIA-153-9"]) = true'),
    ("golden_fp3_motion_five_days_four_hours",
     '(rule_EIA_153_5.amounts.map (·.2) = [⟨5, 1⟩] && '
     'rule_EIA_153_6.amounts.map (·.2) = [⟨4, 1⟩] && '
     'rule_EIA_153_6_SPEAKER.kind == .duty && '
     'rule_EIA_153_6_SPEAKER.actor == "the Speaker of the House of Commons") = true'),
    ("golden_fp4_sitting_day_is_the_local_definition",
     '(rule_EIA_153_9.kind == .definition && '
     'definitionIds == ["EIA-153-2", "EIA-153-4", '
     '"EIA-153-7", "EIA-153-8", "EIA-153-9"]) = true'),
    ("golden_fp5_both_powers_notwithstanding_unencoded",
     '(edgeExists rules "EIA-153-1" "this Act" .notwithstanding && '
     'edgeExists rules "EIA-153.2-1" "any other provisions of this Act" '
     '.notwithstanding && rules.all (fun r => r.overrides.all '
     '(fun o => !o.targetEncoded))) = true'),
    ("golden_fp6_provincial_plan_powers_and_block_size",
     '(rule_EIA_153_2_1.kind == .power && rule_EIA_153_2_2.kind == .power && '
     'rule_EIA_153_2_1.actor == "the Commission" && '
     'rules.length == 12) = true'),
]

INTERACTIONS = [
    ("combo_tabling_uses_sitting_day_definition",
     'rule_EIA_153_5.defLinks.contains "EIA-153-9" = true'),
    ("combo_repeal_outcomes_link_to_in_force_rule",
     '(rule_EIA_153_7.defLinks.contains "EIA-153-4" && '
     'rule_EIA_153_8.defLinks.contains "EIA-153-4") = true'),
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


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Employment Insurance Act (E-5.6): rules block ei-fishing-provincial-plans,",
        "-- Part VIII (s. 153, fishing) and Part VIII.2 (s. 153.2, provincial plans).",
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
        lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"])
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        facts = r.get("eiFishingCond")
        if facts:
            lines.append(f"    defLinks := [{links}],")
            atoms = ", ".join(f".{fact}" for fact in facts)
            lines.append(f"    eiFishingCond := some {{ allOf := [{atoms}] }} }}")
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
    lines.append("")
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    for name, stmt in INTERACTIONS:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines += [
        "",
        "theorem all_explicit_conditions_lifted :",
        "    rules.all (fun r => r.conditions.isEmpty == r.eiFishingCond.isNone) = true := by decide",
    ]
    for rid, facts in FISHING_CONDS.items():
        name = lean_name(rid)
        cases = [("all", facts, "true")]
        for missing in facts:
            present = [fact for fact in facts if fact != missing]
            cases.append((f"without_{missing}", present, "false"))
        for suffix, present, expected in cases:
            atoms = ", ".join(f".{fact}" for fact in present)
            lines.append(
                f"theorem {name}_{suffix} : "
                f"evalRuleEiFishingCond {name} [{atoms}] = {expected} := by decide"
            )
    lines += ["", f"end {NAMESPACE}", ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    cache = json.load(open(CACHE, encoding="utf-8"))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    rules = DATA
    conditional_ids = {r["id"] for r in rules if r["conditions"]}
    if conditional_ids != FISHING_CONDS.keys():
        raise ValueError("The typed condition map must cover every explicit conditional rule")
    for r in rules:
        if r["id"] in FISHING_CONDS:
            r["eiFishingCond"] = FISHING_CONDS[r["id"]]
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
