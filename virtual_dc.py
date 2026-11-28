"""Hipotesis: identidad de pares + rectas no mayores que L0 + condicion diagonal => el Modelo C tiene solucion entera.
Genera presupuestos al azar que cumplen la condicion diagonal (muchos en el borde) y resuelve."""
import random
import sys
from math import comb
from virtual_c import solve_c, rows_from_chains
from virtual_check import verify_rows, nested_rows


def dc_value(rest):
    s = sorted(rest, reverse=True)
    return sum(max(0, K - (i + 1)) for i, K in enumerate(s))


def gen(K, k, rng, fill):
    n = K + k
    left = comb(n, 2) - comb(K, 2)
    rest = []
    for _ in range(300):
        m = rng.randint(3, K) if K >= 3 else 2
        if m < 3 or comb(m, 2) > left:
            continue
        cand = rest + [m]
        if dc_value(cand) <= k and rng.random() < fill:
            rest = cand
            left -= comb(m, 2)
    # preferir rectas grandes al principio en la mitad de los casos
    rest += [2] * left
    return sorted(rest, reverse=True)


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    ok = bad = tight = dense = 0
    ex = []
    for _ in range(trials):
        K = rng.randint(3, 10)
        k = rng.randint(1, 15)
        rest = gen(K, k, rng, rng.choice([0.2, 0.6, 1.0, 1.0]))
        n = K + k
        sizes = [K] + rest
        assert dc_value(rest) <= k
        tight += dc_value(rest) == k
        dense += rest.count(2) <= 2
        M = solve_c(n, sizes, K)
        if M is None:
            bad += 1
            if len(ex) < 10:
                ex.append((K, k, [m for m in rest if m > 2], rest.count(2)))
            continue
        rows = rows_from_chains(n, M)
        assert nested_rows(rows)
        verify_rows(n, sizes, rows)
        ok += 1
    print("casos:", trials, "| con solucion:", ok, "| SIN solucion:", bad, "| diagonal ajustada:", tight, "| densos (<= 2 rectas de 2 puntos):", dense)
    for e in ex:
        print("   SIN solucion: K=%d k=%d rectas=%s rectas de 2: %d" % e)
