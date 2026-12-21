"""Criminal Code Part XXIV with section 2 dependency closure.
Drafting family: OpenAI Codex GPT-6
Reading family: OpenAI GPT-6, independent context
"""
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent.parent
EN_XML=ROOT/"src-data/laws-lois-xml/eng/acts/C-46.xml"
FR_XML=ROOT/"src-data/laws-lois-xml/fra/lois/C-46.xml"
SECTION_LABELS="2 752 752.01 752.1 753 753.01 753.02 753.1 753.2 753.3 753.4 754 755 757 758 759 760 761".split()
sections={}
for sec in ET.parse(EN_XML).iter("Section"):
    label=sec.findtext("Label")
    if label in SECTION_LABELS and label not in sections:
        sections[label]=sec

def unit(provision):
    node=sections[provision.split("(")[0]]
    for label in re.findall(r"\(([^)]+)\)",provision):
        node=next(c for c in node if c.findtext("Label")==f"({label})")
    return node

# Part XXIV, claim 1793, stmt-c1a25fc5. Section 756 was repealed.
RULES = []
providers = {
    "clerk": ("2-CLERK", "CcJuryQualificationsEmpanelling"),
    "common": ("2-CLP", "FoundationsGeneral"),
    "partner": ("2-INTIMATE-PARTNER", None),
    "prison": ("2-PRISON", None),
    "superior": ("2-SUPERIOR-CRIMINAL-COURT", None),
    "court": ("752-COURT", None), "designated": ("752-DESIGNATED", None),
    "primary": ("752-PRIMARY", None), "injury": ("752-SERIOUS", None),
    "supervision": ("752-SUPERVISION", None),
    "AG": ("2-AG", "FoundationsGeneral"), "victim": ("2-VICTIM", "FoundationsGeneral"),
    "appeal": ("2-COURT-OF-APPEAL", "CcAppealsSupremeCourt"),
    "person": ("2-PERSON", "CcAppealsSupremeCourt"),
    "prosecutor": ("2-PROSECUTOR", "CcAppealsSupremeCourt"),
    "judge": ("2-PROVINCIAL-COURT-JUDGE", "CcAppealsSupremeCourt"),
    "counsel": ("2-COUNSEL", "CcJuryQualificationsEmpanelling"),
    "offender": ("2-OFFENDER", "CcJuryPriorConvictionsJurisdiction"),
}

def text(node):
    return " ".join("".join(node.itertext()).split())

def edge(kind, target, words, note=""):
    return dict(kind=kind, target=target, words=words, note=note)

def add(p, kind, actor, statement, conditions, links="", amounts=(), edges=(), suffix="", quote=None):
    key = "CC-" + re.sub(r"\(([^)]+)\)", r"-\1", p).upper() + suffix
    RULES.append(dict(id=key, provision=p, section=p.split("(")[0], kind=kind,
        actor=actor, statement=statement, conditions=conditions,
        defLinks=["CC-"+providers[k][0] for k in links.split()],
        amounts=[[name,n,1] for name,n in amounts], overrides=list(edges),
        quote=quote or text(unit(p).find("Text")), formula=None))

def general(term, suffix, statement, links=""):
    node = next(d for d in sections["2"].iter("Definition") if text(d).startswith(term+" "))
    add("2","definition","the Act",statement,["Within the Criminal Code."],links,
        suffix="-"+suffix,quote=text(node.find("Text")))

general("intimate partner","INTIMATE-PARTNER",
    "A person’s intimate partners include current or former spouses, common-law partners and dating partners.","common person")
general("prison","PRISON",
    "Prison includes penitentiaries, common jails, public or reformatory prisons, lock-ups, guard-rooms and other places usually holding persons charged with or convicted of offences.","person")
general("superior court of criminal jurisdiction","SUPERIOR-CRIMINAL-COURT",
    "In Ontario this means the Court of Appeal or Superior Court of Justice. In Quebec it is the Superior Court. "
    "In Nova Scotia, British Columbia, Prince Edward Island and Newfoundland and Labrador it is the Court of Appeal or Supreme Court. "
    "In New Brunswick, Manitoba, Saskatchewan and Alberta it is the Court of Appeal or Court of Queen’s Bench as named in the pinned text. "
    "It is the Supreme Court in Yukon and the Northwest Territories and the Nunavut Court of Justice in Nunavut.")

