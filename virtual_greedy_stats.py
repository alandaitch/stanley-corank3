"""Estadisticas de la regla voraz: desperdicio, holgura, causas de falla. Prueba presupuestos al azar."""
import random
import sys
from math import comb
from virtual_greedy import greedy
from virtual_dc import gen, dc_value
from virtual_c import solve_c


def run(K, k, rest):
    big = [m for m in rest if m >= 3]
    ch = greedy(K, k, big)
    return ch


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    ok = bad = 0
    bad_ilp_ok = 0
    ex = []
    for _ in range(trials):
        K = rng.randint(3, 12)
        k = rng.randint(1, 30)
        rest = gen(K, k, rng, rng.choice([0.2, 0.6, 1.0, 1.0]))
        ch = run(K, k, rest)
        if ch is None:
            bad += 1
            n = K + k
            if n <= 26:
                M = solve_c(n, [K] + rest, K)
                bad_ilp_ok += M is not None
            if len(ex) < 12:
                ex.append((K, k, [m for m in rest if m > 2], rest.count(2)))
        else:
            ok += 1
    print("presupuestos con condicion diagonal:", trials, "| regla voraz bien:", ok, "| falla:", bad, "| fallas con solucion entera:", bad_ilp_ok)
    for e in ex:
        print("   falla: K=%d k=%d rectas=%s rectas de 2: %d" % e)
