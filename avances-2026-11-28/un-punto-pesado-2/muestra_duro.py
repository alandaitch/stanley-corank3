"""Muestra del regimen duro de grandes.py: T, TX', 10.1' y criterio M en las fallas.

Uso: python3 muestra_duro.py SEMILLA N
"""
import collections
import json
import random
import sys
import time

import grandes as G
import nucleo as K
import torres_ext as X
import torres_flex as T
from cobertura import cond_101p_general
from marcas_milp import buscar_marcas, verificar_marcas


def main():
    sem, N = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(sem)
    vistos, perf = set(), []
    for nom, m, R in G.familia():
        for p in range(m):
            rayos, ext = K.perfil(m, R, p)
            if sum(1 for g in rayos if g >= 3) < 3 or (rayos, ext) in vistos:
                continue
            vistos.add((rayos, ext))
            perf.append((nom, m, R, p, rayos, ext))
    rng.shuffle(perf)
    c = collections.Counter()
    fuera = []
    for nom, m, R, p, rayos, ext in perf[:N]:
        et = [len(L) for L in R if p not in L]
        ords = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
        b = T.b_de(et)
        t_ = T.buscar(rayos, et, ords) is not None
        tx = t_ or X.buscar_mixto(rayos, et, ords, tiempo=20) is not None
        c101 = cond_101p_general(rayos, ext)
        c["perfiles"] += 1
        c["T"] += t_
        c["TX'"] += tx
        c["10.1'"] += c101
        c["TX' o 10.1'"] += (tx or c101)
        if not (tx or c101):
            mm = "?"
            if m <= 40:
                for o in ords:
                    st, f = buscar_marcas(o, b, tiempo=40)
                    if st == "si":
                        mm = "si"
                        if m <= 30:
                            ok, _ = verificar_marcas(m, R, p, o, f)
                            c["M verificado" if ok else "M mal"] += 1
                        break
                    mm = st if mm != "?" else mm
            c["fuera, M=" + mm] += 1
            fuera.append({"nom": nom, "p": p, "rayos": rayos, "ext": ext[:15], "M": mm})
        print(nom, p, rayos, "T" if t_ else ("TX'" if tx else ""), "10.1'" if c101 else "", flush=True)
    print("RESUMEN", dict(c))
    json.dump({"cuenta": dict(c), "fuera": fuera}, open("registros/muestra_duro_%d.json" % sem, "w"), default=str)


if __name__ == "__main__":
    main()
