"""Grillas m x n con n > 2m + 1 y p el punto del infinito de las rectas cortas.

Ahi fallan 10.1', T y los puentes de TP por estructura (anchos n-1 > 2m).
Decide el criterio M y, si no alcanza, I1. Uso: python3 grillas_finas.py
"""
import time

import grandes as G
import nucleo as K
import puentes as P
import torres_flex as T
from caza import decide
from cobertura import cond_101p_general
from marcas_milp import buscar_marcas, verificar_marcas

for mm, nn in [(3, 7), (3, 8), (3, 9), (3, 10), (3, 11), (4, 9), (4, 10), (4, 11)]:
    m, R = G.grilla(mm, nn, [(1, 0, 0)])
    p = mm * nn
    r, e = K.perfil(m, R, p)
    et = [len(L) for L in R if p not in L]
    ords = [tuple(sorted(r)), tuple(sorted(r, reverse=True))]
    t0 = time.time()
    c101 = cond_101p_general(r, e)
    tt = T.buscar(r, et, ords) is not None
    tp = P.buscar(r, et, ords, tiempo=60) is not None
    mres, ver = "-", ""
    if not (c101 or tt or tp):
        for o in ords:
            st, f = buscar_marcas(o, T.b_de(et), tiempo=300)
            mres = st
            if st == "si":
                ver = verificar_marcas(m, R, p, o, f, pesos_a=(1,))[1]
                break
    i1 = "-"
    if mres not in ("si", "-"):
        i1 = decide(m, R, p, tiempo=300)[0]
    print("grilla%dx%d" % (mm, nn), "rayos", r, "ext", e[:5], "10.1'", c101, "T", tt, "TP", tp,
          "M", mres, ver, "I1", i1, round(time.time() - t0, 1), flush=True)
