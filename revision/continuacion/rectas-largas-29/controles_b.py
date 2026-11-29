# Controles: negativo, Corolario C literal, Lema R, Fano en 8_51/8_54, familia (b).
import json, pickle, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import *
from itertools import combinations

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
cat = pickle.load(open(os.path.join(base, 'catalog3_8.pkl'), 'rb'))
random.seed(7)

# 1. Control negativo: mover un ápice de 7_16 y ver que el criterio y Hilbert fallan.
R = json.load(open(os.path.join(base, 'avances-2026-11-29', 'rectas-largas', 'realizaciones.json')))
r = [x for x in R if (x['m'], x['idx']) == (7, 16)][0]
ap = [tuple(a) for a in r['apices']]
ap[0] = (ap[0][0] + 1, ap[0][1])
V, E, c = celdas(ap)
bl = [list(b) for b in cat[7][16]]
w = [1] * 7
print('negativo 7_16: criterio malos', len(criterio(7, bl, c)), 'hilb igual', hilb_gamma(ap, w, V)[0] == h_dual(7, bl, w))

# 2. Corolario C literal: estrella {0,1,2} centro (0,0); p, q pasan por el ápice E=(1,0).
ap = [(0, 1), (-1, -1), (1, 0), (1, 5), (-1, -2)]
V, E, c = celdas(ap)
bl = [[0, 1, 2]]
print('Cor C contraejemplo: P de cada vértice')
for v in sorted(V):
    print('  ', (str(v[0]), str(v[1])), sorted(soporte(ap, v)))
print('  criterio malos', criterio(5, bl, c))
for w in ([1] * 5, [2, 1, 1, 1, 2]):
    print('  hilb', hilb_gamma(ap, w, V)[0], 'h', h_dual(5, bl, w))

# 3. Lema R en arreglos degenerados al azar (grilla chica).
ok = tot = 0
for it in range(400):
    k = random.randint(3, 6)
    ap = [(random.randint(0, 4), random.randint(0, 4)) for _ in range(k)]
    if len(set(ap)) < k:
        continue
    _, _, c = celdas(ap)
    for q in range(k):
        ap2 = ap[:q] + ap[q + 1:]
        _, _, c2 = celdas(ap2)
        idx = [p for p in range(k) if p != q]
        for r_ in range(2, k):
            for S in combinations(idx, r_):
                S = frozenset(S)
                S2 = frozenset(idx.index(p) for p in S)
                tot += 1
                if c2.get(S2, 0) == c.get(S, 0) + c.get(S | {q}, 0):
                    ok += 1
                else:
                    print('Lema R falla', ap, q, sorted(S))
print('Lema R', ok, '/', tot)

# 4. Fano dentro de 8_51 y 8_54.
def es_fano(m, bl):
    b3 = [b for b in bl if len(b) == 3]
    if m != 7 or len(b3) != 7 or len(bl) != 7:
        return False
    return all(sum(1 for b in b3 if p in b and q in b) == 1 for p, q in combinations(range(7), 2))
for i in (51, 54):
    bl = [set(b) for b in cat[8][i]]
    for q in range(8):
        rest = [p for p in range(8) if p != q]
        nb = [frozenset(rest.index(p) for p in b - {q}) for b in bl]
        nb = [b for b in nb if len(b) >= 3]
        if es_fano(7, nb):
            print(f'8_{i}: borrar {q} da Fano')

# 5. Familia (b) con k, g más allá del cómputo del autor.
def star_b(k, g):
    ap = [(0, 1), (-1, -1)] + [(i, 0) for i in range(1, k - 1)]
    ap += [(k - 2 + i, k - 1 + 2 * i) for i in range(1, g + 1)]
    return ap
for k, g in [(10, 1), (11, 2), (12, 3), (8, 6)]:
    ap = star_b(k, g)
    m = len(ap)
    V, E, c = celdas(ap)
    bl = [list(range(k))]
    w = [random.randint(1, 2) for _ in range(m)]
    print('F(b)', k, g, 'criterio malos', len(criterio(m, bl, c)), 'hilb', hilb_gamma(ap, w, V)[0] == h_dual(m, bl, w))
