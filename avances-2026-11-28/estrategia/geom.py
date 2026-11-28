"""Geometrias ponderadas de rango 3: rectas, grupos, vector h por dos metodos.

Una geometria es (m, big, a): m puntos 0..m-1, big = rectas de 3 o mas puntos
(tuplas), a = pesos enteros positivos. Las rectas de 2 puntos son implicitas.
"""
import itertools
import os
import pickle
import random
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))


class Geo:
    def __init__(self, m, big, a):
        self.m = m
        self.big = [tuple(sorted(L)) for L in big]
        self.a = list(a)
        cov = set()
        for L in self.big:
            cov.update(itertools.combinations(L, 2))
        self.lines = [frozenset(L) for L in self.big] + [
            frozenset(p) for p in itertools.combinations(range(m), 2) if p not in cov]
        self.lmask = [sum(1 << i for i in L) for L in self.lines]
        self.line_of = [[0] * m for _ in range(m)]
        for msk, L in zip(self.lmask, self.lines):
            for i, j in itertools.combinations(sorted(L), 2):
                self.line_of[i][j] = self.line_of[j][i] = msk
        self.through = [[msk for msk in self.lmask if msk >> j & 1] for j in range(m)]
        self.n = sum(self.a)

    def collinear(self, Q):
        pts = [i for i in range(self.m) if Q >> i & 1]
        if len(pts) <= 2:
            return True
        return Q & ~self.line_of[pts[0]][pts[1]] == 0

    def groups(self, Q, j):
        """Grupos (mascaras) de Q - j sobre las rectas por j."""
        out = []
        for msk in self.through[j]:
            g = msk & Q & ~(1 << j)
            if g:
                out.append(g)
        return out

    def w(self, mask):
        return sum(self.a[i] for i in range(self.m) if mask >> i & 1)


def hvec_subsets(g):
    """Vector h del dual por la suma sobre generadores: sum y^(n-|A|)(1-y)^(|A|-3)."""
    m, a, n = g.m, g.a, g.n
    full = (1 << m) - 1
    # f[k] = numero de subconjuntos generadores de tamano k
    f = [0] * (n + 1)
    for S in range(1, full + 1):
        if g.collinear(S):
            continue
        pts = [i for i in range(m) if S >> i & 1]
        # cada punto del soporte aporta entre 1 y a_i copias
        poly = [1]
        for i in pts:
            q = [0] + [comb(a[i], c) for c in range(1, a[i] + 1)]
            r = [0] * (len(poly) + len(q) - 1)
            for x, cx in enumerate(poly):
                if cx:
                    for y, cy in enumerate(q):
                        if cy:
                            r[x + y] += cx * cy
            poly = r
        for k, c in enumerate(poly):
            f[k] += c
    d = n - 3
    h = [0] * (d + 1)
    for k in range(3, n + 1):
        if not f[k]:
            continue
        # y^(n-k) (1-y)^(k-3)
        for t in range(k - 3 + 1):
            deg = n - k + t
            h[deg] += f[k] * comb(k - 3, t) * (-1) ** t
    return h


def hvec_recursivo(g):
    """Segundo metodo: Lema 2 (borrado-contraccion) hasta una recta."""
    from functools import lru_cache

    def polmul(p, q):
        r = [0] * (len(p) + len(q) - 1)
        for i, x in enumerate(p):
            for j, y in enumerate(q):
                r[i + j] += x * y
        return r

    def poladd(p, q):
        r = [0] * max(len(p), len(q))
        for i, x in enumerate(p):
            r[i] += x
        for i, x in enumerate(q):
            r[i] += x
        return r

    def rank2(ws):
        # h de rango 2 con clases ws: (1 - sum y^(W-w) + (d-1) y^W)/(1-y)^2
        W = sum(ws)
        num = [0] * (W + 1)
        num[0] += 1
        for w in ws:
            num[W - w] -= 1
        num[W] += len(ws) - 1
        for _ in range(2):  # dividir por (1-y)
            out = [0] * len(num)
            acc = 0
            for i, c in enumerate(num):
                acc += c
                out[i] = acc
            num = out
        while len(num) > 1 and num[-1] == 0:
            num.pop()
        return num

    @lru_cache(maxsize=None)
    def H(Q):
        pts = [i for i in range(g.m) if Q >> i & 1]
        j = pts[-1]
        Qn = Q & ~(1 << j)
        aj = g.a[j]
        P = [g.w(x) for x in g.groups(Q, j)]
        cont = polmul([1] * aj, rank2(P))
        if g.collinear(Qn):
            return tuple(cont)
        return tuple(poladd([0] * aj + list(H(Qn)), cont))

    h = list(H((1 << g.m) - 1))
    while len(h) > 1 and h[-1] == 0:
        h.pop()
    return h


# ---------------------------------------------------------------- catalogos

def catalogo(m):
    for K in (8, 9, 10):
        p = os.path.join(RAIZ, "catalog3_%d.pkl" % K)
        if os.path.exists(p) and K >= m:
            return pickle.load(open(p, "rb"))[m]
    raise FileNotFoundError(m)


def pg_puntos(p):
    pts = []
    for x in range(p):
        for y in range(p):
            pts.append((1, x, y))
    for y in range(p):
        pts.append((0, 1, y))
    pts.append((0, 0, 1))
    return pts


def rectas_de_puntos(pts, p):
    """Rectas grandes (>=3 puntos) de un conjunto de puntos de PG(2,p)."""
    m = len(pts)
    big = set()
    for i, j in itertools.combinations(range(m), 2):
        u, v = pts[i], pts[j]
        # producto vectorial = forma lineal de la recta
        f = ((u[1] * v[2] - u[2] * v[1]) % p, (u[2] * v[0] - u[0] * v[2]) % p,
             (u[0] * v[1] - u[1] * v[0]) % p)
        L = tuple(k for k in range(m) if sum(f[t] * pts[k][t] for t in range(3)) % p == 0)
        if len(L) >= 3:
            big.add(L)
    return sorted(big)


def geo_pg_azar(m, p, rng):
    """m puntos al azar de PG(2,p), no colineales."""
    allp = pg_puntos(p)
    while True:
        pts = rng.sample(allp, m)
        big = rectas_de_puntos(pts, p)
        if not any(len(L) == m for L in big):
            return big


def pesos_azar(m, rng, modo):
    if modo == "u3":
        return [rng.randint(1, 3) for _ in range(m)]
    if modo == "u5":
        return [rng.randint(1, 5) for _ in range(m)]
    if modo == "u9":
        return [rng.randint(1, 9) for _ in range(m)]
    if modo == "geo":  # pesos muy separados, como en las obstrucciones
        return [rng.choice([1, 1, 2, 3, 5, 8, 13]) for _ in range(m)]
    if modo == "pocos":  # mayoria unitarios y pocos pesados
        a = [1] * m
        for i in rng.sample(range(m), rng.randint(1, min(4, m))):
            a[i] = rng.randint(2, 12)
        return a
    raise ValueError(modo)
