"""gp5_4_ag_segundo: ¿sirve e en segundo lugar (relevo) en las bases duras?

Trabajo de una IA. Ningún humano revisó este código.
Órdenes probados: (x, e, resto por peso decreciente), para cada x del
cuadrángulo. Búsqueda exacta de los órdenes de clases.
Uso: python3 gp5_4_ag_segundo.py SEMILLA CANTIDAD MAXPESO
"""
import random
import sys
from collections import Counter
from multiprocessing import Pool
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_buscar import search
from gp5_4_ag_duros import hard_base


def job(args):
    a, pres = args
    g = Geo(pres, 0)
    ok = []
    for x in QUAD:
        rest = sorted([y for y in QUAD if y != x], key=lambda p: (-a[p], p))
        if search(g, a, sigmas=[tuple([x, "e"] + rest)]):
            ok.append(x)
    return ok


if __name__ == "__main__":
    seed, cnt, mx = map(int, sys.argv[1:4])
    rng = random.Random(seed)
    inst = []
    for _ in range(cnt):
        a = hard_base(rng, mx)
        pres = {"A", "B", "C"}
        for i in range(1, 5):
            if rng.random() < 0.5:
                pres.add("h%d" % i)
                a["h%d" % i] = rng.randint(1, 3 * mx)
        a["e"] = rng.randint(1, 3 * mx)
        inst.append((a, pres))
    with Pool(6) as p:
        out = p.map(job, inst, chunksize=2)
    c = Counter()
    for (a, pres), o in zip(inst, out):
        heav = max(QUAD, key=lambda p: a[p])
        c[("alguno" if o else "ninguno")] += 1
        c[("sirve el más pesado primero", heav in o)] += 1
    print(dict(c))
    for (a, pres), o in zip(inst, out):
        if not o:
            print("NINGUNO:", sorted(pres), a)
