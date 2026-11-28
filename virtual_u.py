"""Pilas virtuales con transiciones unitarias (Problema U).

Datos: n puntos y los tamanos de las rectas de un espacio lineal (pesos unitarios).
Incognita: arreglo N[s][c] = cantidad de ladrillos de tamano >= c en la fila s.
Condiciones: N decrece en s y en c. La fila s suma n - s. La columna c suma BB_c.
BB_c = sum_L (|L| - c)^+ - (f - c)^+. La ultima fila tiene 2 ladrillos o mas.
Un arreglo asi es un ideal de orden puro con el h-vector del matroide dual.
Uso: python3 virtual_u.py catalogo m | python3 virtual_u.py disenos
"""
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix


def targets(n, sizes, f):
    K = max(sizes)
    C = K - 1
    k = n - f
    BB = [sum(max(0, m - c) for m in sizes) - max(0, f - c) for c in range(1, C + 1)]
    return k, C, BB


def solve_u(n, sizes, f, integer=True, time_limit=60):
    """Devuelve el arreglo N (lista de filas) o None."""
    k, C, BB = targets(n, sizes, f)
    if k < 1:
        return None
    nv = k * C
    idx = lambda s, c: s * C + c
    rows = k + C + k * (C - 1) + (k - 1) * C
    A = lil_matrix((rows, nv))
    lo = np.zeros(rows)
    hi = np.zeros(rows)
    r = 0
    for s in range(k):
        for c in range(C):
            A[r, idx(s, c)] = 1
        lo[r] = hi[r] = n - 1 - s
        r += 1
    for c in range(C):
        for s in range(k):
            A[r, idx(s, c)] = 1
        lo[r] = hi[r] = BB[c]
        r += 1
    for s in range(k):
        for c in range(C - 1):
            A[r, idx(s, c)] = 1
            A[r, idx(s, c + 1)] = -1
            lo[r], hi[r] = 0, np.inf
            r += 1
    for s in range(k - 1):
        for c in range(C):
            A[r, idx(s, c)] = 1
            A[r, idx(s + 1, c)] = -1
            lo[r], hi[r] = 0, np.inf
            r += 1
    lb = np.zeros(nv)
    lb[idx(k - 1, 0)] = 2
    ub = np.full(nv, float(n))
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(nv) if integer else np.zeros(nv),
               bounds=Bounds(lb, ub), options={"time_limit": time_limit})
    if res.status != 0 or res.x is None:
        return None
    x = res.x
    if integer:
        x = np.rint(x).astype(int)
    return [[x[idx(s, c)] for c in range(C)] for s in range(k)]


def check_u(n, sizes, f, N):
    """Chequeo independiente del arreglo entero."""
    k, C, BB = targets(n, sizes, f)
    assert len(N) == k
    for s in range(k):
        assert sum(N[s]) == n - 1 - s
        assert all(N[s][c] >= N[s][c + 1] for c in range(C - 1))
        assert N[s][C - 1] >= 0
        if s + 1 < k:
            assert all(N[s][c] >= N[s + 1][c] for c in range(C))
    assert N[k - 1][0] >= 2
    for c in range(C):
        assert sum(N[s][c] for s in range(k)) == BB[c]
    return True


def best_f(n, sizes, fs=None, integer=True):
    K = max(sizes)
    for f in (fs or range(2, K + 1)):
        N = solve_u(n, sizes, f, integer)
        if N is not None:
            if integer:
                check_u(n, sizes, f, N)
            return f, N
    return None, None


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "catalogo":
        from catalog3 import load_catalog, all_lines
        m = int(sys.argv[2])
        seen = {}
        for big in load_catalog(m):
            lines = all_lines(m, big)
            sizes = tuple(sorted((len(H) for H in lines), reverse=True))
            if len(sizes) <= 1:
                continue
            seen[sizes] = seen.get(sizes, 0) + 1
        ok2 = okany = 0
        bad = []
        for sizes, cnt in seen.items():
            N = solve_u(m, sizes, 2)
            if N is not None:
                check_u(m, sizes, 2, N)
                ok2 += 1
                okany += 1
                continue
            f, N = best_f(m, sizes)
            if N is not None:
                okany += 1
            else:
                bad.append((sizes, cnt))
        print("puntos", m, "| distribuciones:", len(seen), "| con f=2:", ok2, "| con algun f:", okany, "| sin solucion:", len(bad))
        for sizes, cnt in bad[:20]:
            big = [x for x in sizes if x > 2]
            print("  SIN SOLUCION:", big, "matroides:", cnt)
    elif mode == "disenos":
        cases = []
        for q in (2, 3, 4, 5, 7, 8, 9):
            v = q * q + q + 1
            cases.append(("PG(2,%d)" % q, v, [q + 1] * v))
            cases.append(("AG(2,%d)" % q, q * q, [q] * (q * q + q)))
        for v in (7, 9, 13, 15, 19, 21, 25, 27, 31):
            cases.append(("STS(%d)" % v, v, [3] * (v * (v - 1) // 6)))
        for v in (13, 16, 25, 28, 37, 40, 49):
            cases.append(("S(2,4,%d)" % v, v, [4] * (v * (v - 1) // 12)))
        for v in (21, 25, 41, 45, 61, 65):
            cases.append(("S(2,5,%d)" % v, v, [5] * (v * (v - 1) // 20)))
        for name, n, sizes in cases:
            res = []
            for f in (2, max(sizes)):
                N = solve_u(n, sizes, f)
                if N is not None:
                    check_u(n, sizes, f, N)
                res.append((f, N is not None))
            print(name, "| puntos", n, "| resultado por f:", res, flush=True)
