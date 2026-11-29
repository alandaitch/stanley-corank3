"""Grillas reales m x n con puntos del infinito: el borde donde fallan 10.1' y las torres.

Para cada grilla y cada punto del infinito p: 10.1', T, TX'; despues TP (puentes), criterio M e I1.
Uso: python3 grillas_frontera.py MMAX NMAX
"""
import itertools
import json
import sys
import time

import grandes as G
import nucleo as K
import torres_ext as X
import puentes as P
import torres_flex as T
from caza import decide
from cobertura import cond_101p_general, es_haz
from marcas_milp import buscar_marcas, verificar_marcas


def main():
    mmax, nmax = int(sys.argv[1]), int(sys.argv[2])
    dirs = [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 0), (1, 2, 0), (2, 1, 0)]
    vistos = set()
    res = {"perfiles": 0, "10.1'": 0, "T/TX'": 0, "TP": 0, "TP verificado": 0, "M": 0, "I1": 0, "abiertos": []}
    for m in range(3, mmax + 1):
        for n in range(m, nmax + 1):
            for c in range(1, 4):
                for inf in itertools.combinations(dirs[:4], c):
                    mm, R = G.grilla(m, n, inf)
                    for p in range(m * n, mm):  # solo puntos del infinito
                        r, e = K.perfil(mm, R, p)
                        if (r, e) in vistos or es_haz(r, e):
                            continue
                        vistos.add((r, e))
                        res["perfiles"] += 1
                        if cond_101p_general(r, e):
                            res["10.1'"] += 1
                            continue
                        et = [len(L) for L in R if p not in L]
                        ords = [tuple(sorted(r)), tuple(sorted(r, reverse=True))]
                        if T.buscar(r, et, ords) or X.buscar_mixto(r, et, ords, tiempo=20):
                            res["T/TX'"] += 1
                            continue
                        t0 = time.time()
                        sp = P.buscar(r, et, ords, tiempo=60)
                        if sp:
                            res["TP"] += 1
                            if mm <= 45:
                                res["TP verificado"] += P.verificar(mm, R, p, *sp, pesos_a=(1,))[0]
                            print("TP", m, n, inf, r, round(time.time() - t0, 1), flush=True)
                            continue
                        b = T.b_de(et)
                        ok = False
                        for o in ords:
                            st, f = buscar_marcas(o, b, tiempo=120)
                            if st == "si":
                                ver = verificar_marcas(mm, R, p, o, f, pesos_a=(1,))[1] if mm <= 50 else "sin verificar"
                                res["M"] += 1
                                ok = True
                                print("M", m, n, inf, r, e[:6], ver, round(time.time() - t0, 1), flush=True)
                                break
                        if ok:
                            continue
                        est = decide(mm, R, p, tiempo=120)[0]
                        if est == "si":
                            res["I1"] += 1
                            print("I1", m, n, inf, r, flush=True)
                        else:
                            res["abiertos"].append({"m": m, "n": n, "inf": inf, "p": p, "rayos": r, "est": est})
                            print("ATENCION", m, n, inf, r, est, flush=True)
    print("RESUMEN", {k: (v if isinstance(v, int) else len(v)) for k, v in res.items()})
    json.dump(res, open("registros/grillas_frontera_%d_%d.json" % (mmax, nmax), "w"), default=str)


if __name__ == "__main__":
    main()
