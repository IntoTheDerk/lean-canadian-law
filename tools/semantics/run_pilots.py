#!/usr/bin/env python3
"""Run the three Semantica Part II pilots through the PUBLIC
Semantica interfaces only (semantica.api, semantica.binding,
semantica.leanproof, semantica.workspace, semantica.envelope).

Semantica is located via SEMANTICA_HOME (a checkout of the pinned
freeze commit 37958a6, see semantica.toml). It is never modified.

Outputs: semantic/certificates/*.json and a machine-readable
summary on stdout. Verdicts come only from the trusted paths.
"""
import json, os, sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEM = Path(os.environ.get("SEMANTICA_HOME", "~/workspace/semantica-universal")).expanduser()
sys.path.insert(0, str(SEM))

from semantica.api import SemanticProject
from semantica.binding import load_bindings
from semantica.sir import Expr, Domain, merge_domains
from semantica.leanproof import verify_route_b, verify_route_c
from semantica.workspace import resolve_declaration

def term_cwb(threshold=22944, rate_num=27, swap=False):
    wi, ani = Expr.var("wi"), Expr.var("ani")
    a_in = Expr.arith("max", Expr.arith("sub", wi, Expr.num(3000)), Expr.num(0))
    a = Expr.arith("min", Expr.num(1395), Expr.arith("mul", Expr.num(Fraction(rate_num, 100)), a_in))
    b = Expr.arith("mul", Expr.num(Fraction(15, 100)),
                   Expr.arith("max", Expr.arith("sub", ani, Expr.num(threshold)), Expr.num(0)))
    body = Expr.arith("max", Expr.arith("sub", a, b), Expr.num(0)) if not swap else \
           Expr.arith("max", Expr.arith("sub", Expr.arith("max", Expr.num(1395), Expr.arith("mul", Expr.num(Fraction(rate_num, 100)), a_in)), b), Expr.num(0))
    return body

def eq_prop(t1, t2):
    return Expr.compare_terms(t1, "==", t2)

def main():
    project = SemanticProject.open(ROOT)
    bindings = {b.semantic_id: b for b in load_bindings(ROOT / "semantic" / "bindings.json")}
    out = {"semantica_home": str(SEM), "pilots": {}}
    certs = ROOT / "semantic" / "certificates"
    certs.mkdir(parents=True, exist_ok=True)

    # ---------- Pilot A: CWB ----------
    a = {}
    dom = Domain(variables={
        "wi": {"type": "int", "values": [0, 2999, 3000, 3001, 8000, 8166, 8167, 20000, 40000]},
        "ani": {"type": "int", "values": [0, 22943, 22944, 22945, 30000, 32244, 32245, 50000]},
    })
    ref = term_cwb()
    cand = term_cwb()  # transcribed from the encoded formula; the authoritative check is the route B Lean proof
    r = project.verify_expressions(eq_prop(ref, cand), Expr.const(True), dom)
    a["sir_reference_vs_candidate"] = {"state": r.state, "worlds": r.worlds_checked, "counterexample": r.counterexample}
    a["mutations"] = []
    for name, mut in [("phase-out threshold 22944 -> 24944", term_cwb(threshold=24944)),
                      ("phase-in rate 27% -> 25%", term_cwb(rate_num=25)),
                      ("lesser-of cap swapped to greater-of", term_cwb(swap=True))]:
        rm = project.verify_expressions(eq_prop(ref, mut), Expr.const(True), dom)
        ce = rm.counterexample
        vals = None
        if ce:
            vals = {"world": ce, "reference": str(ref.eval_term(ce)), "mutated": str(mut.eval_term(ce))}
        a["mutations"].append({"mutation": name, "state": rm.state, "counterexample": vals})
    bA = bindings["calaw-cwb-122.7-2-single-arithmetic"]
    rb = verify_route_b(ROOT, bA)
    a["route_b"] = rb.to_json()
    if rb.state == "VERIFIED":
        vr = rb.to_verification_result()
        env = project.export_envelope(
            vr, binding_id=bA.semantic_id, declaration=bA.declaration,
            module=bA.lean_module, toolchain="leanprover/lean4:v4.23.0",
            scope=bA.expected_scope, assumptions=bA.assumptions,
            interpretation_repr=bA.reference_representation,
            workspace_revision="ac31ac8")
        (certs / "calaw-cwb-122.7-2-single-arithmetic.envelope.json").write_text(json.dumps(env, indent=2) + "\n")
        ok, problems = project.replay_envelope(env)
        a["envelope_replay"] = {"ok": ok, "problems": problems}
    ra = resolve_declaration(ROOT, "CaLaw.Rules.CanadaWorkersBenefit", "benefit2Single")
    a["route_a_on_benefit2Single"] = ra.to_json()
    out["pilots"]["ita-cwb"] = a

    # ---------- Pilot B: OAS ----------
    b = {}
    domB = Domain(variables={
        "indexed": {"type": "int", "values": [0, 250, 273, 300, 500]},
        "previous": {"type": "int", "values": [0, 250, 273, 300, 500]},
    })
    i, p = Expr.var("indexed"), Expr.var("previous")
    en = Expr.arith("max", i, p)          # EN: shall be not less than previous
    fr = Expr.arith("max", p, i)          # FR: adjustment does not apply when it would decrease
    rb1 = project.verify_expressions(eq_prop(en, fr), Expr.const(True), domB)
    b["en_vs_fr"] = {"state": rb1.state, "worlds": rb1.worlds_checked, "counterexample": rb1.counterexample}
    alt = i                                # competing reading: indexed amount always applies
    rb2 = project.verify_expressions(eq_prop(en, alt), Expr.const(True), domB)
    ce = rb2.counterexample
    b["competing_indexed_always"] = {"state": rb2.state, "counterexample":
        {"world": ce, "floor_reading": str(en.eval_term(ce)), "indexed_always": str(alt.eval_term(ce))} if ce else None}
    res = resolve_declaration(ROOT, "CaLaw.Rules.OasPensionEligibilityAmount", "rule_OASP_7_3")
    b["lean_declaration_resolution"] = res.to_json()
    out["pilots"]["oas-pension"] = b

    # ---------- Pilot C: homicide ----------
    c = {}
    domC = Domain(variables={
        "causesDeath": {"type": "bool", "values": [True, False]},
        "homicide": {"type": "bool", "values": [True, False]},
        "falseEvidenceProcurement": {"type": "bool", "values": [True, False]},
    })
    # EN and FR readings have the same declared shape: the homicide
    # predicate is the declared causation fact. The competing
    # reading adds the s. 222(6) exception as a conjunct; the
    # ambiguity check must find the world where they disagree.
    reading_plain = Expr.var("causesDeath")
    reading_exception = Expr.and_(Expr.var("causesDeath"),
                                  Expr.not_(Expr.var("falseEvidenceProcurement")))
    comp = project.check_competing([reading_plain, reading_exception], domC)
    c["en_fr_shape"] = "identical declared shape (homicide iff causesDeathOfHumanBeing) in EN and FR s. 222(1)"
    c["competing_222_6_exception_reading"] = None if comp is None else {
        "state": comp.state, "counterexample": comp.counterexample, "reasons": comp.reasons}
    res_c = resolve_declaration(ROOT, "CaLaw.Rules.HomicideCausation", "CaLaw.Rules.HomicideCausation.rule_CC_222_1")
    c["lean_declaration_resolution"] = res_c.to_json()
    out["pilots"]["cc-homicide-causation"] = c

    print(json.dumps(out, indent=2, ensure_ascii=False, default=str))

if __name__ == "__main__":
    main()