court = "the court"
part = "The application is under Part XXIV."
defs = sections["752"].findall("Definition")
def branches(i):
    return [" ".join(p.itertext()).strip() for p in defs[i].findall("Paragraph")]

def define(i, name, statement, conditions, links=""):
    add("752","definition","the Act",statement,["For Part XXIV only."]+conditions,
        links, suffix="-"+name, quote=text(defs[i].find("Text")))

define(0,"COURT","Court means either the court that convicted the offender concerned by the application or a superior court of criminal jurisdiction.", [], "offender superior")
define(1,"DESIGNATED","A designated offence is a primary designated offence, a listed current or historical offence, or an attempt or conspiracy within paragraph (d).",
    ["Any one of the following alternatives suffices."]+branches(1), "primary")
define(2,"SUPERVISION","Long-term supervision means supervision ordered under 753(4), 753.01(5) or (6), 753.1(3) or 759(3)(a)(i).", [])
define(3,"PRIMARY","Primary designated offences include the specified current and historical offences and attempts or conspiracies to commit any offence in paragraphs (a) through (d).",
    ["One of these alternatives must apply, with each historical version limited as specified."]+branches(3))
define(4,"SERIOUS","A serious personal injury offence satisfies either the indictable violence or harm test in (a) or the listed offence or attempt test in (b).",
    ["The exclusions and ten-year threshold belong to (a) only."]+branches(4), "person offender partner")
RULES[-1]["amounts"]=[["paragraph (a) minimum potential imprisonment in years",10,1]]

# S.C. 2026, c. 19, ss. 96, 116 and 205(1), not a date-of-conviction test.
transition = "The triggering offence was committed on or after July 18, 2026 (S.C. 2026, c. 19, s. 116)."
notice = "As soon as feasible after guilt is found and before sentencing, the prosecutor must tell the court whether a 752.1(1) application is intended."
opinion = "In the prosecutor’s opinion the offence of which the offender was found guilty is a serious personal injury offence and the following criteria hold."
add("752.01(a)","duty","the prosecutor",notice,[transition,opinion,
    "The current offence is designated. At least two prior designated convictions each drew imprisonment of at least two years."],
    "prosecutor court offender injury designated",[("minimum previous convictions",2),("minimum years per previous conviction",2)])
add("752.01(b)","duty","the prosecutor",notice,[transition,opinion,
    "The offence was against the offender’s intimate partner or a member of either partner’s family.",
    "At least two prior convictions were each for a designated or serious personal injury offence against someone in those relationship categories."],
    "prosecutor court offender injury designated person partner",[("minimum previous convictions",2)])

for sec in ("752.1","753.01"):
    initial = sec=="752.1"
    grounds = (["The offender was convicted of a serious personal injury offence or an offence referred to in 753.1(2)(a).",
        "The court considers there are reasonable grounds to believe a dangerous or long-term offender finding under 753 or 753.1 might follow."] if initial else
        ["After a dangerous offender finding the offender was convicted of a serious personal injury offence or a 753.3(1) breach."])
    use = "753 or 753.1" if initial else "753.01(4)"
    add(sec+"(1)","duty",court,
        "Before sentence the court must order remand in writing for up to 60 days to its designated custodian who can assess or arrange expert assessment for evidence under "+use+".",
        ["The prosecutor applies."]+grounds,"court prosecutor injury person offender"+("" if initial else " supervision"),[("maximum remand days",60)])
    add(sec+"(2)","duty","the person receiving the offender on remand",
        "File the assessment report with the court within 30 days after the assessment period ends and make copies available to the prosecutor and the offender’s counsel.",
        ["Remand under "+sec+"(1)."],"person court prosecutor counsel offender",[("filing days after assessment period",30)])
    add(sec+"(3)","power",court,"The court may extend the filing period by no more than 30 days.",
        ["The prosecutor applies.","The court is satisfied there are reasonable grounds for the extension."],
        "court prosecutor",[("maximum extension days",30)])

