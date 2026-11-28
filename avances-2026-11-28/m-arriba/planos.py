# Planos proyectivos y afines con unidades en una recta: Algoritmo H y sus hipótesis.
# PG(2,q) entero: una recta L0 con u0 unidades, todo lo demás doble.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines
from haz import pila_haz, verificar
from pistas import pila_mejor
from control_H import datos_H
out = open("planos.log", "w")
for q in [2, 3, 5, 7]:
    P, lines = pg_lines(q); L0 = lines[0]
    for u0 in [1, 2, q + 1]:
        w = {p: 2 for p in range(len(P))}; w.update({p: 1 for p in L0[:u0]})
        G = Geo(range(len(P)), lines, w); L0g = [L for L in G.lines if L == frozenset(L0)][0]
        d = datos_H(G, L0g)
        pisos, why = pila_haz(G, L0g); okA = pisos is not None and verificar(G, pisos)[0]
        v = "A"
        if not okA:
            pisos, v = pila_mejor(G, L0g)
        r = {"q": q, "u0": u0, "n": G.n, "K": G.wl(L0g), "H1": d["H1"], "H2": d["H2"], "H3": d["H3"],
             "algoritmo H": okA, "variante que sirve": v if (okA or pisos is not None) else "ninguna: " + v}
        print(json.dumps(r)); print(json.dumps(r), file=out, flush=True)
