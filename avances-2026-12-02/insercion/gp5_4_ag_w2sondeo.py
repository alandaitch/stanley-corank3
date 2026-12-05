"""gp5_4_ag_w2sondeo: qué parejas (p1, p2) dan certificado W2 en gp5 4.

Trabajo de una IA. Ningún humano revisó este código.
Instancias canónicas: a(r1) >= a(r2) >= a(r3) >= a(r4).
Modo 'duro': A, B, C presentes y pesados, sin libres (ahí el cuadrángulo
suele no tener pila (P1) en 1 eje).
Uso: python3 gp5_4_ag_w2sondeo.py SEMILLA CANTIDAD MAXPESO modo
"""
import random
import sys
from collections import Counter
from multiprocessing import Pool
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_w2 import search_w2

ROLES = ["r1", "r2", "r3", "r4", "e"]
PAIRS = [(p, q) for p in ROLES for q in ROLES if p != q]


def gen(rng, mx, modo):
    if modo == "duro":
        pres = {"A", "B", "C"} | {h for h in ("h1", "h2", "h3", "h4") if rng.random() < 0.5}
        nf = 0
    else:
        while True:
            pres = {x for x in ("A", "B", "C", "h1", "h2", "h3", "h4") if rng.random() < 0.55}
            nf = rng.randint(0, 1)
            if len(pres) + nf >= 2:
                break
    g = Geo(pres, nf)
    rw = sorted((rng.randint(1, mx) for _ in range(4)), reverse=True)
    a = {p: rng.randint(1, 2 * mx) for p in g.points}
    for r, w in zip(QUAD, rw):
        a[r] = w
    a["e"] = rng.randint(1, 2 * mx)
    if modo == "duro":
        for x in "ABC":
            a[x] = rng.randint(rw[0], 3 * mx)
    return pres, nf, a


def job(args):
    pres, nf, a = args
    g = Geo(pres, nf)
    return [pq for pq in PAIRS if search_w2(g, a, pairs=[pq]) is not None]


if __name__ == "__main__":
    seed, cnt, mx = map(int, sys.argv[1:4])
    modo = sys.argv[4]
    rng = random.Random(seed)
    inst = [gen(rng, mx, modo) for _ in range(cnt)]
    with Pool() as p:
        out = p.map(job, inst, chunksize=2)
    c = Counter(pq for o in out for pq in o)
    print("instancias", cnt, "sin W2:", sum(1 for o in out if not o))
    for pq, v in c.most_common():
        print(pq, v)
    for i, o in zip(inst, out):
        if not o:
            print("SIN W2:", sorted(i[0]), i[1], i[2])
