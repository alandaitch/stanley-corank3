"""gp5_4_ag_sondeo2: ¿existe pila (P1) con e primero y el más pesado del
cuadrángulo segundo? Si no, búsqueda completa.

Trabajo de una IA. Ningún humano revisó este código.
Uso: python3 gp5_4_ag_sondeo2.py SEMILLA CANTIDAD MAXPESO MAXL [modo]
modo: 'azar' (pesos uniformes) o 'duro' (L pesado, subcaso 2c forzado).
Usa varios procesos.
"""
import random
import sys
import time
from collections import Counter
from itertools import permutations
from multiprocessing import Pool
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_buscar import search


def rand_geo(rng, maxL):
    while True:
        pres = {x for x in ("A", "B", "C", "h1", "h2", "h3", "h4") if rng.random() < 0.55}
        nf = rng.randint(0, 2)
        if 2 <= len(pres) + nf <= maxL:
            return pres, nf


def rand_w(rng, g, mx, modo):
    a = {p: rng.randint(1, mx) for p in g.points}
    if modo == "duro":
        mu = min(a[r] for r in QUAD)
        for u in g.L:
            if rng.random() < 0.6:
                a[u] = rng.randint(mu, 2 * mx)
    return a


def subcase(g, a):
    mu = min(a[r] for r in QUAD)
    H = [u for u in g.L if a[u] >= mu]
    return "2a" if len(H) <= 1 else "2c"


def job(args):
    pres, nf, a = args
    g = Geo(pres, nf)
    heav = max(a[r] for r in QUAD)
    sig = []
    for r in QUAD:
        if a[r] == heav:
            rest = [x for x in QUAD if x != r]
            for p in permutations(rest):
                sig.append(("e", r) + p)
    res = search(g, a, sigmas=sig)
    if res:
        return subcase(g, a), "e-primero-pesado", res[0][0]
    res = search(g, a)
    if res:
        return subcase(g, a), "otra", res[0][0]
    return subcase(g, a), "NINGUNA", None


def main():
    seed, cnt, mx, maxL = map(int, sys.argv[1:5])
    modo = sys.argv[5] if len(sys.argv) > 5 else "azar"
    rng = random.Random(seed)
    inst = []
    for _ in range(cnt):
        pres, nf = rand_geo(rng, maxL)
        g = Geo(pres, nf)
        inst.append((pres, nf, rand_w(rng, g, mx, modo)))
    t0 = time.time()
    with Pool() as pool:
        out = pool.map(job, inst, chunksize=1)
    c = Counter((o[0], o[1]) for o in out)
    for k, v in sorted(c.items()):
        print(k, v)
    for i, o in zip(inst, out):
        if o[1] != "e-primero-pesado":
            print(o, sorted(i[0]), i[1], i[2])
    print("tiempo", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
