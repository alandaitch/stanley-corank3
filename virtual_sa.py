"""Pilas virtuales ordenadas con transiciones alternadas (Problema SA).

Arreglo N[s][c] = cantidad de ladrillos de tamano >= c en la fila s (filas ordenadas de mayor a menor).
Condiciones: cada fila es una particion (N decrece en c). La fila s suma n - s. La columna c suma BB_c.
Masa truncada R[s][c] = sum_{c' <= c} N[s][c']. Condicion de transicion: R[s][c] - R[s+1][c] en {0, 1} para todo c.
Equivale a: la fila s+1 sale de la fila s con cambios -1, +1, -1, ... alternados en ladrillos ordenados.
"""
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from virtual_u import targets


def solve_sa(n, sizes, f, last_ones=False, integer=True, time_limit=120):
    k, C, BB = targets(n, sizes, f)
    if k < 1:
        return None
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
    lb[idx(k - 1, 0)] = 2
    if last_ones:
        lb[idx(k - 1, 0)] = ub[idx(k - 1, 0)] = f
        for c in range(1, C):
            ub[idx(k - 1, c)] = 0
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(nv) if integer else np.zeros(nv), bounds=Bounds(lb, ub),
               options={"time_limit": time_limit})
    if res.status != 0 or res.x is None:
        return None
    x = np.rint(res.x).astype(int) if integer else res.x
    return [[x[idx(s, c)] for c in range(C)] for s in range(k)]


def check_sa(n, sizes, f, N):
    k, C, BB = targets(n, sizes, f)
    assert len(N) == k
    for s in range(k):
        assert sum(N[s]) == n - 1 - s and N[s][C - 1] >= 0
        assert all(N[s][c] >= N[s][c + 1] for c in range(C - 1))
        if s + 1 < k:
            acc = 0
            for c in range(C):
                acc += N[s][c] - N[s + 1][c]
                assert acc in (0, 1)
    assert N[k - 1][0] >= 2
    for c in range(C):
        assert sum(N[s][c] for s in range(k)) == BB[c]
    return True


if __name__ == "__main__":
    from virtual_rules import dists_catalog
    for m in (8, 9, 10):
        seen = dists_catalog(m)
        res = {"f=K": 0, "f=K, ultima fila de unos": 0, "f=2": 0}
        bad = {key: [] for key in res}
        for sizes in seen:
            K = sizes[0]
            for key, f, lo in (("f=K", K, False), ("f=K, ultima fila de unos", K, True), ("f=2", 2, False)):
                N = solve_sa(m, sizes, f, lo)
                if N is None:
                    bad[key].append([x for x in sizes if x > 2])
                else:
                    check_sa(m, sizes, f, N)
                    res[key] += 1
        print("puntos", m, "| distribuciones", len(seen), "|", res)
        for key, lst in bad.items():
            if lst:
                print("   fallas", key, ":", lst[:6])