finding = "The court must find the offender dangerous."
filed = "A Part XXIV application follows filing of the assessment report under 752.1(2)."
threat = "The court is satisfied the conviction is for a paragraph (a) serious personal injury offence and the evidence establishes a threat to other persons’ life, safety or physical or mental well-being on this basis:"
for label, ground in [
    ("i","Repetitive behaviour including the offence shows failure of restraint and a likelihood that future lack of restraint will cause others death, injury or severe psychological damage."),
    ("ii","Persistent aggression including the offence shows substantial indifference to reasonably foreseeable consequences for others."),
    ("iii","Behaviour associated with the offence is so brutal it compels the conclusion that normal standards of restraint are unlikely to inhibit future behaviour.")]:
    add("753(1)(a)("+label+")","duty",court,finding,[filed,threat,ground],"court offender injury person")
add("753(1)(b)","duty",court,finding+" The French text refers to prior conduct in sexual matters, including the conduct involved in the offence.",[filed,
    "The court is satisfied the conviction is for a paragraph (b) serious personal injury offence and conduct in any sexual matter, including the offence, shows both failure to control sexual impulses and likely injury, pain or other evil to others through future failure of control."],"court offender injury person")
add("753(1.1)","duty",court,"Presume the applicable 753(1)(a) or (b) conditions met unless rebutted on a balance of probabilities.",
    ["The court is satisfied that the present primary designated conviction merits imprisonment of two years or more and at least two earlier primary designated convictions each attracted two or more years of imprisonment."],
    "court offender primary",[("minimum prior convictions",2),("minimum appropriate years",2),("minimum prior years each",2)])
late = ["Before sentence the prosecutor told the offender of possible applications under 752.1 and 753(1) no later than six months after sentencing.",
    "At the 753(1) application within those six months it is shown that relevant evidence not reasonably available to the prosecutor at sentencing has since become available."]
add("753(2)","duty","the applicant","Apply under 753(1) before sentence unless both late-filing conditions hold.",
    ["Exception requires both of the following."]+late,"offender prosecutor",[("late application limit in months",6)])
add("753(3)","permission","the prosecutor","An assessment application under 752.1(1) may follow sentencing or the start of service of the sentence.",
    late,"prosecutor offender",edges=[edge("notwithstanding","752.1(1)","Notwithstanding subsection 752.1(1)")])
add("753(4)","duty",court,"Choose indeterminate penitentiary detention, a sentence of at least two years’ imprisonment plus long-term supervision up to ten years, or a sentence for the offence alone.",
    ["A dangerous offender finding has been made.","The choice is constrained by 753(4.1)."],"court offender supervision",
    [("minimum years imprisonment under (b)",2),("maximum supervision years under (b)",10)])
protect="adequately protect the public against murder or a serious personal injury offence by the offender."
add("753(4.1)","duty",court,"Impose indeterminate detention in a penitentiary unless the lesser-measure test is met.",
    ["The offender is found dangerous.","Exception requires the court to be satisfied by hearing evidence of a reasonable expectation that (4)(b) or (c) will "+protect],
    "court offender injury supervision")
add("753(4.2)","definition","the Act","The 753(4)(a) sentence or the 753(4)(b) sentence and order replace the original sentence for the offence.",
    ["The application follows the start of service and both 753(2)(a) and (b) apply.","The court imposes the specified disposition."],"court offender supervision")
failed = "The court does not find the offender dangerous."
add("753(5)(a)","power",court,"The court may convert the application to a long-term offender application governed by 753.1 and either make that finding or hold another hearing for it.",[failed],"court offender")
add("753(5)(b)","power",court,"Alternatively the court may sentence for the offence of conviction.",[failed],"court offender")

add("753.01(4)","permission","the prosecutor","The prosecutor may seek indeterminate penitentiary detention or a new period of long-term supervision in addition to any other sentence for the offence.",
    ["The later-conviction assessment report has been filed."],"prosecutor offender supervision")
for n, request, result, lesser in [
    (5,"indeterminate penitentiary detention","impose indeterminate penitentiary detention","a sentence for the offence with or without fresh long-term supervision"),
    (6,"a new period of long-term supervision","order a new period of long-term supervision in addition to sentence for the offence","the sentence alone")]:
    add(f"753.01({n})","duty",court,"The court must "+result+" unless the protection exception applies.",
        ["The 753.01(4) application seeks "+request+".",
         "Exception requires the court to be satisfied by hearing evidence of a reasonable expectation that "+lesser+" will "+protect],
        "court offender injury supervision")
