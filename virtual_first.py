"""Estudia que primeras filas admite una pila virtual alternada (Problema SA con f = K, ultima fila de unos).

Hipotesis H: una primera fila con exceso h_c convexo y dentro de la caja por nivel siempre sirve.
Caja por nivel: T(h) <= GG_c <= T(h-1) + h (k - h).
"""
import itertools
import sys
from math import comb
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from virtual_u import targets


def solve_sa_first(n, sizes, f, first=None, time_limit=60):
    """SA con ultima fila de unos y primera fila fija (first = lista N_1..N_C) si se da."""
    k, C, BB = targets(n, sizes, f)
    nv = k * C
    idx = lambda s, c: s * C + c
    R = k + C + k * (C - 1) + (k - 1) * C
    A = lil_matrix((R, nv)); lo = np.zeros(R); hi = np.zeros(R); r = 0
    for s in range(k):
        for c in range(C):
            A[r, idx(s, c)] = 1
        lo[r] = hi[r] = n - 1 - s; r += 1
    for c in range(C):
        for s in range(k):
            A[r, idx(s, c)] = 1
        lo[r] = hi[r] = BB[c]; r += 1
    for s in range(k):
        for c in range(C - 1):
            A[r, idx(s, c)] = 1; A[r, idx(s, c + 1)] = -1; hi[r] = np.inf; r += 1
    for s in range(k - 1):
        for c in range(C):
            for c2 in range(c + 1):
                A[r, idx(s, c2)] = 1; A[r, idx(s + 1, c2)] = -1
            lo[r], hi[r] = 0, 1; r += 1
    lb = np.zeros(nv); ub = np.full(nv, float(n))
    lb[idx(k - 1, 0)] = ub[idx(k - 1, 0)] = f
    for c in range(1, C):
        ub[idx(k - 1, c)] = 0
    if first is not None:
        for c in range(C):
            lb[idx(0, c)] = ub[idx(0, c)] = first[c]
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(nv), bounds=Bounds(lb, ub), options={"time_limit": time_limit})
    return res.status == 0 and res.x is not None


def T(h):
    return h * (h + 1) // 2


def box(n, sizes, f):
    rest = list(sizes); rest.remove(f)
    k = n - f
    C = max(rest) - 1
    GG = [sum(comb(K - c, 2) for K in rest if K - c >= 2) for c in range(C + 1)]
    lo, hi = [], []
    for c in range(1, C + 1):
        hs = [h for h in range(0, k) if T(h) <= GG[c] <= T(h - 1) + h * (k - h)]
        if not hs:
            return None
        lo.append(min(hs)); hi.append(max(hs))
    return GG, lo, hi


def convex_rows(n, lo, hi):
    """Todas las primeras filas: h_0 = n-1, h_c en la caja, N decreciente."""
    C = len(lo)
    out = []
    for h in itertools.product(*[range(lo[c], hi[c] + 1) for c in range(C)]):
        g = [n - 1] + list(h) + [0]
        N = [g[c] - g[c + 1] for c in range(C + 1)]
        if all(N[i] >= N[i + 1] for i in range(C)) and N[-1] >= 0:
            out.append(N[:C] if C else N)
    return out


if __name__ == "__main__":
    from virtual_rules import dists_catalog
    m = int(sys.argv[1])
    seen = dists_catalog(m)
    tot = good = 0
    bad = []
    for sizes in seen:
        K = sizes[0]
        bx = box(m, sizes, K)
        if bx is None:
            print("caja vacia:", sizes); continue
        GG, lo, hi = bx
        C = len(lo)
        for N in convex_rows(m, lo, hi):
            Cs = max(sizes) - 1
            first = (N + [0] * Cs)[:Cs]
            tot += 1
            if solve_sa_first(m, sizes, K, first):
                good += 1
            else:
                bad.append(([x for x in sizes if x > 2], first))
    print("puntos", m, "| primeras filas en la caja:", tot, "| sirven:", good, "| no sirven:", len(bad))
    for b in bad[:12]:
        print("    ", b)
