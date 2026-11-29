"""Ordenes vivos por piso para un orden de borrado fijo.

Un orden del piso s esta vivo si admite pisos s+1, ..., k anidados.
El calculo va de arriba hacia abajo: vivos_k son todos los ordenes.
Reusa los programas de ../rectas-de-tres.
"""
import itertools
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "rectas-de-tres"))
from bloques import pisos_de_orden, tabla_rectas  # noqa: E402
from nucleo import ag23, fano, restringir, rango3, sts13, sts15, sts19, azar_triples  # noqa: E402

W = 10 ** 6


def pesos_casi(m, rng, tope=1000):
    """Pesos w + eps con eps distintos en [0, tope)."""
    return [W + e for e in rng.sample(range(tope), m)]


def orden_pa(m, rectas, a):
    """Orden de borrado de Pa. None si la recta h1 h2 no tiene tercer punto."""
    otros = tabla_rectas(m, rectas)
    r = sorted(range(m), key=lambda x: (-a[x], x))
    h1, h2 = r[0], r[1]
    if not otros[h1][h2]:
        return None
    return orden_desde(m, rectas, a, otros[h1][h2][0])


def orden_desde(m, rectas, a, p1):
    """Orden R1 con primer centro p1."""
    otros = tabla_rectas(m, rectas)
    from bloques import colineal
    Q = set(range(m)) - {p1}
    orden = [p1]
    while not colineal(Q, otros):
        j = min(Q, key=lambda x: (-a[x], x))
        orden.append(j)
        Q.discard(j)
    return orden


def cortes(a, orden_bloques):
    s, out = 0, []
    for b in orden_bloques[:-1]:
        s += sum(a[x] for x in b)
        out.append(s)
    return tuple(out)


def anida(cs, ci, tau):
    """Cada corte superior cs tiene un corte inferior en [l, l + tau]."""
    return all(any(l <= u <= l + tau for u in ci) for l in cs)


def superiores(a, bloques, ci, tau):
    """Ordenes de bloques superiores anidados en los cortes ci. Poda por prefijo."""
    n = len(bloques)
    masas = [sum(a[x] for x in b) for b in bloques]
    usado = [False] * n
    cur = []

    def rec(s):
        if len(cur) == n:
            yield tuple(cur)
            return
        for i in range(n):
            if usado[i]:
                continue
            s2 = s + masas[i]
            if len(cur) < n - 1 and not any(s2 <= u <= s2 + tau for u in ci):
                continue
            usado[i] = True
            cur.append(i)
            yield from rec(s2)
            cur.pop()
            usado[i] = False
    yield from rec(0)


def vivos(m, rectas, a, orden):
    """Devuelve (pisos, viv). viv[s] = conjunto de ordenes vivos del piso s (tuplas de indices)."""
    pisos = pisos_de_orden(m, rectas, orden)
    k = len(pisos)
    viv = [None] * k
    viv[k - 1] = set(itertools.permutations(range(len(pisos[k - 1][1]))))
    for s in range(k - 2, -1, -1):
        bl = pisos[s][1]
        bl2 = pisos[s + 1][1]
        tau = a[pisos[s + 1][0]]
        out = set()
        for o in itertools.permutations(range(len(bl))):
            ci = cortes(a, [bl[i] for i in o])
            for o2 in superiores(a, bl2, ci, tau):
                if o2 in viv[s + 1]:
                    out.add(o)
                    break
        viv[s] = out
    return pisos, viv


def geometrias(nombre, rng=None):
    if nombre == "fano":
        return fano()
    if nombre == "ag23":
        return ag23()
    if nombre == "sts13":
        return sts13()
    if nombre == "sts15":
        return sts15()
    if nombre == "sts19":
        return sts19()
    if nombre.startswith("sub"):
        base = {"subag": ag23, "sub13": sts13, "sub15": sts15}[nombre]()
        while True:
            m, R = base
            k = rng.randint(6, m - 1)
            m2, R2 = restringir(m, R, rng.sample(range(m), k))
            if rango3(m2, R2):
                return m2, R2
    if nombre == "azar":
        while True:
            m2, R2 = azar_triples(rng.randint(8, 13), rng, densidad=rng.choice([0.6, 1.0]))
            if rango3(m2, R2):
                return m2, R2
    raise ValueError(nombre)


def vivos_clase(m, rectas, a, orden, pred, pisos=None):
    """Como vivos, pero solo con ordenes que cumplen pred(pisos, s, orden_de_bloques)."""
    if pisos is None:
        pisos = pisos_de_orden(m, rectas, orden)
    k = len(pisos)
    viv = [None] * k
    viv[k - 1] = {o for o in itertools.permutations(range(len(pisos[k - 1][1])))
                  if pred(pisos, k - 1, [pisos[k - 1][1][i] for i in o])}
    for s in range(k - 2, -1, -1):
        bl = pisos[s][1]
        bl2 = pisos[s + 1][1]
        tau = a[pisos[s + 1][0]]
        out = set()
        for o in itertools.permutations(range(len(bl))):
            if not pred(pisos, s, [bl[i] for i in o]):
                continue
            ci = cortes(a, [bl[i] for i in o])
            for o2 in superiores(a, bl2, ci, tau):
                if o2 in viv[s + 1]:
                    out.add(o)
                    break
        viv[s] = out
    return pisos, viv


def posicion_G(pisos, s, ob):
    """Indice del bloque que contiene al centro siguiente. None en el ultimo piso."""
    if s + 1 >= len(pisos):
        return None
    q = pisos[s + 1][0]
    return [i for i, b in enumerate(ob) if q in b][0]


class LimiteNum(Exception):
    """La busqueda numerica supero su tope de nodos."""


def pila_num(a, pisos, tope=None):
    """Busca en profundidad una pila anidada con pesos numericos. Devuelve los ordenes o None.

    Con tope, lanza LimiteNum si visita mas de tope nodos.
    """
    k = len(pisos)
    memo = {}
    cuenta = [0]

    def rec(s, o):
        cuenta[0] += 1
        if tope is not None and cuenta[0] > tope:
            raise LimiteNum
        if s == k - 1:
            return [o]
        if (s, o) in memo:
            return memo[(s, o)]
        bl, bl2, tau = pisos[s][1], pisos[s + 1][1], a[pisos[s + 1][0]]
        ci = cortes(a, [bl[i] for i in o])
        res = None
        for o2 in superiores(a, bl2, ci, tau):
            sub = rec(s + 1, o2)
            if sub is not None:
                res = [o] + sub
                break
        memo[(s, o)] = res
        return res

    for o in itertools.permutations(range(len(pisos[0][1]))):
        r = rec(0, o)
        if r is not None:
            return r
    return None
