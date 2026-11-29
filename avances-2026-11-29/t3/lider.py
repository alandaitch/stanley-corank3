"""Pilas de lider: una permutacion sigma de los puntos codifica toda la pila.

Orden de borrado: sigma. El piso de centro z_s ordena sus bloques por su primer punto en sigma.
El primer bloque de cada piso contiene al centro siguiente.
La busqueda arma sigma desde la cola: el piso s depende solo de z_s y de la cola.
"""
import sys
from bisect import bisect_left

from base import Geo

sys.setrecursionlimit(100000)


class Lider:
    def __init__(self, m, rectas, a):
        self.g = Geo(m, rectas, a)
        self.m = m
        self.a = list(a)
        self.nodos = 0

    def piso(self, centro, cola):
        """Cortes del piso de centro dado sobre la cola (lista de puntos en orden sigma)."""
        g = self.g
        visto = 0
        cortes = []
        s = 0
        Q = 0
        for x in cola:
            Q |= 1 << x
        for x in cola:
            if visto >> x & 1:
                continue
            b = g.line_of[centro][x] & Q
            visto |= b
            s += g.w(b)
            cortes.append(s)
        return cortes[:-1]

    def anidado(self, sup, inf, tau):
        for lp in sup:
            k = bisect_left(inf, lp)
            if not (k < len(inf) and inf[k] <= lp + tau):
                return False
        return True

    def buscar(self, primero=None, todas=False, tope=None):
        """Busca sigma con pila de lider anidada. Devuelve una sigma, o la lista si todas=True."""
        m, g = self.m, self.g
        sol = []

        def rec(cola, Q, cortes_sup):
            # cola: puntos ya elegidos (sufijo de sigma). Q: su mascara. Q tiene rango 3.
            # cortes_sup: cortes del piso de centro cola[0].
            self.nodos += 1
            if len(cola) == m:
                sol.append(tuple(cola))
                return not todas or (tope is not None and len(sol) >= tope)
            resto = [x for x in range(m) if not Q >> x & 1]
            if primero is not None and len(cola) < m - 1:
                resto = [x for x in resto if x != primero]
            for x in resto:
                inf = self.piso(x, cola)
                if not self.anidado(cortes_sup, inf, self.a[cola[0]]):
                    continue
                if rec([x] + cola, Q | 1 << x, inf):
                    return True
            return False

        # colas iniciales: un conjunto colineal maximal final L (ordenado) mas el ultimo centro.
        # Se enumeran sufijos (z_k, L) con L colineal y {z_k} + L de rango 3.
        import itertools
        pts = list(range(m))
        for r in (2, 3):
            for L in itertools.permutations(pts, r):
                QL = sum(1 << x for x in L)
                if not g.collinear(QL):
                    continue
                for zk in pts:
                    if QL >> zk & 1 or g.collinear(QL | 1 << zk):
                        continue
                    cola = [zk] + list(L)
                    # el primer centro prescrito no puede estar en la cola inicial, salvo que sea toda sigma
                    if primero is not None and len(cola) < m and primero in cola:
                        continue
                    if primero is not None and len(cola) == m and zk != primero:
                        continue
                    c = self.piso(zk, list(L))
                    if rec(cola, QL | 1 << zk, c):
                        return sol if todas else sol[0]
        return sol if todas else None
