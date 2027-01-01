"""gp5_4_ag_rango: prueba órdenes de borrado "primer punto libre, resto decreciente".

Trabajo de una IA. Ningún humano revisó este código.
Para cada instancia (canónica: a(r1) >= ... >= a(r4)):
 - sigma_rango = (r1, resto de {r2, r3, r4, e} por peso decreciente);
 - si falla, las 5 variantes "primero x, resto decreciente";
 - si fallan todas, búsqueda completa.
Modos: 'azar', 'duro' (base sin pila en 1 eje + e).
Uso: python3 gp5_4_ag_rango.py SEMILLA CANTIDAD MAXPESO modo
"""
import random
import sys
from collections import Counter
from multiprocessing import Pool
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_buscar import search


def dec_order(a, pts):
    # empates: e después de los r (orden estable por nombre)
    return sorted(pts, key=lambda p: (-a[p], p == "e", p))


def job(args):
    pres, nf, a = args
    g = Geo(pres, nf)
    R = list(QUAD) + ["e"]
    s0 = tuple(["r1"] + dec_order(a, ["r2", "r3", "r4", "e"]))
    if search(g, a, sigmas=[s0]):
        return "rango"
    variants = [tuple([x] + dec_order(a, [y for y in R if y != x])) for x in R]
    for v in variants:
        if search(g, a, sigmas=[v]):
            return "primero " + ("e" if v[0] == "e" else "r%d" % (1 + QUAD.index(v[0])))
    r = search(g, a)
    return "otro " + " ".join(r[0][0]) if r else "NINGUNA"


def gen(rng, mx, modo):
    if modo == "duro":
        g0 = Geo({"A", "B", "C"}, 0, with_e=False)
        while True:
            rw = sorted((rng.randint(1, mx) for _ in range(4)), reverse=True)
            a = dict(zip(QUAD, rw))
            for x in "ABC":
                a[x] = rng.randint(rw[3], 3 * mx)
            if not search(g0, a):
                break
        pres = {"A", "B", "C"}
        nf = 0
        for i in range(1, 5):
            if rng.random() < 0.5:
                pres.add("h%d" % i)
                a["h%d" % i] = rng.randint(1, 3 * mx)
        a["e"] = rng.randint(1, 3 * mx)
        return pres, nf, a
    while True:
        pres = {x for x in ("A", "B", "C", "h1", "h2", "h3", "h4") if rng.random() < 0.55}
        nf = rng.randint(0, 1)
        if 2 <= len(pres) + nf <= 6:
            break
    g = Geo(pres, nf)
    rw = sorted((rng.randint(1, mx) for _ in range(4)), reverse=True)
    a = {p: rng.randint(1, 2 * mx) for p in g.points}
    for r, w in zip(QUAD, rw):
        a[r] = w
    return pres, nf, a


if __name__ == "__main__":
    seed, cnt, mx = map(int, sys.argv[1:4])
    modo = sys.argv[4]
    rng = random.Random(seed)
    inst = [gen(rng, mx, modo) for _ in range(cnt)]
    with Pool(6) as p:
        out = p.map(job, inst, chunksize=4)
    c = Counter(o.split(" r")[0] if o.startswith("otro") else o for o in out)
    print(modo, cnt, dict(c))
    for i, o in zip(inst, out):
        if o != "rango":
            print(o, sorted(i[0]), i[1], i[2])
