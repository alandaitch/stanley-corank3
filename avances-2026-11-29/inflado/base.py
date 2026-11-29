"""Base comun: pila D', particiones monotonas por funciones crecientes, (C1), seccion Y.

Particion por funciones: s(m) = argmax_i f_i(m_i), con f_i estrictamente crecientes y sin empates.
Toda particion asi es monotona (M1, M2). Se codifica con tres listas de valores f[0], f[1], f[2].
"""
import os
import sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.normpath(os.path.join(RAIZ, "avances-2026-11-29", "general")))
sys.path.insert(0, os.path.normpath(os.path.join(RAIZ, "avances-2026-11-28", "estrategia")))
sys.path.insert(0, RAIZ)
import geom  # noqa: E402
from virtual_dprima import algo_dprima  # noqa: E402
from virtual_c import rows_from_chains  # noqa: E402
from virtual_greedy import array_from_chains  # noqa: E402

BIG = 10 ** 6


def rango2(ws):
    """Funcion de Hilbert de la escalera de una matroide de rango 2 con clases ws."""
    W = sum(ws)
    num = [0] * (W + 1)
    num[0] += 1
    for w in ws:
        num[W - w] -= 1
    num[W] += len(ws) - 1
    for _ in range(2):
        acc = 0
        out = []
        for c in num:
            acc += c
            out.append(acc)
        num = out
    while len(num) > 1 and num[-1] == 0:
        num.pop()
    return num


def filas_dprima(m, big):
    """Filas (composiciones) de la pila D' del espacio simple (m, big). Piso z tiene suma m-1-z."""
    tam = sorted((len(L) for L in big), reverse=True)
    K = tam[0] if tam else 2
    otros = tam[1:]
    k = m - K
    J = max([t - 2 for t in otros if t >= 3], default=0)
    if J == 0:
        return [[1] * (m - 1 - z) for z in range(k)]
    ch = algo_dprima(K, k, otros)
    if ch is None:
        return None
    M = array_from_chains(K, k, ch, J)
    return rows_from_chains(m, M)


def escalera(row):
    """Celdas (x, y) de E(row): union de [0,L_i) x [0,W-L_i)."""
    W = sum(row)
    out = set()
    low = 0
    for c in row[:-1]:
        low += c
        for x in range(low):
            for y in range(W - low):
                out.add((x, y))
    return out


def ideal_pila(rows, espesores=None):
    if espesores is None:
        espesores = [1] * len(rows)
    cells = set()
    z0 = 0
    for row, tau in zip(rows, espesores):
        E = escalera(row)
        for z in range(z0, z0 + tau):
            for (x, y) in E:
                cells.add((x, y, z))
        z0 += tau
    return cells


def hilb(G):
    if not G:
        return [0]
    d = max(sum(m) for m in G)
    h = [0] * (d + 1)
    for m in G:
        h[sum(m)] += 1
    return h


def clausura(T):
    out = set()
    for t in T:
        for x in range(t[0] + 1):
            for y in range(t[1] + 1):
                for z in range(t[2] + 1):
                    out.add((x, y, z))
    return out


class Part:
    """Particion monotona dada por tres funciones crecientes (listas; fuera de rango se extienden)."""

    def __init__(self, f):
        self.f = [list(fi) for fi in f]

    def val(self, i, a):
        fi = self.f[i]
        if a < len(fi):
            return fi[a]
        return fi[-1] + (a - len(fi) + 1) * 1.0 if fi else a

    def s(self, m):
        v = [self.val(i, m[i]) for i in range(3)]
        return max(range(3), key=lambda i: v[i])


def apice(al, be):
    """Apice recto (al, be, 0) con semienteros: f_1(x) = x - al, f_2(y) = y - be, f_3(z) = z."""
    R = 200
    return Part([[x - al for x in range(R)], [y - be for y in range(R)], [float(z) for z in range(R)]])


def camino(word, libre):
    """Particion independiente de la coordenada 'libre' (0, 1 o 2).
    word: palabra en las otras dos letras; la letra i en la posicion t da f_i = t.
    La coordenada libre recibe valores muy negativos."""
    f = [[], [], []]
    for t, c in enumerate(word):
        f[c].append(float(t))
    otras = [i for i in range(3) if i != libre]
    for i in otras:
        # extender con valores crecientes despues de la palabra
        base = len(word)
        while len(f[i]) < 200:
            f[i].append(float(base) + len(f[i]) * 0.5 + (0.25 if i == otras[1] else 0.0))
            base += 1
    f[libre] = [-BIG + z for z in range(200)]
    return Part(f)


def eje(i):
    f = [[-BIG + a for a in range(200)] for _ in range(3)]
    f[i] = [float(a) for a in range(200)]
    return Part(f)


def psi(P, m):
    i = P.s(m)
    q = list(m)
    q[i] += 1
    return tuple(q)


def en_Y(P, m):
    for i in range(3):
        if m[i] >= 1:
            q = list(m)
            q[i] -= 1
            if P.s(tuple(q)) == i:
                return False
    return True


def domina(q, Ts):
    return any(q[0] <= t[0] and q[1] <= t[1] and q[2] <= t[2] for t in Ts)


def inflar(P, T, k):
    out = []
    for t in T:
        i = P.s(t)
        q = list(t)
        q[i] += k
        out.append(tuple(q))
    return out


def c1(P, G, T):
    T1 = inflar(P, T, 1)
    return all(domina(psi(P, m), T1) for m in G)


def seccion(P, G):
    return [m for m in G if en_Y(P, m)]


def prueba(P, G, T, hc):
    """(C1) y H(Gamma cap Y) = hc."""
    if hilb(seccion(P, G)) != hc:
        return False
    return c1(P, G, T)


def h_objetivo(m, big, p, a):
    """h de S(a)* por conteo de conjuntos generadores (bases), otra via."""
    w = [1] * m
    w[p] = a
    return geom.hvec_subsets(geom.Geo(m, big, w))


def verificar(P, T, m, big, p, amax=5):
    """Construye T^(a-1) para a = 1..amax y compara con el conteo de bases. Tambien pureza."""
    for a in range(1, amax + 1):
        Ta = inflar(P, T, a - 1)
        G = clausura(Ta)
        # pureza: todo maximo tiene grado n-3; Ta tiene un solo grado y genera G
        if len(set(sum(t) for t in Ta)) != 1:
            return False
        if hilb(G) != h_objetivo(m, big, p, a):
            return False
    return True


def rayos(m, big, p):
    g = geom.Geo(m, big, [1] * m)
    Q = (1 << m) - 1
    return sorted((g.w(x) for x in g.groups(Q, p)), reverse=True)


def caminos(G, libre):
    """Prefijos de caminos en el plano de las otras dos coordenadas hasta salir de la proyeccion."""
    otras = [i for i in range(3) if i != libre]
    proj = set((m[otras[0]], m[otras[1]]) for m in G)
    out = []

    def rec(q, word):
        if q not in proj:
            out.append(list(word))
            return
        for t, c in enumerate(otras):
            q2 = list(q)
            q2[t] += 1
            word.append(c)
            rec(tuple(q2), word)
            word.pop()
    rec((0, 0), [])
    return out
