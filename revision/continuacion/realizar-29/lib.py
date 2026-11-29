"""Biblioteca propia del revisor. Escrita desde cero.

Arreglo: lista de (x, y, a). Apice q = (x, y, 0) en R^3 / R(1,1,1). Convencion max.
Rayos en (x, y): rho_1 = oeste (-1,0), rho_2 = sur (0,-1), rho_3 = noreste (1,1).
"""
import itertools
import os
from fractions import Fraction

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
DIRS = [(-1, 0), (0, -1), (1, 1)]


def ray_ray(c, i, d, j):
    """Puntos de interseccion de rayo i de c con rayo j de d (rayos cerrados)."""
    (cx, cy), (dx, dy) = c, d
    ux, uy = DIRS[i]
    vx, vy = DIRS[j]
    det = ux * (-vy) - (-vx) * uy
    if det == 0:
        # paralelos: si colineales, devolver los apices que caen en el otro rayo
        out = []
        for (p, q, w) in ((c, d, DIRS[j]), (d, c, DIRS[i])):
            # p en el rayo de q con direccion w ?
            rx, ry = p[0] - q[0], p[1] - q[1]
            if rx * w[1] - ry * w[0] == 0 and rx * w[0] + ry * w[1] >= 0:
                out.append(p)
        return out
    rx, ry = dx - cx, dy - cy
    t = Fraction(rx * (-vy) - (-vx) * ry, det)
    s = Fraction(ux * ry - uy * rx, det)
    if t >= 0 and s >= 0:
        return [(cx + t * ux, cy + t * uy)]
    return []


def vertices(arr):
    pts = set()
    for (x, y, a) in arr:
        pts.add((Fraction(x), Fraction(y)))
    for p, q in itertools.combinations(range(len(arr)), 2):
        c = (Fraction(arr[p][0]), Fraction(arr[p][1]))
        d = (Fraction(arr[q][0]), Fraction(arr[q][1]))
        for i in range(3):
            for j in range(3):
                for v in ray_ray(c, i, d, j):
                    pts.add(v)
    return pts


def stype(q, arr):
    s = [0, 0, 0]
    Q = (q[0], q[1], 0)
    for (x, y, a) in arr:
        f = (Q[0] - x, Q[1] - y, 0 - 0)
        m = max(f)
        if f.count(m) == 1:
            s[f.index(m)] += a
    return tuple(s)


def weight_at(q, arr):
    w = 0
    for (x, y, a) in arr:
        f = (q[0] - x, q[1] - y, 0)
        m = max(f)
        if f.count(m) >= 2:
            w += a
    return w


def gens(arr):
    G = set(stype(v, arr) for v in vertices(arr))
    # minimizar
    G = list(G)
    mins = [g for g in G if not any(h != g and all(h[k] <= g[k] for k in range(3)) for h in G)]
    return sorted(mins)


def gamma(arr, D=None):
    """Monomios fuera de I_A hasta grado D (por defecto n)."""
    n = sum(a for _, _, a in arr)
    if D is None:
        D = n
    G = gens(arr)
    out = []
    for d in range(D + 1):
        for e1 in range(d + 1):
            for e2 in range(d - e1 + 1):
                e = (e1, e2, d - e1 - e2)
                if not any(all(g[k] <= e[k] for k in range(3)) for g in G):
                    out.append(e)
    return out, G


def hilb(arr, D):
    g, _ = gamma(arr, D)
    h = [0] * (D + 1)
    for e in g:
        h[sum(e)] += 1
    return h


def check_cert(arr, target=None):
    """Devuelve (ok, info). Controla finito, ideal de orden, puro, grado max n-3, Hilbert."""
    n = sum(a for _, _, a in arr)
    g, G = gamma(arr, n + 1)
    S = set(g)
    info = {}
    finite = not any(sum(e) >= n - 2 for e in g)  # nada en grado >= n-2
    # finitud real: potencias puras en G
    pure_pows = all(any(gg[k] > 0 and sum(gg) == gg[k] for gg in G) for k in range(3))
    info["finito"] = finite and pure_pows
    # ideal de orden (automatico, pero se controla)
    oi = all(tuple(e[k] - (1 if k == i else 0) for k in range(3)) in S
             for e in g for i in range(3) if e[i] > 0)
    info["orden"] = oi
    maxi = [e for e in g if not any(tuple(e[k] + (1 if k == i else 0) for k in range(3)) in S for i in range(3))]
    degs = set(sum(e) for e in maxi)
    info["puro"] = len(degs) == 1
    info["gradmax"] = max(degs) if degs else None
    h = [0] * (n - 2)
    for e in g:
        if sum(e) < n - 2:
            h[sum(e)] += 1
    while h and h[-1] == 0:
        h.pop()
    info["h"] = h
    ok = info["finito"] and oi and info["puro"] and info["gradmax"] == n - 3
    if target is not None:
        info["igual"] = list(target) == h
        ok = ok and info["igual"]
    return ok, info


