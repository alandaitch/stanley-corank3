"""Experimento 2: busqueda adversaria de geometrias ponderadas sin pila anidada.

Para cada geometria, un ascenso de colinas sobre los pesos minimiza la
holgura = cantidad de primeros pasos (centro, composicion) que se extienden a una pila.
Holgura 0 = contraejemplo a la Conjetura A; entonces se corre el MILP.

Uso: python3 exp_adversario.py fuente cantidad pasos semilla
fuentes: pg3 (9-13 puntos de PG(2,3)), pg5 (10-13 puntos de PG(2,5)),
         cat9, cat10 (catalogo completo), pg7 (10-12 puntos de PG(2,7)).
"""
import json
import random
import sys
import time

from geom import Geo, catalogo, geo_pg_azar, hvec_subsets, pesos_azar
from pilas import Buscador, ideal_de_pila, verificar_ideal

LIM = 400000


def holgura(g, rg="any", tope=None):
    """Numero de primeros pasos que completan una pila (None si se agota el limite)."""
    b = Buscador(g, rg=rg, limite=LIM)
    Q = (1 << g.m) - 1
    cnt = 0
    try:
        for j in range(g.m):
            Qn = Q & ~(1 << j)
            fin = g.collinear(Qn)
            ws = [g.w(x) for x in g.groups(Q, j)]
            for comp in b.ordenes(ws, None, g.a[j]):
                if fin:
                    cnt += 1
                else:
                    cuts, s = [], 0
                    for w in comp[:-1]:
                        s += w
                        cuts.append(s)
                    if b.resolver(Qn, tuple(cuts), 1) is not None:
                        cnt += 1
                if tope and cnt >= tope:
                    return cnt
    except TimeoutError:
        return None
    return cnt


def geometria(fuente, rng):
    if fuente == "pg3":
        m = rng.randint(9, 13)
        return m, geo_pg_azar(m, 3, rng)
    if fuente == "pg5":
        m = rng.randint(10, 13)
        return m, geo_pg_azar(m, 5, rng)
    if fuente == "pg7":
        m = rng.randint(10, 12)
        return m, geo_pg_azar(m, 7, rng)
    if fuente.startswith("cat") and fuente[3:].isdigit() and fuente not in ("cat9", "cat10"):
        m = int(fuente[3:])
        return m, rng.choice(catalogo(m))
    if fuente == "cat9":
        return 9, rng.choice(catalogo(9))
    if fuente == "cat10":
        return 10, rng.choice(catalogo(10))
    raise ValueError(fuente)


def main():
    fuente, cant, pasos, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed)
    res = dict(fuente=fuente, semilla=seed, geometrias=0, evaluaciones=0, agotadas=0,
               minima_holgura=[], contraejemplos=[])
    t0 = time.time()
    for it in range(cant):
        m, big = geometria(fuente, rng)
        a = pesos_azar(m, rng, rng.choice(["u3", "u5", "u9", "geo", "pocos"]))
        g = Geo(m, big, a)
        cur = holgura(g, tope=200)
        res["evaluaciones"] += 1
        if cur is None:
            res["agotadas"] += 1
            continue
        res["geometrias"] += 1
        for _ in range(pasos):
            if cur == 0:
                break
            b = list(a)
            for _k in range(rng.randint(1, 2)):
                i = rng.randrange(m)
                b[i] = max(1, b[i] + rng.choice([-3, -2, -1, 1, 2, 3, 5]))
            gb = Geo(m, big, b)
            hb = holgura(gb, tope=cur + 1)
            res["evaluaciones"] += 1
            if hb is None:
                res["agotadas"] += 1
                continue
            if hb <= cur:
                a, cur = b, hb
        res["minima_holgura"].append(cur)
        if cur == 0:
            g = Geo(m, big, a)
            p = Buscador(g, limite=10 ** 8).resolver()
            res["contraejemplos"].append(dict(m=m, big=big, a=a, pila_confirmada=p))
            print("CONTRAEJEMPLO A", m, big, a, flush=True)
    res["segundos"] = round(time.time() - t0, 1)
    hist = {}
    for c in res["minima_holgura"]:
        k = c if c < 10 else "10+"
        hist[str(k)] = hist.get(str(k), 0) + 1
    res["histograma_holgura"] = hist
    del res["minima_holgura"]
    print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
