"""Pisos con identidad de bloques. Calculo exacto de ordenes vivos con orden de borrado libre.

Un piso es (centro, orden de bloques). Un bloque es una mascara de puntos.
vivo(Q, cortes): existe una pila anidada de Q bajo los cortes dados del piso anterior.
"""
import itertools
import sys
from bisect import bisect_left

from base import Geo

sys.setrecursionlimit(100000)


class Pisos:
    def __init__(self, m, rectas, a):
        self.g = Geo(m, rectas, a)
        self.m = m
        self.a = list(a)
        self.memo = {}
        self._masa = {}

    def masa(self, msk):
        r = self._masa.get(msk)
        if r is None:
            r = sum(self.a[i] for i in range(self.m) if msk >> i & 1)
            self._masa[msk] = r
        return r

    def puntos(self, Q):
        return [i for i in range(self.m) if Q >> i & 1]

    def bloques(self, Q, j):
        """Bloques del piso de centro j dentro de Q (Q contiene a j)."""
        return self.g.groups(Q, j)

    @staticmethod
    def cortes(masas):
        out, s = [], 0
        for w in masas[:-1]:
            s += w
            out.append(s)
        return tuple(out)

    @staticmethod
    def cabe(lp, prev, tau):
        k = bisect_left(prev, lp)
        return k < len(prev) and prev[k] <= lp + tau

    def ordenes_anidados(self, Q, j, prev):
        """Ordenes (tuplas de mascaras) del piso de centro j anidados bajo prev."""
        bl = self.bloques(Q, j)
        tau = self.a[j]
        d = len(bl)
        usados = [False] * d
        cur = []

        def rec(s):
            if len(cur) == d:
                yield tuple(cur)
                return
            for i in range(d):
                if usados[i]:
                    continue
                s2 = s + self.masa(bl[i])
                if len(cur) < d - 1 and prev is not None and not self.cabe(s2, prev, tau):
                    continue
                usados[i] = True
                cur.append(bl[i])
                yield from rec(s2)
                cur.pop()
                usados[i] = False
        yield from rec(0)

    def vivo(self, Q, prev):
        """True si Q admite una pila anidada bajo los cortes prev. Q tiene rango 3."""
        key = (Q, prev)
        r = self.memo.get(key)
        if r is not None:
            return r
        res = False
        for j in self.puntos(Q):
            if self.vivo_centro(Q, j, prev):
                res = True
                break
        self.memo[key] = res
        return res

    def vivo_centro(self, Q, j, prev):
        """True si Q admite una pila anidada bajo prev con primer centro j."""
        Qn = Q & ~(1 << j)
        fin = self.g.collinear(Qn)
        vistos = set()
        for orden in self.ordenes_anidados(Q, j, prev):
            if fin:
                return True
            c = self.cortes([self.masa(b) for b in orden])
            if c in vistos:
                continue
            vistos.add(c)
            if self.vivo(Qn, c):
                return True
        return False

    def admite(self, Q, prev, centros=None):
        """True si algun centro tiene un orden anidado bajo prev (una sola transicion)."""
        for j in (centros if centros is not None else self.puntos(Q)):
            for _ in self.ordenes_anidados(Q, j, prev):
                return True
        return False
