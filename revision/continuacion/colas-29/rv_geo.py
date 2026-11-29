# Geometría, vector h por conteo de generadores y verificación de ideales. Código propio del revisor.
import itertools
from math import comb


def completar(m, largas):
    """largas: rectas de 3 o más puntos. Devuelve todas las rectas (con las de dos puntos). Verifica."""
    usados = {}
    L = [frozenset(y) for y in largas]
    for y in L:
        for c in itertools.combinations(sorted(y), 2):
            assert c not in usados, ("par repetido", c)
            usados[c] = 1
    for c in itertools.combinations(range(m), 2):
        if c not in usados:
            L.append(frozenset(c))
    return L


def es_lineal(m, L):
    cnt = {}
    for y in L:
        for c in itertools.combinations(sorted(y), 2):
            cnt[c] = cnt.get(c, 0) + 1
    return len(cnt) == comb(m, 2) and all(v == 1 for v in cnt.values())


def h_vector(peso, L):
    """peso: dict punto -> peso; L: todas las rectas de la simplificación (rango 3).
    h de M = N^*: f_i(M) = #generadores de N de tamaño n-i; h por la fórmula f->h. Rango de M: n-3."""
    n = sum(peso.values())
    r = n - 3
    pts = list(peso)

    def nogen(s):
        t = 1 if s == 0 else 0
        if s >= 1:
            t += sum(comb(peso[p], s) for p in pts)
        for y in L:
            wl = sum(peso[p] for p in y)
            t += comb(wl, s) - sum(comb(peso[p], s) for p in y)
        return t
    f = [comb(n, n - i) - nogen(n - i) for i in range(r + 1)]
    # H(y) = sum_i f_i y^i (1-y)^{r-i}
    h = [0] * (r + 1)
    for i in range(r + 1):
        for k in range(r - i + 1):
            h[i + k] += f[i] * comb(r - i, k) * (-1) ** k
    return h


def escalera(comp):
    W = sum(comp)
    cortes = list(itertools.accumulate(comp))[:-1]
    return W, cortes


def ideal_de_pila(pila):
    """pila: lista de (espesor, composición). Devuelve el conjunto de celdas (a,b,z)."""
    G = set()
    c = 0
    for (tau, comp) in pila:
        W, cortes = escalera(comp)
        assert len(comp) >= 2
        cel = set()
        for l in cortes:
            for a in range(W - l):
                for bb in range(l):
                    cel.add((a, bb))
        for z in range(c, c + tau):
            for (a, bb) in cel:
                G.add((a, bb, z))
        c += tau
    return G


def verificar_ideal(G, h, d):
    """Cierre por divisores, pureza (maximales de grado d) y conteo por grado igual a h."""
    for (a, b, z) in G:
        for t in ((a - 1, b, z), (a, b - 1, z), (a, b, z - 1)):
            if min(t) >= 0 and t not in G:
                return False, "no cerrado"
    for (a, b, z) in G:
        if a + b + z != d:
            if (a + 1, b, z) not in G and (a, b + 1, z) not in G and (a, b, z + 1) not in G:
                return False, "maximal de grado %d" % (a + b + z)
        elif any(t in G for t in ((a + 1, b, z), (a, b + 1, z), (a, b, z + 1))):
            return False, "grado mayor que d"
    cnt = [0] * (d + 1)
    for (a, b, z) in G:
        cnt[a + b + z] += 1
    hh = list(h) + [0] * (d + 1 - len(h))
    if cnt != hh[: d + 1] or any(hh[d + 1:]):
        return False, "conteo distinto"
    return True, "ok"


def perfil(m, L, L0):
    """Perfil para D': K, x, lista ms de rectas secundarias (m_L = |L|-1)."""
    K = len(L0)
    x = m - K
    ms = [len(y) - 1 for y in L if y != L0]
    return K, x, ms


# --- geometrías ---
def pg2(q):
    """PG(2,q) para q primo. Puntos y rectas como índices."""
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((a, b, 1))
    for a in range(q):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for l in pts:  # dualidad
        y = frozenset(i for i, p in enumerate(pts) if (l[0] * p[0] + l[1] * p[1] + l[2] * p[2]) % q == 0)
        lines.append(y)
    return pts, lines


def ag2_red(q, clases):
    """Red de 'clases' clases paralelas de AG(2,q), q primo. Puntos (a,b) -> a*q+b.
    Direcciones: pendientes 0..q-1 y vertical (índice q). Devuelve (m, rectas largas, rectas por clase)."""
    dirs = list(range(q)) + ["v"]
    usar = dirs[:clases]
    largas = []
    por_clase = {}
    for d in dirs:
        ls = []
        for c in range(q):
            if d == "v":
                y = frozenset(c * q + b for b in range(q))
            else:
                y = frozenset(a * q + ((d * a + c) % q) for a in range(q))
            ls.append(y)
        por_clase[d] = ls
        if d in usar:
            largas += ls
    return q * q, largas, por_clase
