# Biblioteca propia: Gamma_A para arreglos arbitrarios, h del dual de (N, a), realizacion dirigida.
# Apices en coordenadas (x, y) = (q1 - q3, q2 - q3). Direcciones: 0 = este (e1), 1 = norte (e2), 2 = suroeste (e3).
import itertools, random
from fractions import Fraction

BASE = __import__('os').path.dirname(__import__('os').path.abspath(__file__))

def q3(c):
    return (c[0], c[1], 0)

def sector(q, c):
    f = [q[j] - c[j] for j in range(3)]
    m = max(f)
    idx = [j for j in range(3) if f[j] == m]
    return idx[0] if len(idx) == 1 else None

def on_line(q, c):
    return sector(q3(q), q3(c)) is None

def stype(q, apex, w):
    s = [0, 0, 0]
    for c, a in zip(apex, w):
        i = sector(q3(q), q3(c))
        if i is not None:
            s[i] += a
    return tuple(s)

def transversal(c1, c2):
    d = [c2[0] - c1[0], c2[1] - c1[1], 0]
    return len(set(d)) == 3

def inter(c1, c2):
    # punto de corte de dos rectas transversales
    a, b = q3(c1), q3(c2)
    d = [b[j] - a[j] for j in range(3)]
    g, bb, al = sorted(range(3), key=lambda j: d[j])
    v = list(a); v[g] -= (d[bb] - d[g])
    return (v[0] - v[2], v[1] - v[2])

def vertices(apex):
    pts = set(tuple(c) for c in apex)
    for i, j in itertools.combinations(range(len(apex)), 2):
        if transversal(apex[i], apex[j]):
            pts.add(inter(apex[i], apex[j]))
    return pts

def gamma(apex, w):
    """Devuelve (hilbert, puro) de Gamma_A, o None si no es artiniano."""
    n = sum(w)
    gens = set(stype(v, apex, w) for v in vertices(apex))
    L = n + 2
    cm = [[None] * (L + 1) for _ in range(L + 1)]
    for a in range(L + 1):
        for b in range(L + 1):
            best = None
            for g in gens:
                if g[0] <= a and g[1] <= b and (best is None or g[2] < best):
                    best = g[2]
            if best is None:
                return None
            cm[a][b] = best
    if cm[L][0] != 0 or cm[0][L] != 0:
        return None
    hil = [0] * (3 * L + 1)
    tops = set()
    for a in range(L):
        for b in range(L):
            c = cm[a][b]
            if c == 0:
                continue
            for cc in range(c):
                hil[a + b + cc] += 1
            # (a, b, c-1) es maximal si no crece en x1 ni en x2
            if cm[a + 1][b] <= c - 1 and cm[a][b + 1] <= c - 1:
                tops.add(a + b + c - 1)
    while hil and hil[-1] == 0:
        hil.pop()
    return hil, len(tops) == 1

_hcache = {}
def hvec(m, bigs, w):
    """h del dual de (N, a) por conteo de bases de (N, a) segun actividad externa.
    h_i = #{bases B de M : ext(B) = n - 3 - i}, M = N con a_p copias paralelas de p."""
    key = (m, tuple(sorted(tuple(sorted(B)) for B in bigs)), tuple(w))
    if key in _hcache:
        return _hcache[key]
    elems = [p for p in range(m) for _ in range(w[p])]
    n = len(elems)
    lineof = {}
    for B in bigs:
        for x, y in itertools.combinations(sorted(B), 2):
            lineof[(x, y)] = frozenset(B)
    def rk(S):
        pts = sorted(set(elems[i] for i in S))
        if len(pts) <= 2:
            return len(pts)
        L = lineof.get((pts[0], pts[1]))
        if L is None:
            return 3
        return 2 if all(p in L for p in pts) else 3
    h = [0] * (n - 2)
    for B in itertools.combinations(range(n), 3):
        if rk(B) < 3:
            continue
        ext = 0
        for e in range(n):
            if e in B:
                continue
            C = [e] + [b for b in B if rk([x for x in B if x != b] + [e]) == 3]
            if min(C) == e:
                ext += 1
        h[n - 3 - ext] += 1
    while h and h[-1] == 0:
        h.pop()
    _hcache[key] = h
    return h

