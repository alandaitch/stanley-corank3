"""Criterio M: marcas generales en E(pi) por programacion entera.

Filas de E (de abajo hacia arriba), extremos de segmentos e[y][c] (c = 1..ancho).
Regla de apoyo: e[y+1][c] <= e[y][c] + e[y][c+1].
Cada extremo cierra un segmento de ancho w <= m; hay b_w segmentos de ancho w >= 2.
Con una solucion, los lemas 0 y 1 de un-punto-pesado dan el ideal para todo a.
"""
import itertools

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

import torres_flex as T


def anchos(orden):
    W = sum(orden)
    h = list(itertools.accumulate(orden))
    filas = []
    for i in range(len(orden) - 1):
        y0 = h[i - 1] if i > 0 else 0
        filas += [W - h[i]] * (h[i] - y0)
    return filas


def buscar_marcas(orden, b, tiempo=60, alinear=False):
    """alinear=True fuerza extremos en los bordes de torres (version alineada)."""
    om = anchos(orden)
    m = max([w for w in b if b[w] > 0], default=1)
    Y = len(om)
    var = {}
    for y in range(Y):
        for c in range(1, om[y] + 1):
            var[("e", y, c)] = len(var)
            for w in range(1, min(m, c) + 1):
                var[("s", y, c, w)] = len(var)
    rows, lo, hi = [], [], []

    def add(co, l, u):
        rows.append(co)
        lo.append(l)
        hi.append(u)
    lb = np.zeros(len(var))
    ub = np.ones(len(var))
    bordes = sorted(set(om))
    for y in range(Y):
        lb[var[("e", y, om[y])]] = 1
        if alinear:
            for c in bordes:
                if c <= om[y]:
                    lb[var[("e", y, c)]] = 1
        for c in range(1, om[y] + 1):
            e = var[("e", y, c)]
            co = {e: -1}
            for w in range(1, min(m, c) + 1):
                s = var[("s", y, c, w)]
                co[s] = 1
                if c - w >= 1:
                    add({s: 1, var[("e", y, c - w)]: -1}, -np.inf, 0)
                for j in range(1, w):
                    add({s: 1, var[("e", y, c - j)]: 1}, -np.inf, 1)
            add(co, 0, 0)
            if c > m:
                # algun extremo en (c-m, c-1]: lo exige la suma de segmentos
                pass
        if y + 1 < Y:
            for c in range(1, om[y + 1] + 1):
                co = {var[("e", y + 1, c)]: 1, var[("e", y, c)]: -1}
                if c + 1 <= om[y]:
                    co[var[("e", y, c + 1)]] = -1
                add(co, -np.inf, 0)
    for w in range(2, m + 1):
        co = {i: 1 for k, i in var.items() if k[0] == "s" and k[3] == w}
        add(co, b.get(w, 0), b.get(w, 0))
    A = lil_matrix((len(rows), len(var)))
    for r, co in enumerate(rows):
        for j, v in co.items():
            A[r, j] = v
    res = milp(c=np.zeros(len(var)), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(len(var)), bounds=Bounds(lb, ub),
               options={"time_limit": tiempo, "presolve": True})
    if res.status == 0:
        filas = []
        for y in range(Y):
            filas.append({c for c in range(1, om[y] + 1) if res.x[var[("e", y, c)]] > 0.5})
        return "si", filas
    if res.status == 2:
        return "no", None
    return "?", None


def verificar_marcas(m, R, p, orden, filas, pesos_a=(1, 3)):
    import nucleo as K
    if not T.apoyo_ok(filas):
        return False, "apoyo"
    for a in pesos_a:
        pesos = [1] * m
        pesos[p] = a
        hv = K.hvec(m, R, pesos)
        I = T.ideal_lema0(orden, filas, a)
        if not (K.V.es_cerrado(I) and K.V.es_puro(I)[0] and K.V.hilbert(I) == hv):
            return False, "a=%d" % a
    return True, "ok"
