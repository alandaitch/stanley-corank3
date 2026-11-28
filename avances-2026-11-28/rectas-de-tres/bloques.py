"""Buscador por bloques: cada piso es una lista ordenada de bloques de puntos.

Permite imponer restricciones de forma sobre los ordenes.
Sirve para medir que invariantes admiten solucion.
"""
import itertools
import sys

sys.setrecursionlimit(100000)


def tabla_rectas(m, rectas):
    """tercero[i][j] = tupla con los otros puntos de la recta por i y j."""
    otros = [[() for _ in range(m)] for _ in range(m)]
    for L in rectas:
        for i, j in itertools.permutations(L, 2):
            otros[i][j] = tuple(x for x in L if x != i and x != j)
    return otros


def colineal(Q, otros):
    Q = sorted(Q)
    if len(Q) <= 2:
        return True
    L = set(otros[Q[0]][Q[1]]) | {Q[0], Q[1]}
    return all(x in L for x in Q)


def pisos_de_orden(m, rectas, orden):
    """Pisos de un orden de borrado. Devuelve [(centro, bloques, Q_siguiente)] o None."""
    otros = tabla_rectas(m, rectas)
    Q = set(range(m))
    out = []
    for j in orden:
        if colineal(Q, otros):
            return None
        Q.discard(j)
        vistos = set()
        bloques = []
        for x in sorted(Q):
            if x in vistos:
                continue
            b = tuple(sorted({x} | {y for y in otros[j][x] if y in Q}))
            vistos.update(b)
            bloques.append(b)
        out.append((j, bloques, frozenset(Q)))
        if colineal(Q, otros):
            return out
    return None


def orden_r1(m, rectas, a, primero, desempate=None):
    """Orden de borrado R1: primero, despues peso maximo. Para cuando el resto es colineal."""
    otros = tabla_rectas(m, rectas)
    Q = set(range(m))
    orden = [primero]
    Q.discard(primero)
    clave = (lambda x: (-a[x], x)) if desempate is None else (lambda x: (-a[x], desempate[x]))
    while not colineal(Q, otros):
        j = min(Q, key=clave)
        orden.append(j)
        Q.discard(j)
    return orden


class PorBloques:
    """Busca ordenes de bloques anidados para un orden de borrado fijo."""

    def __init__(self, m, rectas, a, orden, modo="libre", limite=10**6):
        self.a = a
        self.pisos = pisos_de_orden(m, rectas, orden)
        self.modo = modo
        self.limite = limite
        self.nodos = 0
        self.memo = {}
        self.orden = orden

    def masa(self, b):
        return sum(self.a[x] for x in b)

    def permitido(self, s, sec, extra):
        """Restriccion de forma sobre el orden completo sec del piso s."""
        modo = self.modo
        if modo == "libre":
            return True
        if s + 1 < len(self.pisos):
            q = self.pisos[s + 1][0]
            pos = [i for i, b in enumerate(sec) if q in b][0]
        else:
            q, pos = None, None
        if modo == "Gprimero":
            return pos is None or pos == 0
        if modo == "Gultimo":
            return pos is None or pos == len(sec) - 1
        if modo == "Gpunta":
            return pos is None or pos in (0, len(sec) - 1)
        if modo == "desc":
            ms = [self.masa(b) for b in sec]
            return all(ms[i] >= ms[i + 1] for i in range(len(ms) - 1))
        if modo == "asc":
            ms = [self.masa(b) for b in sec]
            return all(ms[i] <= ms[i + 1] for i in range(len(ms) - 1))
        if modo in ("valle", "monte"):
            # valle: masas no crecientes y despues no decrecientes. monte: al reves.
            ms = [self.masa(b) for b in sec]
            if modo == "monte":
                ms = [-x for x in ms]
            k = ms.index(min(ms))
            return (all(ms[i] >= ms[i + 1] for i in range(k)) and
                    all(ms[i] <= ms[i + 1] for i in range(k, len(ms) - 1)))
        if modo == "pesadas_punta":
            # los bloques pesados (masa >= tau siguiente + 2) van en las puntas
            if q is None:
                return True
            t = self.a[q]
            return all(self.masa(b) <= t + 1 for b in sec[1:-1])
        raise ValueError(modo)

    def resolver(self):
        if self.pisos is None:
            return None
        return self._rec(0, None)

    def _rec(self, s, prev):
        if s == len(self.pisos):
            return []
        key = (s, prev)
        if key in self.memo:
            return self.memo[key]
        j, bloques, _ = self.pisos[s]
        tau = self.a[j]
        d = len(bloques)
        ms = [self.masa(b) for b in bloques]
        res = None
        vistos = set()

        def rec(usados, tot, sec):
            self.nodos += 1
            if self.nodos > self.limite:
                raise TimeoutError
            if len(sec) == d:
                if not self.permitido(s, [bloques[i] for i in sec], None):
                    return None
                cuts = []
                t = 0
                for i in sec[:-1]:
                    t += ms[i]
                    cuts.append(t)
                cuts = tuple(cuts)
                if self.modo in ("libre", "desc", "asc", "valle", "monte", "pesadas_punta"):
                    if cuts in vistos:
                        return None
                    vistos.add(cuts)
                    sub = self._rec(s + 1, cuts)
                else:
                    sub = self._rec(s + 1, cuts)
                if sub is not None:
                    return [(j, [bloques[i] for i in sec])] + sub
                return None
            probados = set()
            for i in range(d):
                if usados >> i & 1:
                    continue
                if self.modo == "libre" and ms[i] in probados:
                    continue
                probados.add(ms[i])
                t = tot + ms[i]
                if len(sec) < d - 1 and prev is not None and not any(t <= l <= t + tau for l in prev):
                    continue
                r = rec(usados | 1 << i, t, sec + [i])
                if r is not None:
                    return r
            return None

        res = rec(0, 0, [])
        self.memo[key] = res
        return res


def cortes(a, sec):
    out = []
    t = 0
    for b in sec[:-1]:
        t += sum(a[x] for x in b)
        out.append(t)
    return out


def pila_anidada(a, pila):
    prev = None
    for j, sec in pila:
        c = cortes(a, sec)
        if prev is not None:
            for lp in c:
                if not any(lp <= l <= lp + a[j] for l in prev):
                    return False
        prev = c
    return True
