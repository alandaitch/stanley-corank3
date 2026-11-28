"""Busca fallas de D en datos al azar con (F1) y (F3). Clasifica por (F2) y (F4)."""
import sys, random
from math import comb
from collections import Counter
from algoD import algoD

rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2])
tot = Counter(); fal = Counter(); ej = []
for _ in range(N):
    J = rng.randint(1, 9)
    K = J + 2 + rng.choice([0, 0, 0, 1, 2, 5])
    k = J + 1 + rng.choice([0, 1, 2, 3, rng.randint(0, 12), rng.randint(0, 60)])
    n = K + k
    area = k * K + comb(k, 2)
    modo = rng.choice(["chico", "medio", "grande", "mixto"])
    top = {"chico": 3, "medio": 2 * J + 3, "grande": area, "mixto": k}[modo]
    beta = sorted([rng.randint(1, max(1, top)) for _ in range(J)], reverse=True)
    b = area - sum((j + 2) * x for j, x in enumerate(beta))
    if b < beta[0]:
        continue
    f2 = b >= n - 1
    f4 = 1 + sum(min(j + 2, x) for j, x in enumerate(beta)) <= k      # suma_{j>=0} min(j+1, beta_j) <= k
    big = []
    for j in range(J, 0, -1):
        big += [j + 2] * (beta[j - 1] - (beta[j] if j < J else 0))
    key = ("F2" if f2 else "no F2", "F4" if f4 else "no F4")
    tot[key] += 1
    ch, info = algoD(K, k, big)
    if ch is None:
        fal[key] += 1
        if f2 and f4 and len(ej) < 10: ej.append((K, k, beta, b, info))
for key in sorted(tot):
    print(key, "casos:", tot[key], "| fallas de D:", fal[key])
for e in ej: print("FALLA CON F2 y F4:", e)
