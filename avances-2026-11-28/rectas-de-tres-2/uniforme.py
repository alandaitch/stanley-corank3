"""Certificados uniformes: una pila que anida para todos los pesos generales con un orden de rangos.

Cono general de rangos: pesos a con a_x >= a_y si rango(x) < rango(y), y a >= 0.
Una forma lineal sum c_x a_x es >= 0 en todo el cono si y solo si
las sumas parciales de c, en orden de rango creciente, son >= 0.
Un corte superior S tiene testigo uniforme si existe un corte inferior T con
a(T) - a(S) >= 0 y a(S) + a_q - a(T) >= 0 en todo el cono.
Una pila uniforme da una pila real anidada para todo peso del cono, sin calculo numerico.
"""
import itertools
import sys

from dominio import orden_r1_rangos, pisos_de_orden


def no_negativa(c, por_rango):
    s = 0
    for x in por_rango:
        s += c.get(x, 0)
        if s < 0:
            return False
    return True


def testigo(S, Tset, q, por_rango):
    cS = {}
    for x in S:
        cS[x] = cS.get(x, 0) - 1
    f1 = dict(cS)
    for x in Tset:
        f1[x] = f1.get(x, 0) + 1
    if not no_negativa(f1, por_rango):
        return False
    f2 = {x: -v for x, v in f1.items()}
    f2[q] = f2.get(q, 0) + 1
    return no_negativa(f2, por_rango)


def forma(mas, menos, extra=None):
    c = {}
    for x in mas:
        c[x] = c.get(x, 0) + 1
    for x in menos:
        c[x] = c.get(x, 0) - 1
    if extra is not None:
        c[extra] = c.get(extra, 0) + 1
    return c


def testigo_cadena(S, prefs, unit, q, por_rango):
    """Cadena de cortes inferiores T_i, ..., T_j con pasos de un punto.

    unit[t] es True si el bloque entre prefs[t-1] y prefs[t] tiene un punto.
    Basta a(T_i) <= a(S) + a_q y a(S) <= a(T_j) en todo el cono: cada paso pesa a lo sumo a_q.
    """
    n = len(prefs)
    bajo = [no_negativa(forma(S, prefs[i], q), por_rango) for i in range(n)]
    alto = [no_negativa(forma(prefs[j], S), por_rango) for j in range(n)]
    for i in range(n):
        if not bajo[i]:
            continue
        for j in range(i, n):
            if j > i and not unit[j]:
                break
            if alto[j]:
                return True
    return False


def superiores_unif(bl2, prefs, q, por_rango, unit=None):
    """Ordenes superiores con testigo uniforme en cada corte. prefs: lista de conjuntos de prefijos inferiores.

    Con unit, acepta tambien testigos en cadena (testigo_cadena).
    """
    n = len(bl2)
    usado = [False] * n
    cur = []
    memo = {}

    def ok(S):
        if S not in memo:
            if unit is None:
                memo[S] = any(testigo(S, T, q, por_rango) for T in prefs)
            else:
                memo[S] = testigo_cadena(S, prefs, unit, q, por_rango)
        return memo[S]

    def rec(S):
        if len(cur) == n:
            yield tuple(cur)
            return
        for i in range(n):
            if usado[i]:
                continue
            S2 = S | frozenset(bl2[i])
            if len(cur) < n - 1 and not ok(S2):
                continue
            usado[i] = True
            cur.append(i)
            yield from rec(S2)
            cur.pop()
            usado[i] = False
    yield from rec(frozenset())


def pila_uniforme(P, rango, cadena=False, tope=None):
    """Busca una pila con testigos uniformes. Devuelve los ordenes o None. cadena=True usa testigos en cadena.

    Con tope, lanza dominio.Limite si visita mas de tope nodos.
    """
    from dominio import Limite
    m = len(rango)
    por_rango = sorted(range(m), key=lambda x: rango[x])
    k = len(P)
    memo = {}
    cuenta = [0]

    def rec(s, o):
        cuenta[0] += 1
        if tope is not None and cuenta[0] > tope:
            raise Limite
        if s == k - 1:
            return [o]
        if (s, o) in memo:
            return memo[(s, o)]
        bl, bl2, q = P[s][1], P[s + 1][1], P[s + 1][0]
        prefs, acc, unit = [], set(), []
        for i in o[:-1]:
            acc = acc | set(bl[i])
            prefs.append(frozenset(acc))
            unit.append(len(bl[i]) == 1)
        res = None
        for o2 in superiores_unif(bl2, prefs, q, por_rango, unit if cadena else None):
            sub = rec(s + 1, o2)
            if sub is not None:
                res = [o] + sub
                break
        memo[(s, o)] = res
        return res

    for o in itertools.permutations(range(len(P[0][1]))):
        r = rec(0, o)
        if r is not None:
            return r
    return None


def centros_uniformes(m, R, rango, todos=False, cadena=False):
    out = []
    for p1 in range(m):
        if pila_uniforme(pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), rango, cadena) is not None:
            out.append(p1)
            if not todos:
                break
    return out
