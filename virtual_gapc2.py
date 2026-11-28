"""Modelo C con presupuestos de rectas virtuales densos y ralos.
Hipotesis: hay solucion entera si y solo si K_L - 1 <= k para toda recta L distinta de L0 (y K_L <= K)."""
import random
import sys
from math import comb
from virtual_c import solve_c, rows_from_chains
from virtual_check import verify_rows, nested_rows


def dense_lines(K, k, rng, maxsize, fill):
    n = K + k
    left = comb(n, 2) - comb(K, 2)
    sizes = []
    tries = 0
    while tries < 200:
        tries += 1
        m = rng.randint(3, maxsize)
        if comb(m, 2) <= left and rng.random() < fill:
            sizes.append(m); left -= comb(m, 2)
        elif rng.random() > fill:
            break
    sizes += [2] * left
    return sorted(sizes, reverse=True)


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    res = {}
    ex = []
    for _ in range(trials):
        K = rng.randint(2, 9)
        k = rng.randint(1, 14)
        maxsize = rng.randint(3, max(3, K))
        rest = dense_lines(K, k, rng, maxsize, rng.choice([0.3, 0.7, 0.95, 1.0]))
        n = K + k
        sizes = [K] + rest
        fits = all(m - 1 <= k for m in rest)
        M = solve_c(n, sizes, K)
        ok = M is not None
        if ok:
            rows = rows_from_chains(n, M)
            assert nested_rows(rows)
            verify_rows(n, sizes, rows)
        res[(fits, ok)] = res.get((fits, ok), 0) + 1
        if fits != ok and len(ex) < 12:
            ex.append((K, k, [m for m in rest if m > 2], "cabe" if fits else "no cabe", "con solucion" if ok else "SIN solucion"))
    print("resultado (cabe, tiene solucion):", sorted(res.items()))
    for e in ex:
        print("   ", e)
