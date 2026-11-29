"""Lema de separacion y teorema mixto: rayos unitarios por D', rayos largos por ranuras escalonadas.

Orden de rayos: primero el grupo A, despues el grupo B.
Parte derecha: filas de E(rayos de A) con los conteos de la geometria restringida a A.
Parte izquierda: filas de E(suma de A, rayos de B) con los conteos restantes.
La columna que separa ambas partes es extremo en todas las filas.
Con A = rayos unitarios, la parte derecha sale del Algoritmo D' (teorema A del informe).
"""
import os
import sys

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

import base as B

sys.path.insert(0, B.BASE)
from virtual_dprima import algo_dprima  # noqa: E402


# ------------------------------------------------------------ D' en filas

def pisos_dprima(n, K, cadenas):
    """Pisos s = 1..n-K de la seccion 4 del informe. Cada piso es una lista de partes."""
    k = n - K
    partes = [[1 + len(ch), i] for i, ch in enumerate(cadenas)]
    usados = sum(w for w, _ in partes)
    assert usados <= n - 1, "los ladrillos no caben en el piso 1"
    partes += [[1, None] for _ in range(n - 1 - usados)]
    pisos = [[w for w, _ in partes]]
    for s in range(1, k):
        # ladrillos que pierden una unidad al pasar de s a s+1: tienen una etiqueta igual a s
        afect = [idx for idx, (w, c) in enumerate(partes)
                 if c is not None and sum(1 for u in cadenas[c] if u == s) > 0]
        for idx in afect:
            assert sum(1 for u in cadenas[partes[idx][1]] if u == s) == 1, "pierde dos unidades"
        if afect:
            ult = afect[-1]
            nuevas = []
            for idx, (w, c) in enumerate(partes):
                if idx in afect:
                    w2 = w - 1
                    nuevas.append([w2, c if w2 >= 2 else None])
                    if idx != ult:
                        nuevas.append([1, None])
                else:
                    nuevas.append([w, c])
            partes = nuevas
        else:
            pos = next(i for i, (w, c) in enumerate(partes) if c is None)
            partes = partes[:pos] + partes[pos + 1:]
        assert sum(w for w, _ in partes) == n - s - 1
        pisos.append([w for w, _ in partes])
    return pisos


def filas_unitarias(n, tamanos):
    """Filas de E(1^n) para un espacio simple de n puntos con rectas de los tamanos dados (>= 2).

    Usa D' con la recta mas larga al final. Devuelve lista de conjuntos de extremos, o None.
    """
    if n <= 1:
        return []
    K = max(tamanos) if tamanos else 1
    if K >= n:  # colineal
        return [{w} for w in range(n - 1, 0, -1)]
    resto = sorted(tamanos, reverse=True)[1:]
    big = [l for l in resto if l >= 3]
    cadenas = algo_dprima(K, n - K, big)
    if cadenas is None:
        return None
    filas = []
    if n - K >= 1:
        for comp in pisos_dprima(n, K, cadenas):
            ancho = sum(comp)
            ends, acc = set(), 0
            for w in reversed(comp):
                acc += w
                ends.add(acc)
            assert max(ends) == ancho
            filas.append(ends)
    for w in range(K - 1, 0, -1):
        filas.append({w})
    return filas


# ------------------------------------------------------------ ranuras escalonadas con demanda libre

def S_de_b(b):
    m = max([w for w in b if b[w] > 0], default=1)
    return {w: sum(b.get(v, 0) for v in range(w, m + 1)) for w in range(1, m + 1)}


