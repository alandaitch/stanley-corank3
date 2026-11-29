"""Geometrías propias para la revisión y función h por conteo de conjuntos generadores.

Una geometría es (puntos 0..m-1, lista de rectas como frozensets, todas las de 2 o más puntos).
h(N) con pesos a: f_i(M) = #{conjuntos generadores de N de tamaño n-i}; h por la fórmula f->h.
"""
import itertools
from math import comb


def pg2(q):
    """Puntos y rectas de PG(2,q), q primo."""
    pts = []
    for v in itertools.product(range(q), repeat=3):
        if any(v):
            # normalizar: primera coordenada no nula = 1
            f = next(x for x in v if x)
            inv = pow(f, q - 2, q)
            w = tuple((x * inv) % q for x in v)
            if w not in pts:
                pts.append(w)
    return pts


def geometria(pts, q):
    m = len(pts)
    rectas = set()
    for a, b in itertools.combinations(range(m), 2):
        L = frozenset(c for c in range(m) if det(pts[a], pts[b], pts[c], q) == 0)
        rectas.add(L)
    return m, sorted(rectas, key=sorted)


def det(u, v, w, q):
    return (u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0])
            + u[2] * (v[0] * w[1] - v[1] * w[0])) % q


def fano():
    L = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
    return 7, [frozenset(x) for x in L]


def rango(U, rectas):
    U = set(U)
    if len(U) <= 2:
        return len(U)
    for L in rectas:
        if U <= L:
            return 2
    return 3


def hvec(geo, a):
    m, rectas = geo
    n = sum(a)
    r = n - 3
    # g[s] = # conjuntos generadores de N de tamaño s
    g = [0] * (n + 1)
    for k in range(1, m + 1):
        for U in itertools.combinations(range(m), k):
            if rango(U, rectas) < 3:
                continue
            pol = [1]
            for p in U:
                f = [0] + [comb(a[p], c) for c in range(1, a[p] + 1)]
                nue = [0] * (len(pol) + len(f) - 1)
                for i, x in enumerate(pol):
                    if x:
                        for j, y in enumerate(f):
                            nue[i + j] += x * y
                pol = nue
            for s, x in enumerate(pol):
                g[s] += x
    f = [g[n - i] for i in range(r + 1)]  # f_i independientes de M de tamaño i
    h = [sum((-1) ** (k - i) * comb(r - i, k - i) * f[i] for i in range(k + 1)) for k in range(r + 1)]
    return h


def cl2(u, v, rectas):
    for L in rectas:
        if u in L and v in L:
            return L
    raise ValueError
