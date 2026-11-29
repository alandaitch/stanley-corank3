"""AG(2,q) más un punto p del infinito, y quitas chicas: busca casos del Corolario 27
(falla (R3), vale la condición del Lema 25) y los verifica.
Uso: python3 p2_test8.py q quitas semilla
"""
import sys, random
from collections import Counter
from p2_core import *
from p2_test2 import control_T24

q, nq, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
lines = [frozenset(i for i, P in enumerate(pts) if (L[0] * P[0] + L[1] * P[1] + L[2] * P[2]) % q == 0) for L in pts]
p0 = len(pts) - 1  # (0,0,1)
ray_lines = [L for L in lines if p0 in L]
kill = [L for L in ray_lines if 0 not in L][0]
base = [x for x in range(len(pts)) if x not in kill or x == p0]
st = Counter()
for it in range(nq):
    S = set(base)
    quita = rng.sample([x for x in base if x != p0], rng.randint(0, 3)) if it else []
    S -= set(quita)
    S = sorted(S)
    idx = {x: i for i, x in enumerate(S)}
    big = [tuple(idx[x] for x in L if x in idx) for L in lines if len([x for x in L if x in idx]) >= 3]
    m = len(S)
    rectas = completar(m, big)
    p = idx[p0]
    hs = {}
    control_T24(m, rectas, p, st, hs, cor27=True)
    print(it, m, dict(st), flush=True)
