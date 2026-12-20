#!/usr/bin/env python3
"""Encode Criminal Code ss. 271–275 for the cc-sexual-offences slice.

Drafting family: OpenAI Codex. Source: Justice Canada C-46 XML.
Run with python3 tools/rules_cc-sexual-offences.py from the parsed checkout.
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "C-46"
BLOCK = "cc-sexual-offences"
EXTERNAL_DEFINITIONS = {
    "cc-assaults": ("CcAssaults", ["CC-2-BH", "CC-2-COMP"]),
    "cc-parties-defences": ("PartiesDefences", ["CC-2-WPN"]),
    "cc-sentencing-principles": ("SentencingPrinciples", ["CC-467.1-CO"]),
}
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CcSexualOffences.lean")
NAMESPACE = "CaLaw.Rules.CcSexualOffences"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = set()  # no typed formulas in this block

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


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


# The boundary witnesses distinguish the youth penalty tiers, the ten-year
# conviction exclusion, and the separate voluntariness and timing rules.
GOLDEN = [
    ("golden_271_age_boundary",
     '(rule_CC_271_A_YOUTH.amounts.map (·.2) = [⟨14, 1⟩, ⟨1, 1⟩] && '
     'rule_CC_271_A.amounts.map (·.2) = [⟨10, 1⟩]) = true'),
    ("golden_prior_conviction_windows",
     '(rule_CC_272_3.amounts.map (·.2) = [⟨10, 1⟩] && '
     'rule_CC_273_3.amounts.map (·.2) = [⟨10, 1⟩]) = true'),
    ("golden_consent_rules",
     '(rule_CC_273_1_1.kind == .definition && rule_CC_273_1_1_1.kind == .applicationGate && '
     'edgeExists rules "CC-273.1-1" "265(3)" .subjectTo) = true'),
]
EVALUATOR = ""
INTERACTIONS = []

def provision(rid, ref, kind, actor, statement, quote, *, when=None,
              amounts=(), links=(), overrides=()):
    return rule(
        rid, ref, ref.split("(")[0], kind, actor,
        statement + (" (prose conditions marked debt)." if when else ""),
        quote=quote, conditions=[when] if when else [],
        amounts=amounts, def_links=links, overrides=overrides,
    )


OFFENDER = "a person who commits the specified offence"
COURT = "the court"
ACT = "the Act"
COMPLAINANT = ("CC-2-COMP",)
CONSENT = ("CC-273.1-1",)
ORG = ("CC-467.1-CO",)
DATA = [
    provision("CC-271-A", "271(a)", "penalty", OFFENDER,
              "On indictment, the maximum for sexual assault where the complainant is 16 or older is ten years.",
              "an indictable offence and is liable to imprisonment for a term of not more than 10 years",
              when="Sexual assault prosecuted by indictment and the complainant is not under 16",
              amounts=[("maximum, years",10,1)], links=COMPLAINANT),
    provision("CC-271-A-YOUTH", "271(a)", "penalty", OFFENDER,
              "On indictment, the maximum for sexual assault of a complainant under 16 is fourteen years and the minimum is one year.",
              "if the complainant is under the age of 16 years, to imprisonment for a term of not more than 14 years and to a minimum punishment of imprisonment for a term of one year",
              when="Sexual assault prosecuted by indictment and complainant under 16",
              amounts=[("maximum, years",14,1),("minimum, years",1,1)], links=COMPLAINANT),
    provision("CC-271-B", "271(b)", "penalty", OFFENDER,
              "On summary conviction for sexual assault, the maximum is two years less a day. Where the complainant is under 16, the same maximum applies and the minimum is six months. The mixed-unit maximum is carried in prose.",
              "an offence punishable on summary conviction and is liable to imprisonment for a term of not more than two years less a day",
              when="Sexual assault prosecuted summarily; the same maximum applies at any age, and the minimum applies only when the complainant is under 16",
              amounts=[("minimum for complainant under 16, months",6,1)], links=COMPLAINANT),
    provision("CC-272-1", "272(1)", "prohibition", "every person",
              "A person commits this offence if, during a sexual assault, they carry, use or threaten to use a weapon or imitation weapon, threaten bodily harm to someone other than the complainant, cause bodily harm to the complainant, choke, suffocate or strangle the complainant, or are a party with another person.",
              "Every person commits an offence who, in committing a sexual assault",
              when="The person commits a sexual assault and any of paragraphs 272(1)(a) to (d), including (c.1), applies",
              links=(*COMPLAINANT,"CC-2-BH","CC-2-WPN",*CONSENT)),
    provision("CC-273-1", "273(1)", "prohibition", "every one",
              "A person commits aggravated sexual assault if, during a sexual assault, they wound, maim, disfigure or endanger the life of the complainant.",
              "wounds, maims, disfigures or endangers the life of the complainant",
              when="During a sexual assault, the person wounds, maims, disfigures or endangers the complainant's life",
              links=(*COMPLAINANT,*CONSENT)),
]

for section, other in (("272","273"), ("273","272")):
    ceiling = "fourteen years" if section == "272" else "life imprisonment"
    maxima = [("maximum, years",14,1)] if section=="272" else []
    firearm = "A restricted or prohibited firearm was used, or any firearm was used and the offence was committed for the benefit of, at the direction of, or in association with a criminal organization"
    DATA += [
        provision(f"CC-{section}-2-A", f"{section}(2)(a)", "penalty", OFFENDER,
                  f"The indictable maximum is {ceiling}. The minimum is five years for a first offence or seven years for a subsequent offence, as counted under subsections (3) and (4).",
                  "if a restricted firearm or prohibited firearm is used in the commission of the offence",
                  when=firearm, amounts=[*maxima,("first-offence minimum, years",5,1),("subsequent-offence minimum, years",7,1)], links=ORG),
        provision(f"CC-{section}-2-A1", f"{section}(2)(a.1)", "penalty", OFFENDER,
                  f"The indictable maximum is {ceiling} and the minimum is four years.",
                  "in any other case where a firearm is used in the commission of the offence",
                  when="A firearm was used in a case outside paragraph (2)(a)",
                  amounts=[*maxima,("minimum, years",4,1)]),
        provision(f"CC-{section}-2-A2", f"{section}(2)(a.2)", "penalty", OFFENDER,
                  "The indictable maximum is life imprisonment and the minimum is five years.",
                  "if the complainant is under the age of 16 years",
                  when="The complainant is under 16", amounts=[("minimum, years",5,1)], links=COMPLAINANT),
        provision(f"CC-{section}-2-B", f"{section}(2)(b)", "penalty", OFFENDER,
                  f"In any other case not covered by paragraphs (a), (a.1) or (a.2), the maximum is {ceiling}.",
                  "in any other case, to imprisonment",
                  when="The case falls outside the preceding penalty categories", amounts=maxima),
        provision(f"CC-{section}-3", f"{section}(3)", "definition", COURT,
                  f"For paragraph (2)(a), an earlier conviction under this section or under ss. 85(1), 85(2), 244 or 244.2 counts as an earlier offence. An earlier conviction under ss. 220, 236, 239, {other}, 279(1), 279.1, 344 or 346 counts only if a firearm was used in committing that earlier offence. In either group, exclude time in custody when comparing the two conviction dates. The English text excludes an earlier offence when ten years have elapsed. The French excludes convictions more than ten years earlier. The exact ten-year boundary is unresolved in this encoding.",
                  "an earlier offence shall not be taken into account if 10 years have elapsed",
                  when="Determine whether a conviction counts as an earlier offence for paragraph (2)(a)",
                  amounts=[("elapsed time excluding custody, years",10,1)],
                  overrides=[edge("exception","earlier conviction after ten years excluding custody","an earlier offence shall not be taken into account if 10 years have elapsed")]),
        provision(f"CC-{section}-4", f"{section}(4)", "duty", "the decision-maker applying subsection (3)",
                  "When applying subsection (3), consider only the order of convictions. Do not consider the order of commission or whether any offence occurred before or after any conviction.",
                  "the only question to be considered is the sequence of convictions"),
    ]

DATA += [
    provision("CC-273.1-1", "273.1(1)", "definition", ACT,
              "For ss. 271, 272 and 273, consent is the complainant’s voluntary agreement to engage in the sexual activity in question, subject to ss. 273.1(2) and 265(3).",
              "consent means, for the purposes of sections 271, 272 and 273, the voluntary agreement of the complainant",
              links=COMPLAINANT, overrides=[
                  edge("subjectTo","273.1(2)","Subject to subsection (2) and subsection 265(3)"),
                  edge("subjectTo","265(3)","Subject to subsection (2) and subsection 265(3)"),
              ]),
    provision("CC-273.1-1.1", "273.1(1.1)", "applicationGate", ACT,
              "Consent must exist when the sexual activity in question takes place.",
              "Consent must be present at the time the sexual activity in question takes place.", links=CONSENT),
    provision("CC-273.1-1.2", "273.1(1.2)", "definition", COURT,
              "Whether consent is not obtained under s. 265(3), 273.1(2) or 273.1(3) is a question of law.",
              "is a question of law", links=CONSENT),
    provision("CC-273.1-2", "273.1(2)", "applicationGate", ACT,
              "For subsection (1), no consent is obtained when another person expresses agreement, the complainant is unconscious or otherwise incapable of consenting, the accused induces participation by abusing trust, power or authority, or the complainant expresses by words or conduct a lack of agreement to begin or continue the activity after consenting.",
              "no consent is obtained if",
              when="Any one of the circumstances in paragraphs 273.1(2)(a) to (e), including (a.1), applies",
              links=(*COMPLAINANT,*CONSENT)),
    provision("CC-273.1-3", "273.1(3)", "saving", ACT,
              "The circumstances listed in subsection (2) do not exhaust the circumstances in which consent is not obtained.",
              "Nothing in subsection (2) shall be construed as limiting the circumstances in which no consent is obtained.",
              links=CONSENT),
    provision("CC-273.2", "273.2", "prohibition", "the accused",
              "On a charge under s. 271, 272 or 273, belief in consent is unavailable if it arose from self-induced intoxication, recklessness, wilful blindness or a no-consent circumstance under s. 265(3) or 273.1(2) or (3); if the accused did not take reasonable steps in the circumstances then known to ascertain consent; or if there is no evidence of voluntary agreement affirmatively expressed by words or actively expressed by conduct.",
              "It is not a defence to a charge under section 271, 272 or 273",
              when="Any branch of s. 273.2(a), (b) or (c) applies", links=(*COMPLAINANT,*CONSENT)),
]

REMOVAL = [
    ("a","under 16","151, 152, 160(3) or 173(2)","under the age of 16 years"),
    ("b","16 or 17","153","16 years of age or more but under the age of eighteen years"),
    ("c","under 18","155, 160(2), 170, 171, 267, 268, 269, 271, 272, 273 or 320.102","under the age of 18 years"),
    ("d","under 18 for s. 293.1 or under 16 for s. 293.2","293.1 or 293.2 at the corresponding age","would be an offence against section 293.1"),
]
for paragraph, age, offences, anchor in REMOVAL:
    DATA.append(provision(
        f"CC-273.3-1-{paragraph.upper()}", f"273.3(1)({paragraph})", "prohibition", "no person",
        f"A person must not act to remove an ordinarily resident person from Canada where that person is {age} and the intended act abroad would, if committed in Canada, be an offence under {offences} in respect of that person.",
        anchor, when=f"The person ordinarily resides in Canada, is {age}, and the act is done for the purpose of removal with the specified intent",
    ))

DATA += [
    provision("CC-273.3-2", "273.3(2)", "penalty", OFFENDER,
              "Contravention is punishable on indictment by imprisonment for at most five years or on summary conviction.",
              "Every person who contravenes this section is guilty of",
              when="The person contravenes s. 273.3", amounts=[("maximum on indictment, years",5,1)]),
    provision("CC-274", "274", "prohibition", "the judge",
              "For charges under ss. 151, 152, 153, 153.1, 155, 160, 170, 171, 172, 173, 271, 272, 273, 286.1, 286.2 or 286.3, corroboration is not required for conviction and the judge must not instruct the jury that absence of corroboration makes conviction unsafe.",
              "no corroboration is required for a conviction",
              when="The accused is charged under one of the provisions listed in s. 274"),
    provision("CC-275", "275", "saving", ACT,
              "The recent-complaint evidence rules are abrogated for offences under ss. 151, 152, 153, 153.1 and 155, ss. 160(2) and (3), and ss. 170, 171, 172, 173, 271, 272 and 273.",
              "The rules relating to evidence of recent complaint are hereby abrogated"),
]
COMBOS = [("CC-273.1-1", "265(3)", "subjectTo")]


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
        "-- Criminal Code (C-46): rules block cc-sexual-offences (first sub-block of cc-offences-person),",
        "-- assault and its tiers, torture, and assaults on peace officers and others (ss. 265-270.03).",
        "import CaLaw.Rules",
        *(f"import CaLaw.Rules.{module}" for module, _ids in EXTERNAL_DEFINITIONS.values()),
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
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}] ++",
        "  [" + ", ".join(
            f"CaLaw.Rules.{module}.{lean_name(rid)}.id"
            for module, ids in EXTERNAL_DEFINITIONS.values() for rid in ids
        ) + "]",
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
    linked_definitions = set(definition_ids)
    for block, (_module, ids) in EXTERNAL_DEFINITIONS.items():
        with open(os.path.join(ROOT, "results", f"{block}-rules.json"), encoding="utf-8") as source:
            definitions = {r["id"] for r in json.load(source) if r["kind"] == "definition"}
        missing = set(ids) - definitions
        if missing:
            failures.append(f"{block}: missing reused definitions {sorted(missing)}")
        linked_definitions.update(set(ids) & definitions)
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
            if link not in linked_definitions:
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
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, {len(COMBOS)} combination theorems"
    )
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
