"""Busqueda dirigida de espacios lineales REALES con menos de 45 puntos donde G no termina bien."""
import sys, random, time
sys.dont_write_bytecode = True
from collections import Counter
from rev import *
def pg2_prime(q):
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = [tuple(i for p, i in idx.items() if (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0) for L in pts]
    return len(pts), lines
planes = {q: pg2_cyclic(q, p) for q, p in ((7, 7), (8, 2), (9, 3))}
for q in (11, 13):
    planes[q] = pg2_prime(q)
rng = random.Random(int(sys.argv[1])); T = float(sys.argv[2])
t0 = time.time(); S = Counter(); fails = []
while time.time() - t0 < T:
    q = rng.choice(sorted(planes)); v, L = planes[q]
    center = rng.randrange(v)
    thru = [i for i, H in enumerate(L) if center in H]
    s = rng.randint(2, min(6, q + 1)); t = rng.choice([0, 0, 1, 2, 3])
    chosen = rng.sample(thru, s) + rng.sample(range(len(L)), t)
    keep = set(p for i in chosen for p in L[i])
    if rng.random() < 0.3:
        keep.discard(center)
    for p in rng.sample(sorted(keep), min(len(keep) - 4, rng.choice([0, 0, 1, 2, 3, 4, 6, 9]))):
        keep.discard(p)
    n2, l2 = restrict(v, L, keep)
    sizes = sorted((len(x) for x in l2), reverse=True)
    if not (20 <= n2 <= 44) or sizes[0] > n2 - 1 or sizes[1] <= 2:
        continue
    S["reales"] += 1
    ch, ok = algG(sizes[0], n2 - sizes[0], [x - 1 for x in sizes[1:]])
    if not ok:
        S["G_NO_TERMINA_BIEN"] += 1
        fails.append((n2, q, sorted(Counter(sizes).items(), reverse=True), sorted(keep)))
print("reales con 20 <= n <= 44:", dict(S), flush=True)
fails.sort()
for f in fails[:5]:
    print("  FALLA REAL n=%d q=%d tamanos=%s puntos=%s" % f)
