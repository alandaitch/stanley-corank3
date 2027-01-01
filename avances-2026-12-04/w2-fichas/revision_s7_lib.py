# Tercera revision (6.6 bis, 6.7, 6.8). Codigo propio: certificados CW en 3 ejes y chequeo de Gamma.
import random, itertools, sys
from functools import lru_cache
from revision_nrp_base import config, rectas, clases
from revision_s6_lib import etapas, cls_de, R_

def stair(cuts, m):
    """Escalera 2D: lista de rectangulos (ancho_en_coord_A = M, ancho_en_coord_B = m - M)."""
    return [(M, m - M) for M in cuts]
def cuts_of(o, a):
    ws = [sum(a[y] for y in c) for c in o]
    return list(itertools.accumulate(ws[:-1]))
def hil2(o, a):
    m = sum(sum(a[y] for y in c) for c in o)
    pts = set()
    for M in cuts_of(o, a):
        for i in range(M):
            for j in range(m - M): pts.add((i, j))
    h = {}
    for (i, j) in pts: h[i + j] = h.get(i + j, 0) + 1
    return h
def pmul_bracket(h, a):          # h(y) * (1 + y + ... + y^{a-1})
    out = {}
    for d, c in h.items():
        for e in range(a): out[d + e] = out.get(d + e, 0) + c
    return out
def padd(p, q, shift=0):
    out = dict(p)
    for d, c in q.items(): out[d + shift] = out.get(d + shift, 0) + c
    return {d: c for d, c in out.items() if c}

class Mat:
    def __init__(s, lines, a): s.lines, s.a = lines, a
    def rank3(s, S): return len(S) >= 3 and not any(S <= l for l in s.lines)
    def H3(s, S, rng=None):
        return s._H3(frozenset(S), 0 if rng is None else rng)
    @lru_cache(maxsize=None)
    def _H3(s, S, salt):
        pts = sorted(S)
        if salt: random.Random(salt).shuffle(pts)
        for p in pts:
            T = S - {p}
            cl = clases(s.lines, S, p)
            h2 = pmul_bracket(hil2(cl, s.a), s.a[p])
            if s.rank3(T): return padd(h2, s._H3(T, salt), s.a[p])
        p = pts[0]; cl = clases(s.lines, S, p)
        return pmul_bracket(hil2(cl, s.a), s.a[p])

def gamma_pila_y(st_orders, a, sig, mpp):
    """Pila por el eje y; etapa s en C_{s-1} <= y < C_s; escalera en (z, x): z < mpp - C_s - l, x < l."""
    G = set(); C = 0
    for s, o in enumerate(st_orders):
        C0 = C; C += a[sig[s]]
        for l in cuts_of(o, a):
            for y in range(C0, C):
                for x in range(l):
                    for z in range(mpp - C - l): G.add((x, y, z))
    return G
def add_x(G, cuts, m, ap):        # W1 por el eje x, escalera en (y, z): y < M, z < m - M
    out = {(x + ap, y, z) for (x, y, z) in G}
    for M in cuts:
        for x in range(ap):
            for y in range(M):
                for z in range(m - M): out.add((x, y, z))
    return out
def add_z(G, cuts, m, ap):        # W1 por el eje z, escalera en (x, y): x < m - M, y < M
    out = {(x, y, z + ap) for (x, y, z) in G}
    for M in cuts:
        for x in range(m - M):
            for y in range(M):
                for z in range(ap): out.add((x, y, z))
    return out
def chequear_gamma(G, deg, H):
    for (x, y, z) in G:
        for q in ((x-1, y, z), (x, y-1, z), (x, y, z-1)):
            if min(q) >= 0 and q not in G: return "no ideal"
    for (x, y, z) in G:
        if x + y + z < deg and not any(q in G for q in ((x+1, y, z), (x, y+1, z), (x, y, z+1))): return "no puro"
        if x + y + z > deg: return "grado"
    h = {}
    for (x, y, z) in G: h[x+y+z] = h.get(x+y+z, 0) + 1
    if h != {d: c for d, c in H.items() if c}: return "h distinta"
    return None

def rayos(lines, R, u):
    return [frozenset(l & set(R)) for l in lines if u in l and l & set(R)]
def PS(rs, a):
    return list(itertools.accumulate(sum(a[x] for x in r) for r in rs))
def lema4(inner, outer, w):
    return all(any(lp <= l <= lp + w for l in outer) for lp in inner)

def armar(k, pos, Lpts, lines, a, h1, h2, Z, X, sig, rord, rng):
    """Devuelve (condiciones C1,C2,C3 cumplidas?, resultado del chequeo de Gamma)."""
    R = R_(k); Lpp = [u for u in Lpts if u not in Z and u not in X]
    Npp = R + Lpp; mpp = sum(a[x] for x in Npp); aR = sum(a[x] for x in R)
    st = etapas(lines, Npp, sig)
    ords = []
    for cl in st:
        f = [cls_de(cl, h1)]; l = [cls_de(cl, h2)]
        mid = [c for c in cl if c not in f + l]; rng.shuffle(mid); ords.append(f + mid + l)
    fs = [sum(a[y] for y in o[0]) for o in ords]; us = [sum(a[y] for y in o[-1]) for o in ords]
    Cs = list(itertools.accumulate(a[x] for x in sig))
    ps = {u: PS(rord[u], a) for u in list(Z) + list(X)}
    c1 = all(lema4(ps[ch[t+1]], ps[ch[t]], a[ch[t+1]]) for ch in (Z, X) for t in range(len(ch) - 1))
    c2 = (not X) or all(any(Cs[s] <= M <= Cs[s] + fs[s] for M in ps[X[-1]]) for s in range(k))
    c3 = (not Z) or all(any(Cs[s] <= M <= Cs[s] + us[s] for M in ps[Z[-1]]) for s in range(k))
    G = gamma_pila_y(ords, a, sig, mpp); m = mpp
    for t in range(len(X) - 1, -1, -1):
        G = add_x(G, ps[X[t]], m, a[X[t]]); m += a[X[t]]
    for t in range(len(Z) - 1, -1, -1):
        G = add_z(G, ps[Z[t]], m, a[Z[t]]); m += a[Z[t]]
    N = R + list(Lpts); M = Mat(lines, a)
    H = M.H3(frozenset(N))
    return (c1, c2, c3), chequear_gamma(G, sum(a[x] for x in N) - 3, H)
