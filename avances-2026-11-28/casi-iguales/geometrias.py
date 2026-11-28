"""Blancos del experimento: catalogos, AG(2,3), PG(2,3), AG(2,4), S(2,4,25), PG(2,4).

Cada geometria es (m, rectas). rectas lista las rectas de 3 puntos o mas.
"""
import itertools
import os
import pickle
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
EST = os.path.join(AQUI, "..", "estrategia")
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, EST)
from geom import pg_puntos, rectas_de_puntos  # noqa: E402


def es_lineal(m, rectas):
    """Cada par de puntos esta en una recta grande como maximo."""
    vistos = set()
    for L in rectas:
        for p in itertools.combinations(sorted(L), 2):
            if p in vistos:
                return False
            vistos.add(p)
    return all(0 <= x < m for L in rectas for x in L)


def catalogo_largas(m, k=4):
    """Geometrias del catalogo con m puntos y alguna recta de k puntos o mas."""
    d = pickle.load(open(os.path.join(RAIZ, "catalog3_10.pkl"), "rb"))
    return [(m, [tuple(L) for L in R]) for R in d[m] if any(len(L) >= k for L in R)]


def ag23():
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    R = set()
    for p, q in itertools.combinations(pts, 2):
        r = ((-p[0] - q[0]) % 3, (-p[1] - q[1]) % 3)
        R.add(tuple(sorted((idx[p], idx[q], idx[r]))))
    return 9, sorted(R)


def pg23():
    pts = pg_puntos(3)
    return len(pts), rectas_de_puntos(pts, 3)


# GF(4): elementos 0, 1, w, w^2 codificados 0, 1, 2, 3. Suma: xor.
_LOG = {1: 0, 2: 1, 3: 2}
_EXP = [1, 2, 3]


def mul4(x, y):
    if x == 0 or y == 0:
        return 0
    return _EXP[(_LOG[x] + _LOG[y]) % 3]


def ag24():
    pts = [(x, y) for x in range(4) for y in range(4)]
    idx = {p: i for i, p in enumerate(pts)}
    R = set()
    for mm in range(4):
        for b in range(4):
            R.add(tuple(sorted(idx[(x, mul4(mm, x) ^ b)] for x in range(4))))
    for c in range(4):
        R.add(tuple(sorted(idx[(c, y)] for y in range(4))))
    return 16, sorted(R)


def pg24():
    pts = []
    for v in itertools.product(range(4), repeat=3):
        if v == (0, 0, 0):
            continue
        piv = next(x for x in v if x)
        inv = next(y for y in range(1, 4) if mul4(piv, y) == 1)
        w = tuple(mul4(inv, x) for x in v)
        if w not in pts:
            pts.append(w)
    R = set()
    for f in pts:
        L = tuple(i for i, p in enumerate(pts)
                  if (mul4(f[0], p[0]) ^ mul4(f[1], p[1]) ^ mul4(f[2], p[2])) == 0)
        R.add(L)
    return len(pts), sorted(R)


def s2425(semilla=0):
    """S(2,4,25) por una familia de diferencias en Z5 x Z5 hallada por busqueda."""
    rng = random.Random(semilla)
    G = [(x, y) for x in range(5) for y in range(5)]
    nz = set(G) - {(0, 0)}
    while True:
        bases = []
        usadas = set()
        ok = True
        for _ in range(2):
            for _t in range(2000):
                B = [(0, 0)] + rng.sample(sorted(nz), 3)
                dif = [((p[0] - q[0]) % 5, (p[1] - q[1]) % 5) for p in B for q in B if p != q]
                if len(set(dif)) == 12 and not (set(dif) & usadas):
                    usadas |= set(dif)
                    bases.append(B)
                    break
            else:
                ok = False
                break
        if ok and usadas == nz:
            break
    idx = {p: i for i, p in enumerate(G)}
    R = set()
    for B in bases:
        for g in G:
            R.add(tuple(sorted(idx[((p[0] + g[0]) % 5, (p[1] + g[1]) % 5)] for p in B)))
    return 25, sorted(R)


def chequear():
    for nom, (m, R) in [("AG(2,3)", ag23()), ("PG(2,3)", pg23()), ("AG(2,4)", ag24()),
                        ("PG(2,4)", pg24()), ("S(2,4,25)", s2425())]:
        tam = sorted({len(L) for L in R})
        pares = sum(len(L) * (len(L) - 1) // 2 for L in R)
        assert es_lineal(m, R) and pares == m * (m - 1) // 2, nom
        print(nom, m, "puntos", len(R), "rectas de tamanos", tam)


if __name__ == "__main__":
    chequear()
    for m in (7, 8, 9, 10):
        print("catalogo", m, len(catalogo_largas(m)))
