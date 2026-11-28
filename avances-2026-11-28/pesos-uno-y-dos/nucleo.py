# Núcleo común: geometrías ponderadas, vector objetivo, verificador de ideales.
# Todo es propio. No importa código de otras carpetas.
import itertools, random
from math import comb

# ---------------------------------------------------------------- geometrías

class Geo:
    """Espacio lineal de rango 3 con pesos enteros positivos por punto."""
    def __init__(self, pts, lines, w):
        self.pts = list(pts)
        self.lines = [frozenset(L) for L in lines if len(L) >= 2]
        self.w = dict(w)
        self._check()

    def _check(self):
        cov = {}
        for i, L in enumerate(self.lines):
            for a, b in itertools.combinations(sorted(L), 2):
                assert (a, b) not in cov, "par cubierto dos veces"
                cov[(a, b)] = i
        for a, b in itertools.combinations(sorted(self.pts), 2):
            assert (a, b) in cov, "par sin recta"
        assert all(L != frozenset(self.pts) for L in self.lines), "rango dos"

    @property
    def n(self):
        return sum(self.w[p] for p in self.pts)

    def wl(self, L):
        return sum(self.w[p] for p in L)

    def deg(self, p):
        return sum(1 for L in self.lines if p in L)

    def reweight(self, w):
        return Geo(self.pts, self.lines, w)


def pg_lines(q):
    """Puntos y rectas de PG(2,q), q primo."""
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for u in pts:  # rectas = vectores duales normalizados
        L = [idx[p] for p in pts if (u[0]*p[0] + u[1]*p[1] + u[2]*p[2]) % q == 0]
        lines.append(L)
    return pts, lines


def restrict(points, lines):
    S = set(points)
    out = []
    for L in lines:
        M = [p for p in L if p in S]
        if len(M) >= 2:
            out.append(M)
    return out


def geo_pg_subset(q, subset, w=None):
    pts, lines = pg_lines(q)
    L = restrict(subset, lines)
    if w is None:
        w = {p: 1 for p in subset}
    return Geo(subset, L, w)


def random_linear_space(npts, blocks, rng):
    """Espacio lineal abstracto: bloques aleatorios sin pares repetidos,
    completado con rectas de dos puntos. Puede no ser representable."""
    used = set()
    lines = []
    tries = 0
    while len(lines) < len(blocks) and tries < 20000:
        tries += 1
        s = blocks[len(lines)]
        B = rng.sample(range(npts), s)
        pairs = [tuple(sorted(x)) for x in itertools.combinations(B, 2)]
        if any(p in used for p in pairs):
            continue
        used.update(pairs)
        lines.append(B)
    for a, b in itertools.combinations(range(npts), 2):
        if (a, b) not in used:
            lines.append([a, b])
    return Geo(range(npts), lines, {p: 1 for p in range(npts)})

# ------------------------------------------------------------ polinomios

def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i+j] += x*y
    return r

def padd(a, b):
    r = [0]*max(len(a), len(b))
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i] += x
    return r

def pdiv_1my(a):
    """Divide por (1-y). Exige división exacta."""
    a = list(a)
    q = [0]*(len(a)-1) if len(a) > 1 else []
    # a = (1-y) q  ->  q_i = a_0 + ... + a_i
    s = 0
    for i in range(len(a)-1):
        s += a[i]
        q[i] = s
    assert s + a[-1] == 0, "no divisible por 1-y"
    return q

def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a

# ---------------------------------------------------------- vector objetivo

def target_h(G):
    """Vector h del dual por la fórmula de soportes generadores.
    Z(x) = x^n - 1 - sum_p (x^a_p - 1) - sum_L [x^w(L) - 1 - sum_{p in L}(x^a_p - 1)].
    H(y) = y^n Z(1/y) / (1-y)^3. Se exige división exacta y grado <= n-3."""
    n = G.n
    # coeficientes de y^n Z(1/y): término x^m -> y^(n-m)
    num = [0]*(n+1)
    def addx(m, c):
        num[n-m] += c
    addx(n, 1); addx(0, -1)
    for p in G.pts:
        addx(G.w[p], -1); addx(0, 1)
    for L in G.lines:
        addx(G.wl(L), -1); addx(0, 1)
        for p in L:
            addx(G.w[p], 1); addx(0, -1)
    h = num
    for _ in range(3):
        h = pdiv_1my(h)
    h = trim(h)
    assert len(h) <= n-2, "grado mayor que n-3"
    return h


