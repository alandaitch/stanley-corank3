"""Revision independiente: arreglos de rectas tropicales (convencion max).

Coordenadas: q = (x, y) representa (x, y, 0) en R^3/R(1,1,1). Aritmetica exacta (Fraction).
Recta L_c: max_j (q_j - c_j) alcanzado al menos dos veces.
Rayos: rho_1 = c - t e1 -> direccion (-1,0); rho_2 -> (0,-1); rho_3 = c - t e3 -> (+1,+1).
"""
from fractions import Fraction as Fr
import itertools, math
from collections import defaultdict

DIRS = {0: (-1, 0), 1: (0, -1), 2: (1, 1)}


def diffs(q, c):
    return (q[0] - c[0], q[1] - c[1], -c[2] if len(c) == 3 else 0)


def sector(q, c):
    """indice de sector abierto (0,1,2) o None si q esta en L_c."""
    d = (q[0] - c[0], q[1] - c[1], 0)
    m = max(d)
    idx = [i for i in range(3) if d[i] == m]
    return idx[0] if len(idx) == 1 else None


def stype(q, ap, a):
    s = [0, 0, 0]
    for c, w in zip(ap, a):
        i = sector(q, c)
        if i is not None:
            s[i] += w
    return tuple(s)


def on_line(q, c):
    return sector(q, c) is None


def is_PG(ap):
    for c, d in itertools.combinations(ap, 2):
        v = (d[0] - c[0], d[1] - c[1], 0)
        if len(set(v)) < 3:
            return False
    return True


def ray_point(c, j, t):
    dx, dy = DIRS[j]
    return (c[0] + dx * t, c[1] + dy * t)


def ray_intersections(c, j, d, k):
    """puntos (t>0 en ambos) donde rho_j(c) corta rho_k(d); None si se superponen."""
    (ax, ay), (bx, by) = DIRS[j], DIRS[k]
    # c + t A = d + u B
    det = ax * (-by) - (-bx) * ay
    rx, ry = d[0] - c[0], d[1] - c[1]
    if det == 0:
        # paralelos: superpuestos?
        cross = rx * ay - ry * ax
        if cross != 0:
            return []
        return None
    t = Fr(rx * (-by) - (-bx) * ry, det)
    u = Fr(ax * ry - ay * rx, det)
    if t > 0 and u > 0:
        return [ray_point(c, j, t)]
    return []


def analyze(ap, a, check_bs=False):
    """Devuelve dict con todo. ap: lista de apices enteros (x,y). a: pesos."""
    m = len(ap)
    n = sum(a)
    res = {"ok": True, "msgs": []}
    # cruces
    pts = {}
    pair_cross = defaultdict(list)
    overlap = False
    for p, q in itertools.combinations(range(m), 2):
        for j in range(3):
            for k in range(3):
                r = ray_intersections(ap[p], j, ap[q], k)
                if r is None:
                    overlap = True
                    continue
                for x in r:
                    pair_cross[(p, q)].append(x)
        # apice de uno sobre otra recta
        if on_line(ap[q], ap[p]):
            pair_cross[(p, q)].append(tuple(ap[q]))
        if on_line(ap[p], ap[q]):
            pair_cross[(p, q)].append(tuple(ap[p]))
    res["overlap"] = overlap
    crossings = set()
    for pq, lst in pair_cross.items():
        for x in lst:
            crossings.add((Fr(x[0]), Fr(x[1])))
    apices = set((Fr(c[0]), Fr(c[1])) for c in ap)
    verts = crossings | apices
    # bloques
    blocks = {}
    for v in crossings:
        B = frozenset(p for p in range(m) if on_line(v, ap[p]))
        blocks[v] = B
    res["pairs_once"] = all(len(set(pair_cross[(p, q)])) == 1 for p, q in itertools.combinations(range(m), 2))
    blockset = set(B for B in blocks.values())
    res["blocks"] = blockset
    res["crossings"] = crossings
    # etiquetas de vertices
    vlab = {v: stype(v, ap, a) for v in verts}
    # aristas acotadas
    edges = []
    seen_e = set()
    for p in range(m):
        c = (Fr(ap[p][0]), Fr(ap[p][1]))
        for j in range(3):
            dx, dy = DIRS[j]
            on = []
            for v in verts:
                if v == c:
                    continue
                if not on_line(v, ap[p]):
                    continue
                t = (v[0] - c[0]) * dx if dx != 0 else (v[1] - c[1]) * dy
                if t > 0 and v == ray_point(c, j, t):
                    on.append((t, v))
            on.sort()
            seq = [c] + [v for _, v in on]
            for u, w in zip(seq, seq[1:]):
                mid = ((u[0] + w[0]) / 2, (u[1] + w[1]) / 2)
                key = frozenset((u, w))
                if key in seen_e:
                    continue
                seen_e.add(key)
                edges.append((u, w, stype(mid, ap, a), p))
    # regiones: muestras alrededor de vertices
    eps = Fr(1, 20)
    regions = {}  # phi -> (label, set of verts)
    for v in verts:
        for k in range(16):
            th = (k + 0.5) * math.pi / 8
            q = (v[0] + eps * Fr(round(1000 * math.cos(th)), 1000), v[1] + eps * Fr(round(1000 * math.sin(th)), 1000))
            phi = tuple(sector(q, c) for c in ap)
            if None in phi:
                continue
            if set(phi) != {0, 1, 2}:
                continue
            if phi not in regions:
                regions[phi] = [stype(q, ap, a), set()]
            regions[phi][1].add(v)
    res["nverts"], res["nedges"], res["nregions"] = len(verts), len(edges), len(regions)
    res["chi"] = len(verts) - len(edges) + len(regions)
    # lcm
    lcm_ok = True
    for u, w, lab, p in edges:
        if lab != tuple(max(x, y) for x, y in zip(vlab[u], vlab[w])):
            lcm_ok = False
    for phi, (lab, vs) in regions.items():
        mx = tuple(max(vlab[v][i] for v in vs) for i in range(3))
        if lab != mx:
            lcm_ok = False
    res["lcm_ok"] = lcm_ok
    # ideal y Gamma
    gens = set(vlab.values())
    gens = [g for g in gens if not any(h != g and all(h[i] <= g[i] for i in range(3)) for h in gens)]
    res["gens"] = gens

    def inI(e):
        return any(all(g[i] <= e[i] for i in range(3)) for g in gens)

    Gam = []
    finite = True
    for d in range(0, n + 1):
        found = False
        for i in range(d + 1):
            for j in range(d - i + 1):
                e = (i, j, d - i - j)
                if not inI(e):
                    Gam.append(e)
                    found = True
        if d > n - 3 and found:
            finite = False
            break
    res["finite"] = finite
    Gs = set(Gam)
    maxi = [e for e in Gam if all(tuple(e[k] + (k == i) for k in range(3)) not in Gs for i in range(3))]
    res["pure"] = finite and all(sum(e) == n - 3 for e in maxi)
    res["maxi"] = set(maxi)
    regmax = set(tuple(x - 1 for x in lab) for lab, _ in regions.values())
    res["max_eq_regions"] = (set(maxi) == regmax)
    hil = [0] * (n + 1)
    for e in Gam:
        hil[sum(e)] += 1
    res["hilb"] = hil
    # cellular complex numerator check vs actual
    if check_bs:
        res["bs_ok"] = bs_check(verts, vlab, edges, regions, n)
    return res


