"""Prueba abstracta del invariante I para pilas virtuales alternadas.

Estado: m pasos restantes; exceso actual g = (g_0, ..., g_C) con g_C = 0; areas restantes rr_c (c = 1..C-1)
para las filas futuras. Fila final: g_c = 0 para c >= 1 (todos unos).
Paso: elegir x en {0,1}^(C-1); g'_c = g_c - x_c (c >= 1), g'_0 = g_0 - 1; rr' = rr - g'.
Invariante I: g convexa, N_1 >= 2 ...; presupuesto rr convexo; caja por nivel:
  T(g_c - 1) <= rr_c <= T(g_c - 1) + g_c (m - g_c).
Pregunta: todo estado con I se puede completar?
"""
import itertools
import sys
from functools import lru_cache


def T(h):
    return h * (h + 1) // 2 if h > 0 else 0


def convex(g):
    """g_0..g_C con g_C = 0: N_c = g_{c-1} - g_c decreciente y no negativa."""
    N = [g[c - 1] - g[c] for c in range(1, len(g))]
    return all(N[i] >= N[i + 1] for i in range(len(N) - 1)) and N[-1] >= 0


def inv(g, rr, m, W):
    """g = (g_1..g_{C-1}); rr igual largo. W = total actual (g_0)."""
    full = (W,) + g + (0,)
    if not convex(full):
        return False
    for c in range(len(g)):
        if g[c] > m:
            return False
        if not (T(g[c] - 1) <= rr[c] <= T(g[c] - 1) + g[c] * (m - g[c])):
            return False
    # presupuesto: rr_0 = suma de totales futuros; rr convexo con rr_C = 0
    r0 = sum(W - j for j in range(1, m + 1))
    R = (r0,) + rr + (0,)
    B = [R[c - 1] - 2 * R[c] + R[c + 1] for c in range(1, len(R) - 1)]
    if any(b < 0 for b in B):
        return False
    return True


@lru_cache(maxsize=None)
def completable(g, rr, m, W):
    if m == 0:
        return all(v == 0 for v in g) and all(v == 0 for v in rr)
    L = len(g)
    for x in itertools.product((0, 1), repeat=L):
        g2 = tuple(g[c] - x[c] for c in range(L))
        if min(g2, default=0) < 0:
            continue
        if not convex((W - 1,) + g2 + (0,)):
            continue
        rr2 = tuple(rr[c] - g2[c] for c in range(L))
        if min(rr2, default=0) < 0:
            continue
        if completable(g2, rr2, m - 1, W - 1):
            return True
    return False


if __name__ == "__main__":
    Wmax, Lmax = int(sys.argv[1]), int(sys.argv[2])
    tot = ok = 0
    bad = []
    for L in range(1, Lmax + 1):
        for W in range(3, Wmax + 1):
            for m in range(1, W - 1):          # la fila final tiene total W - m >= 2
                # enumerar g convexas
                for g in itertools.product(range(0, m + 1), repeat=L):
                    if any(g[i] < g[i + 1] for i in range(L - 1)):
                        continue
                    if not convex((W,) + g + (0,)):
                        continue
                    ranges = [range(T(g[c] - 1), T(g[c] - 1) + g[c] * (m - g[c]) + 1) for c in range(L)]
                    for rr in itertools.product(*ranges):
                        if not inv(g, rr, m, W):
                            continue
                        tot += 1
                        if completable(g, rr, m, W):
                            ok += 1
                        elif len(bad) < 15:
                            bad.append((W, m, g, rr))
    print("estados con I:", tot, "| completables:", ok, "| no completables:", tot - ok)
    for b in bad:
        print("   W=%d m=%d g=%s rr=%s" % b)
