"""Herramientas comunes para el subcaso "p en una recta maxima" del Teorema H.

- Tablero MT (L_0 = recta mas larga por p) y subcaso r = g_1 >= J + 1.
- Geometrias: catalogo m <= 10, restricciones de PG(2, q) (q primo o potencia de primo chica), familia S_q.
- Reexporta el Algoritmo D original y los controles de avances-2026-11-29/algoritmo-t/control_teorema_od.py.
"""
import os
import sys
import pickle
import itertools

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-29", "algoritmo-t"))
from control_teorema_od import run_original_D, verify_chains_C1_C2, check_criterio_OD, nu_from_ms  # noqa: E402


# ------------------------------------------------------------------ tablero MT
def tablero_MT_desde_rectas(rectas, p):
    """rectas: lista de conjuntos (todas las rectas del espacio, incluidas las de 2 puntos).
    Devuelve dict con k, r, holes, nu, e, rays, ms."""
    rays = sorted([len(x) - 1 for x in rectas if p in x], reverse=True)
    g1, rest = rays[0], rays[1:]
    k = sum(rest)
    holes = [sum(max(0, g - u) for g in rest) for u in range(1, max(rest))] if rest else []
    tam = [len(x) for x in rectas if p not in x]
    nu = nu_from_ms([t - 1 for t in tam])
    e = len(tam)
    return dict(k=k, r=g1, holes=holes, nu=nu, e=e, rays=rays, tam=tam)


def en_subcaso(T):
    """Subcaso de la tarea: r = g_1 >= J + 1 y J >= 1."""
    J = len(T["nu"]) - 1
    return J >= 1 and T["r"] >= J + 1


def area(k, r, holes):
    hs = set(holes)
    return r * k + sum(l for l in range(1, k) if l not in hs)


def holgura(k, r, holes, nu):
    return area(k, r, holes) - (2 * nu[1] + sum(nu[2:]))


# ------------------------------------------------------------------ catalogo
def todas_las_rectas(m, big):
    L = [frozenset(x) for x in big]
    cub = set()
    for x in big:
        for u in x:
            for v in x:
                if u < v:
                    cub.add((u, v))
    for u in range(m):
        for v in range(u + 1, m):
            if (u, v) not in cub:
                L.append(frozenset((u, v)))
    return L


def catalogo(mmax=10):
    c10 = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    for m in range(4, mmax + 1):
        for big in c10[m]:
            L = todas_las_rectas(m, big)
            if max(len(x) for x in L) == m:
                continue
            yield m, L


# ------------------------------------------------------------------ cuerpos finitos chicos
_IRRED = {4: (2, 2, [1, 1]), 8: (2, 3, [1, 1, 0]), 9: (3, 2, [1, 0]), 16: (2, 4, [1, 1, 0, 0]),
          25: (5, 2, [2, 1]), 27: (3, 3, [1, 2, 0]), 32: (2, 5, [1, 0, 1, 0, 0]), 49: (7, 2, [3, 1])}
# (caracteristica, grado, coeficientes c_0..c_{n-1} de x^n = -(c_0 + c_1 x + ...)) -- se verifica abajo


def cuerpo(q):
    """Tablas de suma y producto de GF(q). Elementos 0..q-1 (representacion polinomial)."""
    primos = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    if q in primos:
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        return add, mul
    car, n, c = _IRRED[q]

    def a_vec(a):
        return [(a // car ** i) % car for i in range(n)]

    def de_vec(v):
        return sum((v[i] % car) * car ** i for i in range(n))

    def pmul(u, v):
        prod = [0] * (2 * n - 1)
        for i in range(n):
            for j in range(n):
                prod[i + j] = (prod[i + j] + u[i] * v[j]) % car
        for d in range(2 * n - 2, n - 1, -1):
            co = prod[d]
            if co:
                prod[d] = 0
                for i in range(n):
                    prod[d - n + i] = (prod[d - n + i] - co * c[i]) % car
        return prod[:n]

    add = [[de_vec([(x + y) % car for x, y in zip(a_vec(a), a_vec(b))]) for b in range(q)] for a in range(q)]
    mul = [[de_vec(pmul(a_vec(a), a_vec(b))) for b in range(q)] for a in range(q)]
    # control: grupo multiplicativo sin divisores de cero
    for a in range(1, q):
        assert sorted(mul[a][1:]) == list(range(1, q)), f"polinomio no irreducible para q={q}"
    return add, mul


def pg_rectas(q):
    """Puntos y rectas de PG(2,q): devuelve (puntos, rectas) con rectas como frozensets de indices."""
    add, mul = cuerpo(q)
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    lineas = pts[:]  # misma normalizacion para el dual
    rectas = []
    for l in lineas:
        S = []
        for i, P in enumerate(pts):
            s = add[add[mul[l[0]][P[0]]][mul[l[1]][P[1]]]][mul[l[2]][P[2]]]
            if s == 0:
                S.append(i)
        assert len(S) == q + 1
        rectas.append(frozenset(S))
    return pts, rectas


def restringir(rectas_pg, sub):
    """Rectas del espacio lineal restringido a sub (lista de indices), reindexado 0..m-1."""
    idx = {x: i for i, x in enumerate(sub)}
    subs = set(sub)
    L = []
    for R in rectas_pg:
        I = [idx[x] for x in R if x in subs]
        if len(I) >= 2:
            L.append(frozenset(I))
    return L


def es_espacio_lineal(m, L):
    vistos = set()
    for R in L:
        for u, v in itertools.combinations(sorted(R), 2):
            if (u, v) in vistos:
                return False
            vistos.add((u, v))
    return len(vistos) == m * (m - 1) // 2


# ------------------------------------------------------------------ ronda 1 simbolica en el subcaso
def ronda1(k, r, holes, nu):
    """Ronda 1 de D original en el subcaso r >= J + 1 (todas las ofertas valen k).
    Devuelve q1, W1, reservas (lista de filas retiradas por salidas, en orden), nu1 (con ceros recortados)."""
    J = len(nu) - 1
    assert r >= J + 1
    hs = set(holes)
    libres = sorted([k] * r + [l for l in range(1, k) if l not in hs])
    q1 = 0
    while q1 < J and nu[q1 + 1] >= k:
        q1 += 1
    from bisect import bisect_left
    if q1 >= 1:
        del libres[len(libres) - (q1 + 1):]
    W1 = 0
    res = []
    for i in range(q1 + 1, J + 1):
        v = nu[i]
        for _ in range(2 if i == 1 else 1):
            pos = bisect_left(libres, v)
            w = libres[pos]
            del libres[pos]
            W1 += w - v
            res.append(w)
    nu1 = [0] + [nu[i] - k for i in range(1, q1 + 1)]
    while len(nu1) > 1 and nu1[-1] == 0:
        nu1.pop()
    return q1, W1, res, nu1, libres
