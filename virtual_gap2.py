"""Brecha real/entera del Problema SA y del Problema U con presupuestos 'de rectas'.

Presupuesto de rectas: multiconjunto de tamanos m_j >= 2 (rectas virtuales distintas de L0) con
sum_j C(m_j, 2) = C(n, 2) - C(K, 2).  BB_c = sum_j (m_j - c)^+.
No se pide que exista un espacio lineal con esos tamanos.
"""
import random
import sys
from math import comb
from virtual_gap import solve


def random_lines(K, k, rng, maxsize):
    """Tamanos al azar con suma de pares exacta; rellena con rectas de 2 puntos."""
    n = K + k
    total = comb(n, 2) - comb(K, 2)
    sizes = []
    left = total
    for _ in range(rng.randint(0, 12)):
        m = rng.randint(3, maxsize)
        if comb(m, 2) <= left:
            sizes.append(m)
            left -= comb(m, 2)
    sizes += [2] * left
    return sorted(sizes, reverse=True)


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    stats = {"SA": [0, 0, 0], "U": [0, 0, 0]}
    ex = {"SA": [], "U": []}
    for _ in range(trials):
        K = rng.randint(2, 7)
        k = rng.randint(2, 10)
        maxsize = rng.randint(3, max(3, min(K + 2, 8)))
        sizes = random_lines(K, k, rng, maxsize)
        C = max(sizes) - 1
        BB = [sum(max(0, m - c) for m in sizes) for c in range(1, C + 1)]
        for key, unit in (("SA", False), ("U", True)):
            a = solve(K, k, BB, False, unit)
            b = solve(K, k, BB, True, unit) if a else False
            if a and b:
                stats[key][0] += 1
            elif a:
                stats[key][1] += 1
                if len(ex[key]) < 8:
                    ex[key].append((K, k, [m for m in sizes if m > 2]))
            else:
                stats[key][2] += 1
    for key in ("SA", "U"):
        print(key, "| ambas:", stats[key][0], "| solo real:", stats[key][1], "| ninguna:", stats[key][2])
        for e in ex[key]:
            print("   solo real: K=%d k=%d rectas=%s" % e)