def hvec_formula(m, bigs, w):
    """Control: numerador 1 - sum_bloques y^(n-w(B)) + sum_p (d_p - 1) y^(n-a_p) - beta y^n."""
    n = sum(w)
    blocks = [frozenset(B) for B in bigs]
    cov = set()
    for B in bigs:
        cov.update(itertools.combinations(sorted(B), 2))
    blocks += [frozenset(p) for p in itertools.combinations(range(m), 2) if p not in cov]
    num = [0] * (n + 1)
    num[0] += 1
    for B in blocks:
        num[n - sum(w[p] for p in B)] -= 1
    beta = 1 - len(blocks)
    for p in range(m):
        d = sum(1 for B in blocks if p in B)
        num[n - w[p]] += d - 1
        beta += d - 1
    num[n] -= beta
    # dividir por (1-y)^3
    for _ in range(3):
        out = []; acc = 0
        for c in num:
            acc += c; out.append(acc)
        num = out
    while num and num[-1] == 0:
        num.pop()
    return num

# ---------- receta y realizacion dirigida ----------
DIRV = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}

def recipe_ok(apex, lines):
    """Receta reformulada: para cada recta L (>= 3 puntos) y cada q fuera de L,
    q corta transversalmente a cada p de L, en puntos distintos dos a dos, y no pasa por apices de L."""
    for L in lines:
        for q in range(len(apex)):
            if q in L:
                continue
            seen = set()
            for p in L:
                if not transversal(apex[p], apex[q]):
                    return False
                x = inter(apex[p], apex[q])
                if x in seen or x == tuple(apex[p]):
                    return False
                seen.add(x)
    return True

