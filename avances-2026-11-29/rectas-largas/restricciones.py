# Para cada geometria de 8 puntos: clases de isomorfismo de sus restricciones a 7 puntos (indices del catalogo m = 7).
import os, sys, pickle, itertools, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import BASE
ROOT = os.path.abspath(os.path.join(BASE, '..', '..'))
sys.path.insert(0, ROOT)
from catalog3 import isomorphic, invariant
cat = pickle.load(open(os.path.join(ROOT, 'catalog3_8.pkl'), 'rb'))

def restrict(m, bigs, S):
    idx = {p: i for i, p in enumerate(S)}
    return [tuple(sorted(idx[p] for p in B if p in idx)) for B in bigs if sum(p in idx for p in B) >= 3]

def classify(m, bigs):
    inv = invariant(m, bigs)
    for i, b2 in enumerate(cat[m]):
        if invariant(m, b2) == inv and isomorphic(m, bigs, b2): return i
    return -1  # restriccion de rango 2

out = {}
for m in (7, 8):
    for idx, bigs in enumerate(cat[m]):
        subs = sorted(set(classify(m - 1, restrict(m, bigs, S)) for S in itertools.combinations(range(m), m - 1)))
        out['%d,%d' % (m, idx)] = subs
json.dump(out, open(os.path.join(BASE, 'restricciones.json'), 'w'))
print(out)
