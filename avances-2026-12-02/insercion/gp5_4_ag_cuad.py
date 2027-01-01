"""gp5_4_ag_cuad: el cuadrángulo tipo Fano solo (sin e).

Trabajo de una IA. Ningún humano revisó este código.
L = {A, B, C} (cada uno presente o ausente) más libres.
Pesos canónicos a(r1) >= a(r2) >= a(r3) >= a(r4).
Cuenta, para cada orden de borrado sigma, en cuántas instancias hay pila (P1).
Uso: python3 gp5_4_ag_cuad.py SEMILLA CANTIDAD MAXPESO
"""
import random
import sys
from collections import Counter
from itertools import permutations
from multiprocessing import Pool
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_buscar import search_sigma

SIG = list(permutations(QUAD))


def job(args):
    pres, nf, a = args
    g = Geo(pres, nf, with_e=False)
    return [s for s in SIG if search_sigma(g, a, s) is not None]


def gen(rng, mx):
    while True:
        pres = {x for x in "ABC" if rng.random() < 0.7}
        nf = rng.randint(0, 2)
        if len(pres) + nf >= 2:
            break
    g = Geo(pres, nf, with_e=False)
    rw = sorted((rng.randint(1, mx) for _ in range(4)), reverse=True)
    a = {p: rng.randint(1, 2 * mx) for p in g.points}
    for r, w in zip(QUAD, rw):
        a[r] = w
    return pres, nf, a


if __name__ == "__main__":
    seed, cnt, mx = map(int, sys.argv[1:4])
    rng = random.Random(seed)
    inst = [gen(rng, mx) for _ in range(cnt)]
    with Pool() as p:
        out = p.map(job, inst, chunksize=4)
    c = Counter(s for o in out for s in o)
    print("instancias", cnt, "sin pila:", sum(1 for o in out if not o))
    for s, v in c.most_common():
        print(" ".join(s), v)
    for i, o in zip(inst, out):
        if ("r1", "r2", "r3", "r4") not in o:
            print("falla r1 r2 r3 r4:", sorted(i[0]), i[1], i[2], "sirven:", len(o))