add("753.02","definition","the Act","Treat the victim’s evidence from the 753(1) hearing as also given at any 753(5)(a), 753.01(5) or (6) hearing concerning that offender.",
    ["The witness is a victim of an offence for which that offender was convicted."],"victim offender",
    edges=[edge("deeming","victim evidence at subsequent specified hearings","is deemed also to have been given")])

add("753.1(1)","power",court,"The court may find the offender to be a long-term offender.",
    [filed,"The court is satisfied that imprisonment of at least two years would be appropriate for the conviction, the reoffending risk is substantial and eventual community control of that risk is reasonably possible."],
    "court offender",[("minimum appropriate years",2)])
risk = "The court must be satisfied there is a substantial risk of reoffending."
predicate = "Conviction of a listed offence or serious sexual conduct in another offence of conviction. The exact alternatives are "+text(unit("753.1(2)(a)").find("Text"))
for label,reason in [
    ("i","Repetitive behaviour including the offence shows a likelihood of causing others death, injury or severe psychological damage."),
    ("ii","Conduct in any sexual matter, including the offence, shows likely future injury, pain or other evil to others through similar offences. The French text says de ce fait without expressly specifying similar offences.")]:
    add("753.1(2)(b)("+label+")","duty",court,risk,[predicate,reason],"court offender person")
long_finding="The court finds the offender to be a long-term offender."
add("753.1(3)(a)","duty",court,"Sentence for the offence to at least two years’ imprisonment.",[long_finding,"The 753.1(3.1) exception does not apply."],"court offender",[("minimum imprisonment years",2)])
add("753.1(3)(b)","duty",court,"Order long-term supervision for no more than ten years.",[long_finding,"The limits in 755 apply."],"court offender supervision",[("maximum supervision years",10)])
add("753.1(3.1)","prohibition",court,"The court cannot impose a 753.1(3)(a) sentence. The existing sentence stands despite the long-term finding.",
    [long_finding,"The application came after service began in a case meeting both 753(2)(a) and (b).","The court converted the application under 753(5)(a)."],
    "court offender",edges=[edge("exception","753.1(3)(a)","may not impose a sentence under paragraph (3)(a)")])
add("753.1(6)","duty",court,"Sentence for the offence of conviction.",["The court does not find the offender to be a long-term offender."],"court offender")

add("753.2(1)","duty","the authority supervising the offender","Community supervision must follow the Corrections and Conditional Release Act.",
    ["The offender is subject to long-term supervision.","The offender has completed the predicate sentence and all other sentences of imprisonment for convictions before or after that conviction."],
    "offender supervision",edges=[edge("subjectTo","753.2(2)","Subject to subsection (2)")])
add("753.2(2)","duty","the offender","Serve any non-imprisonment sentence concurrently with long-term supervision.",
    ["The offender is covered by 753.2(1).","The sentence does not require imprisonment."],"offender supervision")
add("753.2(3)","permission","the offender required to be supervised, a Parole Board of Canada member or the offender’s Board-approved parole supervisor",
    "Apply to a superior court of criminal jurisdiction to reduce or terminate long-term supervision.",
    ["The ground is that the offender no longer presents a substantial risk of reoffending and thereby being a danger to the community.",
     "Only the parole supervisor defined by Corrections and Conditional Release Act 99(1) needs Board approval to apply."],"offender supervision superior")
add("753.2(3)","duty","the applicant","The applicant bears the burden of proving the absence of that substantial risk and consequent danger.",
    ["A reduction or termination application is made under 753.2(3)."],"offender supervision superior",suffix="-ONUS")
add("753.2(4)","duty","the applicant","Notify the Attorney General when making the application.",
    ["The application is under 753.2(3)."],"AG supervision")
breach="The offender fails or refuses to comply with long-term supervision without reasonable excuse."
add("753.3(1)","prohibition","the offender","Failure or refusal to comply with long-term supervision without reasonable excuse is an offence.",[breach],"offender supervision")
add("753.3(1)(a)","penalty","the offender","On indictment the maximum prison term is ten years.",[breach,"Indictable route."],"offender supervision",[("maximum imprisonment years",10)])
add("753.3(1)(b)","penalty","the offender","The breach is alternatively punishable on summary conviction.",[breach,"Summary route."],"offender supervision")
venue="The accused is charged under 753.3(1)."
add("753.3(2)","power","a court with jurisdiction to try the breach","Try and punish in the place of alleged commission or where the accused is found, arrested or in custody.",
    [venue],"supervision")
