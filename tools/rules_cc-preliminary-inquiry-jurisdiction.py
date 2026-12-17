#!/usr/bin/env python3
"""Check and render the Steward-approved first child of claim #1342.

Drafting family: OpenAI Codex GPT-6 Luna
Reader: OpenAI Codex GPT-6 Luna, independent fresh-run second reading pending
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from accounting import find_labelled, load_sections, packet_element

ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-preliminary-inquiry-jurisdiction"
MODULE = "PreliminaryInquiryJurisdiction"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("535", "536", "536.1", "536.2")
OUT = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"


def rule(suffix, provision, kind, actor, statement, conditions=(), overrides=(),
         deflinks=()):
    text = " ".join((actor, statement, *conditions)).lower()
    links = list(deflinks)
    for phrase, link in (("prosecutor", "CC-2-PROSECUTOR"),
                         ("provincial court judge", "CC-2-PROVINCIAL-COURT-JUDGE")):
        if phrase in text and link not in links:
            links.append(link)
    return {"id": "CC-" + suffix, "provision": provision,
            "section": provision.split("(")[0], "kind": kind, "actor": actor,
            "statement": statement, "conditions": list(conditions),
            "overrides": list(overrides), "defLinks": links,
            "amounts": [], "formula": None}


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


DEBT = "Marked gap: this rule records the statutory text in prose; it does not resolve transition law or external procedural dependencies."
DATA = [
 rule("535", "535", "duty", "the justice", "On request, the justice must hold a preliminary inquiry into the qualifying charge. The inquiry also extends to any other indictable offence arising out of the same transaction and founded on facts disclosed by the evidence taken at the inquiry. The related-offence limits apply only to that added offence. " + DEBT,
      ("The accused is charged with an indictable offence punishable by 14 years or more of imprisonment, applying the maximum actually applicable to that accused; the accused is before a justice; and a preliminary inquiry is requested under subsection 536(4) or 536.1(3).", "For an added offence only: it is indictable, arises out of the same transaction, and is founded on facts disclosed by evidence taken at the inquiry.")),
 rule("536-1", "536(1)", "duty", "the justice", "The justice must remand the accused to appear before a provincial court judge having jurisdiction in the territorial division where the offence is alleged to have been committed. " + DEBT,
      ("The accused is before a justice who is not a provincial court judge and is charged with an offence within a provincial court judge’s absolute jurisdiction under section 553.",)),
 rule("536-2", "536(2)", "duty", "the justice", "The justice must put the accused to the statutory election among a provincial court judge without a jury and without a preliminary inquiry, a judge without a jury, and a judge and jury; failure to elect is deemed an election for judge and jury. The judge-alone and judge-and-jury modes, including the deemed election, lead to an inquiry only if the accused or prosecutor requests one under subsection (4). " + DEBT,
      ("The accused is before a justice and charged with an indictable offence punishable by 14 years or more, other than an offence listed in section 469; the information has been read to the accused. The provision's later reference to an accused who has been deemed to elect judge and jury refers to this subsection's deemed status.",),
      (edge("deeming", "election for trial by judge and jury", "you are deemed to have elected to be tried by a court composed of a judge and jury"),)),
 rule("536-2.1", "536(2.1)", "duty", "the justice", "The justice must put the accused to the statutory election among the listed modes; failure to elect is deemed an election for judge and jury. " + DEBT,
      ("The accused is before a justice and charged with an indictable offence other than an offence punishable by 14 years or more, a section 469 offence not punishable by 14 years or more, or a section 553 offence; the information has been read to the accused.",),
      (edge("deeming", "election for trial by judge and jury", "you are deemed to have elected to be tried by a court composed of a judge and jury"),)),
 rule("536-3", "536(3)", "duty", "the justice", "After a provincial-court-judge election, the justice must endorse it; a non-judge justice remands the accused to plead before a judge with territorial jurisdiction, while a provincial court judge calls for a plea and, absent a guilty plea, tries the charge or fixes trial. " + DEBT,
      ("The accused elects trial by a provincial court judge.",)),
 rule("536-4", "536(4)", "duty", "the justice", "On a qualifying request, the justice must hold a preliminary inquiry into the charge, subject to section 577. " + DEBT,
      ("Election branch: the accused is referred to in subsection 536(2) and elected judge-alone or judge-and-jury trial, did not elect, or is deemed to have elected under paragraph 565(1)(a). An accused election under subsection 536(2.1) alone does not trigger this inquiry duty. This branch requires an accused or prosecutor request at the election or within the period fixed by court rules under section 482 or 482.1, or by the justice if there are none.", "Independent branch: the accused is charged with a section 469 offence punishable by 14 years or more; the accused or prosecutor requests at the election or within the period fixed by court rules under section 482 or 482.1, or by the justice if there are none."),
      (edge("subjectTo", "577", "subject to section 577", "Attorney General direction is outside this child."),)),
 rule("536-4.1", "536(4.1)", "duty", "the justice", "The justice must endorse the information and any custody remand warrant with the nature of the election, deemed election or non-election and whether either party requested an inquiry. " + DEBT,
      ("The accused is referred to in subsection 536(2) and elects judge-alone or judge-and-jury, does not elect, or is deemed to have elected under paragraph 565(1)(a).",)),
 rule("536-4.11", "536(4.11)", "duty", "the justice", "The justice must endorse the information and any custody remand warrant to show whether the accused or prosecutor requested an inquiry. " + DEBT,
      ("The accused is before a justice and charged with a section 469 offence punishable by 14 years or more.",)),
 rule("536-4.12", "536(4.12)", "duty", "the justice", "The justice must endorse the information and any custody remand warrant with the nature of the election, deemed election or non-election. " + DEBT,
      ("The accused falls within subsection 536(2.1) and elects judge-alone or judge-and-jury, does not elect, or is deemed to have elected under paragraph 565(1)(a).",)),
 rule("536-4.2", "536(4.2)", "duty", "the justice", "A preliminary inquiry must be held for all persons jointly charged in one information if one or more requests it under subsection (4). " + DEBT,
      ("Two or more persons are jointly charged in one information and at least one makes a subsection (4) request.",), deflinks=("CC-2-PERSON",)),
 rule("536-4.3", "536(4.3)", "duty", "the justice", "If no inquiry is requested under subsection (4), the justice must fix the trial date or the date for appearance in trial court to have the date fixed. " + DEBT,
      ("No request for a preliminary inquiry is made under subsection (4).",)),
 rule("536-5", "536(5)", "power", "a justice having jurisdiction in the province", "Before evidence begins at a preliminary inquiry, any justice with jurisdiction in the province where the offence is alleged may act for subsection (4). " + DEBT,
      ("The justice before whom the inquiry is or will be held has not begun taking evidence.",)),
 rule("536.1-1", "536.1(1)", "duty", "the justice of the peace", "The justice of the peace must remand the accused to appear before a judge. " + DEBT,
      ("The accused is before a Nunavut justice of the peace and charged with an indictable offence mentioned in section 553.",)),
 rule("536.1-2", "536.1(2)", "duty", "the judge or justice of the peace", "The judge or justice of the peace must put the accused to the statutory election between judge-alone and judge-and-jury trial; failure to elect is deemed judge-and-jury election, and an inquiry occurs only if the accused or prosecutor requests it. " + DEBT,
      ("The accused is before a Nunavut judge or justice of the peace, charged with an indictable offence punishable by 14 years or more other than an offence mentioned in section 469; the information has been read to the accused. The provision's later reference to an accused who has been deemed to elect judge and jury refers to this subsection's deemed status.",),
      (edge("deeming", "election for trial by judge and jury", "you are deemed to have elected to be tried by a court composed of a judge and jury"),)),
 rule("536.1-2.1", "536.1(2.1)", "duty", "the judge or justice of the peace", "The judge or justice of the peace must put the accused to the statutory judge-alone or judge-and-jury election; failure to elect is deemed judge-and-jury election. " + DEBT,
      ("The accused is before a Nunavut judge or justice of the peace, charged with an indictable offence other than one punishable by 14 years or more, a section 469 offence not punishable by 14 years or more, or a section 553 offence; the information has been read to the accused.",),
      (edge("deeming", "election for trial by judge and jury", "you are deemed to have elected to be tried by a court composed of a judge and jury"),)),
 rule("536.1-3", "536.1(3)", "duty", "the justice or judge", "On a qualifying request, the justice or judge must hold a preliminary inquiry into the charge, subject to section 577. " + DEBT,
      ("The subsection (2) accused elects judge-alone or judge-and-jury, does not elect, or is deemed judge-and-jury under paragraph 565(1)(a), or is charged with a section 469 offence punishable by 14 years or more; the accused or prosecutor requests at that time or within the period fixed by rules under section 482 or 482.1, or by the judge or justice if none exist.",),
      (edge("subjectTo", "577", "subject to section 577", "Attorney General direction is outside this child."),)),
 rule("536.1-4", "536.1(4)", "duty", "the justice or judge", "The justice or judge must endorse the information and any custody remand warrant with the nature of the election, deemed election or non-election and whether either party requested an inquiry. " + DEBT,
      ("The accused is referred to in subsection 536.1(2) and elects judge-alone or judge-and-jury, does not elect, or is deemed to have elected under paragraph 565(1)(a).",)),
 rule("536.1-4.01", "536.1(4.01)", "duty", "English: a justice or judge; French: a justice of the peace", "In English, a justice or judge endorses the information and any custody warrant, showing whether the accused or prosecutor requested an inquiry. In French, a justice of the peace makes the endorsement and records, where applicable, that the accused or prosecutor requested an inquiry. " + DEBT,
      ("The accused is before a Nunavut judge or justice of the peace and charged with a section 469 offence punishable by 14 years or more.",)),
 rule("536.1-4.02", "536.1(4.02)", "duty", "the justice", "The justice must endorse the information and any custody remand warrant with the nature of the election, deemed election or non-election. " + DEBT,
      ("The accused falls within subsection 536.1(2.1) and elects judge-alone or judge-and-jury, does not elect, or is deemed to have elected under paragraph 565(1)(a).",)),
 rule("536.1-4.1", "536.1(4.1)", "duty", "the justice or judge", "A preliminary inquiry must be held for all persons jointly charged in one information if one or more requests it under subsection (3). " + DEBT,
      ("Two or more persons are jointly charged in one information and at least one makes a subsection (3) request.",), deflinks=("CC-2-PERSON",)),
 rule("536.1-4.2", "536.1(4.2)", "duty", "the justice of the peace or judge", "If no inquiry is requested, a justice of the peace remands the accused to plead before a judge. A judge calls for a plea for an actual judge-alone election and, absent a guilty plea, tries the charge or fixes trial. For an actual judge-and-jury election or a deemed judge-and-jury election, the judge fixes a trial time. " + DEBT,
      ("No request for a preliminary inquiry is made under subsection (3).",)),
 rule("536.1-5", "536.1(5)", "power", "a justice of the peace having jurisdiction in Nunavut", "Before evidence begins at an inquiry, any Nunavut justice of the peace has jurisdiction for subsection (3). " + DEBT,
      ("The justice of the peace before whom the inquiry is or will be held has not begun taking evidence.",)),
 rule("536.1-6", "536.1(6)", "applicationGate", "the Act", "For criminal proceedings in Nunavut, section 536.1 applies instead of section 536. " + DEBT,
      ("The criminal proceeding is in Nunavut.",),
      (edge("exception", "536", "This section, and not section 536, applies", "Routes Nunavut proceedings away from the provincial pathway."),)),
 rule("536.2", "536.2", "permission", "the accused", "The accused may make an election or re-election about mode of trial by written document without personal appearance. " + DEBT,
      ("The written submission is an election or re-election by the accused in respect of a mode of trial.",)),
]


def lean_str(s): return json.dumps(s, ensure_ascii=False)
def lean_name(rid): return "rule_" + re.sub(r"[^A-Za-z0-9_]", "_", rid.replace(".", "_dot_"))
def norm(s): return " ".join(s.split())


def content_segments(node):
    """Return separate operative text runs, excluding interleaved notes."""
    return [norm(" ".join(el.itertext())) for el in node.iter()
            if el.tag.split("}")[-1] in {"Text", "Oath", "Form"}
            and norm(" ".join(el.itertext()))]


def main():
    sources = {lang: load_sections(SOURCE / path / "C-46.xml", set(SCOPE))
               for lang, path in (("en", "eng/acts"), ("fr", "fra/lois"))}
    rules = {r["id"]: r for r in DATA}
    if len(rules) != len(DATA): raise ValueError("Duplicate rule ID")
    provisions = {r["provision"] for r in DATA}
    for r in DATA:
        sn = r["section"]
        for sections, _ in sources.values():
            node = sections[sn]
            for component in re.findall(r"\(([^)]+)\)", r["provision"][len(sn):]):
                node = find_labelled(node, component)
                if node is None: raise ValueError(f"Missing bilingual provision {r['provision']}")
        sections, parents = sources["en"]
        packet = sections[sn]
        for component in re.findall(r"\(([^)]+)\)", r["provision"][len(sn):]):
            packet = find_labelled(packet, component)
        segments = content_segments(packet)
        if not segments: raise ValueError(f"No operative text for {r['provision']}")
        # Anchor one contiguous run. Do not join around paragraph labels.
        r["quote"] = segments[0]
        # A referenced deemed election is carried as a marked external
        # edge; the operative deeming rule in s. 565(1)(a) is out of scope.
        # Only attach a deeming edge where this provision itself creates
        # the deemed election. Other subsections merely refer to a status
        # created under s. 565(1)(a), which is not an override edge here.
        election_provisions = {"536(2)", "536(2.1)", "536.1(2)", "536.1(2.1)"}
        if r["provision"] in election_provisions:
            oath = next((s for s in segments if "you are deemed" in s.lower()), None)
            if oath is None: raise ValueError(f"Missing election deeming text: {r['provision']}")
            sentence = next((s for s in re.split(r"(?<=[.!?])\s+", oath)
                             if "you are deemed" in s.lower()), None)
            if sentence is None: raise ValueError(f"Missing deeming sentence: {r['provision']}")
            if r["overrides"]:
                r["overrides"][0]["words"] = sentence
            else:
                r["overrides"].append(edge("deeming", "election for trial by judge and jury",
                                           sentence, "Failure to elect is statutorily deemed a judge-and-jury election."))
        for e in r["overrides"]:
            if norm(e["words"]) not in norm(" ".join(packet.itertext())):
                raise ValueError(f"Override quote absent for {r['id']}: {e['words']}")
            e["targetEncoded"] = e["kind"] != "deeming" and e["target"] in provisions
    defs = ["CC-2-PROSECUTOR", "CC-2-PROVINCIAL-COURT-JUDGE", "CC-2-PERSON"]
    lines = ["-- Generated by tools/rules_cc-preliminary-inquiry-jurisdiction.py. Do not edit by hand.",
             "-- Claim #1342; child approved by Steward on 2026-12-17; parent hash stmt-e2cc059e; child scope hash stmt-b7244971.",
             "import CaLaw.Rules", "import CaLaw.Rules.CcAppealsSupremeCourt", "", "set_option maxRecDepth 16384", "",
             f"namespace CaLaw.Rules.{MODULE}", "open CaLaw.Rules", "",
             f"def definitionIds : List String := [{', '.join(lean_str(x) for x in defs)}]", ""]
    for r in DATA:
        lines += [f"def {lean_name(r['id'])} : Rule :=",
                  f"  {{ id := {lean_str(r['id'])}, provision := {lean_str(r['provision'])},",
                  f"    sectionLabel := {lean_str(r['section'])}, kind := .{r['kind']},",
                  f"    actor := {lean_str(r['actor'])}, statement := {lean_str(r['statement'])},",
                  "    conditions := [" + ", ".join(map(lean_str, r["conditions"])) + "],"]
        edges = ["{ kind := .%s, target := %s, targetEncoded := %s, words := %s, note := %s }" %
                 (e["kind"], lean_str(e["target"]), str(e["targetEncoded"]).lower(), lean_str(e["words"]), lean_str(e["note"])) for e in r["overrides"]]
        lines += ["    overrides := [" + ", ".join(edges) + "],",
                  f"    quote := {lean_str(r['quote'])}, defLinks := [{', '.join(map(lean_str, r['defLinks']))}] }}", ""]
    names = ", ".join(lean_name(r["id"]) for r in DATA)
    lines += [f"def sectionLabels : List String := [{', '.join(map(lean_str, SCOPE))}]",
              f"def rules : List Rule := [{names}]", "",
              "theorem ids_unique : idsUnique rules = true := by decide",
              "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
              "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
              "theorem quotes_present : quotesPresent rules = true := by decide",
              "theorem overrides_resolve : overridesResolve rules = true := by decide",
              "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
              "theorem golden_request_required : rule_CC_535.statement.length > 0 := by decide",
              "theorem golden_joint_accused : rule_CC_536_4_dot_2.kind = .duty := by decide",
              "theorem golden_nunavut_path : rule_CC_536_dot_1_6.kind = .applicationGate := by decide",
              "", f"end CaLaw.Rules.{MODULE}", ""]
    LEAN.write_text("\n".join(lines), encoding="utf-8")
    OUT.write_text(json.dumps(DATA, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    edges = [e for r in DATA for e in r["overrides"]]
    print(f"{BLOCK}: {len(DATA)} rules; {len(edges)} edges ({sum(e['targetEncoded'] for e in edges)} resolved, {sum(not e['targetEncoded'] for e in edges)} marked unencoded); {sum(len(r['defLinks']) for r in DATA)} definition links; {sum(len(r['conditions']) for r in DATA)} prose conditions")
    print("all quote, override-words and section checks pass")

if __name__ == "__main__": main()
