"""Busca casos del Corolario 27 (falla (R3), vale el Lema 25 en el resto) dentro de PG(2,q):
p, un rayo entero, una exterior larga casi entera, y puntos al azar. Verifica los que aparecen.
Uso: python3 p2_test9.py q cantidad semilla extra_max
"""
import sys, random
from collections import Counter
from p2_core import *
from p2_test2 import control_T24

q, cant, seed, xmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
lines = [frozenset(i for i, P in enumerate(pts) if (L[0] * P[0] + L[1] * P[1] + L[2] * P[2]) % q == 0) for L in pts]
st = Counter()
for it in range(cant):
    p0 = rng.randrange(len(pts))
    rays = [L for L in lines if p0 in L]
    L = rng.choice(rays)
    M0 = rng.choice([M for M in lines if p0 not in M])
    S = set(L) | set(M0)
    S.discard(rng.choice([x for x in M0 if x not in L]))  # H = q = g_1
    resto = [x for x in range(len(pts)) if x not in S]
    S |= set(rng.sample(resto, rng.randint(1, xmax)))
    S = sorted(S)
    idx = {x: i for i, x in enumerate(S)}
    big = [tuple(idx[x] for x in Lx if x in idx) for Lx in lines if len([x for x in Lx if x in idx]) >= 3]
    m = len(S)
    rectas = completar(m, big)
    p = idx[p0]
    Wq, rsQ, _ = Q_rectas(m, rectas, p)
    if any(len(Lx) == Wq for Lx in rsQ):
        continue
    st["espacios"] += 1
    antes = st["C27 hip"]
    control_T24(m, rectas, p, st, {}, cor27=True)
print(dict(st))
