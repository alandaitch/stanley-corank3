"""Busqueda completa propia: un orden de un piso esta vivo si admite pisos siguientes anidados hasta el final.

Orden de borrado libre. Centros siguientes libres. Ordenes libres.
"""
import functools
import rgeo


def ordenes_anidados(bl, ci, tau, a):
    """Genera los ordenes de los bloques bl cuyos cortes caen en ventanas de los cortes inferiores ci."""
    ms = [sum(a[x] for x in B) for B in bl]
    tot = sum(ms)
    n = len(bl)
    usado = [False] * n
    pref = []

    def ok(l):
        return any(l <= u <= l + tau for u in ci)

    def rec(acc):
        if len(pref) == n:
            yield list(pref)
            return
        for i in range(n):
            if not usado[i]:
                l = acc + ms[i]
                if len(pref) < n - 1 and not ok(l):
                    continue
                usado[i] = True
                pref.append(bl[i])
                yield from rec(l)
                pref.pop()
                usado[i] = False
    yield from rec(0)


class Buscador:
    def __init__(self, geo, a):
        self.g = geo
        self.a = a
        self.memo = {}

    def vivo(self, Q1, orden):
        """Q1 = puntos del piso (sin su centro). orden = orden del piso. Devuelve pila del resto o None."""
        g, a = self.g, self.a
        if not g.rango3(Q1):
            return []
        ci = tuple(rgeo.cortes(orden, a))
        key = (frozenset(Q1), ci)
        if key in self.memo:
            return self.memo[key]
        self.memo[key] = None
        res = None
        for q in sorted(Q1, key=lambda x: -a[x]):
            bl = g.bloques(q, Q1)
            for o in ordenes_anidados(bl, ci, a[q], a):
                r = self.vivo(set(Q1) - {q}, o)
                if r is not None:
                    res = [(q, o)] + r
                    break
            if res is not None:
                break
        self.memo[key] = res
        return res

    def pila_con_primer_centro(self, p):
        g, a = self.g, self.a
        Q1 = set(range(g.m)) - {p}
        bl = g.bloques(p, Q1 | {p})
        import itertools
        for o in itertools.permutations(bl):
            r = self.vivo(Q1, list(o))
            if r is not None:
                return [(p, list(o))] + r
        return None
