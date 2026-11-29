# Caso (b) del Lema sigma0: fallas de la estrategia OE con L0 de masa máxima (registros de busca_contra_B.py b).
# Pregunta: ¿sirve el D' bicolor con la recta de las unidades L1 como recta terminal?
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from perfil_bicolor import pila_perfil
from bicolor import ESTRATEGIAS
from collections import Counter
st = Counter()
for f in ("busca_contra_B_b_33.log", "busca_contra_B_b_41.log"):
    for ln in open(f):
        if not ln.startswith("falla"): continue
        o = json.loads(ln[6:]); P, lines = pg_lines(o["q"])
        w = {p: 2 for p in o["puntos"]}; w.update({u: 1 for u in o["unidades"]})
        G = Geo(o["puntos"], restrict(o["puntos"], lines), w)
        L1 = [L for L in G.lines if set(o["unidades"]) <= L][0]
        K1 = G.wl(L1); sec = sorted((G.wl(L) for L in G.lines if L != L1 and G.wl(L) >= 3), reverse=True)
        st["fallas de OE con L0 maxima"] += 1
        res = {}
        for e in ESTRATEGIAS:
            pisos, why = pila_perfil(G.n, K1, sec, e)
            res[e] = pisos is not None and check_ideal(stack_ideal(pisos), target_h(G))[0]
        st["OE con terminal L1"] += res["OE"]; st["alguna con terminal L1"] += any(res.values())
        st["otras con L0 maxima: " + ",".join(o["otras"])] += 1
print(json.dumps(st)); open("caso_b_fallas.log", "w").write(json.dumps(st) + "\n")
