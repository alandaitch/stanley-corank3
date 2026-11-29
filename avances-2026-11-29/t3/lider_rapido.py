"""Buscador de pilas de lider con limite de nodos y reinicios al azar.

Arma sigma desde la cola. Antepone primero los puntos mas livianos (regla G1) y retrocede si hace falta.
Con rng, baraja el orden de los candidatos dentro de un margen.
"""
import itertools
import random
import sys

from lider import Lider

sys.setrecursionlimit(100000)


class Limite(Exception):
    pass


def buscar(L, primero=None, limite=200000, rng=None):
    """Devuelve sigma o None. Lanza Limite si agota los nodos."""
    m, g, a = L.m, L.g, L.a
    nodos = [0]
    liv = sorted(range(m), key=lambda x: (a[x], x))

    def rec(cola, Q, sup):
        nodos[0] += 1
        if nodos[0] > limite:
            raise Limite
        if len(cola) == m:
            return cola
        cand = [x for x in liv if not Q >> x & 1]
        if primero is not None and len(cola) < m - 1:
            cand = [x for x in cand if x != primero]
        if rng is not None:
            # baraja local: intercambia vecinos con probabilidad 1/3
            for i in range(len(cand) - 1):
                if rng.random() < 0.33:
                    cand[i], cand[i + 1] = cand[i + 1], cand[i]
        for x in cand:
            inf = L.piso(x, cola)
            if not L.anidado(sup, inf, a[cola[0]]):
                continue
            r = rec([x] + cola, Q | 1 << x, inf)
            if r is not None:
                return r
        return None

    # colas iniciales: puntos livianos primero
    ini = []
    for r in (2, 3):
        for Lf in itertools.permutations(liv[:6], r):
            QL = sum(1 << x for x in Lf)
            if not g.collinear(QL):
                continue
            for zk in liv[:8]:
                if QL >> zk & 1 or g.collinear(QL | 1 << zk):
                    continue
                if primero is not None and m > r + 1 and zk == primero:
                    continue
                ini.append([zk] + list(Lf))
    ini.sort(key=lambda c: sum(a[x] for x in c))
    if rng is not None:
        rng.shuffle(ini)
    for cola in ini:
        if primero is not None and primero in cola and len(cola) < m:
            continue
        r = rec(cola, sum(1 << x for x in cola), L.piso(cola[0], cola[1:]))
        if r is not None:
            return r
    return None


def buscar_reinicios(L, primero=None, limite=20000, reinicios=30, semilla=0):
    """Devuelve (estado, sigma). estado: 'si', 'no' (busqueda completa) o 'limite'."""
    try:
        s = buscar(L, primero, limite)
        return ("si", s) if s is not None else ("no_parcial", None)
    except Limite:
        pass
    rng = random.Random(semilla)
    for _ in range(reinicios):
        try:
            s = buscar(L, primero, limite, random.Random(rng.random()))
            if s is not None:
                return "si", s
        except Limite:
            continue
    return "limite", None
