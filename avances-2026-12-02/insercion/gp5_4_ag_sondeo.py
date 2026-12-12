"""gp5_4_ag_sondeo: sondeo al azar. ¿Existe pila en 1 eje con (P1)?

Trabajo de una IA. Ningún humano revisó este código.
Para cada instancia: geometría al azar (|L| <= 6), pesos al azar.
Reporta: subcaso de L4 para el cuadrángulo (H se calcula en L de N - e,
donde los h_i son libres), existencia de pila para N - e y para N,
y la forma de las pilas de N (posición de e, primer borrado).
Uso: python3 gp5_4_ag_sondeo.py SEMILLA CANTIDAD MAXPESO
"""
import random
import sys
import time
from collections import Counter
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_buscar import search


def rand_geo(rng, maxL=6):
    while True:
        pres = {x for x in ("A", "B", "C", "h1", "h2", "h3", "h4") if rng.random() < 0.5}
        nf = rng.randint(0, 2)
        if 2 <= len(pres) + nf <= maxL:
            return Geo(pres, nf)


def subcase(geo, a):
    mu = min(a[r] for r in QUAD)
    H = [u for u in geo.L if a[u] >= mu]
    return "2a" if len(H) <= 1 else "2c"


def main():
    seed, cnt, mx = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    stats = Counter()
    t0 = time.time()
    for it in range(cnt):
        g = rand_geo(rng)
        a = {p: rng.randint(1, mx) for p in g.points}
        g0 = Geo_from(g)  # en N - e los h_i presentes son puntos libres de L
        sc = subcase(g0, a)
        r0 = bool(search(g0, a))
        res = search(g, a, first=False)
        epos = Counter(s.index("e") for s, _ in res)
        stats[(sc, r0, bool(res))] += 1
        if not res:
            print("SIN PILA N:", sc, "N-e:", r0, sorted(g.present), a, flush=True)
        else:
            heav = max(a[r] for r in QUAD)
            efirst_heavy = any(s[0] == "e" and a[s[1]] == heav for s, _ in res)
            stats[("e primero y luego el más pesado", sc, efirst_heavy)] += 1
            stats[("e en posiciones", sc, tuple(sorted(epos)))] += 1
    for k, v in sorted(stats.items(), key=str):
        print(k, v)
    print("tiempo", round(time.time() - t0, 1))


def Geo_from(g):
    """N - e: los h_i presentes pasan a ser puntos libres de L."""
    nh = len([x for x in g.L if x[0] == "h"])
    nf = len([x for x in g.L if x[0] == "f"])
    g0 = Geo({x for x in g.present if x in "ABC"}, nh + nf, with_e=False)
    # renombrar libres: los primeros nh son los h_i
    hs = [x for x in g.L if x[0] == "h"]
    ren = {}
    frees = [x for x in g0.L if x[0] == "f"]
    for old, new in zip(frees, hs + [x for x in g.L if x[0] == "f"]):
        ren[old] = new
    g0.L = [ren.get(x, x) for x in g0.L]
    g0.points = [ren.get(x, x) for x in g0.points]
    g0.lines = [frozenset(ren.get(x, x) for x in l) for l in g0.lines]
    return g0


if __name__ == "__main__":
    main()