def ht_bases(orden, S, tiempo=20):
    """Programa entero del criterio HT para la demanda S. Devuelve dict j -> bases, o None."""
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    m = max(S)
    if m < 2 or all(S[w] == 0 for w in range(2, m + 1)):
        return {j: [] for j in range(1, t)}
    var = {}
    for j in range(1, t):
        for w in range(2, min(m, orden[j]) + 1):
            var[(w, j)] = len(var)
    if not var:
        return None
    N = len(var)
    rows, lo, hi = [], [], []
    for j in range(1, t):
        r = np.zeros(N)
        for (w, jj), i in var.items():
            if jj == j:
                r[i] = w
        rows.append(r)
        lo.append(-np.inf)
        hi.append(orden[j])
    for w in range(2, m + 1):
        r = np.zeros(N)
        for (ww, j), i in var.items():
            if ww >= w:
                r[i] = h[j]
        rows.append(r)
        lo.append(S[w])
        hi.append(np.inf)
    cost = np.array([float(w) for (w, j) in var])
    res = milp(c=cost, constraints=LinearConstraint(np.array(rows), lo, hi),
               integrality=np.ones(N), bounds=Bounds(0, np.inf), options={"time_limit": tiempo})
    if res.status != 0 or res.x is None:
        return None
    out = {j: [] for j in range(1, t)}
    for (w, j), i in var.items():
        out[j] += [w] * int(round(res.x[i]))
    return out


def ht_etiquetas(orden, bases, S):
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    m = max(S)
    torres = [[j, a, {}] for j in sorted(bases) for a in sorted(bases[j], reverse=True)]
    for w in range(m, 1, -1):
        vivos = [T for T in torres if T[1] >= w]
        falta = S[w] - sum(T[2].get(w + 1, 0) for T in vivos)
        assert falta >= 0
        for T in vivos:
            u0 = T[2].get(w + 1, 0)
            d = min(falta, h[T[0]] - u0)
            T[2][w] = u0 + d
            falta -= d
        if falta > 0:
            return None
    return torres


def ht_filas(orden, S):
    import colgantes as H
    bases = ht_bases(orden, S)
    if bases is None:
        return None
    torres = ht_etiquetas(orden, bases, S)
    if torres is None:
        return None
    return H.construir(orden, torres)


# ------------------------------------------------------------ separacion

def pegar(orden, s, filas_A, filas_B):
    """Une las filas de E(orden[:s]) (derecha) y de E(sum(orden[:s]), orden[s:]) (izquierda)."""
    W = sum(orden)
    ls = sum(orden[:s])
    corte = W - ls  # ancho de la parte izquierda en las filas bajas
    out = []
    for y, fb in enumerate(filas_B):
        ends = set(fb)
        if y < len(filas_A):
            ends |= {corte + e for e in filas_A[y]}
        out.append(ends)
    return out


def mixto(m, R, p):
    """Certificado mixto para (N, p): A = rayos unitarios (D'), B = el resto (ranuras escalonadas).

    Devuelve (orden, filas) o None.
    """
    rayos_rectas = [L for L in R if p in L]
    unit = sorted(x for L in rayos_rectas if len(L) == 2 for x in L if x != p)
    grandes = sorted(len(L) - 1 for L in rayos_rectas if len(L) > 2)
    s = len(unit)
    if not grandes:
        return None
    ext = [L for L in R if p not in L]
    uset = set(unit)
    lam = [len(uset.intersection(L)) for L in ext]
    # demanda restante: anchos lam..l-1 (o 1..l-1 si lam <= 1)
    b2 = {}
    for L, la in zip(ext, lam):
        for w in range(max(la, 1), len(L)):
            b2[w] = b2.get(w, 0) + 1
    orden = tuple([1] * s + grandes)
    if s == 0:
        ordenB = tuple(grandes)
    else:
        ordenB = tuple([s] + grandes)
    if len(ordenB) < 2:
        return None
    filas_B = ht_filas(ordenB, S_de_b(b2))
    if filas_B is None:
        return None
    if s == 0:
        return orden, filas_B
    tam_A = [la for la in lam if la >= 2]
    filas_A = filas_unitarias(s, tam_A)
    if filas_A is None:
        return None
    return orden, pegar(orden, s, filas_A, filas_B)
