# Controles de la biblioteca: h por bases contra la formula del numerador; Gamma contra el conteo directo.
import os, sys, pickle, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import *
ROOT = os.path.abspath(os.path.join(BASE, '..', '..'))
cat = pickle.load(open(os.path.join(ROOT, 'catalog3_8.pkl'), 'rb'))
rng = random.Random(1)
nh = bad = 0
for m in range(4, 8):
    for bigs in cat[m]:
        for _ in range(2):
            w = [rng.randint(1, 3) for _ in range(m)]
            nh += 1
            if hvec(m, bigs, w) != hvec_formula(m, bigs, w):
                bad += 1; print('h distinto', m, bigs, w)
print('h: casos', nh, 'diferencias', bad)

def gamma_direct(apex, w):
    n = sum(w)
    gens = set(stype(v, apex, w) for v in vertices(apex))
    inI = lambda mn: any(all(mn[k] >= g[k] for k in range(3)) for g in gens)
    S = set((a, b, d - a - b) for d in range(n + 1) for a in range(d + 1) for b in range(d + 1 - a) if not inI((a, b, d - a - b)))
    if any(sum(x) == n for x in S): return None
    hil = [0] * (n + 1)
    for x in S: hil[sum(x)] += 1
    while hil and hil[-1] == 0: hil.pop()
    top = len(hil) - 1
    pure = all(sum(x) == top or any(tuple(x[k] + (k == j) for k in range(3)) in S for j in range(3)) for x in S)
    return hil, pure
ng = bad = 0
for t in range(300):
    m = rng.randint(3, 6)
    apex = [(rng.randint(-6, 6), rng.randint(-6, 6)) for _ in range(m)]
    if len(set(apex)) < m: continue
    w = [rng.randint(1, 3) for _ in range(m)]
    a, b = gamma(apex, w), gamma_direct(apex, w)
    ng += 1
    if a != b: bad += 1; print('gamma distinto', apex, w, a, b)
print('gamma: casos', ng, 'diferencias', bad)
