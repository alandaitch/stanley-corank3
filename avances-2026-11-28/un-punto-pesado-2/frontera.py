"""Frontera: rayos largos y exteriores cortas, donde fallan 10.1' y las torres.

Espacios: p en PG(2,q), q en {4,5,7,8,9}; se conservan solo t rayos (3 <= t <= 6)
con muchos puntos cada uno. Las exteriores tienen a lo sumo t puntos.
Para cada perfil nuevo: 10.1', T, TX'. Si ninguno aplica, decide I1
(busqueda exacta y despues programacion entera) y verifica el ideal.
Uso: python3 frontera.py SEMILLA N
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
from caza import decide
from cobertura import cond_101p_general
from milp_i1 import verificar_i1_comps


def espacio(rng):
    q = rng.choice([4, 5, 7, 8, 9])
    pts, R = G.pg(q)
    M = len(pts)
    p = rng.randrange(M)
    por_p = [L for L in R if p in L]
    t = rng.randint(3, min(6, len(por_p)))
    sub = {p}
    for L in rng.sample(por_p, t):
        otros = [x for x in L if x != p]
        lo = max(2, len(otros) // 2)
        sub.update(rng.sample(otros, rng.randint(lo, len(otros))))
    sub = sorted(sub)
    m, R2 = G.restringir(M, R, sub)
    return "PG(2,%d)t%d[%d]" % (q, t, m), m, R2, sub.index(p)


def main():
    sem, N = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(sem)
    c = collections.Counter()
    vistos = set()
    fuera = []
    for _ in range(N):
        nom, m, R, p = espacio(rng)
        if not G.no_colineal(m, R):
            continue
        rayos, ext = K.perfil(m, R, p)
        if (rayos, ext) in vistos:
            continue
        vistos.add((rayos, ext))
        c["perfiles"] += 1
        if cond_101p_general(rayos, ext):
            c["10.1'"] += 1
            continue
        et = [len(L) for L in R if p not in L]
        ords = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
        if T.buscar(rayos, et, ords):
            c["T"] += 1
            continue
        if X.buscar_mixto(rayos, et, ords, tiempo=20):
            c["TX'"] += 1
            continue
        t0 = time.time()
        est, cert, via = decide(m, R, p, tiempo=120)
        c["fuera; I1=" + est] += 1
        d = {"nom": nom, "p": p, "rayos": rayos, "ext": ext, "I1": est, "via": via}
        if est == "si" and m <= 40:
            ok, _ = verificar_i1_comps(m, R, p, cert, pesos_a=(1, 4))
            c["I1 verificado" if ok else "I1 mal"] += 1
        if est != "si":
            d["rectas"] = [L for L in R if len(L) >= 3]
            print("ATENCION", nom, p, rayos, est, flush=True)
        fuera.append(d)
        print(nom, p, rayos, "fuera", est, via, round(time.time() - t0, 1), flush=True)
    print("RESUMEN", dict(c))
    json.dump({"cuenta": dict(c), "fuera": fuera}, open("registros/frontera_%d.json" % sem, "w"),
              default=str)


if __name__ == "__main__":
    main()
