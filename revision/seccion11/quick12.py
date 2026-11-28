"""Espacios reales: planos proyectivos con pocos puntos borrados y subconjuntos al azar. Solo terminacion de G y (E1)-(E3)."""
import sys, random, time
sys.dont_write_bytecode = True
from collections import Counter
from rev import *
from tests import labels_only
def pg2_prime(q):
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = [tuple(i for p, i in idx.items() if (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0) for L in pts]
    return len(pts), lines
planes = [pg2_cyclic(q, p) for q, p in ((3, 3), (4, 2), (5, 5), (7, 7), (8, 2), (9, 3))] + [pg2_prime(11), pg2_prime(13)]
rng = random.Random(21); t0 = time.time(); S = Counter(); fails = []
while time.time() - t0 < 75:
    v, L = rng.choice(planes)
    size = max(6, v - rng.randint(1, 14)) if rng.random() < 0.5 else rng.randint(6, v - 1)
    n2, l2 = restrict(v, L, rng.sample(range(v), size))
    sizes = sorted((len(x) for x in l2), reverse=True)
    if len(sizes) < 2 or sizes[0] > n2 - 1 or sizes[1] <= 2:
        continue
    S["reales"] += 1; S["n>22"] += n2 > 22; S["pocos_borrados"] += v - n2 <= 14
    if not labels_only(n2, sizes[0], [s for s in sizes[1:] if s >= 3]):
        S["G_NO_TERMINA_BIEN"] += 1
        fails.append((n2, v, sorted(Counter(sizes).items(), reverse=True)))
print("planos perforados:", dict(S), "| %.0fs" % (time.time() - t0))
for f in sorted(fails)[:5]:
    print("  FALLA REAL n=%d (plano de %d puntos) tamanos=%s" % f)
