"""Conjetura de la pared (I1): intentos de refutación con buscador propio.

Uso: python3 t5_pared.py denso SEMILLA CANTIDAD   espacios densos de 11 a 14 puntos
     python3 t5_pared.py numerico SEMILLA CANTIDAD perfiles numéricos con W <= 14
     python3 t5_pared.py grandes                   planos q <= 7 y PG menos un punto
"""
import itertools
import json
import os
import random
import sys
import time
from collections import Counter
import rev_base as B
import t1_lemaP as P

AQUI = os.path.dirname(os.path.abspath(__file__))


def espacio_denso(rng, gs):
    """p = 0 y rayos gs; agrega exteriores transversales lo más largas posible."""
    t = len(gs)
    rayos, pts = [], 1
    for g in gs:
        rayos.append(list(range(pts, pts + g)))
        pts += g
    m = pts
    usados = set()
    ext = []
    for ell in range(t, 2, -1):
        fallas = 0
        while fallas < 300:
            cuales = rng.sample(range(t), ell)
            L = sorted(rng.choice(rayos[i]) for i in cuales)
            pares = set(itertools.combinations(L, 2))
            if pares & usados:
                fallas += 1
                continue
            usados |= pares
            ext.append(L)
        if rng.random() < 0.3:
            break
    grandes = [[0] + R for R in rayos if len(R) >= 2] + ext
    return m, B.completar(m, grandes)


def objetivo_perfil(W, tamanos, Wk):
    lam = Counter(tamanos)
    obj = {}
    for mu in range(2, W + 1):
        v = sum(c for s, c in lam.items() if s > mu) - (1 if Wk > mu else 0)
        if v < 0:
            return None
        if v:
            obj[mu] = v
    uno = sum(range(Wk, W)) - sum(mu * v for mu, v in obj.items())
    if uno < 0:
        return None
    obj[1] = uno
    return obj


def I1_perfil(gs, ext, limite=400_000, max_ordenes=24):
    W = sum(gs)
    tamanos = [g for g in gs if g >= 3] + list(ext)
    gsd = sorted(gs, reverse=True)
    ords = [tuple(gsd)] + [o for o in B.ordenes(gsd, max_ordenes) if o != tuple(gsd)]
    agot = False
    for orden in ords:
        for Wk in range(2, W):
            obj = objetivo_perfil(W, tamanos, Wk)
            if obj is None:
                continue
            try:
                pila = B.buscar_pila(W, B.cortes(list(orden)), obj, Wk, limite)
            except RuntimeError:
                agot = True
                continue
            if pila is not None:
                return list(orden), Wk, pila, agot
    return None, None, None, agot


def main():
    modo = sys.argv[1]
    t0 = time.time()
    res = {"modo": modo, "casos": 0, "perfiles": 0, "sin_I1": [], "agotados": [], "ideales": 0,
           "ideales_malos": [], "no_decreciente": 0, "Wk": Counter(), "max_ext": Counter()}
    vistos = set()
    if modo == "denso":
        seed, cant = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(seed)
        casos = []
        while len(casos) < cant:
            t = rng.randint(3, 7)
            W = rng.randint(10, 13)
            gs = [3, 3, 3] + [1] * (t - 3)
            while sum(gs) < W:
                gs[rng.randrange(t)] += 1
            if sum(gs) > W:
                continue
            m, R = espacio_denso(rng, gs)
            assert B.es_espacio_lineal(m, R)
            casos.append(("denso", m, R, 0))
    elif modo == "grandes":
        casos = []
        for q in (3, 4, 5, 7):
            n, R = B.plano_proyectivo(q)
            casos.append(("PG(2,%d)" % q, n, R, 0))
            m, RA = B.plano_afin(q)
            casos.append(("AG(2,%d)" % q, m, RA, 0))
            mX, RX = B.restringir(R, list(range(1, n)))
            casos.append(("PG(2,%d)-x" % q, mX, RX, 0))
            casos.append(("PG(2,%d)-x" % q, mX, RX, mX - 1))
            # AG más uno y dos puntos del infinito
            inf = [L for L in R if (q * q) in L and (q * q + q) in L][0]
            afin = [v for v in range(n) if v not in inf]
            for k in (1, 2, 3):
                sub = afin + sorted(inf)[:k]
                mm, RR = B.restringir(R, sub)
                for p in (0, mm - 1):
                    casos.append(("AG(2,%d)+%dinf" % (q, k), mm, RR, p))
    if modo in ("denso", "grandes"):
        for nombre, m, R, p in casos:
            res["casos"] += 1
            pf = P.perfil(m, R, p)
            if pf in vistos:
                continue
            vistos.add(pf)
            res["perfiles"] += 1
            res["max_ext"][str(max(pf[1]) if pf[1] else 0)] += 1
            orden, Wk, pila, agot = P.buscar_I1(m, R, p)
            if pila is None:
                (res["agotados"] if agot else res["sin_I1"]).append([nombre, m, p, pf])
                print("SIN" if not agot else "AGOT", nombre, pf, flush=True)
                continue
            res["Wk"][str(Wk)] += 1
            if list(orden) != sorted(orden, reverse=True):
                res["no_decreciente"] += 1
            pesos = (1, 2, 5) if m <= 31 else (2,)
            malos = P.verificar_P(m, R, p, orden, pila, pesos)
            res["ideales"] += len(pesos)
            if malos:
                res["ideales_malos"].append([nombre, pf, malos])
                print("MALO", nombre, pf, malos, flush=True)
            if modo == "grandes":
                print(nombre, p, pf[0], "Wk", Wk, round(time.time() - t0, 1), flush=True)
    else:
        seed, cant = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(seed)
        while res["casos"] < cant:
            t = rng.randint(3, 7)
            W = rng.randint(9, 14)
            gs = [3, 3, 3] + [1] * (t - 3)
            while sum(gs) < W:
                gs[rng.randrange(t)] += 1
            if sum(gs) > W:
                continue
            pares = sum(gs[i] * gs[j] for i in range(t) for j in range(i + 1, t))
            ext = []
            usado = 0
            while True:
                ell = rng.randint(max(3, t - 2), t) if t >= 3 else 3
                if usado + ell * (ell - 1) // 2 > pares:
                    break
                ext.append(ell)
                usado += ell * (ell - 1) // 2
                if rng.random() < 0.03:
                    break
            pf = (tuple(sorted(gs, reverse=True)), tuple(sorted(ext, reverse=True)))
            res["casos"] += 1
            if pf in vistos:
                continue
            vistos.add(pf)
            res["perfiles"] += 1
            orden, Wk, pila, agot = I1_perfil(gs, ext)
            if pila is None:
                (res["agotados"] if agot else res["sin_I1"]).append(pf)
                print("SIN" if not agot else "AGOT", pf, flush=True)
            else:
                res["Wk"][str(Wk)] += 1
                if list(orden) != sorted(orden, reverse=True):
                    res["no_decreciente"] += 1
    res["segundos"] = round(time.time() - t0, 1)
    salida = "t5_%s_%s.json" % (modo, sys.argv[2] if len(sys.argv) > 2 else "")
    json.dump(res, open(os.path.join(AQUI, salida), "w"), indent=1)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()})


if __name__ == "__main__":
    main()
