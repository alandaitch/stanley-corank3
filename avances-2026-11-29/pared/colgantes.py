"""Torres colgantes: teorema HT y teorema de los rayos largos.

Orden de rayos o[0..t-1]. El rango j (j >= 1) tiene ancho o[j] y altura h_j = o[0]+...+o[j-1].
Una torre colgante de base a vive en a columnas de un rango.
Tiene etiquetas h_j >= u_2 >= u_3 >= ... >= u_a >= 0.
En las u_w filas de arriba su tramo principal mide al menos w. El resto son unidades.
Criterio HT: para cada w >= 2, la suma de alturas de las torres de base >= w es al menos S_w.
S_w = suma sobre las exteriores de (l - w)^+ = cantidad de tramos de ancho >= w.
"""
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

import base as B


def S_de(ext_todas):
    """S[w] para w = 1..m, con m = (mayor exterior) - 1."""
    m = max(ext_todas) - 1
    return {w: sum(max(l - w, 0) for l in ext_todas) for w in range(1, m + 1)}


def bases_redondeo(orden, ext_todas):
    """Bases del teorema de los rayos largos. Devuelve dict j -> lista de bases, o None si no caben."""
    t = len(orden)
    S = S_de(ext_todas)
    m = max(S)
    E = sum(orden[i] * orden[j] for i in range(t) for j in range(i + 1, t))
    out = {}
    for j in range(1, t):
        lam = {w: -(-orden[j] * S[w] // E) for w in range(2, m + 1)}  # techo
        k = lam.get(2, 0)
        bases = [1 + sum(1 for w in range(2, m + 1) if lam[w] >= i) for i in range(1, k + 1)]
        if sum(bases) > orden[j]:
            return None
        out[j] = bases
    return out


def bases_entero(orden, ext_todas, tiempo=20):
    """Programa entero del criterio HT. Devuelve dict j -> lista de bases, o None."""
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    S = S_de(ext_todas)
    m = max(S)
    if m < 2:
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


def etiquetas(orden, bases, ext_todas):
    """Reparte S_w entre las torres. Devuelve lista de torres (j, base, u), con u[w] para w = 2..base."""
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    S = S_de(ext_todas)
    m = max(S)
    torres = [[j, a, {}] for j in sorted(bases) for a in sorted(bases[j], reverse=True)]
    for w in range(m, 1, -1):
        vivos = [T for T in torres if T[1] >= w]
        piso = sum(T[2].get(w + 1, 0) for T in vivos)
        falta = S[w] - piso
        assert falta >= 0
        for T in vivos:
            u0 = T[2].get(w + 1, 0)
            d = min(falta, h[T[0]] - u0)
            T[2][w] = u0 + d
            falta -= d
        if falta > 0:
            return None  # el criterio HT no vale
    return torres


def construir(orden, torres):
    """Filas de E(orden) a partir de las torres colgantes."""
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    W = sum(orden)
    izq = {j: W - h[j] - orden[j] for j in range(1, t)}
    col = dict(izq)
    puestas = []
    for j, a, u in torres:
        puestas.append((j, col[j], a, u))
        col[j] += a
        assert col[j] <= izq[j] + orden[j]
    out = []
    for i in range(t - 1):
        for y in range(h[i], h[i + 1]):
            ends = set()
            ocupadas = set()
            for j, c0, a, u in puestas:
                if j <= i:
                    continue
                d = h[j] - 1 - y  # profundidad desde el techo del rango
                w = 1
                for ww in range(2, a + 1):
                    if u.get(ww, 0) > d:
                        w = ww
                ends.add(c0 + w)
                for x in range(c0 + w, c0 + a):
                    ends.add(x + 1)
                ocupadas.update(range(c0, c0 + a))
            for j in range(i + 1, t):
                for x in range(izq[j], izq[j] + orden[j]):
                    if x not in ocupadas:
                        ends.add(x + 1)
            out.append(ends)
    return out


def colgantes(orden, ext_todas, modo="entero"):
    """Certificado por torres colgantes. Devuelve (filas, torres) o None."""
    if max(ext_todas) <= 2:
        torres = []
    else:
        bases = bases_redondeo(orden, ext_todas) if modo == "redondeo" else bases_entero(orden, ext_todas)
        if bases is None:
            return None
        torres = etiquetas(orden, bases, ext_todas)
        if torres is None:
            return None
    return construir(orden, torres), torres


def cota_rayos_largos(rayos, ext_todas):
    """Cota del teorema L: (l* - 1) |E| / b_1. Devuelve (cota, cantidad de rayos por debajo)."""
    t = len(rayos)
    E = sum(rayos[i] * rayos[j] for i in range(t) for j in range(i + 1, t))
    cota = (max(ext_todas) - 1) * E / len(ext_todas)
    return cota, sum(1 for g in rayos if g < cota)
