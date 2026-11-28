# Revisión de m-arriba. Geometría, vector h y verificador de ideales. Código propio.
# Una geometría es (pts, lines, w): pts lista, lines lista de frozenset (>= 2 puntos), w peso 1 o 2.
import itertools, pickle, os
from math import comb

BASE = os.path.dirname(os.path.abspath(__file__))
CATALOGO = os.path.join(BASE, "..", "..", "..", "catalog3_9.pkl")

def pg(q):
    """Puntos y rectas de PG(2,q), q primo. Puntos normalizados."""
    P = []
    for a in range(q):
        for b in range(q):
            P.append((1, a, b))
    for b in range(q):
        P.append((0, 1, b))
    P.append((0, 0, 1))
    idx = {p: i for i, p in enumerate(P)}
    lines = []
    for l in P:  # rectas con las mismas coordenadas normalizadas
        L = frozenset(i for i, p in enumerate(P) if (l[0]*p[0] + l[1]*p[1] + l[2]*p[2]) % q == 0)
        lines.append(L)
    return P, lines

def restringir(pts, lines):
    s = set(pts)
    out = []
    for L in lines:
        M = frozenset(L & s)
        if len(M) >= 2:
            out.append(M)
    return out

def lineas_catalogo(m, trip):
    L = [frozenset(t) for t in trip]
    cub = set()
    for t in L:
        for a, b in itertools.combinations(sorted(t), 2):
            cub.add((a, b))
    for a, b in itertools.combinations(range(m), 2):
        if (a, b) not in cub:
            L.append(frozenset((a, b)))
    return L

def catalogo(mmin=4, mmax=9):
    cat = pickle.load(open(CATALOGO, "rb"))
    for m in range(mmin, mmax + 1):
        for gi, trip in enumerate(cat[m]):
            Ls = lineas_catalogo(m, trip)
            if any(len(L) == m for L in Ls):
                continue
            yield m, gi, Ls

def control_espacio(pts, lines):
    """Cada par de puntos en una sola recta."""
    cnt = {}
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            cnt[(a, b)] = cnt.get((a, b), 0) + 1
    for a, b in itertools.combinations(sorted(pts), 2):
        if cnt.get((a, b), 0) != 1:
            return False
    return True

def vector_h(pts, lines, w):
    """h de M = N^*, con N de rango 3. f_i(M) = conjuntos generadores de N de tamaño n-i."""
    n = sum(w[p] for p in pts)
    r = n - 3
    def no_gen(j):
        if j == 0:
            return 1
        t = sum(comb(w[p], j) for p in pts)  # rango 1
        for L in lines:
            wl = sum(w[p] for p in L)
            t += comb(wl, j) - sum(comb(w[p], j) for p in L)  # rango 2 exacto
        return t
    f = [comb(n, n - i) - no_gen(n - i) for i in range(r + 1)]
    # sum h_i y^i = sum f_i y^i (1-y)^(r-i)
    h = [0] * (r + 1)
    for i, fi in enumerate(f):
        for k in range(r - i + 1):
            h[i + k] += fi * comb(r - i, k) * (-1) ** k
    return h

def filas_escalera(comp):
    """Escalera de una composición: largo de la fila b, para b = 0..W-1."""
    W = sum(comp)
    cortes = list(itertools.accumulate(comp))[:-1]
    filas = []
    for b in range(W):
        cands = [l for l in cortes if l > b]
        filas.append(W - min(cands) if cands else 0)
    return filas

def verificar_pve(pisos, h, n):
    """pisos: lista (tau, comp). Arma el ideal y controla totales, partes, cierre, pureza y h."""
    c = 0
    tot = []
    for tau, comp in pisos:
        c += tau
        if sum(comp) != n - c:
            return False, "total del piso"
        if len(comp) < 2 or min(comp) < 1:
            return False, "partes"
    G = set()
    z = 0
    for tau, comp in pisos:
        fl = filas_escalera(comp)
        for zz in range(z, z + tau):
            for b, ln in enumerate(fl):
                for a in range(ln):
                    G.add((a, b, zz))
        z += tau
    for (a, b, zz) in G:
        for d in ((a - 1, b, zz), (a, b - 1, zz), (a, b, zz - 1)):
            if min(d) >= 0 and d not in G:
                return False, "cierre"
    d = n - 3
    for (a, b, zz) in G:
        if (a + 1, b, zz) not in G and (a, b + 1, zz) not in G and (a, b, zz + 1) not in G:
            if a + b + zz != d:
                return False, "pureza"
    cnt = [0] * (d + 1)
    for (a, b, zz) in G:
        if a + b + zz > d:
            return False, "grado"
        cnt[a + b + zz] += 1
    if cnt != list(h):
        return False, "funcion de Hilbert"
    return True, "ok"
