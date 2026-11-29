"""Núcleo propio del revisor (parte II). No usa código del autor.

- h-vector de N(a)^* por conteo de conjuntos generadores (Tutte T_N(1,x)).
- Ideal Gamma_a desde un juego de marcas en E, con cierre, pureza y función de Hilbert.
- Ideal de una pila (lista de pisos con espesor y composición), para el teorema R.
"""
import itertools
import pickle
import os
from math import comb

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')


def all_lines(m, big):
    covered = set()
    for H in big:
        covered.update(itertools.combinations(sorted(H), 2))
    return [tuple(sorted(H)) for H in big] + [p for p in itertools.combinations(range(m), 2) if p not in covered]


def load_catalog(maxm):
    f = os.path.join(BASE, 'catalog3_%d.pkl' % max(8, maxm))
    d = pickle.load(open(f, 'rb'))
    return {m: d[m] for m in d if m <= maxm}


# ---------- polinomios como listas ----------
def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def ppow1(w):  # (1+x)^w
    return [comb(w, i) for i in range(w + 1)]


def hvec_dual(m, lines, weights):
    """h-vector (h_0..h_{n-3}) del dual de la matroide de rango 3 con clases paralelas de pesos dados."""
    n = sum(weights)
    tot = ppow1(n)
    nonsp = [1]  # vacío
    for w in weights:
        nonsp = padd(nonsp, padd(ppow1(w), [-1]))
    for L in lines:
        P = [1]
        for q in L:
            P = pmul(P, ppow1(weights[q]))
        r2 = padd(P, [-1])
        for q in L:
            r2 = padd(r2, [-c for c in padd(ppow1(weights[q]), [-1])])
        nonsp = padd(nonsp, r2)
    sp = padd(tot, [-c for c in nonsp])
    # T_N(1,x) = sum_k sp[k] (x-1)^(k-3)
    T = [0]
    for k, c in enumerate(sp):
        if c == 0:
            continue
        assert k >= 3
        poly = [1]
        for _ in range(k - 3):
            poly = pmul(poly, [-1, 1])
        T = padd(T, [c * v for v in poly])
    r = n - 3
    T = T + [0] * (r + 1 - len(T))
    assert all(v == 0 for v in T[r + 1:])
    return [T[r - i] for i in range(r + 1)]


# ---------- escalera E ----------
def staircase(g):
    W = sum(g)
    l = list(itertools.accumulate(g))
    rows = []  # ancho de cada fila y
    for i in range(len(g) - 1):
        for y in range(l[i - 1] if i else 0, l[i]):
            rows.append(W - l[i])
    return rows


def marks_from_rows(rows, parts):
    """parts[y] = lista de anchos de tramos de la fila y, de izquierda a derecha."""
    U = set()
    for y, P in enumerate(parts):
        assert sum(P) == rows[y], (y, P, rows[y])
        e = 0
        for w in P:
            assert w >= 1
            e += w
            U.add((e - 1, y))
    return U


def ideal_from_marks(rows, U, W, a):
    cells = [(x, y) for y in range(len(rows)) for x in range(rows[y])]
    Ul = list(U)
    d = {}
    for (x, y) in cells:
        best = None
        for (ux, uy) in Ul:
            if ux >= x and uy >= y:
                v = ux + uy - x - y
                if best is None or v < best:
                    best = v
        d[(x, y)] = best
    G = set()
    for (x, y) in cells:
        for z in range(a):
            G.add((x, y, z))
        h = W - 2 - x - y - d[(x, y)]
        for z in range(max(h, 0)):
            G.add((x, y, a + z))
    return G, d


def check_ideal(G, hv):
    """cierre, pureza, función de Hilbert = hv."""
    for (x, y, z) in G:
        for v in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            if min(v) >= 0 and v not in G:
                return 'no cerrado'
    degs = set()
    for (x, y, z) in G:
        if (x + 1, y, z) not in G and (x, y + 1, z) not in G and (x, y, z + 1) not in G:
            degs.add(x + y + z)
    if len(degs) != 1:
        return 'no puro %s' % sorted(degs)
    cnt = {}
    for (x, y, z) in G:
        cnt[x + y + z] = cnt.get(x + y + z, 0) + 1
    hf = [cnt.get(i, 0) for i in range(max(cnt) + 1)]
    if hf != hv:
        return 'hilbert %s vs %s' % (hf, hv)
    return 'ok'


def rays_ext(m, lines, p):
    rays = [L for L in lines if p in L]
    ext = [L for L in lines if p not in L]
    return rays, ext


def q_rank3(m, lines, p):
    return all(not (set(range(m)) - {p} <= set(L)) for L in lines)


def verify_rows(m, lines, p, order_rays, parts, alist=(1, 2, 3)):
    """order_rays: lista de rayos (rectas por p) en el orden elegido. parts: tramos por fila."""
    g = [len(L) - 1 for L in order_rays]
    W = sum(g)
    rows = staircase(g)
    U = marks_from_rows(rows, parts)
    out = []
    for a in alist:
        G, _ = ideal_from_marks(rows, U, W, a)
        wts = [1] * m
        wts[p] = a
        hv = hvec_dual(m, lines, wts)
        out.append(check_ideal(G, hv))
    return out


def support_ok(parts):
    """regla de apoyo con extremos como bordes derechos."""
    ends = []
    for P in parts:
        s = set()
        e = 0
        for w in P:
            e += w
            s.add(e)
        ends.append(s)
    for y in range(len(parts) - 1):
        for e in ends[y + 1]:
            if e not in ends[y] and e + 1 not in ends[y]:
                return False, (y, e)
    return True, None


def counts(parts):
    c = {}
    for P in parts:
        for w in P:
            c[w] = c.get(w, 0) + 1
    return c


def bvec(ext_sizes):
    mx = max(ext_sizes) if ext_sizes else 2
    return {w: sum(1 for l in ext_sizes if l > w) for w in range(1, mx)}


# ---------- pila (pared de abajo) ----------
def stack_ideal(floors, n):
    """floors: lista (tau, composición). Gamma = U_s E(pi_s) x [c_{s-1}, c_s)."""
    G = set()
    c = 0
    for tau, pi in floors:
        rows = staircase(list(pi))
        for y, wdt in enumerate(rows):
            for x in range(wdt):
                for z in range(c, c + tau):
                    G.add((x, y, z))
        c += tau
    return G