add("753.3(2)","prohibition","the person instituting proceedings","Proceedings in that other place cannot begin without the consent of the Attorney General of that province.",
    [venue,"The place of discovery, arrest or custody lies outside the province of alleged commission."],"AG supervision",
    suffix="-CONSENT",quote="no proceedings in respect of that offence shall be instituted in that place without the consent of the Attorney General of that province.")
new=["The offender under long-term supervision commits one or more offences under this or another Act.","A court imposes imprisonment for the new offence or offences."]
add("753.4(1)","applicationGate","the Act","Supervision is interrupted until all sentences are served unless the court orders its termination.",new,"court offender supervision")
add("753.4(2)","power","the sentencing court","The court imposing imprisonment may shorten the supervision period.",new,"court offender supervision")

add("754(1)","prohibition",court,"Except for assessment remand, the court may not hear a Part XXIV application unless all three safeguards are met.",
    [part,"The Attorney General of the province of trial consented before or after application.",
     "After applying the prosecutor gave the offender at least seven days’ notice (French: sept jours francs) stating the basis.",
     "A copy was filed with the court clerk or provincial court judge as appropriate."],
    "court AG offender prosecutor judge clerk",[("minimum clear notice days",7)])
add("754(2)","duty",court,"The court must hear and decide the application without a jury.",[part],"court")
add("754(3)","exemption","the party otherwise required to prove the allegations","No proof is needed for the allegations admitted by the offender.",
    [part,"The admissions concern allegations in the 754(1)(b) notice."],"offender")
add("754(4)","definition","the Act","Production proves the Attorney General’s nomination or consent without proof of signature or the apparent signer’s official character.",
    ["The document purports to contain a nomination or consent available to the Attorney General under this Part and to bear that official’s signature.","No contrary evidence appears."],"AG person")
add("755(1)","prohibition",court,"Do not order long-term supervision for an offender sentenced to life imprisonment.",
    ["The offender has been sentenced to life imprisonment."],"court offender supervision")
add("755(2)","prohibition","the Act","Long-term supervision periods applying to an offender at any one time cannot total more than ten years.",
    ["Aggregate all periods to which the offender is then subject."],"offender supervision",[("aggregate maximum years",10)])
add("757","saving","the offender","The offender’s right to tender evidence of character and repute is preserved.",["Evidence under section 757 is in issue."],"offender court",
    edges=[edge("exception","the offender’s right to tender character and repute evidence",
                "Without prejudice to the right of the offender to tender evidence as to their character and repute",
                "The court’s evidentiary discretion preserves this right.")])
add("757","power",court,"The court may receive character and repute evidence if it sees fit, preserving the offender’s own right to tender it.",
    ["The issue is dangerous or long-term offender status, or a sentence or order under this Part."],"court offender",suffix="-ADMIT")
hearing="A Part XXIV application is being heard."
add("758(1)","duty","the offender","The offender must attend the hearing.",[hearing,"Subject to the exceptions under 758(2)."],"offender court prison person")
add("758(1)(a)","power",court,"The court may order the custodian in writing to bring the accused before it.",
    [hearing,"The offender is confined in prison at hearing time."],"court offender person prison")
add("758(1)(b)","duty",court,"Issue a summons or warrant compelling attendance. Apply the corresponding Part XVI provisions with necessary adaptations.",
    [hearing,"The offender is not confined in prison at hearing time."],"court offender prison")
for label,statement,condition in [
    ("a","The court may remove and keep the offender out of court.","Misconduct interrupts proceedings so continuation in the offender’s presence would be infeasible."),
    ("b","The court may permit absence for all or part of the hearing.","The court sets such conditions as it considers proper.")]:
    add("758(2)("+label+")","power",court,statement,[hearing,condition],"court offender",
        edges=[edge("notwithstanding","758(1)","Notwithstanding subsection (1)")])

add("759(1)","permission","the offender","Appeal a Part XXIV decision to the court of appeal on law, fact or mixed law and fact.",
    ["The offender was found dangerous or a long-term offender."],"offender appeal")
