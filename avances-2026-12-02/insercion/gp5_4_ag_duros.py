"""gp5_4_ag_duros: ¿N = cuadrángulo + e tiene pila (P1) en 1 eje cuando el
cuadrángulo solo no la tiene?

Trabajo de una IA. Ningún humano revisó este código.
Genera pesos del cuadrángulo con A, B, C pesados y sin libres. Se queda con
los que no tienen pila (P1) en 1 eje (búsqueda exacta). Les agrega e con
peso al azar y cada h_i presente o ausente con peso al azar. Busca pila (P1)
en 1 eje para N. Reporta las instancias sin pila.
Uso: python3 gp5_4_ag_duros.py SEMILLA CANTIDAD MAXPESO
"""
import random
import sys
from multiprocessing import Pool
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_buscar import search


def hard_base(rng, mx):
    g0 = Geo({"A", "B", "C"}, 0, with_e=False)
    while True:
        rw = sorted((rng.randint(1, mx) for _ in range(4)), reverse=True)
        a = dict(zip(QUAD, rw))
        for x in "ABC":
            a[x] = rng.randint(rw[3], 3 * mx)
        if not search(g0, a):
            return a


def job(args):
    a, pres = args
    g = Geo(pres, 0)
    r = search(g, a)
    return r[0][0] if r else None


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
        out = p.map(job, inst, chunksize=4)
    bad = [i for i, o in zip(inst, out) if o is None]
    print("bases duras + e: %d instancias, sin pila (P1) en 1 eje: %d" % (cnt, len(bad)))
    from collections import Counter
    print(Counter(o.index("e") for o in out if o))
    for a, pres in bad[:20]:
        print(sorted(pres), a)
