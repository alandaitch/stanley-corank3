"""Codigo propio del revisor 3. Rectas tropicales max en coordenadas (x, y) = (q1-q3, q2-q3).
Apice c = (a, b). Rayos: O (-1,0), S (0,-1), NE (1,1)."""
from fractions import Fraction as Fr
from itertools import combinations
import math

DIRS = [(-1, 0), (0, -1), (1, 1)]  # rayo j = c - t e_j, j = 0,1,2


def stype(q, aps, w):
    s = [0, 0, 0]
    for c, a in zip(aps, w):
        f = (q[0] - c[0], q[1] - c[1], 0)
        mx = max(f)
        if f.count(mx) == 1:
            s[f.index(mx)] += a
    return tuple(s)


def on_line(q, c):
    f = (q[0] - c[0], q[1] - c[1], 0)
    return f.count(max(f)) >= 2


def ray_t(c, j, q):
    """t >= 0 con q = c + t*DIRS[j], o None."""
    dx, dy = DIRS[j]
    vx, vy = q[0] - c[0], q[1] - c[1]
    if dx == 0:
        if vx != 0:
            return None
        t = vy / dy
    else:
        t = Fr(vx) / dx
        if vy != t * dy:
            return None
    return t if t >= 0 else None


def cross(c, j, d, k):
    """Interseccion transversal de rayo j de c con rayo k de d (j != k)."""
    (ax, ay), (bx, by) = DIRS[j], DIRS[k]
    # c + t A = d + u B
    det = ax * (-by) - ay * (-bx)
    rx, ry = d[0] - c[0], d[1] - c[1]
    t = Fr(rx * (-by) - ry * (-bx), det)
    u = Fr(ax * ry - ay * rx, det)
    if t >= 0 and u >= 0:
        return (c[0] + t * ax, c[1] + t * ay)
    return None


def complejo(aps, w):
    """Devuelve vertices, aristas acotadas, rayos (como (v, j)), etiquetas."""
    aps = [(Fr(a), Fr(b)) for a, b in aps]
    V = set(aps)
    m = len(aps)
    for p in range(m):
        for q in range(m):
            if p == q:
                continue
            for j in range(3):
                for k in range(3):
                    if j != k:
                        x = cross(aps[p], j, aps[q], k)
                        if x is not None:
                            V.add(x)
    V = sorted(V)
    E = set()
    R = set()
    for p in range(m):
        for j in range(3):
            pts = sorted((ray_t(aps[p], j, v), v) for v in V if ray_t(aps[p], j, v) is not None)
            for (t1, v1), (t2, v2) in zip(pts, pts[1:]):
                E.add((v1, v2) if v1 < v2 else (v2, v1))
            R.add((pts[-1][1], j))
    vlab = {v: stype(v, aps, w) for v in V}
    elab = {}
    for (u, v) in E:
        mid = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
        elab[(u, v)] = stype(mid, aps, w)
    rlab = {}
    for (v, j) in R:
        dx, dy = DIRS[j]
        rlab[(v, j)] = stype((v[0] + dx, v[1] + dy), aps, w)
    return aps, V, E, R, vlab, elab, rlab


def gamma(gens, n):
    """Monomios fuera del ideal, grado <= n. None si no es artiniano en esa caja."""
    G = []
    for a in range(n + 1):
        for b in range(n + 1 - a):
            for c in range(n + 1 - a - b):
                if not any(a >= g[0] and b >= g[1] and c >= g[2] for g in gens):
                    G.append((a, b, c))
    S = set(G)
    for g in G:
        if sum(g) == n:
            return None, None
    maxi = [g for g in G if all((g[0] + (i == 0), g[1] + (i == 1), g[2] + (i == 2)) not in S for i in range(3))]
    return G, maxi


def serie(num, n):
    """Coeficientes de num/(1-y)^3 hasta grado n. num: dict grado->coef."""
    out = []
    for d in range(n + 1):
        out.append(sum(cf * math.comb(d - e + 2, 2) for e, cf in num.items() if e <= d))
    return out


def chequeo_teorema(aps, w):
    """Controla, sin usar PG: lcm en aristas, artiniano, Hilbert = suma alternada, pureza, #maximos = beta."""
    n = sum(w)
    aps, V, E, R, vlab, elab, rlab = complejo(aps, w)
    res = {}
    # Paso 2 general
    res['arista_lcm'] = all(elab[(u, v)] == tuple(max(x, y) for x, y in zip(vlab[u], vlab[v])) for (u, v) in E)
    beta = len(E) - len(V) + 1  # Euler plano (grafo conexo)
    num = {0: 1}
    for v in V:
        e = sum(vlab[v]); num[e] = num.get(e, 0) - 1
    for x in E:
        e = sum(elab[x]); num[e] = num.get(e, 0) + 1
    num[n] = num.get(n, 0) - beta
    G, maxi = gamma(list(vlab.values()), n)
    if G is None:
        res['artiniano'] = False
        return res, beta
    res['artiniano'] = True
    hil = [0] * (n + 1)
    for g in G:
        hil[sum(g)] += 1
    res['hilbert'] = hil == serie(num, n)
    res['puro'] = all(sum(g) == n - 3 for g in maxi)
    res['nmax_beta'] = len(maxi) == beta
    res['hil'] = hil
    return res, beta


def bloques(aps):
    """Bloques de N_A: conjuntos maximales de rectas por un punto del plano (via vertices)."""
    aps2 = [(Fr(a), Fr(b)) for a, b in aps]
    _, V, _, _, _, _, _ = complejo(aps, [1] * len(aps))
    B = set()
    for v in V:
        S = frozenset(p for p, c in enumerate(aps2) if on_line(v, c))
        if len(S) >= 2:
            B.add(S)
    return B


def es_pg(aps):
    for (a, b), (c, d) in combinations(aps, 2):
        if a == c or b == d or a - b == c - d:
            return False
    return True


def h_dual(m, w, triples):
    """h del dual de (N, w): N espacio lineal de rango 3 sobre m puntos con esas ternas."""
    tri = [set(t) for t in triples]

    def rk(S):
        if len(S) <= 2:
            return len(S)
        return 2 if any(set(S) <= t for t in tri) else 3
    n = sum(w)
    d = n - 3
    f = [0] * (n + 1)
    for mask in range(1 << m):
        S = [p for p in range(m) if mask >> p & 1]
        if rk(S) != 3:
            continue
        poly = [1]
        for p in range(m):
            if p in S:
                opts = {r: math.comb(w[p], r) for r in range(w[p])}
            else:
                opts = {w[p]: 1}
            new = [0] * (len(poly) + w[p])
            for i, cf in enumerate(poly):
                for r, cr in opts.items():
                    new[i + r] += cf * cr
            poly = new
        for k, cf in enumerate(poly):
            f[k] += cf
    f = f[:d + 1]
    h = [0] * (d + 1)
    for k in range(d + 1):
        for i in range(d - k + 1):
            h[k + i] += f[k] * math.comb(d - k, i) * (-1) ** i
    return h
