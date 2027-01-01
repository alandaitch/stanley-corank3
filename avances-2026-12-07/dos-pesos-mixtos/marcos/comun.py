"""Funciones comunes: región R, X, G y holguras de las cotas (a) a (f)."""
import os, sys
sys.dont_write_bytecode = True
DPM = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(DPM, 'segmentos'))
sys.path.insert(0, os.path.join(DPM, 'cono'))
import numpy as np
import teorema_f as tf
import gdp2

h3tabla = tf.h3tabla
o_de = tf.o_de


def Gset(n, m):
    """G: H3, C >= 1 y H, V >= 0. Con m = 7 usa G* con topes #a, #(w+a) <= 21 (exacto si C + V <= 21)."""
    if m >= 7:
        import gdp6
        g = gdp6.Gs_tope(n, m, m * (m - 1) // 2)
        g = g[(g[:, 0] >= 1) & (g[:, 1] >= 1) & (g[:, 2] >= 0) & (g[:, 3] >= 0)]
        return {tuple(int(x) for x in r) for r in g}
    return {tuple(int(x) for x in r) for r in gdp2.G(n, m)}


def carga(v):
    return 3 * v[0] + 4 * v[1] + 2 * v[2] + 2 * v[3]


def cotas(n, m, v):
    """Holguras de (b), (c), (d), (e), (f) para v = (H3, C, H, V). Negativa = la viola."""
    H3, C, H, V = v
    K = m * (m - 1) // 2
    out = {'b': K - C - V, 'c': n * (m // 2) - 2 * C - V,
           'd': n * (n - 1) // 2 - 3 * H3 - C - H, 'e': n * m - carga(v)}
    if C <= K and V <= K:
        hm = int(h3tabla(n, m)[C, V])
        out['f'] = (hm - H3) if hm >= 0 else -999
    else:
        out['f'] = -999
    return out


def Rset(n, m):
    R, X = tf.region_mask(n, m)
    return ({tuple(int(x) for x in r) for r in np.argwhere(R)},
            {tuple(int(x) for x in r) for r in np.argwhere(X)})
