# Teorema 1' y Lema 1': torres virtuales. Control con espacios al azar dentro de PG(2,8) y los pares duros.
import sys, os, random, json
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_lib import *

def todo(S, lines, p, gfin, aa=(1, 2)):
    g, ells = perfil(S, lines, p)
    W, e, H, J, E = datos(g, ells)
    T = torre(g, gfin)
    pred = (gfin <= g[1]) or (gfin == g[0])
    # existencia de alguna torre que baja de a uno: valor gfin-1 presente o gfin == 1 con ... (argumento del texto)
    ms = []
    for gi in g:
        ms += list(range(gi))
    for v in range(gfin):
        ms.remove(v)
    out = dict(pred=pred, capas=T['ok'])
    if not T['ok']:
        # argumento: si g2 < gfin < g1, el valor gfin-1 falta y hay valores >= gfin
        out['falta'] = (gfin - 1) not in ms and any(x >= gfin for x in ms)
        return out
    k, Hs = T['k'], T['Hs']
    filas = filas_de(Hs)
    # identidad de area
    out['area'] = sum(Hs) == 2 * E[0] + sum(E[1:]) + e if J >= 1 else sum(Hs) == e
    # filas: gfin de longitud k
    out['filas'] = filas.count(k) == gfin and sorted(x for x in filas if x < k) == sorted(x for x in range(1, k) if x not in T['Z'])
    if J < 1:
        cad = []
        ok = True
    else:
        ok, cad, info = algT(k, filas, E)
    out['T'] = ok
    if not ok:
        return out
    c_ok, _ = check_chains(k, Hs, cad, E) if J >= 1 else (True, '')
    om = pared(k, Hs, cad)
    p_ok, msg = check_pared(Hs, om, ells)
    out['pared'] = c_ok and p_ok
    res = []
    for a in aa:
        n = W + a
        piles = [om[s] + [a + T['j'][s]] for s in range(k)]
        closed, pure, hil = ideal_hilbert(piles, n)
        res.append(closed and pure and hil == h_dual(S, lines, p, a))
    out['ideal'] = all(res)
    return out

if __name__ == '__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    pts, lines, idx = pg2_8()
    st = {}
    def add(key):
        st[key] = st.get(key, 0) + 1
    # ejemplo D7: 5 puntos, rectas {0,3,4},{1,2,4}, p = 4, gfin = 1
    S5 = list(range(5))
    L5 = [frozenset(x) for x in ({0, 3, 4}, {1, 2, 4}, {0, 1}, {0, 2}, {1, 3}, {2, 3})]
    print("D7 gfin=1:", todo(S5, L5, 4, 1, aa=(1, 2, 3, 4, 5)))
    import time
    t0 = time.time()
    while time.time() - t0 < float(sys.argv[2] if len(sys.argv) > 2 else 60):
        m = random.randint(5, 13)
        # sesgo: incluir rectas enteras por p
        p = 0
        S = set([p])
        rp = [L for L in lines if p in L]
        for L in random.sample(rp, random.randint(0, 3)):
            S |= set(random.sample(sorted(L), random.randint(2, 6)))
        while len(S) < m:
            S.add(random.randrange(73))
        S = sorted(S)
        sub = restrict(lines, S)
        if any(set(S) <= L for L in sub):
            continue
        g, ells = perfil(S, sub, p)
        if len(g) < 2:
            continue
        for gfin in range(1, g[0] + 1):
            o = todo(S, sub, p, gfin)
            add('casos')
            if o['capas'] != o['pred']:
                add('lema1p_capas_falla')
            if not o['capas']:
                add('sin_torre')
                if not o.get('falta'):
                    add('lema1p_arg_falla')
                continue
            if not o['area']: add('area_falla')
            if not o['filas']: add('filas_falla')
            if not o['T']:
                add('T_falla'); continue
            add('T_ok')
            if gfin not in g: add('virtual_T_ok')
            if not o['pared']: add('pared_falla')
            if not o['ideal']: add('ideal_falla')
            else:
                add('ideal_ok')
                if gfin not in g: add('virtual_ideal_ok')
    print(st)
    # pares duros con g virtual
    BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
    d = json.load(open(os.path.join(BASE, 'avances-2026-11-29/pared/registros/caza_union_52_resisten.json')))
    for ent in d:
        R = [frozenset(L) for L in ent['R']]
        m = ent['m']
        cov = set()
        for L in R:
            cov |= set(combinations(sorted(L), 2))
        R2 = R + [frozenset(pq) for pq in combinations(range(m), 2) if pq not in cov]
        for gfin in (1, 2, 3, 5):
            print("par", m, "gfin", gfin, todo(list(range(m)), R2, ent['p'], gfin, aa=(1,)))
