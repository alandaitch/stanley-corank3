# Existencia (por SAT) de los ideales unitarios que piden los Lemas 3 y 4 en la forma que usa la nota.
# Lema 3 (permutado): G_T^0 puro, con la serie de T, que evita (0, m-3-3b, 3b) para b < c, c = min(L3(T), m//3).
# Lema 4: G_Q^0 puro, con la serie de Q, que contiene (n-3, 0, 0).
import random, signal, sys, json
from itertools import combinations
from lib import *
from gen import KNOWN, random_packing
signal.alarm(int(sys.argv[1]) if len(sys.argv) > 1 else 600)
rng = random.Random(11)
res = {'L3_ok': 0, 'L3_falla': 0, 'L4_ok': 0, 'L4_falla': 0, 'matroides': 0}
fallas = []
def rand_matroid(m):
    pts = list(range(m)); used = set(); big = []
    # una recta grande a veces
    if m >= 5 and rng.random() < 0.4:
        k = rng.randint(4, max(4, m - 2)); L = frozenset(rng.sample(pts, k))
        big.append(L); used.update(combinations(sorted(L), 2))
    for L in random_packing(m, rng, tries=rng.randint(0, 400)):
        prs = list(combinations(sorted(L), 2))
        if any(p in used for p in prs): continue
        used.update(prs); big.append(L)
    return big
cases = []
for m in range(4, 13):
    for k in range(25):
        cases.append((m, rand_matroid(m)))
    for nm, tr in KNOWN.get(m, []):
        cases.append((m, list(tr)))
for (m, big) in cases:
    lines = all_lines(m, big)
    if not is_rank3(range(m), lines):
        continue
    res['matroides'] += 1
    h = unit_hvector(list(range(m)), lines)
    L3 = L3_of(list(range(m)), lines)
    c = min(L3, m // 3)
    out = [(0, m - 3 - 3 * b, 3 * b) for b in range(c)]
    G = unit_ideal(m - 3, h, must_out=out)
    if G in (None, 'unknown'):
        res['L3_falla'] += 1; fallas.append(('L3', m, [sorted(L) for L in big], c, str(G)))
    else:
        assert check_unit(G, m - 3, h); res['L3_ok'] += 1
    G4 = unit_ideal(m - 3, h, must_in=[(m - 3, 0, 0)])
    if G4 in (None, 'unknown'):
        res['L4_falla'] += 1; fallas.append(('L4', m, [sorted(L) for L in big], str(G4)))
    else:
        assert check_unit(G4, m - 3, h); res['L4_ok'] += 1
print(json.dumps(res))
for f in fallas[:10]: print('FALLA', f)
