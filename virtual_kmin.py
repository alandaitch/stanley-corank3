"""Para un multiconjunto de rectas grandes (distintas de L0) y K = |L0|, busca el minimo k con solucion del Modelo C.
Compara con: cota por pares (area), cota diagonal, y cota de union de las j rectas mayores."""
import sys
from math import comb
from virtual_c import solve_c


def feasible(K, k, big):
    n = K + k
    left = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)
    if left < 0:
        return None
    return solve_c(n, [K] + big + [2] * left, K) is not None


def kmin(K, big, kmax=60):
    for k in range(1, kmax):
        r = feasible(K, k, big)
        if r:
            return k
    return None


def area_bound(K, big):
    k = 1
    while comb(K + k, 2) - comb(K, 2) < sum(comb(m, 2) for m in big):
        k += 1
    return k


def dc(big):
    return sum(max(0, m - i - 1) for i, m in enumerate(sorted(big, reverse=True)))


if __name__ == "__main__":
    tests = [
        (8, [7, 7, 7]), (8, [7, 7]), (8, [7]), (7, [7, 7, 7, 7]), (6, [6] * 6), (6, [6] * 10), (5, [5] * 12),
        (4, [4] * 12), (4, [4] * 20), (5, [5] * 30), (9, [9, 8, 7, 6, 5]), (9, [9, 9, 9, 9, 9]),
        (10, [10, 9, 3, 3, 3]), (6, [6, 5, 5, 4, 4, 4]), (7, [7, 6, 6, 5, 5, 4, 4, 3, 3]), (3, [3] * 26), (3, [3] * 40),
        (7, [7] * 56), (6, [6] * 30), (8, [8] * 8), (8, [8] * 20),
    ]
    for K, big in tests:
        km = kmin(K, big)
        print("K=%d rectas=%s | k minimo: %s | cota de area: %d | diagonal: %d" % (
            K, (big if len(big) <= 9 else "%d x %d" % (len(big), big[0])), km, area_bound(K, big), dc(big)), flush=True)
