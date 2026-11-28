"""Enumera multiconjuntos de rectas grandes (3..K) para K y k chicos. Lista los casos donde el area alcanza
pero el Modelo C no tiene solucion. Muestra la condicion diagonal y la union minima de las rectas."""
import itertools
import sys
from math import comb
from virtual_c import solve_c


def dc(big):
    return sum(max(0, m - i - 1) for i, m in enumerate(sorted(big, reverse=True)))


if __name__ == "__main__":
    Kmax, kmax, tmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    tot = fails = 0
    for K in range(3, Kmax + 1):
        for k in range(1, kmax + 1):
            n = K + k
            area = comb(n, 2) - comb(K, 2)
            for t in range(1, tmax + 1):
                for big in itertools.combinations_with_replacement(range(K, 2, -1), t):
                    big = list(big)
                    used = sum(comb(m, 2) for m in big)
                    if used > area:
                        continue
                    tot += 1
                    sizes = [K] + big + [2] * (area - used)
                    if solve_c(n, sizes, K) is None:
                        fails += 1
                        print("FALLA K=%d k=%d rectas=%s | diagonal=%d (k=%d) | rectas de 2: %d" % (K, k, big, dc(big), k, area - used), flush=True)
    print("casos con area suficiente:", tot, "| fallas:", fails)
