"""Compara la factibilidad real y la entera del Problema SA con margenes arbitrarios.

Filas: totales K + k - 1, ..., K. Ultima fila: K unos. Columnas: BB_c (c = 1..C) decreciente, con la suma correcta.
Pregunta: toda instancia con solucion real tiene solucion entera?
"""
import random
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix


def solve(K, k, BB, integer, unit=False):
    C = len(BB)
    n = K + k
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
            if unit:
                A[r, idx(s, c)] = 1; A[r, idx(s + 1, c)] = -1
                lo[r], hi[r] = 0, np.inf
            else:
                for c2 in range(c + 1):
                    A[r, idx(s, c2)] = 1; A[r, idx(s + 1, c2)] = -1
                lo[r], hi[r] = 0, 1
            r += 1
    lb = np.zeros(nv); ub = np.full(nv, float(n))
    lb[idx(k - 1, 0)] = ub[idx(k - 1, 0)] = K
    for c in range(1, C):
        ub[idx(k - 1, c)] = 0
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(nv) if integer else np.zeros(nv), bounds=Bounds(lb, ub))
    return res.status == 0 and res.x is not None


def random_bb(total, C, rng):
    cuts = sorted(rng.randint(0, total) for _ in range(C - 1))
    parts = [b - a for a, b in zip([0] + cuts, cuts + [total])]
    return sorted(parts, reverse=True)


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    both = lp_only = none = 0
    ex = []
    for _ in range(trials):
        K = rng.randint(2, 6)
        k = rng.randint(2, 9)
        n = K + k
        C = rng.randint(2, 5)
        total = sum(n - 1 - s for s in range(k))
        BB = random_bb(total, C, rng)
        a = solve(K, k, BB, False)
        b = solve(K, k, BB, True) if a else False
        if a and b:
            both += 1
        elif a:
            lp_only += 1
            if len(ex) < 10:
                ex.append((K, k, BB))
        else:
            none += 1
    print("SA | ambas:", both, "| solo real:", lp_only, "| ninguna:", none)
    for e in ex:
        print("   solo real: K=%d k=%d BB=%s" % e)
