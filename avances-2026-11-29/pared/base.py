"""Base comun de la carpeta pared.

Reusa el nucleo de un-punto-pesado-2: perfiles, verificador e ideal del Lema 0.
Una fila es un conjunto de extremos de tramo (posiciones 1..ancho).
Regla de apoyo: cada extremo e de la fila y+1 tiene e o e+1 en la fila y.
"""
import itertools
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))
UPP2 = os.path.join(BASE, "avances-2026-11-28", "un-punto-pesado-2")
sys.path.insert(0, UPP2)
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "un-punto-pesado"))

import nucleo as K  # noqa: E402
import torres_flex as T  # noqa: E402


def anchos(orden):
    """Ancho de cada fila de E(orden), de abajo hacia arriba."""
    W = sum(orden)
    h = list(itertools.accumulate(orden))
    out = []
    for i in range(len(orden) - 1):
        out += [W - h[i]] * orden[i]
    return out


def alturas(orden):
    """Altura de cada columna de E(orden), de izquierda a derecha."""
    om = anchos(orden)
    if not om:
        return []
    return [sum(1 for w in om if w > x) for x in range(om[0])]


def b_de(ext_todas):
    """b_w = cantidad de exteriores con mas de w puntos."""
    return T.b_de(ext_todas)


def perfil_completo(m, R, p):
    """(rayos, tamanos de todas las exteriores, incluidas las de dos puntos)."""
    rayos = tuple(sorted(len(L) - 1 for L in R if p in L))
    ext = tuple(sorted((len(L) for L in R if p not in L), reverse=True))
    return rayos, ext


def conteo(filas):
    """Histograma de anchos de tramo."""
    c = {}
    for ends in filas:
        prev = 0
        for e in sorted(ends):
            c[e - prev] = c.get(e - prev, 0) + 1
            prev = e
    return c


def filas_ok(orden, filas, b):
    """Control completo de un certificado por filas.

    Mira anchos de fila, regla de apoyo y cantidad de tramos de cada ancho.
    Devuelve (bool, mensaje).
    """
    om = anchos(orden)
    if len(filas) != len(om):
        return False, "cantidad de filas"
    for y, ends in enumerate(filas):
        if not ends or max(ends) != om[y] or min(ends) < 1:
            return False, "ancho de la fila %d" % y
    if not T.apoyo_ok(filas):
        return False, "apoyo"
    c = conteo(filas)
    mx = max(list(c) + list(b))
    for w in range(1, mx + 1):
        if c.get(w, 0) != b.get(w, 0):
            return False, "conteo ancho %d: %d != %d" % (w, c.get(w, 0), b.get(w, 0))
    return True, "ok"


def verificar_ideal(m, R, p, orden, filas, pesos_a=(1, 2, 5)):
    """Arma el ideal del Lema 0 y lo compara con h. Devuelve (bool, mensaje)."""
    for a in pesos_a:
        pesos = [1] * m
        pesos[p] = a
        hv = K.hvec(m, R, pesos)
        I = T.ideal_lema0(orden, filas, a)
        if not (K.V.es_cerrado(I) and K.V.es_puro(I)[0] and K.V.hilbert(I) == hv):
            return False, "a=%d" % a
    return True, "ok"


def catalogo_perfiles(mmax, mmin=4):
    """Recorre el catalogo. Devuelve dict perfil -> (m, R, p) de un ejemplo."""
    vistos = {}
    for m in range(mmin, mmax + 1):
        for big in K.catalogo(m):
            R = K.rectas_completas(m, big)
            for p in range(m):
                pf = perfil_completo(m, R, p)
                if pf not in vistos:
                    vistos[pf] = (m, R, p)
    return vistos
