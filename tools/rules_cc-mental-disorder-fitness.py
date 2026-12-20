#!/usr/bin/env python3
"""Check and render Criminal Code Part XX.1 fitness provisions (claim #1435)."""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from accounting import find_labelled, packet_element

ROOT = Path(__file__).resolve().parents[1]
BLOCK = "cc-mental-disorder-fitness"
MODULE = "CcMentalDisorderFitness"
SOURCE = ROOT / "src-data" / "laws-lois-xml"
SCOPE = ("672.22", "672.23", "672.24", "672.25", "672.26", "672.27", "672.28", "672.29", "672.3", "672.31", "672.32", "672.33")
RULE_JSON = ROOT / "results" / f"{BLOCK}-rules.json"
LEAN = ROOT / "CaLaw" / "Rules" / f"{MODULE}.lean"
DEFS = {"CC-672.1-ACCUSED", "CC-672.1-COURT", "CC-672.1-HOSPITAL", "CC-2-AG"}


def rule(provision, kind, actor, statement, quote, conditions=(), definitions=(), suffix="", overrides=()):
    return {"id": "CC-" + provision.replace("(", "-").replace(")", "") + suffix, "provision": provision,
            "section": provision.split("(")[0], "kind": kind, "actor": actor,
            "statement": statement, "conditions": list(conditions), "overrides": list(overrides),
            "quote": quote, "defLinks": list(definitions), "amounts": [], "formula": None}


A = "the accused"
C = "the court"
P = "the prosecutor"
ACC = ("CC-672.1-ACCUSED",)
COURT = ("CC-672.1-COURT",)
BOARD = ("CC-672.1-REVIEW-BOARD",)

