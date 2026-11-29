"""Revisor 3: C3 / Teorema A sin PG, y familias C, U, H, ejemplo E2."""
import random
import sys
from fractions import Fraction as Fr
from collections import Counter
from r3_comun import complejo, chequeo_teorema, on_line, es_pg, bloques, h_dual

random.seed(33)
CLAVES = ['arista_lcm', 'artiniano', 'hilbert', 'puro', 'nmax_beta']


def phi(aps):
    aps2, V, E, R, vl, el, rl = complejo(aps, [1] * len(aps))
    F = Counter()
    for v in V:
        F[frozenset(p for p, c in enumerate(aps2) if on_line(v, c))] += 1
    for (u, v) in E:
        mid = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
        F[frozenset(p for p, c in enumerate(aps2) if on_line(mid, c))] -= 1
    return Counter({k: x for k, x in F.items() if x})


def phi_N(m, lines):
    F = Counter()
    for L in lines:
        F[frozenset(L)] += 1
    for p in range(m):
        d = sum(1 for L in lines if p in L)
        F[frozenset([p])] -= d - 1
    return Counter({k: x for k, x in F.items() if x})


def lineas_completas(m, largas):
    """Espacio lineal: rectas largas dadas + pares restantes."""
    L = [frozenset(x) for x in largas]
    for p in range(m):
        for q in range(p + 1, m):
            if not any(p in x and q in x for x in L):
                L.append(frozenset([p, q]))
    return L


def certifica(aps, lines, nw=2):
    m = len(aps)
    ok = True
    for _ in range(nw):
        w = [random.randint(1, 3) for _ in range(m)]
        while sum(w) > 13:
            w[random.randrange(m)] = 1
        res, beta = chequeo_teorema(aps, w)
        th = all(res.get(k) for k in CLAVES)
        n = sum(w)
        larg = [L for L in lines if len(L) >= 3]
        h = h_dual(m, w, larg)
        ok = ok and th and res['hil'][:n - 2] == h and all(x == 0 for x in res['hil'][n - 2:])
    return ok


def sin_pg(nrep=1000):
    st = Counter()
    fallas = []
    while st['casos'] < nrep:
        m = random.randint(3, 7)
        aps = [(random.randint(0, 3), random.randint(0, 3)) for _ in range(m)]
        w = [random.randint(1, 3) for _ in range(m)]
        aps2, V, E, R, vl, el, rl = complejo(aps, w)
        if any(sum(x) == 0 for x in list(vl.values()) + list(el.values()) + list(rl.values())):
            st['concurrentes'] += 1
            continue
        st['casos'] += 1
        if not es_pg(aps):
            st['no_pg'] += 1
        if len(set(aps)) < m:
            st['repetidas'] += 1
        res, beta = chequeo_teorema(aps, w)
        for k in CLAVES:
            st[k] += bool(res.get(k))
        if not all(res.get(k) for k in CLAVES):
            fallas.append((aps, w, res))
    return st, fallas


def fam_U():
    ok = 0; tot = 0
    for m in range(4, 10):
        aps = [(p, -p) for p in range(1, m + 1)]
        tot += 1
        B = bloques(aps)
        ok += es_pg(aps) and all(len(b) == 2 for b in B) and certifica(aps, lineas_completas(m, []), 3)
    return ok, tot


def fam_C(nrep=60):
    ok = 0
    for _ in range(nrep):
        while True:
            X = sorted(random.sample(range(-4, 5), random.randint(1, 3)))
            Y = sorted(random.sample(range(-4, 5), random.randint(1, 3)))
            G = sorted(random.sample(range(-4, 5), random.randint(1, 3)))
            if 4 <= len(X) + len(Y) + len(G) <= 8:
                break
        r, s, t = len(X), len(Y), len(G)
        mu = max(abs(z) for z in X + Y + G)
        Rr = 3 * mu + r + s + t + 1
        A = [(Rr - i, Y[i - 1]) for i in range(1, s + 1)]
        Bq = [(X[j - 1], Rr - j) for j in range(1, r + 1)]
        C = [(G[k - 1] - Rr + k, -Rr + k) for k in range(1, t + 1)]
        aps = A + Bq + C
        tri = [frozenset([i, s + j, s + r + k]) for i in range(s) for j in range(r) for k in range(t)
               if X[j] - Y[i] == G[k]]
        B = bloques(aps)
        geo = es_pg(aps) and {b for b in B if len(b) >= 3} == set(tri)
        ok += geo and certifica(aps, lineas_completas(len(aps), tri))
    return ok, nrep


def fam_H(nrep=60):
    ok = 0; phi_ok = 0
    for _ in range(nrep):
        while True:
            X = sorted(random.sample(range(-4, 5), random.randint(1, 4)))
            Y = sorted(random.sample(range(-4, 5), random.randint(1, 4)))
            G = sorted(random.sample(range(-4, 5), random.randint(1, 3)))
            if 4 <= len(X) + len(Y) + len(G) <= 9:
                break
        r, s, t = len(X), len(Y), len(G)
        mu = max(abs(z) for z in X + Y + G)
        Rr = 3 * mu + 1 + random.randint(0, 3)
        aps = [(Rr, y) for y in Y] + [(x, Rr) for x in X] + [(g - Rr, -Rr) for g in G]
        m = len(aps)
        largas = []
        if s >= 2: largas.append(range(0, s))
        if r >= 2: largas.append(range(s, s + r))
        if t >= 2: largas.append(range(s + r, m))
        largas += [[i, s + j, s + r + k] for i in range(s) for j in range(r) for k in range(t) if X[j] - Y[i] == G[k]]
        lines = lineas_completas(m, largas)
        if any(len(L) == m for L in lines):
            continue
        pa, pn = phi(aps), phi_N(m, lines)
        phi_ok += pa == pn
        ok += (pa == pn) and certifica(aps, lines)
    return ok, phi_ok, nrep


if __name__ == '__main__':
    parte = sys.argv[1]
    if parte == 'sinpg':
        st, fa = sin_pg()
        print('sin PG:', dict(st))
        for f in fa[:3]:
            print('FALLA', f)
    else:
        aps = [(0, 0), (-2, 0), (-3, 2), (-5, 3)]
        print('E2 phi:', dict(phi(aps)))
        res, beta = chequeo_teorema(aps, [2, 1, 3, 2])
        print('E2 hil:', res.get('hil'), {k: res.get(k) for k in CLAVES})
        print('U:', fam_U())
        print('C:', fam_C())
        print('H (ok, phi_ok, tot):', fam_H())
