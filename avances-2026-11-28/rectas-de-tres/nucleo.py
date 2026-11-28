"""Nucleo: geometrias con rectas cortas y buscador completo de la regla R1.

R1: primer centro libre. Despues borrar siempre un punto de peso maximo.
El buscador prueba todos los desempates y todos los ordenes de partes.
Reusa geom.py y pilas.py de ../estrategia.
"""
import itertools
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import Geo, catalogo, hvec_recursivo, hvec_subsets  # noqa: E402
from pilas import Buscador, ideal_de_pila, verificar_ideal  # noqa: E402


# ------------------------------------------------------------ geometrias

def fano():
    return 7, [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]


def ag23():
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    rectas = set()
    for p, q in itertools.combinations(pts, 2):
        r = ((-p[0] - q[0]) % 3, (-p[1] - q[1]) % 3)
        rectas.add(tuple(sorted((idx[p], idx[q], idx[r]))))
    return 9, sorted(rectas)


def ciclico(n, bases):
    return n, sorted({tuple(sorted((x + g) % n for x in B)) for B in bases for g in range(n)})


def sts13():
    return ciclico(13, ([0, 1, 4], [0, 2, 7]))


def sts15():
    rectas = set()
    for a, b in itertools.combinations(range(1, 16), 2):
        rectas.add(tuple(sorted((a - 1, b - 1, (a ^ b) - 1))))
    return 15, sorted(rectas)


def sts19():
    return ciclico(19, ([0, 1, 4], [0, 2, 9], [0, 5, 11]))


def es_lineal(m, rectas):
    """Cada par de puntos esta en una recta grande como maximo."""
    vistos = set()
    for L in rectas:
        for p in itertools.combinations(sorted(L), 2):
            if p in vistos:
                return False
            vistos.add(p)
    return True


def restringir(m, rectas, puntos):
    """Restriccion a un conjunto de puntos. Renumera los puntos."""
    idx = {p: i for i, p in enumerate(sorted(puntos))}
    out = []
    for L in rectas:
        R = tuple(sorted(idx[p] for p in L if p in idx))
        if len(R) >= 3:
            out.append(R)
    return len(idx), out


def azar_triples(m, rng, densidad=1.0, maxrecta=3):
    """Espacio lineal al azar con rectas de hasta maxrecta puntos."""
    pares = set()
    rectas = []
    cand = []
    for k in range(3, maxrecta + 1):
        cand += list(itertools.combinations(range(m), k))
    rng.shuffle(cand)
    tope = int(densidad * m * (m - 1) / 6)
    for L in cand:
        if len(rectas) >= tope:
            break
        ps = list(itertools.combinations(L, 2))
        if any(p in pares for p in ps):
            continue
        pares.update(ps)
        rectas.append(L)
    return m, rectas


def rango3(m, rectas):
    return m >= 3 and not any(len(L) == m for L in rectas)


# ---------------------------------------------------------------- pesos

def pesos(m, rng, modo):
    if modo == "uno":
        return [1] * m
    if modo == "casi":  # casi iguales y genericos
        base = rng.choice([50, 200, 1000])
        return [base + e for e in rng.sample(range(0, max(m + 2, base // 4)), m)]
    if modo == "casi2":  # casi iguales con empates
        base = rng.choice([10, 30])
        return [base + rng.randint(0, 3) for _ in range(m)]
    if modo == "perm":
        return rng.sample(range(1, 3 * m), m)
    if modo == "ancho":
        return rng.sample(range(1, 100000), m)
    if modo == "geo":
        return [rng.choice([1, 1, 2, 3, 5, 8, 13, 21, 34]) for _ in range(m)]
    if modo == "pot":
        return [int(1.6 ** rng.uniform(0, 14)) + 1 for _ in range(m)]
    if modo == "u5":
        return [rng.randint(1, 5) for _ in range(m)]
    if modo == "u12":
        return [rng.randint(1, 12) for _ in range(m)]
    if modo == "pocos":
        a = [rng.randint(1, 2) for _ in range(m)]
        for i in rng.sample(range(m), rng.randint(1, min(4, m))):
            a[i] = rng.randint(3, 40)
        return a
    raise ValueError(modo)


MODOS = ["casi", "casi2", "perm", "ancho", "geo", "pot", "u5", "u12", "pocos"]


# ------------------------------------------------------------- buscador

def buscar_r1(m, rectas, a, limite=2 * 10**6, primero=None):
    """Decide si existe pila real anidada con R1.

    Devuelve (estado, pila). estado es 'si', 'no' o 'limite'.
    """
    g = Geo(m, rectas, a)
    B = Buscador(g, rc="desc1", rg="any", rf="any", primero=primero, limite=limite)
    try:
        pila = B.resolver()
    except TimeoutError:
        return "limite", None
    except RecursionError:
        return "limite", None
    return ("si" if pila is not None else "no"), pila


def primeros_validos(m, rectas, a, limite=10**6):
    """Lista de primeros centros que completan una pila R1. None si agota el limite."""
    out = []
    for j in range(m):
        e, _ = buscar_r1(m, rectas, a, limite=limite, primero=j)
        if e == "limite":
            return None
        if e == "si":
            out.append(j)
    return out


def verificar_pila(m, rectas, a, pila):
    """Verifica el ideal de la pila contra h: cierre, pureza y conteo."""
    g = Geo(m, rectas, a)
    h = hvec_recursivo(g)
    return verificar_ideal(ideal_de_pila(g, pila), h)


def anidada(pila, a):
    """Chequeo directo del anidamiento de una pila [(centro, composicion)]."""
    prev = None
    for j, comp in pila:
        cuts = []
        s = 0
        for w in comp[:-1]:
            s += w
            cuts.append(s)
        if prev is not None:
            for lp in cuts:
                if not any(lp <= l <= lp + a[j] for l in prev):
                    return False
        prev = cuts
    return True
