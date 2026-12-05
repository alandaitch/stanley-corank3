# Construye N = L u R a partir de (k, rectas de R, grupos de fusion, puntos libres, intersecciones ausentes).
from base import *

def build_LR(k, rlines, groups, absent=(), n_free=0):
    """Puntos de R: 0..k-1. Devuelve (geo, Lpts, host_pt) con host_pt[i] = punto de L de la recta i de R (o None)."""
    host_pt = [None] * len(rlines)
    m = k
    used = set()
    for g in groups:
        for i in g:
            host_pt[i] = m
            used.add(i)
        m += 1
    for i in range(len(rlines)):
        if i in used or i in absent:
            continue
        host_pt[i] = m
        m += 1
    Lpts = list(range(k, m + n_free))
    m += n_free
    big = [frozenset(Lpts)] if len(Lpts) >= 3 else []
    by_host = {}
    for i, l in enumerate(rlines):
        if host_pt[i] is not None:
            big.append(frozenset(l) | {host_pt[i]})
        elif len(l) >= 3:
            big.append(frozenset(l))
    geo = Geo(m, big)
    return geo, Lpts, host_pt

def token_stack(geo, k, Lpts, sigma, omegaL):
    """Pila (P1) de mismo orden: borra sigma (puntos de R); en cada etapa las clases van en el orden omegaL de L,
    cada ficha junto a su anfitrion. Las clases sin punto de L (fantasmas) se insertan segun 'omegaL' extendido:
    omegaL es una lista de 'posiciones': puntos de L o rectas de R (frozenset) sin punto de L."""
    alive = set(range(geo.m))
    dels = list(sigma)
    orders = []
    for j in dels:
        cls = geo.classes(alive, j)
        pos = {}
        for c in cls:
            lp = [q for q in c if q in Lpts]
            if lp:
                key = lp[0]
            else:
                key = frozenset(c | {j})  # fantasma: la recta completa de R por j (en N original) restringida
                # buscar la posicion fantasma por la recta de R original
                key = [o for o in omegaL if isinstance(o, frozenset) and (c | {j}) <= o][0]
            pos[c] = omegaL.index(key)
        orders.append(sorted(cls, key=lambda c: pos[c]))
        alive.discard(j)
    return dels, orders