add("759(2)","permission","the Attorney General","Appeal to the court of appeal on any ground of law.",["A Part XXIV decision is challenged."],"AG appeal")
appeal="An appeal under 759 is before the court of appeal."
for p,result in [
    ("759(3)(a)(i)","Allow the appeal and find for or against dangerous or long-term status, or impose a sentence or order available to the trial court under this Part."),
    ("759(3)(a)(ii)","Allow the appeal and order a new hearing with any directions considered appropriate."),
    ("759(3)(b)","Dismiss the appeal.")]:
    add(p,"power","the court of appeal",result,[appeal],"appeal"+(" court offender supervision" if p.endswith("(i)") else ""))
add("759(4)","definition","the Act","The appellate decision has the force and effect of a trial court decision.",[appeal,"The appellate court decides."],"appeal court",
    edges=[edge("deeming","force and effect of appellate decision","as if it were a decision of the trial court")])
add("759(6)","definition","the Act","The appellate sentence is treated as starting when the convicting court sentenced the offender.",
    ["The court of appeal imposes a sentence under this section."],"appeal court offender",
    edges=[edge("notwithstanding","719(1)","Notwithstanding subsection 719(1)","The target is in SentencingProcedureCommencement."),
           edge("deeming","commencement of appellate sentence","shall be deemed to have commenced")])
add("759(7)","applicationGate","the court of appeal and parties","Apply Part XXI appeal procedures with the adaptations required by the circumstances.",[appeal],"appeal")
add("760","duty",court,"Order transmission to the Correctional Service of Canada for information of copies of all reports and testimony of psychiatrists, psychologists, criminologists and other experts, any court observations on the reasons, and the trial transcript (French: notes sténographiques).",
    ["The court finds the offender dangerous or a long-term offender."],"court offender")
for n,timing in [(1,"as soon as possible after seven years from entry into custody and no later than two years after each previous review"),(2,"at least once each year")]:
    add(f"761({n})","duty","the Parole Board of Canada",
        "Review the person’s condition, history and circumstances "+timing+" to determine whether to grant parole under Part II of the Corrections and Conditional Release Act and on what conditions.",
        ["The person is in custody under an indeterminate penitentiary detention sentence."]+
        (["The sentence was imposed before October 15, 1977."] if n==2 else []),"person",
        [("years from custody to first review threshold",7),("maximum years between reviews",2)] if n==1 else [("minimum reviews each year",1)],
        [edge("subjectTo","761(2)","Subject to subsection (2)")] if n==1 else [])

provisions = {r["provision"] for r in RULES}
for rule in RULES:
    for ov in rule["overrides"]:
        ov["targetEncoded"] = ov["kind"] != "deeming" and ov["target"] in provisions
EXPECTED_EN_SHA256="acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518"
EXPECTED_FR_SHA256="b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679"
def verify_source_pins():
    for path,expected in [(EN_XML,EXPECTED_EN_SHA256),(FR_XML,EXPECTED_FR_SHA256)]:
        assert hashlib.sha256(path.read_bytes().replace(b"\r\n",b"\n")).hexdigest()==expected,path
    bodies={s:" ".join(" ".join("".join(c.itertext()).split()) for c in node
        if c.tag not in ("HistoricalNote","MarginalNote","Label")) for s,node in sections.items()}
    for r in RULES:
        assert r["quote"] in bodies[r["section"]],(r["id"],r["quote"])


        for ov in r["overrides"]:
            assert ov["words"] in bodies[r["section"]], (r["id"],ov)
    assert set(SECTION_LABELS) == set(sections) == {r["section"] for r in RULES}
    assert len(RULES)==len({r["id"] for r in RULES})

def lean_name(rule_id: str) -> str:
    return "rule_" + rule_id.replace("-", "_").replace(".", "p")



DEFINITION_PROVIDER_REFS = [
    (module+"." if module else "")+lean_name("CC-"+suffix)+".id"
    for suffix,module in providers.values()
]

def lean_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def lean_str_list(items: list[str]) -> str:
    if not items:
        return "[]"
    return "[" + ", ".join(lean_str(x) for x in items) + "]"


def lean_amounts(items: list[list]) -> str:
    if not items:
        return "[]"
    parts = []
    for name, num, den in items:
        if den == 1:
            parts.append(f"({lean_str(name)}, Amount.ofInt {num})")
        else:
            parts.append(f"({lean_str(name)}, ⟨{num}, {den}⟩)")
    return "[" + ", ".join(parts) + "]"


