"""Lema S en un caso fuera de la union: B = los rayos mayores, certificado de filas de B por programa entero.

Uso: python3 caso_union_s.py ARCHIVO_JSON [INDICE [SEGUNDOS]]
Para cada corte con B = los rayos de tamano maximo (y B mas un rayo), mira la condicion de A y busca filas para B.
"""
import json
import sys
import time

import base as B
import exp_mixto_general as MG
sys.path.insert(0, B.UPP2)
from marcas_milp import buscar_marcas  # noqa: E402


def main():
    casos = json.load(open(sys.argv[1]))
    casos.sort(key=lambda d: d["m"])
    d = casos[int(sys.argv[2]) if len(sys.argv) > 2 else 0]
    segundos = int(sys.argv[3]) if len(sys.argv) > 3 else 120
    m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
    rr = sorted((L for L in R if p in L), key=len)
    exts = [L for L in R if p not in L]
    t = len(rr)
    gmax = len(rr[-1])
    s0 = min(i for i in range(t) if len(rr[i]) == gmax)
    for s in (s0, s0 - 1):
        A, Bs = rr[:s], rr[s:]
        ptsA = set(x for L in A for x in L if x != p)
        lam = [len(ptsA.intersection(L)) for L in exts]
        ca = MG.condicion_a([len(L) - 1 for L in A], [la for la in lam if la >= 2])
        b2 = {}
        for L, la in zip(exts, lam):
            for w in range(max(la, 1), len(L)):
                b2[w] = b2.get(w, 0) + 1
        ordenB = tuple([len(ptsA)] + [len(L) - 1 for L in Bs])
        t0 = time.time()
        st, filas = buscar_marcas(ordenB, b2, tiempo=segundos)
        ok = B.filas_ok(ordenB, filas, b2) if st == "si" else None
        print("%d puntos | corte s=%d | A %s: %s | tablero de B %s | filas de B: %s %s | seg %.1f" % (
            m, s, tuple(len(L) - 1 for L in A), ca, ordenB, st, ok, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
