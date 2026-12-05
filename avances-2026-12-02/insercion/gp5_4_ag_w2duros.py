"""gp5_4_ag_w2duros: certificados W2 en bases duras + e, por pareja (p1, p2).

Trabajo de una IA. Ningún humano revisó este código.
Bases duras: cuadrángulo sin pila (P1) en 1 eje (gp5_4_ag_duros.hard_base).
Para cada pareja (p1, p2) con e en la pareja, y para las parejas del
cuadrángulo, busca W2 (búsqueda exacta, Γ verificado).
Uso: python3 gp5_4_ag_w2duros.py SEMILLA CANTIDAD MAXPESO
"""
import random
import sys
from collections import Counter
from multiprocessing import Pool
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_w2 import search_w2
from gp5_4_ag_duros import hard_base

ROLES = list(QUAD) + ["e"]
PAIRS = [(p, q) for p in ROLES for q in ROLES if p != q]


def job(args):
    a, pres = args
    g = Geo(pres, 0)
    return [pq for pq in PAIRS if search_w2(g, a, pairs=[pq]) is not None]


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
        out = p.map(job, inst, chunksize=1)
    c = Counter(pq for o in out for pq in o)
    print("instancias", cnt, "sin W2:", sum(1 for o in out if not o))
    for pq, v in c.most_common():
        print(pq, v)
    for (a, pres), o in zip(inst, out):
        if not o:
            print("SIN W2:", sorted(pres), a)