def lean_overrides(items: list[dict]) -> str:
    if not items:
        return "[]"
    parts = []
    for ov in items:
        parts.append(
            "{ "
            f"kind := .{ov['kind']}, "
            f"target := {lean_str(ov['target'])}, "
            f"targetEncoded := {'true' if ov['targetEncoded'] else 'false'}, "
            f"words := {lean_str(ov['words'])}, "
            f"note := {lean_str(ov['note'])} "
            "}"
        )
    return "[" + ", ".join(parts) + "]"


def build_lean() -> str:
    lines = [
        "-- Generated by tools/rules_cc-dangerous-offenders.py. Do not edit by hand.",
        "-- Criminal Code Part XXIV, ss. 752-761 (pinned XML 2026-07-18 / current-date 2026-07-21;",
        "-- EN LF sha256:acfbc183b0281f0e; FR LF sha256:b55a7f16c667b5fb).",
        "-- Claim #1793 (parent #975), statement hash stmt-c1a25fc5.",
        "import CaLaw.Rules",
        "import CaLaw.Rules.FoundationsGeneral",
        "import CaLaw.Rules.CcJuryPriorConvictionsJurisdiction",
        "",
        "set_option maxRecDepth 16384",
        "",
        "namespace CaLaw.Rules.CcDangerousOffenders",
        "open CaLaw.Rules",
        "",
    ]

    rule_names = []
    for r in RULES:
        name = lean_name(r["id"])
        rule_names.append(name)
        lines.append(f"def {name} : Rule :=")
        lines.append(f"  {{ id := {lean_str(r['id'])},")
        lines.append(f"    provision := {lean_str(r['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(r['section'])},")
        lines.append(f"    kind := .{r['kind']},")
        lines.append(f"    actor := {lean_str(r['actor'])},")
        lines.append(f"    statement := {lean_str(r['statement'])},")
        lines.append(f"    conditions := {lean_str_list(r['conditions'])},")
        lines.append(f"    amounts := {lean_amounts(r['amounts'])},")
        lines.append(f"    overrides := {lean_overrides(r['overrides'])},")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append(f"    defLinks := {lean_str_list(r['defLinks'])} }}")
        lines.append("")

    lines.append(f"def sectionLabels : List String := {lean_str_list(SECTION_LABELS)}")
    lines.append(f"def definitionIds : List String := [{', '.join(DEFINITION_PROVIDER_REFS)}]")
    lines.append(f"def rules : List Rule := [{', '.join(rule_names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append("theorem sections_exist : sectionsExist sectionLabels rules = true := by decide")
    lines.append("theorem provisions_match_sections : provisionsMatchSections rules = true := by decide")
    lines.append("theorem quotes_present : quotesPresent rules = true := by decide")
    lines.append("theorem overrides_resolve : overridesResolve rules = true := by decide")
    lines.append("theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide")
    lines.append("")




    lines.append("theorem late_application_and_review_edges :")
    lines.append('  rule_CC_753_3.overrides.map (·.target) = ["752.1(1)"] ∧')
    lines.append('  rule_CC_761_1.overrides.map (·.target) = ["761(2)"] := by decide')
    lines.append("theorem distinct_notice_routes :")
    lines.append('  rule_CC_752p01_A.amounts.length = 2 ∧ rule_CC_752p01_B.amounts.length = 1 ∧')
    lines.append('  rule_CC_752p01_A.defLinks.contains rule_CC_752_SERIOUS.id = true ∧')
    lines.append('  rule_CC_752p01_B.defLinks.contains rule_CC_752_SERIOUS.id = true := by decide')
    lines.append("end CaLaw.Rules.CcDangerousOffenders")
    lines.append("")
    return "\n".join(lines)

def main():
    verify_source_pins()
    (ROOT/"CaLaw/Rules/CcDangerousOffenders.lean").write_text(build_lean(),encoding="utf-8",newline="\n")
    keys=["id","provision","section","kind","actor","statement","conditions","overrides","quote","defLinks","amounts","formula"]
    (ROOT/"results/cc-dangerous-offenders-rules.json").write_text(
        json.dumps([{k:r[k] for k in keys} for r in RULES],indent=2,ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")
    print(f"cc-dangerous-offenders: {len(RULES)} rules, {sum(len(r['overrides']) for r in RULES)} edges; all quote, override-words and section checks pass")

if __name__ == "__main__":
    main()
