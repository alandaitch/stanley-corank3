"""Brecha real/entera del Modelo C con presupuestos de rectas virtuales (no pide espacio lineal)."""
import random
import sys
from math import comb
from virtual_c import solve_c
from virtual_gap2 import random_lines


def diag_cond(sizes_rest, k):
    """Condicion diagonal: sum_i (K_i - i)^+ <= k, con las rectas ordenadas de mayor a menor (sin L0)."""
    s = sorted(sizes_rest, reverse=True)
    return sum(max(0, K - (i + 1)) for i, K in enumerate(s)) <= k


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    both = lp_only = none = 0
    dc_fail = 0
    ex = []
    for _ in range(trials):
        K = rng.randint(2, 7)
        k = rng.randint(2, 10)
        maxsize = rng.randint(3, max(3, min(K, 8)))      # rectas no mayores que L0
        rest = random_lines(K, k, rng, maxsize)
        n = K + k
        sizes = [K] + rest
        a = solve_c(n, sizes, K, integer=False)
        b = solve_c(n, sizes, K, integer=True) if a else None
        dc = diag_cond(rest, k)
        if a and b is not None:
            both += 1
        elif a:
            lp_only += 1
            if len(ex) < 10:
                ex.append((K, k, [m for m in rest if m > 2], dc))
        else:
            none += 1
            if dc:
                dc_fail += 1
                if len(ex) < 10:
                    ex.append(("SIN SOLUCION REAL CON CONDICION DIAGONAL", K, k, [m for m in rest if m > 2]))
    print("Modelo C | ambas:", both, "| solo real:", lp_only, "| ninguna:", none, "| ninguna pese a condicion diagonal:", dc_fail)
    for e in ex:
        print("   ", e)
