# Ascenso sobre apices enteros: minimiza el defecto sum_S |c_A(S) - [S bloque de N]| (|S| >= 2). Sin suponer estrellas.
import os, sys, json, random, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import *
import censo

def defect(apex, blocks):
    c = cell_coeffs(apex); d = 0
    for S, k in c.items():
        if len(S) >= 2: d += abs(k - (1 if S in blocks else 0))
    for B in blocks:
        if B not in c: d += 1
    return d

def climb(m, bigs, budget, rng, G=12):
    cov = set()
    for B in bigs: cov.update(itertools.combinations(sorted(B), 2))
    blocks = set(frozenset(B) for B in bigs) | set(frozenset(p) for p in itertools.combinations(range(m), 2) if p not in cov)
    t0 = time.time(); best = (10 ** 9, None)
    while time.time() - t0 < budget:
        ap = [(rng.randint(-G, G), rng.randint(-G, G)) for _ in range(m)]
        if len(set(ap)) < m: continue
        d = defect(ap, blocks); stall = 0
        while d > 0 and stall < 400 and time.time() - t0 < budget:
            p = rng.randrange(m); dx, dy = rng.choice([(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)])
            s = rng.randint(1, 3)
            new = list(ap); new[p] = (ap[p][0] + s * dx, ap[p][1] + s * dy)
            if len(set(new)) < m: continue
            d2 = defect(new, blocks)
            if d2 <= d:
                stall = 0 if d2 < d else stall + 1
                ap, d = new, d2
            else: stall += 1
        if d < best[0]: best = (d, ap)
        if d == 0 and is_universal(m, bigs, ap, rng): return ap, 0
    return None, best[0]

if __name__ == '__main__':
    budget, seed = float(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed); out = []
    for mk in sys.argv[3].split(','):
        m, idx = map(int, mk.split('_'))
        bigs = censo.cat[m][idx]
        ap, d = climb(m, bigs, budget, rng)
        out.append({'m': m, 'idx': idx, 'rectas': [list(B) for B in bigs], 'realizada': ap is not None, 'apices': ap, 'mejor_defecto': d})
        print(m, idx, 'SI' if ap else 'NO', 'mejor defecto', d, ap, flush=True)
    json.dump(out, open(os.path.join(BASE, 'ascenso_%s.json' % sys.argv[3].replace(',', '-')[:30]), 'w'), indent=1)
