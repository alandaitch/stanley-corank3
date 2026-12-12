#!/usr/bin/env python3
"""Familias de espacios lineales para la revisión de UNIDADES.md.

Todas devuelven listas de rectas grandes (tres puntos o más) sobre 0..n-1.
nucleo.Espacio valida cada espacio.

Familias:
- azar: rectas al azar, insertadas con cuidado de no cubrir un par dos veces;
- muchas_dos: pocas rectas chicas, muchas rectas de dos puntos;
- dos_grandes: L0 y L1 grandes, secantes o no, más rectas chicas;
- grilla: grillas a × b del plano real, con todas sus colinealidades;
- plano_real: puntos enteros al azar en una caja, con todas sus colinealidades;
- pg: subconjuntos de PG(2, q), q en {2, 3, 4, 5, 7, 8, 9, 11};
- lapiz: rectas concurrentes y puntos sueltos (familia propia);
- casi_lapiz: una recta de n - r puntos y r puntos fuera (familia propia);
- peine: L0 grande y muchas rectas de tres puntos que la cortan (familia propia).
"""
import random
from math import gcd


def _par(a, b):
    return (a, b) if a < b else (b, a)


def cubiertos_de(grandes):
    cub = set()
    for L in grandes:
        pts = sorted(L)
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                cub.add((pts[i], pts[j]))
    return cub


def agrega_recta(n, grandes, cub, tam, rng, base=(), prohibidos=()):
    """Intenta agregar una recta de tamaño tam que contiene base. Devuelve la recta o None."""
    L = list(base)
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            if _par(L[a], L[b]) in cub:
                return None
    cand = [x for x in range(n) if x not in L and x not in prohibidos]
    rng.shuffle(cand)
    for x in cand:
        if len(L) >= tam:
            break
        if all(_par(x, y) not in cub for y in L):
            L.append(x)
    if len(L) < max(3, tam) or len(L) >= n:
        return None
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            cub.add(_par(L[a], L[b]))
    grandes.append(frozenset(L))
    return frozenset(L)


