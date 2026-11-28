"""Torres flexibles: marcas alineadas con los rayos (teorema T de RESULTADO.md).

Orden de rayos g_1..g_t. Torre j (j >= 2): ancho g_j, altura h_j = g_1+...+g_{j-1}.
Ranuras: n[w][j] segmentos de ancho w en la torre j, con
  sum_w w n[w][j] <= g_j   y   sum_j h_j n[w][j] >= b_w,  b_w = #{ext > w}.
Construye las marcas, el ideal del Lema 0 y lo verifica contra h.
"""
import itertools
import os
import sys

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "un-punto-pesado"))
import nucleo as K  # noqa: E402


def b_de(ext_todas):
    """ext_todas: tamanos de todas las exteriores, incluidas las de 2 puntos."""
    mx = max(ext_todas) if ext_todas else 1
    return {w: sum(1 for l in ext_todas if l > w) for w in range(1, mx)}


def ranuras(orden, b, tiempo=10):
    """Programa entero chico. Devuelve dict (w, j) -> n o None."""
    t = len(orden)
    h = list(itertools.accumulate(orden))
    ws = [w for w in b if w >= 2 and b[w] > 0]
    js = list(range(1, t))  # torre j (indice 0-based) con altura h[j-1]
    if not ws:
        return {}
    var = [(w, j) for w in ws for j in js if w <= orden[j]]
    if not var:
        return None
    idx = {v: i for i, v in enumerate(var)}
    A, lo, hi = [], [], []
    for j in js:
        row = np.zeros(len(var))
        for (w, jj), i in idx.items():
            if jj == j:
                row[i] = w
        A.append(row)
        lo.append(-np.inf)
        hi.append(orden[j])
    for w in ws:
        row = np.zeros(len(var))
        for (ww, j), i in idx.items():
            if ww == w:
                row[i] = h[j - 1]
        A.append(row)
        lo.append(b[w])
        hi.append(np.inf)
    res = milp(c=np.ones(len(var)), constraints=LinearConstraint(np.array(A), lo, hi),
               integrality=np.ones(len(var)), bounds=Bounds(0, np.inf),
               options={"time_limit": tiempo})
    if res.status != 0:
        return None
    return {v: int(round(res.x[i])) for v, i in idx.items() if round(res.x[i]) > 0}


def buscar(rayos, ext_todas, ordenes=None):
    b = b_de(ext_todas)
    for o in (ordenes or K.ordenes(rayos)):
        n = ranuras(o, b)
        if n is not None:
            return o, n
    return None


# ------------------------------------------------------------ construccion

def marcas(orden, b, n):
    """Filas de E (de abajo hacia arriba): lista de conjuntos de extremos (fin de segmento).

    Columnas: torre t ocupa [0, g_t), torre t-1 a continuacion, etc.
    Fila y del bloque i (rayo i) tiene ancho g_{i+1}+...+g_t.
    """
    t = len(orden)
    h = list(itertools.accumulate(orden))
    W = h[-1]
    # izquierda de cada torre j (0-based, j >= 1): columnas [W - h[j], W - h[j-1])
    izq = {j: W - h[j] for j in range(1, t)}
    # multiplicidades exactas por ancho, repartidas en ranuras
    slots = {j: [] for j in range(1, t)}  # (ancho, filas activas)
    for w in sorted({w for (w, j) in n}):
        falta = b[w]
        for j in range(1, t):
            for _ in range(n.get((w, j), 0)):
                c = min(falta, h[j - 1])
                slots[j].append((w, c))
                falta -= c
        assert falta == 0, (w, falta)
    filas = []
    for i in range(t - 1):  # bloque del rayo i (0-based): filas h[i-1] .. h[i]-1
        y0 = h[i - 1] if i > 0 else 0
        for y in range(y0, h[i]):
            ext_ = set()
            for j in range(i + 1, t):
                hj = h[j - 1]
                # ranuras ordenadas por actividad decreciente; activa si y >= hj - c
                x = izq[j]
                for (w, c) in sorted(slots[j], key=lambda s: -s[1]):
                    if y >= hj - c:
                        x += w
                        ext_.add(x)
                    else:
                        for _ in range(w):
                            x += 1
                            ext_.add(x)
                while x < izq[j] + orden[j]:
                    x += 1
                    ext_.add(x)
            filas.append(ext_)
    return filas


def ideal_lema0(orden, filas, a):
    """Gamma_a del Lema 0 con d(x,y) = (extremo del segmento) - 1 - x."""
    W = sum(orden)
    h = list(itertools.accumulate(orden))
    pts = set()
    for y, ends in enumerate(filas):
        i = next(k for k in range(len(h)) if y < h[k])
        ancho = W - h[i]
        es = sorted(ends)
        assert es[-1] == ancho, (y, es, ancho)
        for x in range(ancho):
            e = next(e for e in es if e > x)
            d = e - 1 - x
            hx = W - 2 - (x + y) - d
            for z in range(a):
                pts.add((x, y, z))
            for z in range(hx):
                pts.add((x, y, a + z))
    return pts


def apoyo_ok(filas):
    for y in range(len(filas) - 1):
        for e in filas[y + 1]:
            if e not in filas[y] and (e + 1) not in filas[y]:
                return False
    return True


def verificar(m, R, p, orden, n, pesos_a=(1, 2, 5)):
    rayos, ext = K.perfil(m, R, p)
    ext_todas = [len(L) for L in R if p not in L]
    b = b_de(ext_todas)
    filas = marcas(orden, b, n)
    if not apoyo_ok(filas):
        return False, "apoyo"
    for a in pesos_a:
        pesos = [1] * m
        pesos[p] = a
        hv = K.hvec(m, R, pesos)
        I = ideal_lema0(orden, filas, a)
        ok = K.V.es_cerrado(I) and K.V.es_puro(I)[0] and K.V.hilbert(I) == hv
        if not ok:
            return False, "a=%d" % a
    return True, "ok"
