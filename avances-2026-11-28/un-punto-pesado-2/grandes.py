"""Espacios lineales grandes: planos finitos, subconjuntos, grillas y disenos.

Cada generador devuelve (nombre, m, rectas) con todas las rectas,
incluidas las de dos puntos.
"""
import itertools
import os
import random
import sys
from fractions import Fraction
from math import gcd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "un-punto-pesado"))


# ------------------------------------------------------------ cuerpos finitos

IRRED = {4: (2, [1, 1]), 8: (2, [1, 1, 0]), 9: (3, [2, 0]), 16: (2, [1, 1, 0, 0]),
         25: (5, [2, 0]), 27: (3, [1, 1, 0])}
# IRRED[q] = (p, c): x^k = c_0 + c_1 x + ... (coeficientes de la reduccion)


class GF:
    def __init__(self, q):
        self.q = q
        if q in IRRED:
            p, c = IRRED[q]
            k = len(c)
        else:
            p, c, k = q, None, 1
        self.p, self.k = p, k
        self.mul = [[0] * q for _ in range(q)]
        self.add = [[0] * q for _ in range(q)]

        def dig(x):
            return [(x // p ** i) % p for i in range(k)]

        def num(d):
            return sum(v * p ** i for i, v in enumerate(d))
        for x in range(q):
            for y in range(q):
                dx, dy = dig(x), dig(y)
                self.add[x][y] = num([(u + v) % p for u, v in zip(dx, dy)])
                if k == 1:
                    self.mul[x][y] = x * y % p
                    continue
                prod = [0] * (2 * k - 1)
                for i, u in enumerate(dx):
                    for j, v in enumerate(dy):
                        prod[i + j] = (prod[i + j] + u * v) % p
                for e in range(2 * k - 2, k - 1, -1):
                    co = prod[e]
                    if co:
                        prod[e] = 0
                        for i, ci in enumerate(c):
                            prod[e - k + i] = (prod[e - k + i] + co * ci) % p
                self.mul[x][y] = num(prod[:k])
        # control de cuerpo: todo no nulo es invertible
        for x in range(1, q):
            assert any(self.mul[x][y] == 1 for y in range(q)), q


def pg(q):
    F = GF(q)
    pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    rectas = []
    for ln in pts:  # dualidad: las rectas tienen las mismas coordenadas normalizadas
        L = []
        for i, P in enumerate(pts):
            s = 0
            for u, v in zip(ln, P):
                s = F.add[s][F.mul[u][v]]
            if s == 0:
                L.append(i)
        rectas.append(tuple(L))
    return pts, rectas


def restringir(m_total, rectas, conservar):
    """Subespacio inducido por la lista de puntos conservar."""
    idx = {x: i for i, x in enumerate(conservar)}
    out = []
    for L in rectas:
        R = tuple(sorted(idx[x] for x in L if x in idx))
        if len(R) >= 2:
            out.append(R)
    return len(conservar), out


def es_espacio(m, rectas):
    vistos = set()
    for R in rectas:
        for par in itertools.combinations(sorted(R), 2):
            if par in vistos:
                return False
            vistos.add(par)
    return len(vistos) == m * (m - 1) // 2


def no_colineal(m, rectas):
    return not any(len(R) == m for R in rectas)


# ------------------------------------------------------------ plano real

def rectas_reales(pts):
    def norm(v):
        g = gcd(gcd(abs(v[0]), abs(v[1])), abs(v[2]))
        v = tuple(x // g for x in v)
        return v if v > (0, 0, 0) else tuple(-x for x in v)
    idx = {}
    for i, j in itertools.combinations(range(len(pts)), 2):
        p, q = pts[i], pts[j]
        cr = (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])
        idx.setdefault(norm(cr), set()).update((i, j))
    return [tuple(sorted(s)) for s in idx.values()]


def grilla(m, n, infinito=()):
    pts = [(i, j, 1) for i in range(m) for j in range(n)] + list(infinito)
    return len(pts), rectas_reales(pts)


def triangular(m):
    pts = [(i, j, 1) for i in range(m) for j in range(m - i)]
    return len(pts), rectas_reales(pts)


# ------------------------------------------------------------ catalogo grande

def familia(semilla=1, azar_por_q=40):
    rng = random.Random(semilla)
    out = []
    for q in (2, 3, 4, 5, 7, 8, 9):
        pts, R = pg(q)
        M = len(pts)
        assert es_espacio(M, R)
        out.append(("PG(2,%d)" % q, M, R))
        L0 = R[0]
        resto = [x for x in range(M) if x not in L0]
        out.append(("AG(2,%d)" % q,) + restringir(M, R, resto))
        out.append(("PG(2,%d)-p" % q,) + restringir(M, R, list(range(1, M))))
        if q >= 3:
            # AG mas un punto del infinito; AG mas dos
            for c in (1, 2, 3):
                out.append(("AG(2,%d)+%dinf" % (q, c),) + restringir(M, R, resto + list(L0[:c])))
        nz = azar_por_q if q >= 3 else 5
        for _ in range(nz):
            k = rng.randint(max(6, M // 3), M - 1)
            sub = sorted(rng.sample(range(M), k))
            m2, R2 = restringir(M, R, sub)
            if no_colineal(m2, R2):
                out.append(("PG(2,%d)[%d]" % (q, k), m2, R2))
    dirs = [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 0), (1, 2, 0), (2, 1, 0)]
    for m in range(2, 8):
        for n in range(m, 8):
            if m * n < 4:
                continue
            for c in range(0, 4):
                for inf in itertools.combinations(dirs[:4], c):
                    mm, RR = grilla(m, n, inf)
                    if no_colineal(mm, RR):
                        out.append(("grilla%dx%d+%s" % (m, n, len(inf)), mm, RR))
    for m in range(3, 8):
        mm, RR = triangular(m)
        out.append(("triang%d" % m, mm, RR))
    import torres
    for q in (3, 5, 7):
        for t in range(2, q + 1):
            n, rr, c = torres.td_afin(t, q)
            out.append(("TD(%d,%d)" % (t, q), n, [tuple(sorted(r)) for r in rr]))
    for g in (2, 3, 4, 5, 6):
        n, rr, c = torres.td_latino(g)
        rr = [tuple(sorted(r)) for r in rr]
        cub = set()
        for r in rr:
            cub.update(itertools.combinations(r, 2))
        rr += [pq for pq in itertools.combinations(range(n), 2) if pq not in cub]
        out.append(("TDlat(3,%d)" % g, n, rr))
    # td_afin no lista rectas de dos puntos: completar
    fin = []
    for nom, m, R in out:
        cub = set()
        for r in R:
            cub.update(itertools.combinations(sorted(r), 2))
        R = [tuple(sorted(r)) for r in R] + [pq for pq in itertools.combinations(range(m), 2) if pq not in cub]
        assert es_espacio(m, R), nom
        fin.append((nom, m, R))
    return fin
