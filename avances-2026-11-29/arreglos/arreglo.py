"""Arreglos de rectas tropicales con apices enteros y pesos.

Coordenadas: q = (x, y) representa (x, y, 0) en R^3 / R(1,1,1).
Recta tropical (max) con apice c: rayos oeste (-e1), sur (-e2) y noreste (-e3).
Tipo fino de q respecto de c: T = argmax(x - cx, y - cy, 0), como mascara de bits (1, 2, 4).
Sector abierto i: T = {i}. Tipo estricto s(q)_i = masa de los p con T_p(q) = {i}.

Celdas: el arreglo se refina con la triangulacion de alcobas (rectas x = k, y = k, x - y = k).
Cada celda del arreglo es la union de las celdas de alcoba con el mismo tipo fino.
Celda acotada: la union de los T_p es {1,2,3} (Develin y Sturmfels).
No se supone posicion generica.
"""
import itertools
import os
import sys
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, "..", "..", "avances-2026-11-28", "estrategia")))
import geom  # noqa: E402  (solo lectura: vector h por borrado-contraccion y por generadores)

ESC = 6  # escala: vertices 6(i,j); medios de arista y baricentros son enteros


def muestras(ap):
    """Puntos de muestra (escala 6) de las celdas de alcoba dentro de la caja de los apices."""
    xs = [c[0] for c in ap]
    ys = [c[1] for c in ap]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    P, D = [], []
    for i in range(x0, x1 + 1):
        for j in range(y0, y1 + 1):
            P.append((6 * i, 6 * j)); D.append(0)
            if i < x1:
                P.append((6 * i + 3, 6 * j)); D.append(1)
            if j < y1:
                P.append((6 * i, 6 * j + 3)); D.append(1)
            if i < x1 and j < y1:
                P.append((6 * i + 3, 6 * j + 3)); D.append(1)
                P.append((6 * i + 4, 6 * j + 2)); D.append(2)
                P.append((6 * i + 2, 6 * j + 4)); D.append(2)
    return np.array(P, dtype=np.int64), np.array(D, dtype=np.int8)


def celdas(ap, soloacotadas=True):
    """Devuelve la lista de celdas del arreglo: (dim, tipo fino como tupla de mascaras)."""
    Q, D = muestras(ap)
    C = np.array(ap, dtype=np.int64) * ESC
    V1 = Q[:, 0][:, None] - C[None, :, 0]
    V2 = Q[:, 1][:, None] - C[None, :, 1]
    M = np.maximum(np.maximum(V1, V2), 0)
    T = (V1 == M) * 1 + (V2 == M) * 2 + (M == 0) * 4
    T = T.astype(np.int8)
    if soloacotadas:
        ok = np.bitwise_or.reduce(T, axis=1) == 7
        T, D = T[ok], D[ok]
    res = {}
    for row, d in zip(map(bytes, T), D):
        if res.get(row, -1) < d:
            res[row] = int(d)
    return [(d, tuple(row)) for row, d in res.items()]


def estricto(tipo, a):
    s = [0, 0, 0]
    for t, w in zip(tipo, a):
        if t == 1:
            s[0] += w
        elif t == 2:
            s[1] += w
        elif t == 4:
            s[2] += w
    return tuple(s)


def soporte(tipo):
    """P_sigma: los p cuya recta contiene a la celda."""
    return frozenset(p for p, t in enumerate(tipo) if t not in (1, 2, 4))


def suma_formal(cel):
    """Phi_A = sum_v [P_v] - sum_e [P_e] sobre celdas acotadas; devuelve (dict, cantidad de 2-celdas)."""
    phi = {}
    caras = 0
    for d, tipo in cel:
        if d == 2:
            caras += 1
            continue
        P = soporte(tipo)
        phi[P] = phi.get(P, 0) + (1 if d == 0 else -1)
    return {k: v for k, v in phi.items() if v != 0}, caras


def matroide_de(phi, m):
    """Si Phi_A = sum_L [L] - sum_p (d_p - 1)[p] para un espacio lineal en m puntos, devuelve
    la lista de rectas grandes (>= 3 puntos). Si no, None."""
    lineas = []
    simples = {}
    for P, c in phi.items():
        if len(P) >= 2:
            if c != 1:
                return None
            lineas.append(P)
        elif len(P) == 1:
            simples[next(iter(P))] = c
        else:
            return None
    par = set()
    for L in lineas:
        for pr in itertools.combinations(sorted(L), 2):
            if pr in par:
                return None
            par.add(pr)
    if len(par) != m * (m - 1) // 2:
        return None
    if any(len(L) == m for L in lineas):
        return None
    for p in range(m):
        dp = sum(1 for L in lineas if p in L)
        if simples.get(p, 0) != -(dp - 1):
            return None
    return sorted(tuple(sorted(L)) for L in lineas if len(L) >= 3)


def gamma_de(gens, tope):
    """Monomios de grado <= tope fuera del ideal generado por gens. Devuelve un conjunto."""
    G = sorted(set(gens))
    out = set()
    for dg in range(tope + 1):
        for i in range(dg + 1):
            for j in range(dg - i + 1):
                k = dg - i - j
                if not any(g[0] <= i and g[1] <= j and g[2] <= k for g in G):
                    out.add((i, j, k))
    return out


def clausura(T):
    out = set()
    for t in T:
        for i in range(t[0] + 1):
            for j in range(t[1] + 1):
                for k in range(t[2] + 1):
                    out.add((i, j, k))
    return out


def hilb(G, d):
    h = [0] * (d + 1)
    for m_ in G:
        h[sum(m_)] += 1
    return h


def analizar(ap, a):
    """Analisis completo de un arreglo con pesos. Devuelve un dict."""
    m = len(ap)
    n = sum(a)
    cel = celdas(ap)
    phi, ncaras = suma_formal(cel)
    gens = [estricto(t, a) for d, t in cel if d == 0]
    cajas = [tuple(x - 1 for x in estricto(t, a)) for d, t in cel if d == 2]
    r = {"n": n, "celdas": cel, "phi": phi, "ncaras": ncaras, "gens": gens, "cajas": cajas}
    # etiqueta de cada celda = mcm de sus vertices: se controla aparte (control_mcm)
    r["grado_caras"] = all(sum(c) == n - 3 for c in cajas)
    G = gamma_de(gens, n - 2)
    r["artiniano"] = not any(sum(g) == n - 2 for g in G)
    r["gamma"] = G
    r["puro"] = (G == clausura(cajas)) and len(set(cajas)) == len(cajas)
    r["hilb"] = hilb(G, max(n - 2, 0))[: max(n - 2, 0)] if n >= 3 else []
    # numerador por conteo de celdas
    num = [0] * (n + 1)
    num[0] += 1
    for d, t in cel:
        g = sum(estricto(t, a))
        num[g] += (-1) ** (d + 1)
    for _ in range(3):
        acc = 0
        for i in range(len(num)):
            acc += num[i]
            num[i] = acc
    r["hilb_celdas"] = num[: max(n - 2, 0)]
    r["cola_celdas"] = num[max(n - 2, 0):]
    big = matroide_de(phi, m)
    r["big"] = big
    if big is not None:
        g = geom.Geo(m, big, list(a))
        h = geom.hvec_recursivo(g)
        r["h"] = h
        r["ok_h"] = (list(h) == [x for x in r["hilb"]])
    return r


def generico(ap):
    m = len(ap)
    return (len(set(c[0] for c in ap)) == m and len(set(c[1] for c in ap)) == m
            and len(set(c[0] - c[1] for c in ap)) == m)