def azar(n, rng, densidad=None, tam_max=None):
    densidad = rng.random() if densidad is None else densidad
    tam_max = tam_max or rng.choice([3, 3, 4, 5, max(3, n // 3), max(3, n // 2)])
    grandes, cub = [], set()
    intentos = int(densidad * n * 1.5) + 1
    for _ in range(intentos):
        tam = rng.randint(3, max(3, tam_max))
        agrega_recta(n, grandes, cub, tam, rng)
    return grandes


def muchas_dos(n, rng):
    grandes, cub = [], set()
    for _ in range(rng.randint(0, max(1, n // 4))):
        agrega_recta(n, grandes, cub, rng.choice([3, 3, 3, 4]), rng)
    return grandes


def dos_grandes(n, rng):
    K = rng.randint(3, max(3, n - 3))
    J2 = rng.randint(3, K)               # |L1| = J + 2
    secantes = rng.random() < 0.5
    pts = list(range(n))
    rng.shuffle(pts)
    L0 = pts[:K]
    if secantes:
        L1 = [L0[0]] + pts[K:K + J2 - 1]
    else:
        L1 = pts[K:K + J2]
    if len(L1) < 3 or len(set(L1)) != len(L1) or max(len(L0), len(L1)) >= n:
        return [frozenset(L0)] if K < n else []
    grandes = [frozenset(L0), frozenset(L1)]
    cub = cubiertos_de(grandes)
    for _ in range(rng.randint(0, n)):
        agrega_recta(n, grandes, cub, rng.randint(3, max(3, J2)), rng)
    return grandes


def colinealidades(puntos):
    """Rectas de tres puntos o más de un conjunto finito del plano real (coordenadas enteras)."""
    n = len(puntos)
    rectas = {}
    for i in range(n):
        for j in range(i + 1, n):
            (x1, y1), (x2, y2) = puntos[i], puntos[j]
            A, B = y2 - y1, x1 - x2
            C = -(A * x1 + B * y1)
            g = gcd(gcd(abs(A), abs(B)), abs(C)) or 1
            A, B, C = A // g, B // g, C // g
            if A < 0 or (A == 0 and B < 0):
                A, B, C = -A, -B, -C
            rectas.setdefault((A, B, C), set()).update((i, j))
    return [frozenset(L) for L in rectas.values() if len(L) >= 3]


def grilla(a, b):
    pts = [(x, y) for x in range(a) for y in range(b)]
    return a * b, colinealidades(pts)


def plano_real(n, rng, lado=None):
    lado = lado or rng.randint(3, max(4, n // 2))
    todos = [(x, y) for x in range(lado) for y in range(lado)]
    if n > len(todos):
        lado = int(n ** 0.5) + 2
        todos = [(x, y) for x in range(lado) for y in range(lado)]
    pts = rng.sample(todos, n)
    return colinealidades(pts)


# ---------------------------------------------------------------- PG(2, q)

class GF:
    """Cuerpo finito chico: primos y q en {4, 8, 9}."""

    def __init__(self, q):
        self.q = q
        primos = {2: 2, 3: 3, 5: 5, 7: 7, 11: 11, 4: 2, 8: 2, 9: 3}
        self.p = primos[q]
        self.k = {2: 1, 3: 1, 5: 1, 7: 1, 11: 1, 4: 2, 8: 3, 9: 2}[q]
        # polinomio irreducible mónico, coeficientes de grado 0..k-1
        self.irr = {4: (1, 1), 8: (1, 1, 0), 9: (1, 0)}.get(q)
        self.elems = list(range(q))
        self._mul = [[self._m(a, b) for b in range(q)] for a in range(q)]
        self._add = [[self._a(a, b) for b in range(q)] for a in range(q)]

    def _vec(self, a):
        v = []
        for _ in range(self.k):
            v.append(a % self.p)
            a //= self.p
        return v

    def _num(self, v):
        a = 0
        for c in reversed(v):
            a = a * self.p + c
        return a

    def _a(self, a, b):
        return self._num([(x + y) % self.p for x, y in zip(self._vec(a), self._vec(b))])

    def _m(self, a, b):
        if self.k == 1:
            return (a * b) % self.p
        va, vb = self._vec(a), self._vec(b)
        prod = [0] * (2 * self.k - 1)
        for i, x in enumerate(va):
            for j, y in enumerate(vb):
                prod[i + j] = (prod[i + j] + x * y) % self.p
        # reducir con x^k = -(irr)
        for d in range(len(prod) - 1, self.k - 1, -1):
            c = prod[d]
            if c:
                prod[d] = 0
                for i, coef in enumerate(self.irr):
                    prod[d - self.k + i] = (prod[d - self.k + i] - c * coef) % self.p
        return self._num(prod[:self.k])

    def add(self, a, b):
        return self._add[a][b]

    def mul(self, a, b):
        return self._mul[a][b]


def pg(q):
    """Puntos y rectas de PG(2, q) como listas de índices."""
    F = GF(q)
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((a, b, 1))
    for a in range(q):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    rectas = []
    for (a, b, c) in pts:                 # recta ax + by + cz = 0
        L = []
        for i, (x, y, z) in enumerate(pts):
            s = F.add(F.add(F.mul(a, x), F.mul(b, y)), F.mul(c, z))
            if s == 0:
                L.append(i)
        rectas.append(L)
    return pts, rectas


_PG = {}


def pg_subconjunto(q, n, rng, sesgo=None):
    """Subconjunto de n puntos de PG(2, q). sesgo: incluir rectas enteras."""
    if q not in _PG:
        _PG[q] = pg(q)
    pts, rectas = _PG[q]
    N = len(pts)
    n = min(n, N)
    elegidos = set()
    sesgo = rng.random() if sesgo is None else sesgo
    if sesgo > 0.5:
        for L in rng.sample(rectas, rng.randint(1, 3)):
            for x in L:
                if len(elegidos) < n and rng.random() < 0.9:
                    elegidos.add(x)
    resto = [x for x in range(N) if x not in elegidos]
    rng.shuffle(resto)
    for x in resto:
        if len(elegidos) >= n:
            break
        elegidos.add(x)
    orden = sorted(elegidos)
    idx = {x: i for i, x in enumerate(orden)}
    grandes = []
    for L in rectas:
        M = [idx[x] for x in L if x in idx]
        if len(M) >= 3:
            grandes.append(frozenset(M))
    return len(orden), grandes


# ---------------------------------------------------------------- familias propias

def lapiz(n, rng):
    """t rectas concurrentes por el punto 0, más puntos sueltos y rectas chicas transversales."""
    grandes, cub = [], set()
    libres = list(range(1, n))
    rng.shuffle(libres)
    t = rng.randint(1, max(1, (n - 1) // 2))
    for _ in range(t):
        s = rng.randint(2, max(2, min(len(libres), (n - 1) // max(1, t) + 1)))
        if len(libres) < s:
            break
        L = [0] + [libres.pop() for _ in range(s)]
        if len(L) >= 3 and len(L) < n:
            grandes.append(frozenset(L))
    cub = cubiertos_de(grandes)
    for _ in range(rng.randint(0, n // 2)):
        agrega_recta(n, grandes, cub, 3, rng, prohibidos=(0,))
    return grandes


def casi_lapiz(n, rng):
    r = rng.randint(2, max(2, n // 3))
    L0 = list(range(n - r))
    grandes = [frozenset(L0)] if len(L0) >= 3 else []
    cub = cubiertos_de(grandes)
    for _ in range(rng.randint(0, r + 2)):
        agrega_recta(n, grandes, cub, rng.randint(3, 4), rng)
    return grandes


def peine(n, rng):
    """L0 grande y rectas de tres puntos que la cortan: muchas rectas (1, 2) respecto de L0."""
    K = rng.randint(3, max(3, n // 2))
    L0 = list(range(K))
    grandes = [frozenset(L0)]
    cub = cubiertos_de(grandes)
    for _ in range(rng.randint(1, 2 * n)):
        base = (rng.randrange(K),) if rng.random() < 0.8 else ()
        agrega_recta(n, grandes, cub, rng.choice([3, 3, 4]), rng, base=base)
    return grandes


FAMILIAS = ["azar", "muchas_dos", "dos_grandes", "grilla", "plano_real", "pg", "lapiz",
            "casi_lapiz", "peine"]


def genera(fam, rng, nmin=6, nmax=30):
    """Devuelve (n, grandes, etiqueta) para la familia pedida."""
    if fam == "grilla":
        a = rng.randint(2, 6)
        b = rng.randint(3, 7)
        n, gr = grilla(a, b)
        return n, gr, "grilla %dx%d" % (a, b)
    if fam == "pg":
        q = rng.choice([2, 3, 4, 5, 7, 8, 9, 11])
        N = q * q + q + 1
        n = rng.randint(min(nmin, N), min(nmax, N))
        n, gr = pg_subconjunto(q, n, rng)
        return n, gr, "PG(2,%d)" % q
    n = rng.randint(nmin, nmax)
    if fam == "azar":
        return n, azar(n, rng), "azar"
    if fam == "muchas_dos":
        return n, muchas_dos(n, rng), "muchas_dos"
    if fam == "dos_grandes":
        return n, dos_grandes(n, rng), "dos_grandes"
    if fam == "plano_real":
        return n, plano_real(n, rng), "plano_real"
    if fam == "lapiz":
        return n, lapiz(n, rng), "lapiz"
    if fam == "casi_lapiz":
        return n, casi_lapiz(n, rng), "casi_lapiz"
    if fam == "peine":
        return n, peine(n, rng), "peine"
    raise ValueError(fam)