def nullspace(rows, nv):
    M = [list(map(Fraction, r)) for r in rows]
    piv = []; r = 0
    for c in range(nv):
        pr = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        pv = M[r][c]; M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M):
            break
    free = [c for c in range(nv) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * nv; v[f] = Fraction(1)
        for i, c in enumerate(piv):
            v[c] = -M[i][f]
        den = 1
        for x in v:
            den = den * x.denominator // __import__('math').gcd(den, x.denominator)
        basis.append([int(x * den) for x in v])
    return basis

def setup(m, lines, dirs):
    """dirs[(L_index, p)] = direccion. Devuelve base del espacio de soluciones y desigualdades."""
    nv = 2 * m + 2 * len(lines)
    rows, ineq = [], []
    for li, L in enumerate(lines):
        vx, vy = 2 * m + 2 * li, 2 * m + 2 * li + 1
        for p in L:
            j = dirs[(li, p)]
            r = [0] * nv; s = [0] * nv
            if j == 0:
                r[2 * p + 1] = 1; r[vy] = -1; s[2 * p] = 1; s[vx] = -1
            elif j == 1:
                r[2 * p] = 1; r[vx] = -1; s[2 * p + 1] = 1; s[vy] = -1
            elif j == 2:
                r[2 * p] = 1; r[2 * p + 1] = -1; r[vx] = -1; r[vy] = 1; s[vx] = 1; s[2 * p] = -1
            else:
                # j == 3: apice en el centro de la estrella
                r2 = [0] * nv; r[2 * p] = 1; r[vx] = -1; r2[2 * p + 1] = 1; r2[vy] = -1
                rows.append(r); rows.append(r2); continue
            rows.append(r); ineq.append(s)
    return nullspace(rows, nv) if rows else [[1 if i == k else 0 for i in range(nv)] for k in range(nv)], ineq

def sample(basis, ineq, m, rng, K):
    nv = len(basis[0])
    v = [0] * nv
    for b in basis:
        c = rng.randint(-K, K)
        if c:
            v = [x + c * y for x, y in zip(v, b)]
    if any(sum(a * b for a, b in zip(s, v)) <= 0 for s in ineq):
        return None
    apex = [(v[2 * p], v[2 * p + 1]) for p in range(m)]
    if len(set(apex)) < m:
        return None
    return apex

def is_universal(m, bigs, apex, rng, nrand=5):
    w1 = [1] * m
    r = gamma(apex, w1)
    if r is None or not r[1] or r[0] != hvec(m, bigs, w1):
        return False
    for _ in range(nrand):
        w = [rng.randint(1, 4) for _ in range(m)]
        r = gamma(apex, w)
        if r is None or not r[1] or r[0] != hvec(m, bigs, w):
            return False
    return True

# ---------- criterio de celdas: c(S) = #vertices con P = S - #aristas acotadas con P = S ----------
def lines_through(q, apex):
    return frozenset(p for p in range(len(apex)) if on_line(q, apex[p]))

def cell_coeffs(apex):
    V = vertices(apex)
    c = {}
    for v in V:
        S = lines_through(v, apex); c[S] = c.get(S, 0) + 1
    edges = set()
    for p, a in enumerate(apex):
        for j in range(3):
            # rayo rho_j: a - t e_j; en (x, y): e1 -> (1,0), e2 -> (0,1), e3 -> (-1,-1)
            dx, dy = [(-1, 0), (0, -1), (1, 1)][j]
            on = []
            for v in V:
                if v == tuple(a): continue
                ux, uy = v[0] - a[0], v[1] - a[1]
                t = ux if dx else uy
                if t * (dx if dx else dy) > 0 and (ux, uy) == (dx * abs(t), dy * abs(t)):
                    on.append(abs(t))
            on.sort()
            prev = tuple(a)
            for t in on:
                nxt = (a[0] + dx * t, a[1] + dy * t)
                edges.add(frozenset([prev, nxt])); prev = nxt
    for e in edges:
        u, w2 = tuple(e)
        mid = (Fraction(u[0] + w2[0], 2), Fraction(u[1] + w2[1], 2))
        S = lines_through(mid, apex); c[S] = c.get(S, 0) - 1
    return c

def cell_criterion(apex, m, bigs):
    """True si c(S) = 1 para cada bloque de N (rectas de 2 puntos incluidas) y 0 para los otros S con |S| >= 2."""
    c = cell_coeffs(apex)
    cov = set()
    for B in bigs: cov.update(itertools.combinations(sorted(B), 2))
    blocks = set(frozenset(B) for B in bigs) | set(frozenset(p) for p in itertools.combinations(range(m), 2) if p not in cov)
    for S, k in c.items():
        if len(S) >= 2 and k != (1 if S in blocks else 0): return False
    return all(c.get(B, 0) == 1 for B in blocks)

def perceptron(basis, ineq, rng, K, iters=300):
    B = basis; nb = len(B)
    proj = [[sum(s[i] * b[i] for i in range(len(s))) for b in B] for s in ineq]
    c = [rng.randint(-K, K) for _ in range(nb)]
    for _ in range(iters):
        bad = [g for g in proj if sum(x * y for x, y in zip(g, c)) < 1]
        if not bad: return c
        g = rng.choice(bad)
        c = [x + y for x, y in zip(c, g)]
    return None

def sample2(basis, ineq, m, rng, K):
    c = perceptron(basis, ineq, rng, K)
    if c is None: return None
    # mezclar escala y ruido para variar los parametros
    lam = rng.randint(1, 3)
    c = [lam * x + rng.randint(-1, 1) for x in c]
    v = [sum(ci * b[i] for ci, b in zip(c, basis)) for i in range(len(basis[0]))]
    if any(sum(a * b for a, b in zip(s, v)) <= 0 for s in ineq): return None
    apex = [(v[2 * p], v[2 * p + 1]) for p in range(m)]
    if len(set(apex)) < m: return None
    return apex
