"""Admisibles con 30 <= n <= 34: rectas largas mas dos tamanos medianos, cerca del maximo. Solo terminacion de G."""
import sys, time, random, itertools
sys.dont_write_bytecode = True
from math import comb
from collections import Counter
from rev import is_admissible, algG
def diag(b):
    return sum(max(0, x - i) for i, x in enumerate(sorted(b, reverse=True), start=1))
rng = random.Random(9); t0 = time.time(); tot = 0; fails = []
combos = [(n, K) for n in range(30, 34) for K in range(5, 16)]
rng.shuffle(combos)
per = 230.0 / len(combos)
for n, K in combos:
    k = n - K; area = comb(n, 2) - comb(K, 2); t1 = time.time()
    longs = []
    for x in range(1, 8):
        for c in itertools.combinations_with_replacement(range(K, max(4, K - 5), -1), x):
            if diag(c) <= k and sum(comb(m, 2) for m in c) <= area:
                longs.append(list(c))
    rng.shuffle(longs)
    for base in longs:
        if time.time() - t1 > per:
            break
        for B in range(3, min(K, 7) + 1):
            ymax = 0
            while is_admissible(n, K, base + [B] * (ymax + 1)):
                ymax += 1
            for y in sorted(set([ymax, max(0, ymax - 1), max(0, ymax - 2), max(0, ymax - 3), max(0, ymax - 4), max(0, ymax - 6), ymax // 2, ymax // 3])):
                b1 = base + [B] * y
                for C in range(3, B):
                    zmax = 0
                    while is_admissible(n, K, b1 + [C] * (zmax + 1)):
                        zmax += 1
                    for z in sorted(set([zmax, max(0, zmax - 1), max(0, zmax - 2), zmax // 2])):
                        big = sorted(b1 + [C] * z, reverse=True)
                        tot += 1
                        ch, ok = algG(K, k, [m - 1 for m in big])
                        if not ok:
                            fails.append((n, K, sorted(Counter(big).items(), reverse=True)))
                if B == 3:
                    tot += 1
                    ch, ok = algG(K, k, [m - 1 for m in sorted(b1, reverse=True)])
                    if not ok:
                        fails.append((n, K, sorted(Counter(b1).items(), reverse=True)))
print("casos:", tot, "| fallas:", len(fails), "| %.0fs" % (time.time() - t0))
for f in sorted(fails)[:6]:
    print("  FALLA admisible n=%d K=%d %s" % f)