DATA = [
 rule("672.22", "definition", "the court", "An accused is presumed fit to stand trial unless the court is satisfied on the balance of probabilities that the accused is unfit to stand trial.", "An accused is presumed fit to stand trial unless the court is satisfied on the balance of probabilities that the accused is unfit to stand trial", definitions=ACC+COURT),
 rule("672.23(1)", "power", C, "The court may direct the issue of the accused’s fitness to be tried, on its own motion or on an application by the accused or prosecutor.", "the court may direct, of its own motion or on application of the accused or the prosecutor, that the issue of fitness of the accused be tried", ("The court has reasonable grounds to believe the accused is unfit to stand trial.", "The direction is before a verdict is rendered."), ACC+COURT),
 rule("672.23(2)", "definition", "an accused or prosecutor applying under subsection (1)", "An accused or prosecutor who applies under subsection (1) bears the burden of proving that the accused is unfit to stand trial. The burden allocation is carried as a definition under the project convention; no separate burden kind exists.", "has the burden of proof that the accused is unfit to stand trial", ("The accused or prosecutor makes an application under subsection 672.23(1).",), ACC),
 rule("672.24(1)", "duty", C, "The court shall order that an unrepresented accused be represented by counsel.", "the court shall order that the accused be represented by counsel", ("The court has reasonable grounds to believe the accused is unfit to stand trial.", "The accused is not represented by counsel."), ACC+COURT),
 rule("672.24(2)", "duty", "the Attorney General", "The Attorney General shall pay assigned counsel’s fees and disbursements to the extent the accused is unable to pay them.", "the fees and disbursements of counsel shall be paid by the Attorney General to the extent that the accused is unable to pay them", ("Counsel was assigned under subsection 672.24(1).", "Legal aid was not granted under a provincial legal aid program."), ACC+("CC-2-AG",)),
 rule("672.24(3)", "permission", "the Attorney General or counsel", "The English text permits the Attorney General or counsel to apply to the registrar to tax disputed counsel fees or disbursements when they cannot agree. The French text specifies that this occurs in applying subsection (2); cases turning on that added scope are reserved.", "the Attorney General or the counsel may apply to the registrar of the court", ("Counsel and the Attorney General cannot agree on counsel’s fees or disbursements.",), definitions=("CC-2-AG",), suffix="-APPLICATION"),
 rule("672.24(3)", "power", "the registrar of the court", "The registrar may tax disputed counsel fees and disbursements after an application by the Attorney General or counsel when they cannot agree on the amount. The French text specifies application of subsection (2); cases turning on that additional scope are reserved.", "the registrar may tax the disputed fees and disbursements", ("Counsel and the Attorney General cannot agree on counsel’s fees or disbursements.", "The Attorney General or counsel applies to the registrar."), definitions=("CC-2-AG",), suffix="-TAXATION"),
 rule("672.25(1)", "duty", C, "The court shall postpone directing a fitness trial until the prosecutor elects to proceed by indictment or summary conviction in the specified proceedings.", "The court shall postpone directing the trial of the issue of fitness of an accused", ("The offence may be prosecuted by indictment or is punishable on summary conviction.", "The prosecutor has not yet elected to proceed by indictment or summary conviction."), ACC+COURT),
 rule("672.25(2)(a)", "power", C, "The court may postpone directing the fitness trial, where the issue arises before the prosecution closes at a preliminary inquiry, until no later than when the accused is called on to answer the charge.", "where the issue arises before the close of the case for the prosecution at a preliminary inquiry", ("The fitness issue arises before the close of the prosecution case at a preliminary inquiry.", "Any postponement ends no later than when the accused is called on to answer the charge."), ACC+COURT),
 rule("672.25(2)(b)", "power", C, "The court may postpone directing the fitness trial, where the issue arises before the prosecution closes at trial, until no later than the opening of the defence case, or later on the accused’s motion.", "where the issue arises before the close of the case for the prosecution at trial", ("The fitness issue arises before the close of the prosecution case at trial.", "Any postponement ends no later than the opening of the defence case unless the accused moves for a later time directed by the court."), ACC+COURT),
 rule("672.26(a)", "duty", "the jury", "If the judge directs a fitness trial before the accused is given in charge, the required provincial jury shall be sworn to try fitness; with the accused’s consent, that jury is also sworn to try the issues on the indictment.", "if the judge directs that the issue of fitness of the accused be tried before the accused is given in charge to a jury for trial on the indictment, a jury composed of the number of jurors required in respect of the indictment in the province where the trial is to be held shall be sworn to try that issue and, with the consent of the accused, the issues to be tried on the indictment", ("The accused is tried or is to be tried before a judge and jury.", "The judge directs the fitness trial before the accused is given in charge to a jury for trial on the indictment.", "The accused consents before the jury is sworn to try issues on the indictment; consent is not a prerequisite to swearing the jury to try fitness."), ACC),
 rule("672.26(b)", "duty", "the jury", "If the judge directs a fitness trial after the accused has been given in charge to a jury, that jury shall also be sworn to try fitness.", "the jury shall be sworn to try that issue in addition to the issues in respect of which it is already sworn", ("The accused is tried or is to be tried before a judge and jury.", "The judge directs the fitness trial after the accused has been given in charge to a jury for trial on the indictment."), ACC),
 rule("672.27", "duty", C, "The court shall determine the fitness issue and render a verdict if the accused is tried or to be tried before a court other than a judge-and-jury court, or if the issue arises at a preliminary inquiry or another stage of proceedings. French consolidation combines the two English branches in one sentence.", "The court shall try the issue of fitness of an accused and render a verdict where the issue arises", ("The accused is tried or is to be tried before a court other than a court composed of a judge and jury; or the issue arises before a court at a preliminary inquiry or another stage of proceedings.",), ACC+COURT),
 rule("672.28", "duty", "the court", "When the verdict is that the accused is fit, the proceeding shall continue as if the fitness issue had never arisen.", "shall continue as if the issue of fitness of the accused had never arisen", ("The verdict on the fitness issue is that the accused is fit to stand trial.",), ACC),
 rule("672.29", "power", C, "The court may detain an accused in a hospital until trial is complete if the accused is in custody after a fit verdict and release would likely make the accused unfit.", "the court may order the accused to be detained in a hospital until the completion of the trial", ("The accused is detained in custody when a verdict of fitness is delivered.", "The court has reasonable grounds to believe the accused would become unfit if released."), ACC+COURT+ ("CC-672.1-HOSPITAL",)),
 rule("672.3", "prohibition", "the court", "The English text says that after a postponement under subsection 672.25(2), the fitness issue shall not be tried if the accused is discharged or acquitted before it is tried. The French text says the court is then dessaisi of the question. This slice records both formulations and does not decide whether their procedural effects are identical.", "it shall not be tried", ("The court postponed directing the fitness trial under subsection 672.25(2).", "The accused is discharged or acquitted before the issue is tried."), ACC+COURT),
 rule("672.31", "duty", "the court", "On a verdict that the accused is unfit, any plea made shall be set aside and any jury discharged.", "any plea that has been made shall be set aside and any jury shall be discharged", ("The verdict on trial of the issue is that the accused is unfit to stand trial.",), ACC),
 rule("672.32(1)", "permission", "the parties", "A verdict of unfit does not prevent a later trial if the accused becomes fit to stand trial.", "shall not prevent the accused from being tried subsequently where the accused becomes fit to stand trial", ("The accused was found unfit to stand trial.", "The accused subsequently becomes fit to stand trial."), ACC),
 rule("672.32(2)", "definition", "the party asserting restored fitness", "The party asserting that the accused subsequently became fit bears the burden of proving it on a balance of probabilities. The burden allocation is carried as a definition under the project convention; no separate burden kind exists.", "The burden of proof that the accused has subsequently become fit to stand trial is on the party who asserts it, and is discharged by proof on the balance of probabilities", ("A party asserts that the accused subsequently became fit to stand trial.",), ACC),
 rule("672.33(1)", "duty", "the court with jurisdiction in respect of the offence", "The court shall hold an inquiry no later than two years after an unfit verdict and every two years thereafter until acquittal under subsection (6) or trial, to decide whether sufficient evidence can then be adduced for trial.", "shall hold an inquiry, not later than two years after the verdict is rendered and every two years thereafter until the accused is acquitted pursuant to subsection (6) or tried", ("The accused was found unfit to stand trial.",), ACC+COURT),
 rule("672.33(1.1)", "power", C, "Despite subsection (1), the court may extend the inquiry period if satisfied on an application by the prosecutor or accused that extension is necessary for the proper administration of justice.", "Despite subsection (1), the court may extend the period for holding an inquiry", ("An application is made by the prosecutor or accused.", "The court is satisfied that an extension is necessary for the proper administration of justice."), ACC+COURT, overrides=({"kind": "notwithstanding", "target": "672.33(1)", "words": "Despite subsection (1)", "note": "This extension power is an express exception to subsection (1)'s two-year inquiry timing."},)),
 rule("672.33(2)", "power", C, "On the accused’s application, the court may order an inquiry at any time if the application and submitted written material give reason to doubt a prima facie case.", "On application of the accused, the court may order an inquiry under this section to be held at any time", ("The accused applies.", "The application and any written material submitted by the accused give reason to doubt there is a prima facie case against the accused."), ACC+COURT),
 rule("672.33(3)", "definition", P, "At an inquiry under this section, the prosecutor bears the burden of proving that sufficient evidence can be adduced to put the accused on trial. The burden allocation is carried as a definition under the project convention; no separate burden kind exists.", "the burden of proof that sufficient evidence can be adduced to put the accused on trial is on the prosecutor", ("An inquiry is held under section 672.33.",), ACC),
 rule("672.33(4)(a)", "duty", C, "English scope: at an inquiry, the court shall receive as evidence an affidavit containing evidence that would be admissible if its maker gave it as a witness in court. The French text instead states that an affidavit is admissible and qualifies it by its contents; this slice records the distinct wording and reserves cases turning on the difference.", "any affidavit containing evidence that would be admissible if given by the person making the affidavit as a witness in court", ("An inquiry is held under section 672.33.",), COURT),
 rule("672.33(4)(b)", "duty", C, "English scope: at an inquiry, the court shall receive as evidence a certified copy of oral testimony given at a prior inquiry or hearing before a court concerning the charged offence. The French text covers prior similar hearings or judicial proceedings concerning the offence; this slice records the broader French wording and reserves cases turning on that scope difference.", "any certified copy of the oral testimony given at a previous inquiry or hearing held before a court in respect of the offence with which the accused is charged", ("An inquiry is held under section 672.33.",), ACC+COURT),
 rule("672.33(5)", "power", C, "The court may determine how an inquiry is conducted and may follow preliminary-inquiry practices and procedures in Part XVIII if the interests of justice so require.", "The court may determine the manner in which an inquiry under this section is conducted", ("An inquiry is held under section 672.33.", "The court concludes that the interests of justice require following those practices and procedures."), COURT),
 rule("672.33(6)", "duty", C, "The English text requires acquittal on completion of the inquiry if the court is satisfied that sufficient evidence cannot be adduced to put the accused on trial. The French text requires acquittal if, at an inquiry under subsection (1), the prosecutor has not demonstrated that sufficient evidence still exists. This slice records both formulations and reserves any case turning on their distinct test or timing.", "the court shall acquit the accused", ("An inquiry under section 672.33 is complete.", "English text: the court is satisfied sufficient evidence cannot be adduced to put the accused on trial.", "French text: at an inquiry under subsection (1), the prosecutor has not demonstrated that sufficient evidence still exists to order trial."), ACC+COURT),
]

