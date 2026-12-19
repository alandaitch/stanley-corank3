"""Exploración: colocación de rebajas en una cuadrícula n x m de dos pesos.
Columnas j (peso w, eje x), filas i (peso a, eje z). Altura base
b[j][i] = (n-1-j)w + (m-1-i)a. Rebaja d en {0, a, 2a, w, w+a}.
Reglas: monotonía, pureza (sucesor exacto a derecha o abajo),
bordes: última columna d <= a (o 2a en filas permitidas), última fila d <= w.
"""
import sys, signal, itertools
from functools import lru_cache
import z3


def buscar(n, m, w, a, cuenta, filas2a=(), unidades_T=(), sinT=False, sinQ=False, tope=60, unidadQ=None):
    """cuenta: dict valor -> cantidad exacta de celdas con ese valor (valores > 0).
    filas2a: filas i de la última columna donde se permite 2a (Lema 3).
    unidades_T: filas i de la última columna donde una rebaja a tiene sucesor en G_T.
    Devuelve matriz d o None."""
    s = z3.Solver()
    s.set("timeout", tope * 1000)
    vals = sorted(set([0] + list(cuenta.keys())))
    d = [[z3.Int(f"d_{j}_{i}") for i in range(m)] for j in range(n)]
    for j in range(n):
        for i in range(m):
            b = (n - 1 - j) * w + (m - 1 - i) * a
            s.add(z3.Or([d[j][i] == v for v in vals if v <= b]))
    for v, c in cuenta.items():
        s.add(z3.Sum([z3.If(d[j][i] == v, 1, 0) for j in range(n) for i in range(m)]) == c)
    for j in range(n):
        for i in range(m):
            b = (n - 1 - j) * w + (m - 1 - i) * a
            x = d[j][i]
            if j < n - 1:
                s.add(x - d[j + 1][i] <= w)
            if i < m - 1:
                s.add(x - d[j][i + 1] <= a)
            suc = []
            if j < n - 1:
                suc.append(x - d[j + 1][i] == w)
            if i < m - 1:
                suc.append(x - d[j][i + 1] == a)
            if j == n - 1 and i in unidades_T:
                suc.append(x == a)
            if unidadQ is not None and i == m - 1 and j == unidadQ:
                suc.append(x == w)
            s.add(z3.Implies(z3.And(x > 0, x < b), z3.Or(suc) if suc else z3.BoolVal(False)))
    # bordes
    if not sinT:
        for i in range(m):
            lim = 2 * a if i in filas2a else a
            s.add(d[n - 1][i] <= lim)
    if not sinQ:
        for j in range(n):
            s.add(d[j][m - 1] <= w)
    r = s.check()
    if r == z3.sat:
        mo = s.model()
        return [[mo.eval(d[j][i]).as_long() for i in range(m)] for j in range(n)]
    if r == z3.unknown:
        return "tope"
    return None


def mostrar(D, n, m):
    for i in range(m):
        print(" ".join(f"{D[j][i]:3d}" for j in range(n)))
