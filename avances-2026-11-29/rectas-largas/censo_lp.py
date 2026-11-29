# Busqueda dirigida con programacion lineal: para cada asignacion de direcciones (estrellas, con apice opcional en el centro),
# decide por PL si las desigualdades estrictas son factibles; si lo son, muestrea puntos interiores y prueba el criterio de celdas.
import os, sys, json, random, itertools, time
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import *
import censo

def lp_point(basis, ineq, rng=None):
    B = np.array(basis, dtype=float).T  # nv x nb
    A = np.array(ineq, dtype=float) @ B  # ni x nb
    nb = A.shape[1]
    obj = np.zeros(nb) if rng is None else np.array([rng.gauss(0, 1) for _ in range(nb)])
    res = linprog(obj, A_ub=-A, b_ub=-np.ones(A.shape[0]), bounds=[(-30, 30)] * nb, method='highs')
    return None if res.status != 0 else res.x

def search_lp(m, bigs, budget, rng, center=True):
    lines = [tuple(B) for B in bigs]
    t0 = time.time(); nassign = nfeas = nsamp = 0
    while time.time() - t0 < budget:
        dirs = {}
        for li, L in enumerate(lines):
            while True:
                d = [rng.randrange(3) for _ in L]
                if center and rng.random() < 0.3: d[rng.randrange(len(L))] = 3
                if len(set(d) - {3}) >= 2 or (3 in d and len(set(d)) >= 2): break
            for p, j in zip(L, d): dirs[(li, p)] = j
        basis, ineq = setup(m, lines, dirs)
        nassign += 1
        x = lp_point(basis, ineq)
        if x is None: continue
        nfeas += 1
        pts = [x] + [lp_point(basis, ineq, rng) for _ in range(4)]
        for _ in range(30):
            wts = [rng.random() for _ in pts]; tw = sum(wts)
            y = sum((wi / tw) * p for wi, p in zip(wts, pts))
            lam = rng.choice([2, 3, 4, 6])
            c = [int(round(lam * xi)) + rng.randint(-1, 1) for xi in y]
            v = [sum(ci * b[i] for ci, b in zip(c, basis)) for i in range(len(basis[0]))]
            if any(sum(a * b for a, b in zip(s, v)) <= 0 for s in ineq): continue
            apex = [(v[2 * p], v[2 * p + 1]) for p in range(m)]
            if len(set(apex)) < m: continue
            nsamp += 1
            if cell_criterion(apex, m, bigs) and is_universal(m, bigs, apex, rng):
                return apex, dirs, (nassign, nfeas, nsamp)
    return None, None, (nassign, nfeas, nsamp)

if __name__ == '__main__':
    budget, seed = float(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed); out = []
    for mk in sys.argv[3].split(','):
        m, idx = map(int, mk.split('_'))
        bigs = censo.cat[m][idx]
        ap, dirs, st = search_lp(m, bigs, budget, rng)
        out.append({'m': m, 'idx': idx, 'rectas': [list(B) for B in bigs], 'realizada': ap is not None, 'apices': ap,
                    'asignaciones': st[0], 'factibles': st[1], 'muestras': st[2]})
        print(m, idx, [len(B) for B in bigs], 'SI' if ap else 'NO', 'asignaciones/factibles/muestras', st, flush=True)
    json.dump(out, open(os.path.join(BASE, 'lp_%s.json' % sys.argv[3].replace(',', '-')[:40]), 'w'), indent=1)
