"""Blancos: G (DP exacta) y clases K dadas por desigualdades."""
import numpy as np
from comun import *

_G = {}


def blanco_G(n, m):
    if (n, m) not in _G:
        g = gdp2.G(n, m)
        dims = tuple(int(x) + 1 for x in g.max(axis=0))
        mask = np.zeros(dims, bool)
        mask[g[:, 0], g[:, 1], g[:, 2], g[:, 3]] = True
        _G[(n, m)] = (mask, np.zeros(4, np.int64))
    return _G[(n, m)]


def inicio_RX(n, m):
    R, X = tf.region_mask(n, m)
    return np.argwhere(R & ~X)

_Gs = {}


def blanco_Gs(n, m):
    """G*: todas las cuadrículas, con H y V de cualquier signo y H3, C >= 0."""
    if (n, m) not in _Gs:
        import gdp3
        g = gdp3.Gs(n, m).astype(np.int64)
        off = np.array([0, 0, -min(0, int(g[:, 2].min())), -min(0, int(g[:, 3].min()))], dtype=np.int64)
        gg = g + off
        dims = tuple(int(x) + 1 for x in gg.max(axis=0))
        mask = np.zeros(dims, bool)
        mask[gg[:, 0], gg[:, 1], gg[:, 2], gg[:, 3]] = True
        _Gs[(n, m)] = (mask, off)
    return _Gs[(n, m)]


def _mask_de(g):
    g = g.astype(np.int64)
    off = np.array([0, 0, -min(0, int(g[:, 2].min())), -min(0, int(g[:, 3].min()))], dtype=np.int64)
    gg = g + off
    dims = tuple(int(x) + 1 for x in gg.max(axis=0))
    mask = np.zeros(dims, bool)
    mask[gg[:, 0], gg[:, 1], gg[:, 2], gg[:, 3]] = True
    return mask, off


def blanco_Gs_tope(n, m):
    """G* completo con m <= 6; con m = 7, G* con #a, #(w+a) <= 21 (exacto para los blancos que se consultan:
    el blanco v' cumple #a' <= #a(v) <= C + V <= 21 y #(w+a)' <= C <= 21)."""
    if m <= 6:
        return blanco_Gs(n, m)
    if (n, m) not in _Gs:
        import gdp6
        _Gs[(n, m)] = _mask_de(gdp6.Gs_tope(n, m, m * (m - 1) // 2))
    return _Gs[(n, m)]
