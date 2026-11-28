"""Enumera todos los multiconjuntos de tamanos admisibles y resuelve el Modelo C.

Admisible para (n, K): tamanos K_1 >= K_2 >= ... en [3, K], con
  suma C(K_i, 2) <= C(n,2) - C(K,2)   (el resto son rectas de 2 puntos)
  suma (K_i - i)^+ <= k = n - K       (condicion diagonal)
Todo espacio lineal de n puntos con recta mayor de K puntos da un multiconjunto admisible.
Uso: python3 virtual_enum.py contar nmax | python3 virtual_enum.py resolver n
"""
import sys
import time
from math import comb


def candidates(n, K):
    """Genera las listas decrecientes de tamanos de las rectas grandes distintas de L0."""
    k = n - K
    area = comb(n, 2) - comb(K, 2)
    out = []

    def rec(prefix, maxsize, left, dc):
        out.append(list(prefix))
        i = len(prefix)
        for m in range(maxsize, 2, -1):
            c = comb(m, 2)
            if c > left:
                continue
            d = dc + max(0, m - (i + 1))
            if d > k:
                continue
            prefix.append(m)
            rec(prefix, m, left - c, d)
            prefix.pop()

    rec([], K, area, 0)
    return out


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "contar":
        nmax = int(sys.argv[2])
        for n in range(4, nmax + 1):
            tot = 0
            for K in range(3, n):
                tot += len(candidates(n, K))
            print("n =", n, "| multiconjuntos admisibles:", tot, flush=True)
    else:
        from virtual_c import solve_c, rows_from_chains
        from virtual_check import verify_rows, nested_rows
        n = int(sys.argv[2])
        t0 = time.time()
        tot = bad = 0
        for K in range(3, n):
            for big in candidates(n, K):
                area = comb(n, 2) - comb(K, 2)
                sizes = [K] + big + [2] * (area - sum(comb(m, 2) for m in big))
                M = solve_c(n, sizes, K)
                tot += 1
                if M is None:
                    bad += 1
                    print("SIN SOLUCION: n=%d K=%d rectas=%s" % (n, K, big), flush=True)
                    continue
                rows = rows_from_chains(n, M)
                assert nested_rows(rows)
                verify_rows(n, sizes, rows)
        print("n = %d | multiconjuntos admisibles: %d | sin solucion: %d | segundos: %.0f" % (n, tot, bad, time.time() - t0), flush=True)