# ---------- vector h del dual de (N, a) ----------

def polymul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return r


def polyadd(p, q):
    r = [0] * max(len(p), len(q))
    for i, x in enumerate(p):
        r[i] += x
    for i, x in enumerate(q):
        r[i] += x
    return r


def divide_ym1_cubed(p):
    """Divide p(y) por (y-1)^3 exactamente."""
    for _ in range(3):
        # division sintetica por (y - 1); coeficientes de grado bajo a alto
        d = len(p) - 1
        q = [0] * d
        rem = 0
        for k in range(d, -1, -1):
            rem = p[k] + rem
            if k > 0:
                q[k - 1] = rem
        assert rem == 0, "no divisible"
        p = q
    return p


def hvec(m, big, w):
    """h del dual de (N, w). N: m puntos, rectas grandes big. Por suma de rango ponderada:
    T_M(1,y) = sum_{S, r(S)=3} prod_{p in S} (y^{w_p} - 1) / (y-1)^3."""
    n = sum(w)
    lines = [set(L) for L in big]
    covered = set()
    for L in big:
        covered.update(itertools.combinations(sorted(L), 2))
    lines += [set(p) for p in itertools.combinations(range(m), 2) if p not in covered]
    fac = [[-1] + [0] * (w[p] - 1) + [1] for p in range(m)]
    total = [0]
    for k in range(3, m + 1):
        for S in itertools.combinations(range(m), k):
            Ss = set(S)
            if any(Ss <= L for L in lines):
                continue
            pr = [1]
            for p in S:
                pr = polymul(pr, fac[p])
            total = polyadd(total, pr)
    T = divide_ym1_cubed(total + [0])
    # h_i = coef de y^{n-3-i}
    T = T + [0] * (n - 2 - len(T))
    h = [T[n - 3 - i] for i in range(n - 2)]
    while h and h[-1] == 0:
        h.pop()
    return h


def hvec_dc(m, big, w):
    """Segundo metodo: borrado-contraccion sobre T_M(1,y) del multiconjunto (para control)."""
    elems = [p for p in range(m) for _ in range(w[p])]
    lines = [frozenset(L) for L in big]
    covered = set()
    for L in big:
        covered.update(itertools.combinations(sorted(L), 2))
    lines += [frozenset(p) for p in itertools.combinations(range(m), 2) if p not in covered]

    def rank(S):
        pts = set(elems[i] for i in S)
        if len(pts) <= 2:
            return len(pts)
        return 2 if any(pts <= L for L in lines) else 3
    E = list(range(len(elems)))
    # T(1,y) por suma: sobre subconjuntos del multiconjunto (fuerza bruta, n <= 11)
    total = [0]
    for mask in range(1 << len(E)):
        S = [i for i in E if mask >> i & 1]
        if len(S) >= 3 and rank(S) == 3:
            # (y-1)^{|S|-3}
            p = [1]
            for _ in range(len(S) - 3):
                p = polymul(p, [-1, 1])
            total = polyadd(total, p)
    n = len(elems)
    T = total + [0] * (n - 2 - len(total))
    h = [T[n - 3 - i] for i in range(n - 2)]
    while h and h[-1] == 0:
        h.pop()
    return h


FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
AG23 = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (1, 5, 6), (2, 3, 7), (0, 5, 7), (1, 3, 8), (2, 4, 6)]
_pairs = list(itertools.combinations(range(4), 2))
CQ = [tuple(i for i, P in enumerate(_pairs) if L in P) for L in range(4)]


def load_cat(m):
    import pickle
    return pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))[m]
