# Familias: construcciones explicitas (a), (b), (c) y busqueda dirigida para (d), (e), (f).
# Uso: python3 familias.py explicitas | python3 familias.py busqueda <familia> <segundos>
import os, sys, json, random, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import *
import censo

def star_b(k, g, x0=0, y0=0):
    """Recta de k puntos (k >= 3) en estrella con centro (x0, y0) mas g puntos genericos.
    N = (0, 1), SO = (-1, -1), E_i = (i, 0), i = 1..k-2; G_i = (k-2+i, k-1+2i)."""
    ap = [(x0, y0 + 1), (x0 - 1, y0 - 1)] + [(x0 + i, y0) for i in range(1, k - 1)]
    ap += [(x0 + k - 2 + i, y0 + k - 1 + 2 * i) for i in range(1, g + 1)]
    return ap, [tuple(range(k))]

def star_c(k1, k2, g):
    """Dos rectas que se cortan en P0 = SO de la estrella 1.
    Estrella 1 = star_b(k1, 0). Estrella 2: centro v2 = (-1, -1-h); grupo norte = {(-1, -1-h+s), s = 1..k2-3} y P0 (el mas lejano);
    E' = (-1+1, -1-h); SO' = (-1-1, -1-h-1). h = k1 + k2 + 2. Genericos como en (b)."""
    h = k1 + k2 + 2
    ap1, _ = star_b(k1, 0)
    v2 = (-1, -1 - h)
    north = [(-1, -1 - h + s) for s in range(1, k2 - 2)]
    ap = ap1 + north + [(v2[0] + 1, v2[1]), (v2[0] - 1, v2[1] - 1)]
    L1 = tuple(range(k1)); L2 = tuple([1] + list(range(k1, len(ap))))
    ap += [(k1 - 2 + i, k1 - 1 + 2 * i) for i in range(1, g + 1)]
    return ap, [L1, L2]

def verify(ap, lines, rng, maxw=4, nrand=5):
    m = len(ap)
    crit = cell_criterion(ap, m, lines)
    uni = is_universal(m, lines, ap, random.Random(rng.random()), nrand) if crit else False
    # pesos al azar mas chicos si hace falta
    return crit, uni

def explicitas():
    rng = random.Random(7)
    res = []
    for k in range(3, 10):
        for g in range(0, 5):
            if k + g < 4: continue
            ap, L = star_b(k, g)
            nr = 5 if k + g <= 9 else 2
            crit = cell_criterion(ap, len(ap), L)
            uni = crit and is_universal(len(ap), L, ap, rng, nr)
            res.append({'familia': 'b' if g != 1 else 'a,b', 'k': k, 'g': g, 'celdas': crit, 'universal': uni, 'apices': ap})
            print('b', k, g, crit, uni, flush=True)
    for k1 in range(3, 7):
        for k2 in range(3, 7):
            for g in range(0, 3):
                ap, L = star_c(k1, k2, g)
                nr = 3 if len(ap) <= 9 else 1
                crit = cell_criterion(ap, len(ap), L)
                uni = crit and is_universal(len(ap), L, ap, rng, nr)
                res.append({'familia': 'c', 'k1': k1, 'k2': k2, 'g': g, 'celdas': crit, 'universal': uni, 'apices': ap})
                print('c', k1, k2, g, crit, uni, flush=True)
    json.dump(res, open(os.path.join(BASE, 'familias_explicitas.json'), 'w'), indent=1)

def geom(fam, par):
    if fam == 'd':
        k1, k2, g = par
        return k1 + k2 + g, [tuple(range(k1)), tuple(range(k1, k1 + k2))]
    if fam == 'e':
        t, k, g = par
        lines = []; nxt = 1
        for _ in range(t):
            lines.append(tuple([0] + list(range(nxt, nxt + k - 1)))); nxt += k - 1
        return nxt + g, lines
    if fam == 'f':
        a, b = par
        pt = lambda i, j: i * b + j
        lines = [tuple(pt(i, j) for j in range(b)) for i in range(a)] + [tuple(pt(i, j) for i in range(a)) for j in range(b)]
        return a * b, [L for L in lines if len(L) >= 3]

def busqueda(fam, budget):
    pars = {'d': [(4, 3, 0), (4, 3, 1), (4, 4, 0), (5, 3, 0), (5, 4, 0), (5, 5, 0)],
            'e': [(2, 4, 0), (2, 4, 1), (3, 3, 0), (3, 4, 0), (2, 5, 0), (3, 5, 0), (4, 3, 0), (4, 4, 0)],
            'f': [(2, 3), (2, 4), (3, 3), (2, 5), (3, 4)]}[fam]
    rng = random.Random(11)
    censo.CENTRO = True
    res = []
    for par in pars:
        m, lines = geom(fam, par)
        import censo_lp
        apex, dirs, tries = censo_lp.search_lp(m, lines, budget, rng)
        res.append({'familia': fam, 'par': par, 'm': m, 'rectas': lines, 'realizada': apex is not None, 'apices': apex, 'muestras': tries})
        print(fam, par, m, 'SI' if apex else 'NO', tries, flush=True)
    json.dump(res, open(os.path.join(BASE, 'familias_busqueda_%s.json' % fam), 'w'), indent=1)

if __name__ == '__main__':
    if sys.argv[1] == 'explicitas': explicitas()
    else: busqueda(sys.argv[2], float(sys.argv[3]))
