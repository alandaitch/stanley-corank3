# Biblioteca propia del revisor. Geometría de arreglos tropicales (max), Γ_A, c_A, h del dual.
from fractions import Fraction as F
from itertools import combinations
from collections import Counter

D = [(-1, 0), (0, -1), (1, 1)]  # rayo j: c + t*D[j], t > 0  (= c - t e_j)


def tipo(c, q):
    v = (q[0] - c[0], q[1] - c[1], 0)
    m = max(v)
    return frozenset(j for j in range(3) if v[j] == m)


def cruce(c, d, c2, d2):
    # rayos cerrados c + t d, c2 + s d2, d != d2
    det = d[0] * (-d2[1]) - (-d2[0]) * d[1]
    if det == 0:
        return None
    bx, by = c2[0] - c[0], c2[1] - c[1]
    t = F(bx * (-d2[1]) - (-d2[0]) * by, det)
    s = F(d[0] * by - d[1] * bx, det)
    if t < 0 or s < 0:
        return None
    return (c[0] + t * d[0], c[1] + t * d[1])


def vertices(ap):
    V = set((F(x), F(y)) for x, y in ap)
    for p, q in combinations(range(len(ap)), 2):
        for j in range(3):
            for k in range(3):
                if j != k:
                    z = cruce(ap[p], D[j], ap[q], D[k])
                    if z is not None:
                        V.add(z)
    return V


def soporte(ap, q):
    return frozenset(p for p in range(len(ap)) if len(tipo(ap[p], q)) >= 2)


def aristas(ap, V):
    E = set()
    for p, c in enumerate(ap):
        for j in range(3):
            d = D[j]
            pts = []
            for v in V:
                dx, dy = v[0] - c[0], v[1] - c[1]
                # v = c + t d, t >= 0
                if d[0] != 0:
                    t = F(dx, 1) / d[0]
                else:
                    t = F(dy, 1) / d[1]
                if t >= 0 and dx == t * d[0] and dy == t * d[1]:
                    pts.append((t, v))
            pts.sort()
            for (t1, a), (t2, b) in zip(pts, pts[1:]):
                E.add(frozenset([a, b]))
    return E


def celdas(ap):
    V = vertices(ap)
    E = aristas(ap, V)
    c = Counter()
    for v in V:
        c[soporte(ap, v)] += 1
    for e in E:
        a, b = tuple(e)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        c[soporte(ap, m)] -= 1
    return V, E, c


def hilb_gamma(ap, w, V=None):
    if V is None:
        V = vertices(ap)
    n = sum(w)
    gens = set()
    for v in V:
        s = [0, 0, 0]
        for p, c in enumerate(ap):
            t = tipo(c, v)
            if len(t) == 1:
                s[next(iter(t))] += w[p]
        gens.add(tuple(s))
    # mínimos
    gens = [g for g in gens if not any(h != g and all(h[i] <= g[i] for i in range(3)) for h in gens)]
    H = []
    for d in range(n + 1):
        cnt = 0
        for i in range(d + 1):
            for j in range(d - i + 1):
                k = d - i - j
                if not any(i >= g[0] and j >= g[1] and k >= g[2] for g in gens):
                    cnt += 1
        H.append(cnt)
    while H and H[-1] == 0:
        H.pop()
    return H, gens


def lineas(m, bloques):
    # espacio lineal: bloques grandes + pares no cubiertos
    B = [frozenset(b) for b in bloques]
    L = list(B)
    for p, q in combinations(range(m), 2):
        if not any(p in b and q in b for b in B):
            L.append(frozenset([p, q]))
    return L


def h_dual(m, bloques, w):
    # h del dual de (N, w) por conteo de bases y actividad externa
    L = lineas(m, bloques)
    big = [b for b in L if len(b) >= 3]
    def colin(a, b, c):
        return any(a in l and b in l and c in l for l in big)
    els = [(p, k) for p in range(m) for k in range(w[p])]
    n = len(els)
    idx = {e: i for i, e in enumerate(els)}
    h = [0] * (n - 2)
    for B in combinations(els, 3):
        ps = [e[0] for e in B]
        if len(set(ps)) < 3 or colin(*ps):
            continue
        ext = 0
        for e in els:
            if e in B:
                continue
            par = [b for b in B if b[0] == e[0]]
            if par:
                C = [par[0], e]
            else:
                C = None
                for b1, b2 in combinations(B, 2):
                    if colin(b1[0], b2[0], e[0]):
                        C = [b1, b2, e]
                if C is None:
                    C = list(B) + [e]
            if min(C, key=lambda z: idx[z]) == e:
                ext += 1
        h[n - 3 - ext] += 1
    while h and h[-1] == 0:
        h.pop()
    return h


def h_dual_span(m, bloques, w):
    # control independiente: T_M(1,y) = (y-1)^-3 sum_{S generador} prod (y^{a_p}-1)
    L = lineas(m, bloques)
    big = [b for b in L if len(b) >= 3]
    n = sum(w)
    tot = [0] * (n + 1)
    for r in range(3, m + 1):
        for S in combinations(range(m), r):
            Ss = set(S)
            if any(Ss <= b for b in big):
                continue
            poly = [1]
            for p in S:
                f = [0] * (w[p] + 1); f[0] = -1; f[w[p]] = 1
                new = [0] * (len(poly) + len(f) - 1)
                for i, a in enumerate(poly):
                    for j, b in enumerate(f):
                        new[i + j] += a * b
                poly = new
            for i, a in enumerate(poly):
                tot[i] += a
    # dividir por (y-1)^3
    for _ in range(3):
        q = [0] * (len(tot) - 1)
        rem = 0
        for i in range(len(tot) - 1, 0, -1):
            rem = tot[i] + rem
            q[i - 1] = rem
        assert rem + tot[0] == 0
        tot = q
    # tot = sum_B y^ext(B); h_i = coef de y^{n-3-i}
    h = [tot[n - 3 - i] if n - 3 - i < len(tot) else 0 for i in range(n - 2)]
    while h and h[-1] == 0:
        h.pop()
    return h


def criterio(m, bloques, c):
    L = set(lineas(m, bloques))
    malos = []
    for S, v in c.items():
        if len(S) >= 2:
            if v != (1 if S in L else 0):
                malos.append((sorted(S), v))
    for l in L:
        if c.get(l, 0) != 1:
            malos.append((sorted(l), c.get(l, 0)))
    return malos
