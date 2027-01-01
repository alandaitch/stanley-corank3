"""gp5_4_ag_patrones: qué órdenes de borrado sigma admiten pila (P1).

Trabajo de una IA. Ningún humano revisó este código.
Se rotulan los puntos del cuadrángulo para que a(r1) >= a(r2) >= a(r3) >= a(r4)
(el grupo S4 del cuadrángulo permuta A, B, C). Se generan instancias ya
canónicas. Para cada sigma se cuenta en cuántas instancias hay pila.
Uso: python3 gp5_4_ag_patrones.py SEMILLA CANTIDAD MAXPESO MAXL modo
"""
import random
import sys
import time
from collections import Counter
from itertools import permutations
from multiprocessing import Pool
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_buscar import search_sigma

SIGMAS = list(permutations(("r1", "r2", "r3", "r4", "e")))


def job(args):
    pres, nf, a = args
    g = Geo(pres, nf)
    ok = []
    for s in SIGMAS:
        if search_sigma(g, a, s) is not None:
            ok.append(s)
    return ok


def gen(rng, mx, maxL, modo):
    while True:
        pres = {x for x in ("A", "B", "C", "h1", "h2", "h3", "h4") if rng.random() < 0.55}
        nf = rng.randint(0, 2)
        if 2 <= len(pres) + nf <= maxL:
            break
    g = Geo(pres, nf)
    rw = sorted((rng.randint(1, mx) for _ in range(4)), reverse=True)
    a = {p: rng.randint(1, mx) for p in g.points}
    for r, w in zip(QUAD, rw):
        a[r] = w
    if modo == "duro":
        mu = rw[-1]
        for u in g.L:
            if rng.random() < 0.6:
                a[u] = rng.randint(mu, 2 * mx)
    return pres, nf, a


def main():
    seed, cnt, mx, maxL = map(int, sys.argv[1:5])
    modo = sys.argv[5]
    rng = random.Random(seed)
    inst = [gen(rng, mx, maxL, modo) for _ in range(cnt)]
    t0 = time.time()
    with Pool() as pool:
        out = pool.map(job, inst, chunksize=1)
    c = Counter()
    for o in out:
        for s in o:
            c[s] += 1
    print("instancias", cnt, "sin ninguna pila:", sum(1 for o in out if not o))
    for s, v in c.most_common(25):
        print(" ".join(s), v)
    print("tiempo", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
