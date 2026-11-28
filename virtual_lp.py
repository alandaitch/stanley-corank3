"""Compara la factibilidad real y la entera del Problema U con margenes arbitrarios.
Margenes: filas n-1, ..., f. Columnas BB decrecientes con la suma correcta."""
import random
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix


def solve_margins(rows_sum, BB, integer, last_min=2):
    k, C = len(rows_sum), len(BB)
    nv = k * C
    idx = lambda s, c: s * C + c
    R = k + C + k * (C - 1) + (k - 1) * C
    A = lil_matrix((R, nv)); lo = np.zeros(R); hi = np.zeros(R); r = 0
    for s in range(k):
        for c in range(C):
            A[r, idx(s, c)] = 1
        lo[r] = hi[r] = rows_sum[s]; r += 1
    for c in range(C):
        for s in range(k):
            A[r, idx(s, c)] = 1
        lo[r] = hi[r] = BB[c]; r += 1
    for s in range(k):
        for c in range(C - 1):
            A[r, idx(s, c)] = 1; A[r, idx(s, c + 1)] = -1; hi[r] = np.inf; r += 1
    for s in range(k - 1):
        for c in range(C):
            A[r, idx(s, c)] = 1; A[r, idx(s + 1, c)] = -1; hi[r] = np.inf; r += 1
    lb = np.zeros(nv); lb[idx(k - 1, 0)] = last_min
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(nv) if integer else np.zeros(nv), bounds=Bounds(lb, np.full(nv, 1e6)))
    return res.status == 0 and res.x is not None


def random_partition_vec(total, C, rng):
    """Vector decreciente de C enteros no negativos con suma total."""
    cuts = sorted(rng.randint(0, total) for _ in range(C - 1))
    parts = [b - a for a, b in zip([0] + cuts, cuts + [total])]
    return sorted(parts, reverse=True)


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    both = lp_only = none = 0
    examples = []
    for _ in range(trials):
        n = rng.randint(5, 12)
        f = rng.randint(2, n - 2)
        k = n - f
        rows_sum = [n - 1 - s for s in range(k)]
        C = rng.randint(2, 5)
        BB = random_partition_vec(sum(rows_sum), C, rng)
        a = solve_margins(rows_sum, BB, False)
        b = solve_margins(rows_sum, BB, True) if a else False
        if a and b:
            both += 1
        elif a:
            lp_only += 1
            if len(examples) < 8:
                examples.append((n, f, BB))
        else:
            none += 1
    print("ambas:", both, "| solo real:", lp_only, "| ninguna:", none)
    for e in examples:
        print("  solo real:", e)
