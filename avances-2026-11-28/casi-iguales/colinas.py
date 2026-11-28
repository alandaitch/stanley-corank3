"""Ascenso de colinas sobre los desvios e: minimiza la holgura.

Holgura en modo L: pares (recta final L, primer centro) que completan una pila.
Holgura en modo A: primeros centros que completan una pila.
Holgura 0 con busqueda completa prueba que no hay pila.
Con m >= 20 la holgura es una cota inferior por busqueda al azar (holgura_azar).
En ese caso una holgura 0 no prueba nada. Solo marca un candidato.
Uso: python3 colinas.py <blanco> <geometrias> <pasos> <semilla> <modo> [limite]
geometrias: cuantos arranques. Cada arranque toma una geometria del blanco (0 = todas).
Limites por evaluacion: nodos y segundos. Una evaluacion que los agota queda sin decidir.
"""
import json
import os
import random
import sys
import time

from buscador import Busca, holgura_L
from exp_casi import geometrias
from geometrias import AQUI
from pesos import PATRONES, con_base, desvios


SEGUNDOS = 20


def holgura_azar(m, R, a, modo, rng):
    """Cota inferior de la holgura con m >= 20: busqueda al azar, sin completitud.

    Modo L: rectas finales con pila hallada. Modo A: primeros centros con pila hallada.
    """
    from geom import Geo
    g = Geo(m, R, a)
    c = 0
    if modo == "L":
        for L in set(g.lmask):
            for _ in range(3):
                B = Busca(m, R, a, "L", None, random.Random(rng.random()), recta=L)
                B.plazo = time.time() + 0.2
                if B.buscar()[0] == "si":
                    c += 1
                    break
        return c
    for j in range(m):
        for _ in range(3):
            B = Busca(m, R, a, "A", None, random.Random(rng.random()))
            B.plazo = time.time() + 0.2
            if B.buscar(primero=j)[0] == "si":
                c += 1
                break
    return c


AZAR = random.Random(0)


def holgura(m, R, eps, modo, limite):
    a = con_base(eps)
    if m >= 20:
        return holgura_azar(m, R, a, modo, AZAR)
    if modo == "L":
        return holgura_L(m, R, a, limite, SEGUNDOS)
    B = Busca(m, R, a, "A", limite)
    B.plazo = time.time() + SEGUNDOS * 5
    return B.holgura()


def mover(eps, rng):
    e = list(eps)
    m = len(e)
    t = rng.random()
    if t < 0.4:
        e[rng.randrange(m)] = rng.randrange(1, 10**9)
    elif t < 0.7:
        i, j = rng.sample(range(m), 2)
        e[i], e[j] = e[j], e[i]
    else:
        # mover un desvio entre dos valores vecinos de otro par: cambia pocas comparaciones
        i = rng.randrange(m)
        otros = sorted(set(e) - {e[i]})
        k = rng.randrange(len(otros))
        lo = otros[k - 1] if k > 0 else 0
        e[i] = rng.randrange(lo + 1, otros[k]) if otros[k] - lo > 1 else e[i]
    if len(set(e)) < m:
        return list(eps)
    return e


def main():
    blanco, ng, pasos, sem, modo = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), \
        int(sys.argv[4]), sys.argv[5]
    limite = int(sys.argv[6]) if len(sys.argv) > 6 else 100000
    rng = random.Random(sem)
    geos = geometrias(blanco)
    if ng and ng < len(geos):
        geos = rng.sample(geos, ng)
    elif ng > len(geos):
        geos = [rng.choice(geos) for _ in range(ng)]
    res = {"blanco": blanco, "modo": modo, "pasos": pasos, "semilla": sem,
           "geometrias": len(geos), "evaluaciones": 0, "minimos": [], "ceros": [],
           "sin_decidir": 0}
    t0 = time.time()
    for gi, (m, R) in enumerate(geos):
        eps = desvios(m, R, rng, rng.choice(PATRONES))
        eps = [x % (10**9 - 1) + 1 for x in eps]
        cur = holgura(m, R, eps, modo, limite)
        res["evaluaciones"] += 1
        if cur is None:
            res["sin_decidir"] += 1
            continue
        best = (cur, eps)
        for _ in range(pasos):
            e2 = mover(eps, rng)
            h2 = holgura(m, R, e2, modo, limite)
            res["evaluaciones"] += 1
            if h2 is None:
                res["sin_decidir"] += 1
                continue
            if h2 <= cur:
                eps, cur = e2, h2
                if cur < best[0]:
                    best = (cur, eps)
            if cur == 0:
                res["ceros"].append({"m": m, "R": R, "eps": eps, "a": con_base(eps)})
                print("CERO", m, R, eps, flush=True)
                break
        res["minimos"].append({"m": m, "R": R, "holgura": best[0], "eps": best[1]})
        print(blanco, modo, gi, "holgura minima", best[0], round(time.time() - t0), flush=True)
    hs = [x["holgura"] for x in res["minimos"]]
    res["holgura_minima"] = min(hs) if hs else None
    res["segundos"] = round(time.time() - t0)
    json.dump(res, open(os.path.join(AQUI, "registros", "colinas_%s_%s_%d.json"
                                     % (blanco, modo, sem)), "w"), indent=1)
    print("resumen", blanco, modo, "evaluaciones", res["evaluaciones"], "minima",
          res["holgura_minima"], "ceros", len(res["ceros"]), "sin decidir", res["sin_decidir"])


if __name__ == "__main__":
    main()