def target_from_hist(n, masses):
    """Vector objetivo para pesos 1 y 2: sólo dependen n y las masas >= 3.
    h_j = T(j) - sum_L T(j-n+w(L)), 0<=j<=n-3, T(j)=C(j+2,2)."""
    T = lambda j: comb(j+2, 2) if j >= 0 else 0
    return trim([T(j) - sum(T(j-n+m) for m in masses if m >= 3) for j in range(n-2)])


def brute_h(G):
    """Vector h por definición: independientes de M son complementos de
    generadores de N. Enumera soportes; exige pocas clases."""
    pts = G.pts
    assert len(pts) <= 18
    n = G.n
    linesets = G.lines
    tot = [0]*(n+1)  # tot[s] = # generadores de tamaño s
    for r in range(len(pts)+1):
        for S in itertools.combinations(pts, r):
            if r <= 1:
                continue
            Sset = set(S)
            if any(Sset <= L for L in linesets):
                continue
            poly = [1]
            for p in S:
                a = G.w[p]
                poly = pmul(poly, [0] + [comb(a, j) for j in range(1, a+1)])
            for s, c in enumerate(poly):
                tot[s] += c
    # H(y) = sum_A y^(n-|A|) (1-y)^(|A|-3)
    H = [0]
    for s, c in enumerate(tot):
        if c == 0:
            continue
        t = [0]*(n-s) + [c]
        t = pmul(t, [comb(s-3, j)*(-1)**j for j in range(s-2)])
        H = padd(H, t)
    return trim(H)

# ---------------------------------------------------------- verificador

def check_ideal(mons, h):
    """mons: conjunto de monomios (tuplas de 3 enteros >= 0).
    Comprueba cierre por divisores, pureza y la función de Hilbert h."""
    S = set(mons)
    for m in S:
        for i in range(3):
            if m[i] > 0:
                d = list(m); d[i] -= 1
                if tuple(d) not in S:
                    return False, "no cerrado"
    top = len(h)-1
    cnt = [0]*(top+1)
    for m in S:
        d = sum(m)
        if d > top:
            return False, "grado excesivo"
        cnt[d] += 1
        if d < top:
            if not any(tuple(m[j]+(j == i) for j in range(3)) in S for i in range(3)):
                return False, "no puro"
    if cnt != list(h):
        return False, "hilbert %s != %s" % (cnt, list(h))
    return True, "ok"

# ------------------------------------------------- pilas de escaleras

def staircase(comp):
    """Escalera de una composición: unión de [0,W-l) x [0,l) por cortes internos l."""
    W = sum(comp)
    cuts = list(itertools.accumulate(comp))[:-1]
    cells = set()
    for l in cuts:
        for x in range(W-l):
            for y in range(l):
                cells.add((x, y))
    return cells

def stack_ideal(floors):
    """floors: lista de (espesor, composición). Apila las escaleras."""
    mons = set()
    h0 = 0
    for a, comp in floors:
        E = staircase(comp)
        for z in range(h0, h0+a):
            for (x, y) in E:
                mons.add((x, y, z))
        h0 += a
    return mons

def cuts_of(comp):
    return set(itertools.accumulate(comp[:-1]))

def nested_ok(comp_low, comp_up, a_up):
    """Criterio de cortes: cada corte del piso superior tiene un corte inferior
    en [l, l+a_up]. Equivale a inclusión de escaleras."""
    cl = cuts_of(comp_low)
    return all(any(l+d in cl for d in range(a_up+1)) for l in cuts_of(comp_up))
