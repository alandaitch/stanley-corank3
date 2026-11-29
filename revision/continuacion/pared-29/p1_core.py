"""Núcleo propio de la revisión (parte I). No usa código del autor.

- Espacios lineales del catálogo, rayos y exteriores de (N, p).
- h(N(a)^*) por conteo de generadores de N(a) (independiente de H_Q).
- Ideal Gamma_a desde un conjunto de marcas U (lema 0), con d_U por fuerza bruta.
- Control de cierre, pureza y función de Hilbert.
- Control de la regla de apoyo con extremos (convención: posición final exclusiva).
"""
import pickle, os, itertools
from math import comb

BASE = os.path.dirname(os.path.abspath(__file__))
STANLEY = os.path.abspath(os.path.join(BASE, '..', '..', '..'))


def load_catalog(n):
    d = pickle.load(open(os.path.join(STANLEY, 'catalog3_10.pkl'), 'rb'))
    return d[n]


def full_lines(n, big):
    lines = [frozenset(L) for L in big]
    cov = set()
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            cov.add((a, b))
    for a, b in itertools.combinations(range(n), 2):
        if (a, b) not in cov:
            lines.append(frozenset((a, b)))
    return lines


def is_rank3(pts, lines):
    pts = set(pts)
    if len(pts) < 3:
        return False
    for L in lines:
        if pts <= L:
            return False
    return True


def profile(n, lines, p):
    """Devuelve rayos (listas de puntos sin p) y exteriores (conjuntos)."""
    rays = [sorted(L - {p}) for L in lines if p in L]
    ext = [L for L in lines if p not in L]
    return rays, ext


def hvec_dual_weighted(n, lines, p, a):
    """h-vector de N(a)^*, con p de peso a, por conteo de generadores."""
    mult = {x: 1 for x in range(n)}
    mult[p] = a
    tot = sum(mult.values())
    nonsp = [0] * (tot + 1)
    nonsp[0] = 1
    for j in range(1, tot + 1):
        s = sum(comb(mult[x], j) for x in range(n))
        for L in lines:
            m = sum(mult[x] for x in L)
            s += comb(m, j) - sum(comb(mult[x], j) for x in L)
        nonsp[j] = s
    sp = [comb(tot, j) - nonsp[j] for j in range(tot + 1)]
    # T_N(1,x) = sum_j sp_j (x-1)^{j-3}; polinomio en x
    r = tot - 3
    poly = [0] * (r + 1)  # coef de x^e
    for j in range(3, tot + 1):
        if sp[j] == 0:
            continue
        e = j - 3
        for i in range(e + 1):
            poly[i] += sp[j] * comb(e, i) * (-1) ** (e - i)
    # sum_i h_i x^{r-i}
    h = [poly[r - i] for i in range(r + 1)]
    while h and h[-1] == 0:
        h.pop()
    return h


def staircase_rows(gs):
    """Anchos de las filas de E(g_1..g_t)."""
    W = sum(gs)
    rows = []
    l = 0
    for i, g in enumerate(gs[:-1]):
        l += g
        rows += [W - l] * g
    return rows


def cells_of(rows):
    return [(x, y) for y, w in enumerate(rows) for x in range(w)]


def corners(rows):
    c = []
    for y, w in enumerate(rows):
        nxt = rows[y + 1] if y + 1 < len(rows) else 0
        if w > nxt and w > 0:
            c.append((w - 1, y))
    return c


def dist_brute(rows, U):
    Us = list(U)
    d = {}
    for (x, y) in cells_of(rows):
        best = None
        for (ux, uy) in Us:
            if ux >= x and uy >= y:
                v = ux + uy - x - y
                if best is None or v < best:
                    best = v
        d[(x, y)] = best
    return d


def ideal_from_marks(rows, U, a):
    W = rows[0] + 1 if False else None
    raise NotImplementedError


def build_gamma(W, rows, U, a):
    """Gamma_a del lema 0. Devuelve conjunto de puntos o None si d no definido."""
    d = dist_brute(rows, U)
    G = set()
    for (x, y), dv in d.items():
        if dv is None:
            return None, d
        h = W - 2 - x - y - dv
        for z in range(a):
            G.add((x, y, z))
        for z in range(max(h, 0)):
            G.add((x, y, a + z))
        if h < 0:
            return None, d
    return G, d


def check_ideal(G, deg, h):
    """Cierre, pureza de grado deg y función de Hilbert igual a h."""
    for v in G:
        for i in range(3):
            if v[i] > 0:
                w = list(v); w[i] -= 1
                if tuple(w) not in G:
                    return 'no cerrado %s' % (v,)
    for v in G:
        maximal = True
        for i in range(3):
            w = list(v); w[i] += 1
            if tuple(w) in G:
                maximal = False; break
        if maximal and sum(v) != deg:
            return 'no puro: maximal %s grado %d' % (v, sum(v))
    H = [0] * (deg + 1)
    for v in G:
        if sum(v) > deg:
            return 'grado excedido'
        H[sum(v)] += 1
    while H and H[-1] == 0:
        H.pop()
    if H != h:
        return 'Hilbert %s != h %s' % (H, h)
    return None


def endpoints(tramos):
    """Extremos (posición final exclusiva) de una fila dada como lista de anchos."""
    e = set(); s = 0
    for w in tramos:
        s += w; e.add(s)
    return e


def support_ok(rowsT):
    """Regla de apoyo: cada extremo e de la fila y+1 tiene e o e+1 en la fila y."""
    for y in range(len(rowsT) - 1):
        lo = endpoints(rowsT[y]); up = endpoints(rowsT[y + 1])
        for e in up:
            if e not in lo and e + 1 not in lo:
                return (y, e)
    return None


def marks_from_rows(rowsT):
    U = set()
    for y, tr in enumerate(rowsT):
        s = 0
        for w in tr:
            s += w; U.add((s - 1, y))
    return U


def bw_counts(ext_sizes):
    m = max(ext_sizes) if ext_sizes else 0
    return {w: sum(1 for l in ext_sizes if l > w) for w in range(1, m + 1)}


def full_check(n, lines, p, gs, rowsT, U=None, weights=(1, 2, 3)):
    """Controla un certificado de filas o un conjunto de marcas para (N,p) y orden gs.
    Devuelve None si todo bien, o un texto de falla."""
    W = n - 1
    rows = staircase_rows(gs)
    if U is None:
        if [sum(t) for t in rowsT] != rows:
            return 'anchos de fila no coinciden'
        U = marks_from_rows(rowsT)
    for c in corners(rows):
        if c not in U:
            return 'falta esquina %s' % (c,)
    for a in weights:
        G, d = build_gamma(W, rows, U, a)
        if G is None:
            return 'altura negativa o d indefinido'
        h = hvec_dual_weighted(n, lines, p, a)
        err = check_ideal(G, W + a - 3, h)
        if err:
            return 'a=%d: %s' % (a, err)
    return None
