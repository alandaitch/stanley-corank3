"""Espacios lineales grandes: planos sobre cuerpos finitos, subconjuntos y espacios al azar."""
import itertools
from random import Random


class GF:
    """Cuerpo finito de q = p^e elementos. Los elementos son enteros 0..q-1."""

    def __init__(self, q):
        self.q = q
        p = next(x for x in range(2, q + 1) if q % x == 0)
        e = 0
        t = q
        while t % p == 0:
            t //= p
            e += 1
        assert t == 1, "q debe ser potencia de primo"
        self.p, self.e = p, e
        if e == 1:
            self.suma = lambda a, b: (a + b) % p
            self.prod = lambda a, b: (a * b) % p
            return
        # busca un polinomio monico irreducible de grado e
        def dig(x):
            return [(x // p ** i) % p for i in range(e)]

        def undig(d):
            return sum(c * p ** i for i, c in enumerate(d))

        def mulmod(a, b, mod):
            res = [0] * (2 * e - 1)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    res[i + j] = (res[i + j] + x * y) % p
            for i in range(2 * e - 2, e - 1, -1):
                c = res[i]
                if c:
                    for j in range(e + 1):
                        res[i - e + j] = (res[i - e + j] - c * mod[j]) % p
            return res[:e]

        for cand in itertools.product(range(p), repeat=e):
            mod = list(cand) + [1]
            tabla = [[undig(mulmod(dig(a), dig(b), mod)) for b in range(q)] for a in range(q)]
            if all(tabla[a][b] != 0 for a in range(1, q) for b in range(1, q)):
                break
        else:
            raise ValueError
        self.tabla = tabla
        self.suma = lambda a, b: undig([(x + y) % p for x, y in zip(dig(a), dig(b))])
        self.prod = lambda a, b: tabla[a][b]


def plano_proyectivo(q):
    """Puntos 0..q^2+q y rectas de PG(2,q)."""
    F = GF(q)
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((1, x, y))
    for y in range(q):
        pts.append((0, 1, y))
    pts.append((0, 0, 1))
    idx = {P: i for i, P in enumerate(pts)}
    rectas = []
    for A in pts:                                  # recta dual: A . X = 0
        L = []
        for P in pts:
            s = 0
            for c, d in zip(A, P):
                s = F.suma(s, F.prod(c, d))
            if s == 0:
                L.append(idx[P])
        rectas.append(tuple(sorted(L)))
    return len(pts), rectas


def restringir(rectas, puntos):
    """Restringe un espacio a un subconjunto de puntos. Renumera."""
    puntos = sorted(puntos)
    ren = {x: i for i, x in enumerate(puntos)}
    S = set(puntos)
    out = set()
    for L in rectas:
        T = tuple(sorted(ren[x] for x in L if x in S))
        if len(T) >= 2:
            out.add(T)
    return len(puntos), sorted(out)


def no_colineal(m, rectas):
    return m >= 3 and all(len(L) < m for L in rectas)


def plano_afin(q, infinitos=0):
    """AG(2,q) mas algunos puntos de la recta del infinito."""
    m, rectas = plano_proyectivo(q)
    inf = [i for i in range(q * q, q * q + q + 1)]
    return restringir(rectas, list(range(q * q)) + inf[:infinitos])


def azar_lineal(rng, n, smax=12):
    """Espacio lineal al azar: rectas largas disjuntas en pares, mas rectas de dos puntos."""
    usadas = set()
    largas = []
    for _ in range(2 * n):
        s = rng.randint(3, min(smax, n - 1))
        L = tuple(sorted(rng.sample(range(n), s)))
        es = set(itertools.combinations(L, 2))
        if not (usadas & es):
            largas.append(L)
            usadas |= es
    rectas = list(largas)
    rectas += [pq for pq in itertools.combinations(range(n), 2) if pq not in usadas]
    return n, rectas


def recta_larga_y_pocos(rng, H, c, q=None):
    """Una recta de H puntos mas c puntos, dentro de PG(2,q)."""
    if q is None:
        q = next(x for x in (5, 7, 8, 9, 11, 13, 16, 17, 19) if x + 1 >= H)
    m, rectas = plano_proyectivo(q)
    L0 = rectas[0]
    fuera = [x for x in range(m) if x not in L0]
    pts = list(rng.sample(L0, H)) + rng.sample(fuera, c)
    return restringir(rectas, pts)


def red(rng, q, clases, puntos=None):
    """Red: puntos de AG(2,q); rectas largas solo de algunas clases paralelas; el resto son pares.

    Puede sumar los puntos del infinito de las clases elegidas.
    """
    m, rectas = plano_proyectivo(q)
    inf = list(range(q * q, q * q + q + 1))
    elegidas = set(rng.sample(inf, clases))
    largas = []
    for L in rectas:
        ideal = [x for x in L if x >= q * q]
        if len(ideal) == 1 and ideal[0] in elegidas:
            largas.append(tuple(x for x in L if x < q * q))
    pts = list(range(q * q))
    if puntos is not None:
        pts = sorted(rng.sample(pts, puntos))
    S = set(pts)
    ren = {x: i for i, x in enumerate(pts)}
    out = set()
    usados = set()
    for L in largas:
        T = tuple(sorted(ren[x] for x in L if x in S))
        if len(T) >= 2:
            out.add(T)
            usados.update(itertools.combinations(T, 2))
    n = len(pts)
    for pq in itertools.combinations(range(n), 2):
        if pq not in usados:
            out.add(pq)
    return n, sorted(out)