COMBINATIONS = [("CC-672.33-1.1", "672.33(1)", "notwithstanding")]
GOLDEN = [("presumption", "CC-672.22", "definition"), ("trial_direction", "CC-672.23-1", "power"),
          ("periodic_inquiry", "CC-672.33-1", "duty"), ("extension_despite", "CC-672.33-1.1", "power"),
          ("acquittal", "CC-672.33-6", "duty")]


def words(value):
    return " ".join(value.split())


def load_operating_sections(xml_path):
    root = ET.parse(xml_path).getroot()
    body = root.find("Body")
    parents = {}
    sections = {}
    for section in body.findall("Section"):
        label = section.findtext("Label")
        if label in SCOPE:
            sections[label] = section
            for parent in section.iter():
                for child in list(parent):
                    parents[child] = parent
    return sections, parents


def lean_str(value):
    return json.dumps(value, ensure_ascii=False)


def lean_name(value):
    return re.sub(r"[^A-Za-z0-9]+", "_", value).strip("_")


def render(rules):
    lines = ["-- Generated by tools/rules_cc-mental-disorder-fitness.py. Do not edit by hand.",
             "-- Claim #1435, parent stmt-1ef89170. Criminal Code ss. 672.22–672.33.",
             "import CaLaw.Rules", "", "set_option maxRecDepth 16384", "",
             f"namespace CaLaw.Rules.{MODULE}", "open CaLaw.Rules", "",
             f"def definitionIds : List String := [{', '.join(map(lean_str, sorted(DEFS)))}]", ""]
    for item in rules:
        lines += [f"def {lean_name(item['id'])} : Rule :=", f"  {{ id := {lean_str(item['id'])},",
                  f"    provision := {lean_str(item['provision'])},", f"    sectionLabel := {lean_str(item['section'])},",
                  f"    kind := .{item['kind']},", f"    actor := {lean_str(item['actor'])},", f"    statement := {lean_str(item['statement'])},",
                  f"    conditions := [{', '.join(map(lean_str, item['conditions']))}],",
                  "    overrides := [" + ", ".join(
                      "{ kind := ." + edge["kind"] + ", target := " + lean_str(edge["target"]) +
                      ", targetEncoded := " + str(edge.get("targetEncoded", False)).lower() +
                      ", words := " + lean_str(edge["words"]) + ", note := " + lean_str(edge.get("note", "")) + " }"
                      for edge in item["overrides"]
                  ) + "],",
                  f"    quote := {lean_str(item['quote'])},", f"    defLinks := [{', '.join(map(lean_str, item['defLinks']))}] }}", ""]
    names = ", ".join(lean_name(x["id"]) for x in rules)
    lines += [f"def sectionLabels : List String := [{', '.join(map(lean_str, SCOPE))}]", f"def rules : List Rule := [{names}]", "",
              "theorem ids_unique : idsUnique rules = true := by decide",
              "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
              "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
              "theorem quotes_present : quotesPresent rules = true := by decide",
              "theorem overrides_resolve : overridesResolve rules = true := by decide",
              "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide", ""]
    for i, (rid, target, kind) in enumerate(COMBINATIONS, 1):
        lines.append(f"theorem combo_{i} : edgeExists rules {lean_str(rid)} {lean_str(target)} .{kind} = true := by decide")
    for label, rid, kind in GOLDEN:
        lines.append(f"theorem golden_{label} : {lean_name(rid)}.kind = .{kind} := by decide")
    lines += ["", f"end CaLaw.Rules.{MODULE}", ""]
    LEAN.write_text("\n".join(lines), encoding="utf-8")


