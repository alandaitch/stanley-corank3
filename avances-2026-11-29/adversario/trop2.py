"""Segundo programa para pilas tropicales: fuerza bruta sin podas por grado ni memoria.

Firmas: recorre las 3^|T| funciones y filtra por la definición de monotonía.
Caras nuevas: recorre todas las combinaciones de candidatos sobre la recta tropical.
Vector h: borrado-contracción de geom.hvec_recursivo (otro método que trop.py).
Solo sirve para palabras cortas. Confirma negativos de trop.py.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                                "avances-2026-11-28", "estrategia"))
from geom import Geo, hvec_recursivo  # noqa: E402


def h_bc(m, R, cuenta):
    idx = [p for p in range(m) if cuenta[p] > 0]
    pos = {p: i for i, p in enumerate(idx)}
    R2 = [tuple(pos[x] for x in L if x in pos) for L in R]
    R2 = [L for L in R2 if len(L) >= 3]
    h = hvec_recursivo(Geo(len(idx), R2, [cuenta[p] for p in idx]))
    while len(h) > 1 and h[-1] == 0:
        h.pop()
    return h


def cierre(T):
    S = set()
    for t in T:
        for x in range(t[0] + 1):
            for y in range(t[1] + 1):
                for z in range(t[2] + 1):
                    S.add((x, y, z))
    return S


def hilb(T):
    S = cierre(T)
    D = max(sum(s) for s in S)
    c = [0] * (D + 1)
    for s in S:
        c[sum(s)] += 1
    return c


def monotona(T, sig):
    for t in T:
        i = sig[t]
        for u in T:
            if u[i] >= t[i] and all(u[j] <= t[j] for j in range(3) if j != i) and sig[u] != i:
                return False
    return True


def sobre_recta(tp, T, sig):
    for t in T:
        i = sig[t]
        if tp[i] - 1 >= t[i] and all(tp[j] <= t[j] for j in range(3) if j != i):
            return False
    return True


def sucesores(m, R, T, cuenta, p):
    c2 = list(cuenta)
    c2[p] += 1
    meta = h_bc(m, R, c2)
    d1 = sum(c2) - 3
    T = sorted(T)
    faltan = meta[-1] - len(T) if len(meta) == d1 + 1 else -1
    if faltan < 0 or (faltan > 0 and cuenta[p] > 0):
        return []
    out = set()
    for vals in itertools.product(range(3), repeat=len(T)):
        sig = dict(zip(T, vals))
        if not monotona(T, sig):
            continue
        sub = {tuple(t[k] + (k == sig[t]) for k in range(3)) for t in T}
        if len(sub) < len(T):
            continue
        cand = [(x, y, d1 - x - y) for x in range(d1 + 1) for y in range(d1 + 1 - x)]
        cand = [c for c in cand if c not in sub and sobre_recta(c, T, sig)]
        for extra in itertools.combinations(cand, faltan):
            S = frozenset(sub | set(extra))
            if hilb(S) == meta:
                out.add(S)
    return list(out)


def decidir(m, R, palabra):
    cuenta = [0] * m
    for p in palabra[:3]:
        cuenta[p] += 1
    nivel = {frozenset([(0, 0, 0)])}
    for k in range(3, len(palabra)):
        p = palabra[k]
        nuevo = set()
        for T in nivel:
            nuevo.update(sucesores(m, R, T, cuenta, p))
        cuenta[p] += 1
        nivel = nuevo
        if not nivel:
            return False, k
    return True, len(palabra)
