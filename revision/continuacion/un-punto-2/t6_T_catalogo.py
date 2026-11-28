"""Teorema T en el catálogo hasta MMAX puntos y en ejemplos citados.

Uso: python3 t6_T_catalogo.py MMAX
Para cada perfil prueba todos los órdenes distintos de los rayos (hasta 720).
Si halla certificado, construye el ideal del lema 0 y lo verifica para a = 1, 2, 5.
"""
import json
import os
import pickle
import sys
import time
from collections import Counter
import rev_base as B
import t2_torres as T
import t1_lemaP as P

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", "..", ".."))


def certificado(gs0, b):
    agot = False
    for orden in B.ordenes(sorted(gs0, reverse=True), 720):
        try:
            sol = B.resolver_T(list(orden), b, limite=200_000)
        except RuntimeError:
            agot = True
            continue
        if sol is not None:
            return list(orden), sol, agot
    return None, None, agot


def main():
    mmax = int(sys.argv[1])
    d = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    res = {"perfiles": 0, "con_T": 0, "sin_T": 0, "agotados": 0, "verificados": 0, "malos": [],
           "sin_T_por_rayos_largos": Counter(), "ejemplos_sin_T_3largos": []}
    vistos = set()
    t0 = time.time()
    for m in range(4, mmax + 1):
        for big in d[m]:
            if any(len(L) == m for L in big):
                continue
            R = B.completar(m, big)
            for p in range(m):
                W, RQ = B.rectas_Q(m, R, p)
                if len(RQ) <= 1:
                    continue
                pf = P.perfil(m, R, p)
                if pf in vistos:
                    continue
                vistos.add(pf)
                res["perfiles"] += 1
                rayos, ext = B.datos(m, R, p)
                gs0 = [len(r) for r in rayos]
                b = B.bw_de([len(L) for L in ext])
                orden, sol, agot = certificado(gs0, b)
                if sol is None:
                    res["sin_T"] += 1
                    res["agotados"] += int(agot)
                    largos = sum(1 for g in gs0 if g >= 3)
                    res["sin_T_por_rayos_largos"][str(largos)] += 1
                    if largos >= 3 and len(res["ejemplos_sin_T_3largos"]) < 10:
                        res["ejemplos_sin_T_3largos"].append([m, pf])
                    continue
                res["con_T"] += 1
                ok, mot = T.probar(m, R, p, orden, sol, (1, 2, 5))
                res["verificados"] += 1
                if not ok:
                    res["malos"].append([m, pf, mot])
    # ejemplo citado: AG(2,4) más un punto del infinito, p afín
    n, R4 = B.plano_proyectivo(4)
    inf = [L for L in R4 if 16 in L and 20 in L][0]
    sub = [v for v in range(n) if v not in inf] + [sorted(inf)[0]]
    mm, RR = B.restringir(R4, sub)
    rayos, ext = B.datos(mm, RR, 0)
    gs0 = [len(r) for r in rayos]
    b = B.bw_de([len(L) for L in ext])
    orden, sol, agot = certificado(gs0, b)
    res["AG(2,4)+1inf"] = {"rayos": sorted(gs0, reverse=True),
                           "ext_largas": sorted((len(L) for L in ext if len(L) >= 3), reverse=True),
                           "con_T": sol is not None, "agotado": agot}
    res["segundos"] = round(time.time() - t0, 1)
    json.dump(res, open(os.path.join(AQUI, "t6_T_catalogo_%d.json" % mmax), "w"), indent=1)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()})


if __name__ == "__main__":
    main()