def bs_check(verts, vlab, edges, regions, n):
    """X_{<=b} aciclico para todo b en la reticula de valores de etiquetas."""
    labs = list(vlab.values()) + [e[2] for e in edges] + [r[0] for r in regions.values()]
    vals = [sorted(set(l[i] for l in labs)) for i in range(3)]
    vl = list(verts)
    idx = {v: k for k, v in enumerate(vl)}
    for b in itertools.product(*vals):
        V = [v for v in vl if all(vlab[v][i] <= b[i] for i in range(3))]
        if not V:
            continue
        E = [e for e in edges if all(e[2][i] <= b[i] for i in range(3))]
        F = [r for r in regions.values() if all(r[0][i] <= b[i] for i in range(3))]
        par = {v: v for v in V}

        def f(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        comps = len(V)
        for u, w, _, _ in E:
            ru, rw = f(u), f(w)
            if ru != rw:
                par[ru] = rw
                comps -= 1
        if comps != 1 or len(V) - len(E) + len(F) != 1:
            return (False, b)
    return (True, None)


def matroid_rank_fn(blocks, m):
    bl = [B for B in blocks if len(B) >= 3]

    def rk(S):
        S = frozenset(S)
        if len(S) <= 2:
            return len(S)
        for B in bl:
            if S <= B:
                return 2
        return 3
    return rk


def h_dual(blocks, a):
    """h-vector de M = dual de (N,a), por conteo de conjuntos generadores de N.
    N: rango 3 si los bloques no cubren todo."""
    m = len(a)
    n = sum(a)
    rk = matroid_rank_fn(blocks, m)
    r = rk(range(m))
    # f_spanning[k] = # subconjuntos generadores de N de tamano k
    sp = [0] * (n + 1)
    for mask in range(1 << m):
        S = [p for p in range(m) if mask >> p & 1]
        if rk(S) != r:
            continue
        poly = [1]
        for p in S:
            g = [math.comb(a[p], k) for k in range(a[p] + 1)]
            g[0] = 0
            new = [0] * (len(poly) + len(g) - 1)
            for i, x in enumerate(poly):
                for j, y in enumerate(g):
                    new[i + j] += x * y
            poly = new
        for k, x in enumerate(poly):
            sp[k] += x
    d = n - r  # rango de M
    f = [sp[n - k] for k in range(d + 1)]  # independientes de M de tamano k
    # h(t) = sum f_k t^k (1-t)^(d-k)
    h = [0] * (d + 1)
    for k in range(d + 1):
        for i in range(d - k + 1):
            h[k + i] += f[k] * math.comb(d - k, i) * (-1) ** i
    return h, r
