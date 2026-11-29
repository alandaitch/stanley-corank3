"""Experimento 18: orden prescrito en geometrias densas: AG(2,3), MacLane, PG(2,3)."""
import itertools
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from trop_run import correr, verificar
from construir import h_de
from exp15 import palabra_azar

def ag23():
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for (a, b) in itertools.combinations(pts, 2):
        dx, dy = (b[0] - a[0]) % 3, (b[1] - a[1]) % 3
        L = tuple(sorted(idx[((a[0] + t * dx) % 3, (a[1] + t * dy) % 3)] for t in range(3)))
        lines.add(L)
    return 9, sorted(lines)

def quitar(m, big, p):
    mapa = {v: k for k, v in enumerate(i for i in range(m) if i != p)}
    b2 = []
    for L in big:
        L2 = tuple(mapa[i] for i in L if i != p)
        if len(L2) >= 3:
            b2.append(L2)
    return m - 1, b2

def pg23():
    v, D = 13, (0, 1, 3, 9)
    return v, [tuple(sorted((d + i) % v for d in D)) for i in range(v)]

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 2)
    casos = []
    m9, b9 = ag23()
    m8, b8 = quitar(m9, b9, 8)
    casos.append(("MacLane", m8, b8, [1, 2], 6))
    casos.append(("AG(2,3)", m9, b9, [1, 2], 5))
    m13, b13 = pg23()
    casos.append(("PG(2,3)", m13, b13, [1], 3))
    for nombre, m, big, topes, reps in casos:
        for tope in topes:
            for r in range(reps):
                a = [rng.randint(1, tope) for _ in range(m)]
                w = palabra_azar(m, big, a, rng)
                t0 = time.time()
                est, nod, T = correr(m, big, w, limite=100000, tiempo=400)
                if est == "si":
                    assert verificar(m, big, w, T)
                print(nombre, "pesos <=", tope, "masa", sum(a), "palabra al azar:", est, "nodos", nod,
                      "seg", round(time.time() - t0, 1), flush=True)