def main():
    sources = {lang: load_operating_sections(SOURCE / folder / "C-46.xml")
               for lang, folder in (("en", "eng/acts"), ("fr", "fra/lois"))}
    definitions = set(DEFS)
    ext = json.loads((ROOT / "results/cc-mental-disorder-definitions-rules.json").read_text())
    foundations = json.loads((ROOT / "results/cc-foundations-general-rules.json").read_text())
    available = {r["id"] for r in ext + foundations if r["kind"] == "definition"}
    if not DEFS <= available:
        raise ValueError(f"Missing definition links: {DEFS - available}")
    for item in DATA:
        if item["section"] not in SCOPE:
            raise ValueError(item["id"])
        path = item["provision"][len(item["section"]):]
        parts = re.findall(r"\(([^()]+)\)", path)
        for lang, (sections, _) in sources.items():
            node = sections[item["section"]]
            for part in parts:
                candidate = find_labelled(node, part)
                if candidate is None:
                    # French s. 672.27 consolidates the two English paragraph
                    # branches; s. 672.33(4) consolidates both evidence items.
                    if lang == "fr" and item["provision"].startswith("672.33(4)") and part in {"a", "b"}:
                        # The French subsection 4 combines both admissibility
                        # rules in one provision, unlike the English (a)/(b).
                        if node is not None:
                            break
                    else:
                        raise ValueError(f"Missing bilingual provision {item['provision']}")
                node = candidate
        en_sections, parents = sources["en"]
        packet = packet_element(en_sections[item["section"]], parents, item)
        text = words(" ".join(packet.itertext()))
        if words(item["quote"]) not in text:
            raise ValueError(f"Quote missing for {item['id']}: {item['quote']}")
        for edge in item["overrides"]:
            if words(edge["words"]) not in text:
                raise ValueError(f"Override words missing for {item['id']}: {edge['words']}")
            edge["targetEncoded"] = edge["kind"] != "deeming" and any(
                other is not item and other["provision"] == edge["target"] for other in DATA
            )
        if set(item["defLinks"]) - available:
            raise ValueError(f"Unresolved definition link: {item['id']}")
    render(DATA)
    RULE_JSON.write_text(json.dumps(DATA, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    kinds = Counter(r["kind"] for r in DATA)
    edges = [edge for item in DATA for edge in item["overrides"]]
    resolved = sum(edge["targetEncoded"] for edge in edges)
    print(f"C-46 {BLOCK}: {len(DATA)} rules {dict(sorted(kinds.items()))}; {len(edges)} edges ({resolved} resolved, {len(edges)-resolved} marked unencoded); {sum(len(r['defLinks']) for r in DATA)} definition links; {sum(len(r['conditions']) for r in DATA)} prose conditions; {len(COMBINATIONS)} combinations; {len(GOLDEN)} golden theorems")
    print("all bilingual provision, quote and section checks pass")


if __name__ == "__main__":
    main()
