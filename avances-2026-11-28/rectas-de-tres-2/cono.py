"""Certificados por subconos del cono general de rangos.

Un subcono se da por sus generadores (vectores de pesos >= 0).
Una forma lineal es >= 0 en el subcono si y solo si es >= 0 en cada generador.
El cono general G_rho es simplicial: sus generadores son 1_(Top_r), r = 1..m.
Cortar un cono por un hiperplano h = 0 da dos medios conos. Los generadores de h >= 0 son
los generadores con h >= 0 y los rayos h(g_i) g_j - h(g_j) g_i, con h(g_i) > 0 > h(g_j).
Es el paso de doble descripcion. Vale para cualquier conjunto de generadores (RESULTADO.md, Lema U3).

Un arbol de certificados cubre G_rho si cada hoja tiene un primer centro y una pila con testigos en la hoja.
"""
import itertools

from dominio import orden_r1_rangos, pila_dom, pisos_de_orden


def gens_rango(rango):
    m = len(rango)
    por = sorted(range(m), key=lambda x: rango[x])
    out = []
    for r in range(1, m + 1):
        g = [0] * m
        for x in por[:r]:
            g[x] = 1
        out.append(tuple(g))
    return out


def valor(c, g):
    return sum(v * g[x] for x, v in c.items())


def no_negativa(c, gens):
    return all(valor(c, g) >= 0 for g in gens)


def cortar(gens, h):
    """Devuelve (gens de h >= 0, gens de h <= 0)."""
    pos = [g for g in gens if valor(h, g) > 0]
    neg = [g for g in gens if valor(h, g) < 0]
    cero = [g for g in gens if valor(h, g) == 0]
    medio = []
    for gp in pos:
        for gn in neg:
            hp, hn = valor(h, gp), valor(h, gn)
            r = tuple(hp * gn[i] - hn * gp[i] for i in range(len(gp)))
            medio.append(r)
    return reducir(pos + cero + medio), reducir(neg + cero + medio)


def reducir(gens):
    """Quita repetidos y escala por el maximo comun divisor."""
    from math import gcd
    out = set()
    for g in gens:
        d = 0
        for v in g:
            d = gcd(d, abs(v))
        if d == 0:
            continue
        out.add(tuple(v // d for v in g))
    return sorted(out)


def forma(mas, menos, extra=None):
    c = {}
    for x in mas:
        c[x] = c.get(x, 0) + 1
    for x in menos:
        c[x] = c.get(x, 0) - 1
    if extra is not None:
        c[extra] = c.get(extra, 0) + 1
    return {x: v for x, v in c.items() if v}


def testigo(S, T, q, gens):
    return no_negativa(forma(T, S), gens) and no_negativa(forma(S, T, q), gens)


def superiores(bl2, prefs, q, gens):
    n = len(bl2)
    usado = [False] * n
    cur = []
    memo = {}

    def ok(S):
        if S not in memo:
            memo[S] = any(testigo(S, T, q, gens) for T in prefs)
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


def prefijos_de(bl, o):
    out, acc = [], set()
    for i in o[:-1]:
        acc = acc | set(bl[i])
        out.append(frozenset(acc))
    return out


def pila_en(P, gens, tope=None):
    from dominio import Limite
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
        res = None
        for o2 in superiores(bl2, prefijos_de(bl, o), q, gens):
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


def formas_fallidas(P, ords, rango, gens):
    """Formas de la pila D ords que no son >= 0 en gens. Sirven para cortar."""
    out = []
    for s in range(len(P) - 1):
        bl, bl2, q = P[s][1], P[s + 1][1], P[s + 1][0]
        prefs = prefijos_de(bl, ords[s])
        por_tam = {len(T): T for T in prefs}
        S = frozenset()
        for i in ords[s + 1][:-1]:
            S = S | frozenset(bl2[i])
            if any(testigo(S, T, q, gens) for T in prefs):
                continue
            l = len(S)
            for T in (por_tam.get(l), por_tam.get(l + 1)):
                if T is None:
                    continue
                for f in (forma(T, S), forma(S, T, q)):
                    if not no_negativa(f, gens):
                        out.append(f)
    return out


TOPE = 50000


def certificar(m, R, rango, gens=None, prof=4, centros=None):
    """Arbol de certificados. Devuelve ('hoja', p1, ords) o ('corte', h, izq, der) o None."""
    if gens is None:
        gens = gens_rango(rango)
    pr = sorted(range(m), key=lambda x: rango[x])
    if centros is None:
        centros = pr[::-1]
    pisos = {p1: pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)) for p1 in centros}
    from dominio import Limite
    for p1 in centros:
        try:
            ords = pila_en(pisos[p1], gens, TOPE)
        except Limite:
            ords = None
        if ords is not None:
            return ("hoja", p1, ords)
    if prof == 0:
        return None
    cand = []
    for p1 in centros:
        d = pila_dom(pisos[p1], rango)
        if d is not None:
            cand += formas_fallidas(pisos[p1], d, rango, gens)
    vistos = set()
    for h in cand:
        clave = tuple(sorted(h.items()))
        if clave in vistos:
            continue
        vistos.add(clave)
        g1, g2 = cortar(gens, h)
        a = certificar(m, R, rango, g1, prof - 1, centros)
        if a is None:
            continue
        b = certificar(m, R, rango, g2, prof - 1, centros)
        if b is not None:
            return ("corte", h, a, b)
        if len(vistos) >= 6:
            break
    return None


def hojas(arbol):
    if arbol[0] == "hoja":
        return 1
    return hojas(arbol[2]) + hojas(arbol[3])
