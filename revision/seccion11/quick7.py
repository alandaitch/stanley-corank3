"""Busqueda dirigida de multiconjuntos admisibles con 28 <= n <= 34 donde G no termina bien."""
import sys, random, time
sys.dont_write_bytecode = True
from math import comb
from rev import is_admissible, algG
rng = random.Random(int(sys.argv[1]))
T = float(sys.argv[2])
t0 = time.time(); tot = 0; fails = {}
def diag(b):
    return sum(max(0, x - i) for i, x in enumerate(sorted(b, reverse=True), start=1))
while time.time() - t0 < T:
    n = rng.randint(28, 34)
    K = rng.randint(5, min(14, n - 6))
    k = n - K
    area = comb(n, 2) - comb(K, 2)
    big = []
    for _ in range(rng.randint(1, 6)):
        m = rng.randint(max(5, K - 3), K)
        if diag(big + [m]) <= k and sum(comb(x, 2) for x in big + [m]) <= area:
            big.append(m)
    if not big:
        continue
    pool = rng.sample(range(3, min(K, 7) + 1), rng.choice([1, 1, 2]))
    stop = rng.choice([0.0, 0.0, 0.01, 0.03])
    left = area - sum(comb(x, 2) for x in big)
    misses = 0
    while misses < 4:
        m = rng.choice(pool)
        if comb(m, 2) <= left and diag(big + [m]) <= k:
            big.append(m); left -= comb(m, 2)
        else:
            misses += 1
        if rng.random() < stop:
            break
    big.sort(reverse=True)
    assert is_admissible(n, K, big)
    tot += 1
    ch, ok = algG(K, k, [m - 1 for m in big])
    if not ok:
        fails.setdefault(n, []).append((K, big))
print("dirigida: casos", tot, "| fallas por n:", {n: len(v) for n, v in sorted(fails.items())}, flush=True)
for n in sorted(fails)[:3]:
    for K, big in fails[n][:3]:
        from collections import Counter
        print("  FALLA admisible n=%d K=%d rectas=%s rectas de 2=%d" % (n, K, sorted(Counter(big).items(), reverse=True), comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)))
