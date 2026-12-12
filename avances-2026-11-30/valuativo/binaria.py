"""Condicion necesaria binaria: in(span(A^2B^2, A^2C^2, B^2C^2)) = {s^4, s^2t^2, t^4}?
Valuated matroid: S*={4,2,0} debe ser el unico minimo de val(P_S) + c*sum(S) para algun c."""
import random, sys
from fractions import Fraction
from itertools import combinations
from valuativo import val

def cuart(al, be):
    e1, e2 = al + be, al * be
    return [1, -2 * e1, e1 * e1 + 2 * e2, -2 * e1 * e2, e2 * e2]   # s^4..t^4 (indice = 4 - exp de s)

def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))

def prueba(p, rng, ntry):
    hits = 0
    for _ in range(ntry):
        r = [Fraction(rng.randint(1, 50 * p) , 1) * Fraction(p) ** rng.randint(-3, 3) for _ in range(3)]
        al, be, ga = r
        if len({al, be, ga}) < 3: continue
        rows = [cuart(al, be), cuart(al, ga), cuart(be, ga)]
        # columnas indexadas por exponente de s: col k <-> s^(4-k) t^k ; exp de s = 4-k
        pts = {}
        for S in combinations(range(5), 3):
            M = [[rows[i][k] for k in S] for i in range(3)]
            d = det3(M)
            if d != 0:
                pts[S] = (sum(4 - k for k in S), val(d, p))
        star = (0, 2, 4)   # exps de s 4,2,0
        if star not in pts: continue
        x0, v0 = pts[star]
        # existe c con v0 + c x0 < v + c x para todo otro S?
        lo, hi = -1e9, 1e9
        ok = True
        for S, (x, v) in pts.items():
            if S == star: continue
            if x == x0:
                if v <= v0: ok = False; break
            elif x > x0:   # v0 + c x0 < v + c x  <=> c > (v0 - v)/(x - x0)
                lo = max(lo, (v0 - v) / (x - x0))
            else:          # c < (v - v0)/(x0 - x)
                hi = min(hi, (v - v0) / (x0 - x))
        if ok and lo < hi:
            hits += 1
            if hits <= 3: print('p', p, 'raices', [str(t) for t in r], 'c en', (lo, hi))
    return hits

rng = random.Random(1)
for p in (2, 3, 5, 101):
    print('p =', p, 'aciertos:', prueba(p, rng, 3000), flush=True)
