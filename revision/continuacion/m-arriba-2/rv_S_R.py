# Lemas S2, S3 (unidades en L0 de masa máxima) y Lema R (arreglo fraccionario exacto).
import sys, os, random, json, itertools
from fractions import Fraction as F
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv_nucleo import *
from rv_geo import *
from rv_P2 import geos_catalogo, geos_pg
rng = random.Random(11)
st = dict(S=0, S_fallas=[], R=0, R_fallas=[])
def hip_ge(N, Kk, nd, k):  # P(Hyp >= k), N total, Kk exitos, nd extracciones
    tot = comb(N, nd)
    return F(sum(comb(Kk, i) * comb(N - Kk, nd - i) for i in range(max(k, 0), min(Kk, nd) + 1)), tot)
geos = geos_catalogo(rng, 3000) + geos_pg(rng, 1500)
for pts, rect in geos:
    mx = max(len(L) for L in rect)
    L0 = rng.choice([L for L in rect if len(L) >= mx - (1 if rng.random() < 0.3 else 0)])
    peso = {p: 2 for p in pts}
    pr = rng.choice([0.15, 0.3, 0.6])
    for p in L0:
        if rng.random() < pr: peso[p] = 1
    G = Geo(pts, rect, peso)
    L0i = frozenset(G.idx[p] for p in L0)
    K = G.masa(L0i)
    X = [p for p in range(G.np) if p not in L0i]
    x = len(X)
    if K < 3 or x < 1: continue
    maxima = all(G.masa(L) <= K for L in G.rectas)
    sec = [L for L in G.rectas if L != L0i]
    odd = [L for L in sec if G.masa(L) % 2 == 1 and G.masa(L) >= 3]
    even = [L for L in sec if G.masa(L) % 2 == 0 and G.masa(L) >= 4]
    mO = [(G.masa(L) - 1) // 2 for L in odd]; mE = [(G.masa(L) - 2) // 2 for L in even]
    if maxima:
        st['S'] += 1
        S = F(len(even)) + F(len(odd), 2)
        JO = max(mO + [1]) - 1; JE = max(mE + [1]) - 1
        ok = S >= F(x * K, K - 1) and S > x
        if mO: ok = ok and S >= (JO + 1) ** 2 + F(1, 2)
        if mE: ok = ok and S >= (JE + 1) ** 2 + 1
        for ms in (mO, mE):
            for i in range(1, max(ms + [1])):
                B = sum(1 for m in ms if m > i); Ri = sum(max(m - i, 0) for m in ms)
                if Ri - x > comb(B, 2) - i * B: ok = False
        if not ok: st['S_fallas'].append((G.n, K, x))
    # Lema R: arreglo promedio exacto
    if x <= 9 and len(st['R_fallas']) < 5:
        st['R'] += 1
        C = max(mO + mE + [1]) + 1
        a = {col: [[F(0)] * (x + 2) for _ in range(C + 2)] for col in 'OE'}
        for L in sec:
            t = len([p for p in L if p not in L0i])
            if t == 0: continue
            w = G.masa(L)
            if w % 2 == 1: col, dl = 'O', 0
            elif L & L0i: col, dl = 'E', 0
            else: col, dl = 'E', 1
            for s in range(1, x + 1):
                for c in range(1, C + 1):
                    a[col][c][s] += F(t, x) * hip_ge(x - 1, t - 1, x - s, c + dl)
        RO = [sum(max(m - c, 0) for m in mO) for c in range(1, C + 1)]
        RE = [sum(max(m - c, 0) for m in mE) for c in range(1, C + 1)]
        ok = True
        for col, R in (('O', RO), ('E', RE)):
            A = a[col]
            for c in range(1, C + 1):
                if sum(A[c][1:x + 1]) != R[c - 1]: ok = False
                for s in range(1, x):
                    if A[c][s] < A[c][s + 1]: ok = False
                    if c < C and A[c][s + 1] < A[c + 1][s]: ok = False
                if c < C and A[c][x] < A[c + 1][x]: ok = False
        for s in range(1, x + 1):
            tot = sum(2 * a['E'][c][s] + 2 * a['O'][c][s] for c in range(1, C + 1)) + 2 * a['E'][1][s] + a['O'][1][s]
            if tot > G.n - 2 * s: ok = False
        if not ok: st['R_fallas'].append((G.n, K, x))
print(json.dumps(st))
