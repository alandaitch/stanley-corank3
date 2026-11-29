# Los dos contraejemplos a los sistemas de pistas, resueltos con sistemas bicolores.
# 1) PG(2,7), n=23 (revisión): sistema a mano y D' bicolor.  2) n=21 (sección 7): D' bicolor.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from haz import anidan
from arena import pila_arena
from bicolor import pila_bicolor, ESTRATEGIAS
out = open("contra_bicolor.log", "w")
def informe(nombre, G, L0):
    r = {"caso": nombre, "n": G.n, "K": G.wl(L0)}
    for e in ESTRATEGIAS:
        pisos, why = pila_bicolor(G, L0, e)
        r[e] = why if pisos is None else check_ideal(stack_ideal(pisos), target_h(G))[1]
    print(json.dumps(r)); print(json.dumps(r), file=out)
q = 7; P, lines = pg_lines(q)
pts = [0, 47, 51, 9, 29, 18, 27, 38, 53, 35, 3, 48, 22, 56, 41]; U = [0, 9, 18, 27, 29, 47, 51]
w = {p: 2 for p in pts}; w.update({u: 1 for u in U})
G = Geo(pts, restrict(pts, lines), w); L0 = [L for L in G.lines if set([0, 9, 18, 27, 29, 38, 47, 51]) <= L][0]
informe("PG(2,7) n=23", G, L0)
cad = [[7, 2, 1], [7], [1], [2, 1]]; x = 7
marca = [[1] * (x + 2)] * 3 + [[0] * (x + 2)]
sec = [L for L in G.lines if L != L0]
bO = sum(1 for L in sec if G.wl(L) % 2 == 1); bE = sum(1 for L in sec if G.wl(L) % 2 == 0)
pisos, why = pila_arena(G.n, G.wl(L0), x, cad, marca, bO, bE)
r = {"caso": "PG(2,7) n=23, sistema a mano", "motivo": why}
if pisos is not None:
    r["anida"] = all(anidan(a[1], b[1], 2) for a, b in zip(pisos, pisos[1:]))
    r["verificador"] = check_ideal(stack_ideal(pisos), target_h(G))[1]; r["pisos"] = [c for _, c in pisos]
print(json.dumps(r)); print(json.dumps(r), file=out)
d = json.load(open("contraejemplo_pistas.json"))
q = d["q"]; P, lines = pg_lines(q); idx = {tuple(p): i for i, p in enumerate(P)}
X = [idx[tuple(p)] for p in d["X"]]; L0p = [idx[tuple(p)] for p in d["L0"]]
w = {p: 2 for p in X}; w.update({p: 1 for p in L0p})
G = Geo(X + L0p, restrict(X + L0p, lines), w); L0 = [L for L in G.lines if set(L0p) <= L][0]
informe("n=21 de la seccion 7", G, L0)
