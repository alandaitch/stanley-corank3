"""Espacios lineales reales y finitos, rayos por un punto y conteos.

Un espacio es (W, rectas): puntos 0..W-1 y la lista de rectas
(frozensets) con al menos dos puntos. Cada par de puntos esta en una sola recta.
"""
import itertools
import random
from math import gcd


def _norm(v):
    a, b, c = v
    g = gcd(gcd(abs(a), abs(b)), abs(c))
    a, b, c = a // g, b // g, c // g
    if (a, b, c) < (0, 0, 0):
        a, b, c = -a, -b, -c
    return (a, b, c)


def rectas_racionales(pts):
    """pts: lista de ternas enteras proyectivas distintas. Devuelve rectas."""
    idx = {}
    for i, j in itertools.combinations(range(len(pts)), 2):
        p, q = pts[i], pts[j]
        cr = (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])
        key = _norm(cr)
        idx.setdefault(key, set()).update((i, j))
    return [frozenset(s) for s in idx.values()]


def rectas_finitas(pts, q):
    """pts: ternas sobre GF(q), q primo, normalizadas. Devuelve rectas."""
    def nrm(v):
        for c in v:
            if c % q:
                inv = pow(c, q - 2, q)
                return tuple((x * inv) % q for x in v)
        raise ValueError
    idx = {}
    for i, j in itertools.combinations(range(len(pts)), 2):
        p, r = pts[i], pts[j]
        cr = ((p[1] * r[2] - p[2] * r[1]) % q, (p[2] * r[0] - p[0] * r[2]) % q,
              (p[0] * r[1] - p[1] * r[0]) % q)
        idx.setdefault(nrm(cr), set()).update((i, j))
    return [frozenset(s) for s in idx.values()]


def pg(q):
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((a, b, 1))
    for a in range(q):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    return pts


def grilla(m, n):
    return [(i, j, 1) for i in range(m) for j in range(n)]


def triangular(m):
    return [(i, j, 1) for i in range(m) for j in range(m - i)]


def espacio(pts, q=None):
    L = rectas_finitas(pts, q) if q else rectas_racionales(pts)
    return len(pts), L


def es_espacio_lineal(W, L):
    vistos = set()
    for R in L:
        for par in itertools.combinations(sorted(R), 2):
            if par in vistos:
                return False
            vistos.add(par)
    return len(vistos) == W * (W - 1) // 2


def quitar_punto(W, L, p):
    """Devuelve (W-1, rectas de Q, rayos) con puntos renumerados.

    rayos: lista de listas de puntos de Q (particion) segun las rectas por p.
    """
    ren = {x: (x if x < p else x - 1) for x in range(W) if x != p}
    rectasQ, rayos = [], []
    for R in L:
        if p in R:
            rayos.append(sorted(ren[x] for x in R if x != p))
            if len(R) >= 3:
                rectasQ.append(frozenset(ren[x] for x in R if x != p))
        else:
            rectasQ.append(frozenset(ren[x] for x in R))
    return W - 1, rectasQ, rayos


def es_colineal(W, L):
    return any(len(R) == W for R in L)
