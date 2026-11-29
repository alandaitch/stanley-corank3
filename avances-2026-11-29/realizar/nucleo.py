"""Nucleo: vector h por actividad externa y funcion de Hilbert de Gamma_A.

Arreglo: lista de (x, y, w). Apice (x, y, 0) en P = R^3/R(1,1,1), peso w.
Convencion max. Tipo estricto s(q)_i = suma de w_p con q en el sector abierto i de c_p.
"""
import itertools

E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def norm(q):
    return (q[0] - q[2], q[1] - q[2], 0)


# ---------- vector h objetivo ----------
def hvec(m, big, w):
    """h_j = #bases de (N,a) con j elementos externamente pasivos. N simple de rango 3."""
    pts = [p for p in range(m) for _ in range(w[p])]
    n = len(pts)
    bigs = [frozenset(L) for L in big]

    def rank(S):
        P = frozenset(pts[e] for e in S)
        if len(P) <= 2:
            return len(P)
        return 2 if any(P <= L for L in bigs) else 3

    h = [0] * (n - 2)
    for B in itertools.combinations(range(n), 3):
        if rank(B) != 3:
            continue
        ext = 0
        for e in range(n):
            if e in B:
                continue
            # circuito unico en B+e: subconjunto minimo S de B con rank(S+e) = |S|
            C = None
            for k in range(0, 4):
                for S in itertools.combinations(B, k):
                    if rank(S + (e,)) == k:
                        C = S + (e,)
                        break
                if C is not None:
                    break
            if e == min(C):
                ext += 1
        h[n - 3 - ext] += 1
    return tuple(h)


# ---------- arreglo ----------
def candidatos(arr):
    """Apices y cortes aislados de pares (contiene todos los vertices)."""
    cs = [(x, y, 0) for x, y, _ in arr]
    pts = set(cs)
    for a, b in itertools.combinations(range(len(cs)), 2):
        for (ci, cj) in ((cs[a], cs[b]), (cs[b], cs[a])):
            d = [ci[k] - cj[k] for k in range(3)]
            for j in range(3):
                for k in range(3):
                    if j == k:
                        continue
                    l = 3 - j - k
                    t = d[j] - d[l]
                    u = d[l] - d[k]
                    if t >= 0 and u >= 0:
                        q = list(ci)
                        q[j] -= t
                        pts.add(norm(q))
    return pts


def stype(q, arr):
    s = [0, 0, 0]
    for x, y, w in arr:
        f = (q[0] - x, q[1] - y, q[2])
        for i in range(3):
            if f[i] > f[(i + 1) % 3] and f[i] > f[(i + 2) % 3]:
                s[i] += w
    return tuple(s)


def gens(arr):
    G = set(stype(q, arr) for q in candidatos(arr))
    # minimales
    G = sorted(G, key=sum)
    mins = []
    for g in G:
        if not any(all(h[k] <= g[k] for k in range(3)) for h in mins):
            mins.append(g)
    return mins


INF = 10 ** 9


def hilbert(arr, G=None):
    """Devuelve (hil, puro, artiniano). hil hasta el ultimo grado no nulo."""
    n = sum(w for _, _, w in arr)
    if G is None:
        G = gens(arr)
    H = {}
    for a in range(n + 2):
        for b in range(n + 2 - a):
            hh = INF
            for g in G:
                if g[0] <= a and g[1] <= b and g[2] < hh:
                    hh = g[2]
            H[(a, b)] = hh
    if any(H[(a, b)] >= INF for a in range(n + 2) for b in range(n + 2 - a) if a + b == n + 1) or \
            any(H[(a, b)] >= INF for (a, b) in H):
        return None, False, False
    hil = [0] * (n + 2)
    tops = set()
    for (a, b), hh in H.items():
        for c in range(hh):
            if a + b + c <= n + 1:
                hil[a + b + c] += 1
        if hh > 0:
            c = hh - 1
            if H.get((a + 1, b), 0) <= c and H.get((a, b + 1), 0) <= c:
                tops.add(a + b + c)
    if hil[n + 1] > 0:
        return None, False, False
    while hil and hil[-1] == 0:
        hil.pop()
    return tuple(hil), len(tops) == 1, True


def dist(hil, h):
    if hil is None:
        return 1000
    L = max(len(hil), len(h))
    a = list(hil) + [0] * (L - len(hil))
    b = list(h) + [0] * (L - len(h))
    return sum(abs(x - y) for x, y in zip(a, b))


def all_through_point(arr):
    """True si todas las rectas pasan por un punto comun."""
    for q in candidatos(arr):
        if all(sum(1 for i in range(3) for j in range(3) if i < j and
                   (q[i] - (x, y, 0)[i]) == (q[j] - (x, y, 0)[j]) and
                   (q[i] - (x, y, 0)[i]) >= (q[3 - i - j] - (x, y, 0)[3 - i - j])) > 0 for x, y, _ in arr):
            return True
    return False
