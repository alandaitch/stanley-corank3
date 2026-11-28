"""Barrido del tablero de rayos sobre espacios genuinos con un punto elegido."""
import random
import sys
from geometria import espacio, grilla, triangular, pg

semilla = int(sys.argv[1]) if len(sys.argv) > 1 else 7
random.seed(semilla)
from tablero import datos_tablero, correr, presupuesto


def perfiles(W, L):
    for p in range(W):
        rayos = [len(R) - 1 for R in L if p in R]
        ext = [len(R) for R in L if p not in R]
        if len(rayos) < 2:
            continue
        yield p, rayos, ext


def casos():
    for m in range(5, 13):
        yield "grilla%d" % m, espacio(grilla(m, m))
        dirs = [(0, 1, 0), (1, 1, 0), (1, 2, 0), (1, -1, 0), (2, 1, 0)]
        yield "grilla%d+inf" % m, espacio(grilla(m, m) + dirs)
    for m in range(4, 10):
        for n in range(m + 1, m + 6):
            yield "grilla%dx%d+inf" % (m, n), espacio(grilla(m, n) + [(0, 1, 0), (1, 0, 0), (1, 1, 0)])
    for m in range(6, 14):
        yield "tri%d" % m, espacio(triangular(m))
    for q in (5, 7, 11):
        full = pg(q)
        for t in range(8):
            pts = random.sample(full, len(full) - random.randint(1, len(full) // 2))
            yield "PG%d-sub%d" % (q, t), espacio(pts, q)
    for t in range(60):
        m = random.randint(7, 12)
        base = grilla(m, m) + [(0, 1, 0), (1, 0, 0), (1, 1, 0), (1, -1, 0)]
        pts = random.sample(base, random.randint(len(base) // 2, len(base)))
        yield "azar%d" % t, espacio(pts)


tot = fal = presu = 0
for nom, (W, L) in casos():
    if any(len(R) == W for R in L):
        continue
    vistos = set()
    for p, rayos, ext in perfiles(W, L):
        firma = (tuple(sorted(rayos)), tuple(sorted(ext)))
        if firma in vistos:
            continue
        vistos.add(firma)
        d = datos_tablero(rayos, ext)
        tot += 1
        if presupuesto(d):
            presu += 1
        ok, cad, mot = correr(d)
        if not ok:
            fal += 1
            print("FALLA", nom, "p=%d W=%d r=%d g=%s H=%d e=%d k=%d" % (
                p, d["W"], d["r"], d["g"][:5], d["H"], d["e"], d["k"]), mot, flush=True)
print("perfiles distintos:", tot, "con presupuesto previo:", presu, "fallas del tablero:", fal)
