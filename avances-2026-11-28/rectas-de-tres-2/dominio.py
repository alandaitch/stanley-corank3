"""Anidamiento por dominancia de rangos en el regimen casi igual.

Los puntos tienen rangos 0, 1, ... El rango 0 es el mas pesado.
X domina a Y si |X| = |Y| y X tiene al menos tantos puntos como Y entre los r mas pesados, para todo r.
La condicion vale para todo eps con ese orden de rangos si y solo si cada comparacion es una dominancia.
Condicion (C) de RESULTADO.md, seccion 2, con q el centro superior:
  corte superior l con l y l+1 cortes inferiores: libre;
  l corte inferior y l+1 no: T_l domina a S_l;
  l no es corte inferior: S_l + q domina a T_(l+1).
"""
import itertools
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "rectas-de-tres"))
from bloques import pisos_de_orden, tabla_rectas, colineal  # noqa: E402


def domina(X, Y, rango):
    """X y Y conjuntos del mismo tamano. True si X domina a Y."""
    rx = sorted(rango[x] for x in X)
    ry = sorted(rango[y] for y in Y)
    return all(u <= v for u, v in zip(rx, ry))


def orden_pa_rangos(m, rectas, rango):
    """Orden de borrado de Pa por rangos. None si la recta por los rangos 0 y 1 no tiene tercer punto."""
    otros = tabla_rectas(m, rectas)
    por_rango = sorted(range(m), key=lambda x: rango[x])
    h1, h2 = por_rango[0], por_rango[1]
    if not otros[h1][h2]:
        return None
    return orden_r1_rangos(m, rectas, rango, otros[h1][h2][0])


def orden_r1_rangos(m, rectas, rango, p1):
    otros = tabla_rectas(m, rectas)
    Q = set(range(m)) - {p1}
    orden = [p1]
    while not colineal(Q, otros):
        j = min(Q, key=lambda x: rango[x])
        orden.append(j)
        Q.discard(j)
    return orden


def prefijos(ob):
    """Lista de (tamano, conjunto) de los prefijos propios del orden de bloques ob."""
    out, acc = [], set()
    for b in ob[:-1]:
        acc = acc | set(b)
        out.append((len(acc), frozenset(acc)))
    return out


def chequeo_corte(S, pref_inf, q, rango):
    """Condicion (C) para el prefijo superior S. pref_inf: dict tamano -> conjunto."""
    l = len(S)
    T0 = pref_inf.get(l)
    T1 = pref_inf.get(l + 1)
    if T0 is not None and T1 is not None:
        return True
    if T0 is not None:
        return domina(T0, S, rango)
    if T1 is not None:
        return domina(S | {q}, T1, rango)
    return False


def superiores_dom(bl2, pref_inf, q, rango):
    """Ordenes superiores anidados por dominancia. Poda por prefijo."""
    n = len(bl2)
    usado = [False] * n
    cur = []

    def rec(S):
        if len(cur) == n:
            yield tuple(cur)
            return
        for i in range(n):
            if usado[i]:
                continue
            S2 = S | frozenset(bl2[i])
            if len(cur) < n - 1 and not chequeo_corte(S2, pref_inf, q, rango):
                continue
            usado[i] = True
            cur.append(i)
            yield from rec(S2)
            cur.pop()
            usado[i] = False
    yield from rec(frozenset())


def vivos_dom(pisos, rango, pred=None):
    """viv[s] = ordenes del piso s con continuacion anidada por dominancia."""
    k = len(pisos)
    viv = [None] * k
    perm = lambda s: itertools.permutations(range(len(pisos[s][1])))
    ok = (lambda s, o: True) if pred is None else (lambda s, o: pred(pisos, s, [pisos[s][1][i] for i in o]))
    viv[k - 1] = {o for o in perm(k - 1) if ok(k - 1, o)}
    for s in range(k - 2, -1, -1):
        bl, bl2 = pisos[s][1], pisos[s + 1][1]
        q = pisos[s + 1][0]
        out = set()
        for o in perm(s):
            if not ok(s, o):
                continue
            pref = dict(prefijos([bl[i] for i in o]))
            for o2 in superiores_dom(bl2, pref, q, rango):
                if o2 in viv[s + 1]:
                    out.add(o)
                    break
        viv[s] = out
    return viv


def admite_dom(pisos, rango, s):
    """Ordenes del piso s que admiten algun orden superior anidado por dominancia."""
    bl, bl2 = pisos[s][1], pisos[s + 1][1]
    q = pisos[s + 1][0]
    out = set()
    for o in itertools.permutations(range(len(bl))):
        pref = dict(prefijos([bl[i] for i in o]))
        if next(superiores_dom(bl2, pref, q, rango), None) is not None:
            out.add(o)
    return out


class Limite(Exception):
    """La busqueda supero su tope de nodos."""


def pila_dom(pisos, rango, tope=None):
    """Busca en profundidad una pila anidada por dominancia. Devuelve la lista de ordenes o None.

    Con tope, lanza Limite si visita mas de tope nodos.
    """
    k = len(pisos)
    memo = {}
    cuenta = [0]

    def rec(s, o):
        cuenta[0] += 1
        if tope is not None and cuenta[0] > tope:
            raise Limite
        # o es un orden vivo del piso s si tiene continuacion
        if s == k - 1:
            return [o]
        key = (s, o)
        if key in memo:
            return memo[key]
        bl, bl2 = pisos[s][1], pisos[s + 1][1]
        q = pisos[s + 1][0]
        pref = dict(prefijos([bl[i] for i in o]))
        res = None
        for o2 in superiores_dom(bl2, pref, q, rango):
            sub = rec(s + 1, o2)
            if sub is not None:
                res = [o] + sub
                break
        memo[key] = res
        return res

    for o in itertools.permutations(range(len(pisos[0][1]))):
        r = rec(0, o)
        if r is not None:
            return r
    return None
