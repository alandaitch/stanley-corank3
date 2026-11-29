"""Experimento 5: orden de actividad global con pesos uno en familias grandes."""
import itertools
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from actividad import buscar, verificar, filas, chequeo_nivel

def valida(g, w):
    hist = []
    for c in range(1, len(w) + 1):
        rc = filas(g, w, c)
        if not chequeo_nivel(rc, hist, c):
            return c
        hist = rc
    return 0

def singer(q):
    """Conjunto de diferencias de PG(2,q) para q primo chico, por busqueda."""
    v = q * q + q + 1
    for D in itertools.combinations(range(1, v), q):
        D = (0,) + D
        difs = set()
        ok = True
        for x in D:
            for y in D:
                if x != y:
                    d = (x - y) % v
                    if d in difs:
                        ok = False
                        break
                    difs.add(d)
            if not ok:
                break
        if ok:
            return v, D
    return None

if __name__ == "__main__":
    for q in (2, 3, 4):
        v, D = singer(q)
        big = [tuple(sorted((d + i) % v for d in D)) for i in range(v)]
        g = geom.Geo(v, big, [1] * v)
        for nombre, w in (("0..v-1", list(range(v))), ("v-1..0", list(range(v - 1, -1, -1)))):
            print("PG(2,%d)" % q, "orden", nombre, "falla en nivel", valida(g, w), flush=True)
        t0 = time.time()
        w, nod = buscar(g, limite=3 * 10 ** 5)
        print("PG(2,%d)" % q, "busqueda:", w, "nodos", nod, "seg", round(time.time() - t0, 1),
              verificar(g, w) if w else None, flush=True)
    rng = random.Random(5)
    for m, p, reps in ((9, 3, 20), (10, 5, 20), (11, 5, 20), (12, 5, 20), (13, 7, 10)):
        fall = dud = 0
        t0 = time.time()
        for _ in range(reps):
            big = geom.geo_pg_azar(m, p, rng)
            g = geom.Geo(m, big, [1] * m)
            w, nod = buscar(g, limite=10 ** 5)
            if w is None:
                if nod > 10 ** 5:
                    dud += 1
                else:
                    fall += 1
                    print("FALLA", m, p, big, flush=True)
        print("azar m", m, "p", p, "reps", reps, "fallas", fall, "dudas", dud, "seg", round(time.time() - t0, 1), flush=True)
