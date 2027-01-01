"""gp5_4_ag_libre: cuadrángulo tipo Fano con L = {A, B, C} más k libres.

Trabajo de una IA. Ningún humano revisó este código.
Pregunta: ¿con al menos un punto libre siempre hay pila (P1) en 1 eje?
Uso: python3 gp5_4_ag_libre.py SEMILLA CANTIDAD K MAXPESO
"""
import random
import sys
from multiprocessing import Pool
from gp5_4_ag_lib import Geo, QUAD
from gp5_4_ag_buscar import search

K = 1


def job(a):
    k = len([p for p in a if p[0] == "f"])
    g = Geo({"A", "B", "C"}, k, with_e=False)
    r = search(g, a)
    return r[0][0] if r else None


if __name__ == "__main__":
    seed, cnt, k, mx = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    inst = []
    for _ in range(cnt):
        rw = sorted((rng.randint(1, mx) for _ in range(4)), reverse=True)
        a = dict(zip(QUAD, rw))
        for x in "ABC":
            a[x] = rng.randint(rw[3], 3 * mx)
        for i in range(1, k + 1):
            a["f%d" % i] = rng.randint(1, 3 * mx)
        inst.append(a)
    with Pool(6) as p:
        out = p.map(job, inst, chunksize=20)
    bad = [i for i, o in zip(inst, out) if o is None]
    print("cuadrángulo + %d libres: sin pila %d de %d" % (k, len(bad), cnt))
    for b in bad[:15]:
        print(b)
