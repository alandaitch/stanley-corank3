"""revision_s6b_lib: biblioteca propia del revisor de §6.11 a §6.15.

Autor: Claude Opus 5.5 (IA). 5 de diciembre de 2026. Ningún humano revisó este código.
Escrita desde el texto de RESULTADO.md, sin leer recta_fija.py, teorema_gamma.py
ni pesos_separados.py. El verificador final es gp5_4_ag_lib (de otra IA).
"""
import os
import sys
from itertools import combinations, product

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import gp5_4_ag_lib as ag  # noqa: E402


# ---------------------------------------------------------------- geometría
class Geom:
    """Espacio lineal finito = matroide simple de rango 3."""

    def __init__(self, points, longlines):
        self.points = list(points)
        big = [frozenset(l) for l in longlines if len(l) >= 2]
        lines = list(dict.fromkeys(big))
        cov = set()
        for b in lines:
            for p, q in combinations(sorted(b), 2):
                assert (p, q) not in cov, "dos rectas comparten un par"
                cov.add((p, q))
        for p, q in combinations(sorted(self.points), 2):
            if (p, q) not in cov:
                lines.append(frozenset((p, q)))
        self.lines = lines

    def classes(self, Q, j):
        Q = set(Q)
        out = []
        for l in self.lines:
            if j in l:
                c = frozenset((l & Q) - {j})
                if c:
                    out.append(c)
        assert sum(len(c) for c in out) == len(Q) - 1
        return out

    def rank3(self, Q):
        Q = set(Q)
        if len(Q) < 3:
            return False
        return not any(Q <= l for l in self.lines)

    def collinear(self, Q):
        return not self.rank3(Q)


# ---------------------------------------------------------------- L ∪ R
def config_LR(k, rng, p_abs=0.25, p_fus=0.5, nfree=None):
    """R = r1..rk en posición general; cada recta r_i r_j corta L en un punto,
    comparte ese punto con pares disjuntos (fusión, hasta 3 rectas) o no corta L
    (lugar virtual). Devuelve (geo, L, R, virt) con virt: par -> nombre virtual."""
    R = ["r%d" % i for i in range(1, k + 1)]
    pairs = list(combinations(R, 2))
    rng.shuffle(pairs)
    Lpts = {}          # punto de L -> lista de pares
    virt = {}
    cnt = 0
    for pr in pairs:
        x = rng.random()
        if x < p_abs:
            virt[frozenset(pr)] = "v_%s_%s" % pr
            continue
        cands = [u for u, prs in Lpts.items()
                 if len(prs) < 3 and all(not (set(pr) & set(q)) for q in prs)]
        if cands and rng.random() < p_fus:
            u = rng.choice(cands)
            Lpts[u].append(pr)
        else:
            cnt += 1
            u = "u%d" % cnt
            Lpts[u] = [pr]
    if nfree is None:
        nfree = rng.choice([0, 0, 1, 2])
    L = list(Lpts) + ["f%d" % i for i in range(1, nfree + 1)]
    while len(L) < 2:
        L.append("f%d" % (len(L) + 1 + nfree))
    long = [L]
    for u, prs in Lpts.items():
        for pr in prs:
            long.append([pr[0], pr[1], u])
    geo = Geom(R + L, long)
    return geo, L, R, virt


def pila_recta_fija(geo, L, R, virt, a, sigma, omega):
    """Pila de recta fija de (sigma, omega) según §6.12."""
    pos = {x: i for i, x in enumerate(omega)}
    Lset = set(L)
    Q = set(geo.points)
    stages = []
    for q in sigma:
        cl = geo.classes(Q, q)

        def lugar(c):
            lp = [x for x in c if x in Lset]
            if lp:
                assert len(lp) == 1
                return pos[lp[0]]
            assert len(c) == 1
            (t,) = tuple(c)
            return pos[virt[frozenset((q, t))]]
        cl.sort(key=lugar)
        stages.append((q, cl))
        Q.discard(q)
    return stages


def criterio_exacto(geo, L, R, virt, a, sigma, omega):
    """Criterio exacto de §6.12 escrito con bordes y f_s(q). Devuelve True/False."""
    Lset = set(L)
    k = len(sigma)
    # ficha de cada lugar en la etapa s
    def fichas(s):
        q = sigma[s]
        out = {}
        for t in range(s + 1, k):
            r = sigma[t]
            pr = frozenset((q, r))
            if pr in virt:
                out[virt[pr]] = r
            else:
                (u,) = [x for x in geo.lines if q in x and r in x][0] & Lset
                out[u] = r
        return out
    for s in range(k - 1):
        fs, fs1 = fichas(s), fichas(s + 1)
        delta = a[sigma[s + 1]]
        M1 = sum(a[x] for x in L) + sum(a[sigma[t]] for t in range(s + 2, k))

        def fvals(fch):
            vals, acc = [0], 0
            for u in omega:
                acc += a.get(u, 0) + (a[fch[u]] if u in fch else 0)
                vals.append(acc)
            return vals
        v0, v1 = fvals(fs), fvals(fs1)
        nuc = []
        for i, u in enumerate(omega):
            w = a.get(u, 0) + (a[fs[u]] if u in fs else 0)
            if w == 0:
                continue
            nuc.append((v0[i], v0[i] + w - delta))   # abierto
        for c in v1:
            if 1 <= c <= M1 - 1:
                for lo, hi in nuc:
                    if lo < c < hi:
                        return False
    return True


# ---------------------------------------------------------------- PG(2,p)
def pg2(p):
    pts = []
    for v in product(range(p), repeat=3):
        if any(v):
            i = next(j for j in range(3) if v[j])
            if v[i] == 1:
                pts.append(v)
    lines = []
    for w in pts:
        lines.append([x for x in pts if sum(x[i] * w[i] for i in range(3)) % p == 0])
    return pts, lines


def sub_pg(p, n, rng):
    pts, lines = pg2(p)
    while True:
        S = rng.sample(pts, n)
        name = {x: "p%d%d%d" % x for x in S}
        Sset = set(S)
        long = [[name[x] for x in l if x in Sset] for l in lines]
        long = [l for l in long if len(l) >= 3]
        g = Geom([name[x] for x in S], long)
        if g.rank3(g.points):
            return g


# ---------------------------------------------------------------- utilidades
def gamma_R(ws):
    sums = {0}
    for w in ws:
        sums |= {s + w for s in sums}
    s = sorted(sums)
    return min(b - a for a, b in zip(s, s[1:]))


def composiciones(M):
    """Todas las composiciones de M en enteros positivos."""
    if M == 0:
        yield []
        return
    for f in range(1, M + 1):
        for rest in composiciones(M - f):
            yield [f] + rest


def lema4_propio(prev, nxt, d):
    C, s = [], 0
    for w in prev[:-1]:
        s += w
        C.append(s)
    s = 0
    for w in nxt[:-1]:
        s += w
        if not any(s <= l <= s + d for l in C):
            return False
    return True


def masa(a, geo):
    return sum(a[p] for p in geo.points)
