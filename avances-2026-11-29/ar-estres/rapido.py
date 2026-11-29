"""Evaluador rapido de Hilbert de Gamma_A y vector h por numerador.

Arreglo: lista de (x, y, w); apice (x, y, 0); convencion max (como realizar/nucleo.py).
"""
import itertools
import numpy as np

FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
NOFANO = FANO[:-1]
AG23 = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (1, 5, 6), (2, 3, 7), (0, 5, 7), (1, 3, 8), (2, 4, 6)]


def hvec_num(m, big, w):
    """h de (N,a) por el numerador de WEIGHTED_RESULTS sec. 0. big: rectas de >= 3 puntos."""
    n = sum(w)
    lines = [frozenset(L) for L in big]
    for i, j in itertools.combinations(range(m), 2):
        if not any(i in L and j in L for L in lines):
            lines.append(frozenset((i, j)))
    num = [0] * (n + 1)
    num[0] += 1
    for L in lines:
        num[n - sum(w[p] for p in L)] -= 1
    for p in range(m):
        d = sum(1 for L in lines if p in L)
        num[n - w[p]] += d - 1
    num[n] -= sum(num)  # D: el numerador se anula en y = 1
    c = num[:]
    for _ in range(3):
        c = list(itertools.accumulate(c))
    h = c[:n - 2]
    assert all(v == 0 for v in c[n - 2:]), "resto no nulo"
    return tuple(h)


def candidatos(cs):
    cs = np.asarray(cs, dtype=np.int64)
    m = len(cs)
    pts = [cs]
    if m >= 2:
        I, J = np.array(list(itertools.permutations(range(m), 2))).T
        ci = np.c_[cs[I], np.zeros(len(I), np.int64)]
        cj = np.c_[cs[J], np.zeros(len(J), np.int64)]
        d = ci - cj
        for j in range(3):
            for k in range(3):
                if j == k:
                    continue
                l = 3 - j - k
                t = d[:, j] - d[:, l]
                u = d[:, l] - d[:, k]
                ok = (t >= 0) & (u >= 0)
                q = ci[ok].copy()
                q[:, j] -= t[ok]
                pts.append(np.c_[q[:, 0] - q[:, 2], q[:, 1] - q[:, 2]])
    P = np.unique(np.concatenate(pts), axis=0)
    return P


def stypes(P, cs, ws):
    cs = np.asarray(cs, dtype=np.int64)
    ws = np.asarray(ws, dtype=np.int64)
    f0 = P[:, None, 0] - cs[None, :, 0]
    f1 = P[:, None, 1] - cs[None, :, 1]
    f2 = np.zeros_like(f0)
    s0 = ((f0 > f1) & (f0 > f2)) @ ws
    s1 = ((f1 > f0) & (f1 > f2)) @ ws
    s2 = ((f2 > f0) & (f2 > f1)) @ ws
    return np.c_[s0, s1, s2]


INF = 10 ** 6


def hilbert(arr):
    """Devuelve la tupla de Hilbert de Gamma_A, o None si no es artiniano."""
    cs = [(a[0], a[1]) for a in arr]
    ws = [a[2] for a in arr]
    n = sum(ws)
    G = stypes(candidatos(cs), cs, ws)
    N = n + 2
    grid = np.full((N, N), INF, dtype=np.int64)
    G = G[(G[:, 0] < N) & (G[:, 1] < N)]
    np.minimum.at(grid, (G[:, 0], G[:, 1]), G[:, 2])
    grid = np.minimum.accumulate(grid, axis=0)
    grid = np.minimum.accumulate(grid, axis=1)
    if grid.max() >= INF:
        return None
    A, B = np.indices((N, N))
    lo = (A + B).ravel()
    hi = lo + grid.ravel()
    mask = hi > lo
    diff = np.zeros(3 * N + 2, dtype=np.int64)
    np.add.at(diff, lo[mask], 1)
    np.add.at(diff, np.minimum(hi[mask], 3 * N + 1), -1)
    hil = np.cumsum(diff)
    if hil[n + 1:].any():
        return None
    k = n + 1
    while k > 0 and hil[k - 1] == 0:
        k -= 1
    return tuple(int(v) for v in hil[:k])


def dist(hil, h):
    if hil is None:
        return 10 ** 4
    L = max(len(hil), len(h))
    a = list(hil) + [0] * (L - len(hil))
    b = list(h) + [0] * (L - len(h))
    return sum(abs(x - y) for x, y in zip(a, b))


def numerador(hil, n):
    """(1-y)^3 * hil, como lista de largo n + 1."""
    c = list(hil) + [0] * (n + 4 - len(hil))
    out = [c[i] - 3 * (c[i - 1] if i >= 1 else 0) + 3 * (c[i - 2] if i >= 2 else 0) - (c[i - 3] if i >= 3 else 0)
           for i in range(n + 1)]
    return out


def dist_num(hil, h, n):
    """Distancia L1 entre numeradores; mas fina que la de Hilbert con masas grandes."""
    if hil is None:
        return 10 ** 4
    a = numerador(hil, n)
    b = numerador(h, n)
    return sum(abs(x - y) for x, y in zip(a, b)) + (0 if tuple(hil) == tuple(h) else 1)
