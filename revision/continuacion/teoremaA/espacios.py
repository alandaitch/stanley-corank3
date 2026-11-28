#!/usr/bin/env python3
"""Espacios lineales reales para atacar el Lema 1 y correr D'. Codigo propio del revisor.

Un espacio es (n, lineas). Cada linea es un frozenset de puntos 0..n-1.
Los tamanos de las rectas se calculan desde la incidencia.
"""
from itertools import combinations
from math import comb


# ---------------------------------------------------------------- planos proyectivos

_PG = {}


def pg2(q):
    """Puntos y rectas de PG(2,q), q primo. Rectas como tuplas de indices de puntos."""
    if q in _PG:
        return _PG[q]
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    idx = {P: i for i, P in enumerate(pts)}
    lineas = []
    for (a, b, c) in pts:            # la recta dual
        L = tuple(i for i, (x, y, z) in enumerate(pts) if (a * x + b * y + c * z) % q == 0)
        assert len(L) == q + 1
        lineas.append(L)
    _PG[q] = (pts, lineas)
    return _PG[q]


def inducido(lineas_pg, S):
    """Espacio inducido por el conjunto de puntos S de un plano."""
    S = sorted(S)
    ren = {P: i for i, P in enumerate(S)}
    out = []
    for L in lineas_pg:
        T = [ren[P] for P in L if P in ren]
        if len(T) >= 2:
            out.append(frozenset(T))
    return len(S), out


# ---------------------------------------------------------------- espacios abstractos

def completa(n, bloques):
    """Agrega las rectas de dos puntos. Devuelve None si dos bloques comparten dos puntos."""
    cub = set()
    for B in bloques:
        for pr in combinations(sorted(B), 2):
            if pr in cub:
                return None
            cub.add(pr)
    lineas = [frozenset(B) for B in bloques if len(B) >= 2]
    for pr in combinations(range(n), 2):
        if pr not in cub:
            lineas.append(frozenset(pr))
    return n, lineas


def verifica_espacio(n, lineas):
    """Cada par de puntos esta en exactamente una recta. No colineal."""
    vistos = set()
    for L in lineas:
        if len(L) < 2:
            return False
        for pr in combinations(sorted(L), 2):
            if pr in vistos:
                return False
            vistos.add(pr)
    return len(vistos) == comb(n, 2) and len(lineas) >= 2 and n >= 3


def haz(tams):
    """Rectas concurrentes en un punto. tams = puntos de cada recta sin contar el centro."""
    bloques, t = [], 1
    for a in tams:
        bloques.append([0] + list(range(t, t + a)))
        t += a
    return completa(t, bloques)


def posicion_general(extras, libres=0):
    """c rectas en posicion general con sus cruces. extras[i] = puntos propios de la recta i."""
    c = len(extras)
    ids = {}
    t = 0
    for pr in combinations(range(c), 2):
        ids[pr] = t
        t += 1
    bloques = []
    for i in range(c):
        B = [ids[tuple(sorted((i, j)))] for j in range(c) if j != i]
        B += list(range(t, t + extras[i]))
        t += extras[i]
        bloques.append(B)
    return completa(t + libres, bloques)


def azar_voraz(n, rng, intentos, tam_max):
    """Rectas al azar. Cada recta crece punto a punto sin repetir pares."""
    cub = set()
    bloques = []
    for _ in range(intentos):
        obj = rng.randint(3, min(n, tam_max))
        B = []
        orden = list(range(n))
        rng.shuffle(orden)
        for x in orden:
            if all((min(x, y), max(x, y)) not in cub for y in B):
                B.append(x)
                if len(B) == obj:
                    break
        if len(B) >= 3:
            for pr in combinations(sorted(B), 2):
                cub.add(pr)
            bloques.append(B)
    return completa(n, bloques)


def azar_cierre(n, rng, semillas, tam_max):
    """Cierre de pares: rectas al azar; dos rectas con dos puntos comunes se unen."""
    lineas = [set(rng.sample(range(n), rng.randint(3, min(n, tam_max)))) for _ in range(semillas)]
    cambio = True
    while cambio:
        cambio = False
        for a in range(len(lineas)):
            for b in range(a + 1, len(lineas)):
                if len(lineas[a] & lineas[b]) >= 2:
                    lineas[a] |= lineas[b]
                    del lineas[b]
                    cambio = True
                    break
            if cambio:
                break
    if any(len(L) == n for L in lineas):
        return None
    return completa(n, [sorted(L) for L in lineas])


# ---------------------------------------------------------------- datos y Lema 1

def datos(n, lineas):
    """Devuelve (K, k, big, tamanos). big = m_L >= 2 de las rectas secundarias."""
    tams = sorted((len(L) for L in lineas), reverse=True)
    K = tams[0]
    k = n - K
    big = [t - 1 for t in tams[1:] if t >= 3]
    return K, k, big, tams


def chequea_lema1(n, lineas):
    """Chequea el Lema 1 y los pasos de su prueba sobre la incidencia real.

    Devuelve la lista de fallas. Vacia si todo vale.
    """
    fallas = []
    tams = [len(L) for L in lineas]
    K = max(tams)
    k = n - K
    grado = [0] * n
    for L in lineas:
        for x in L:
            grado[x] += 1
    if min(grado) < 2:
        fallas.append('d_x < 2')
    if len(lineas) < n:
        fallas.append('b + 1 < n')
    maximas = [L for L in lineas if len(L) == K]
    for L0 in maximas[:3]:                       # la eleccion de L_0 no cambia los tamanos
        sec = [L for L in lineas if L is not L0]
        m = [len(L) - 1 for L in sec]
        J = max(m) - 1
        b = len(sec)
        A = K * k + comb(k, 2)
        if sum(comb(x + 1, 2) for x in m) != A:
            fallas.append('identidad de area')
        if J == 0:
            continue
        if not J <= min(K - 2, k - 1):
            fallas.append('J <= min(K-2,k-1)')
        for i in range(1, J + 1):
            sel = [L for L in sec if len(L) - 1 > i]
            B = len(sel)
            Ri = sum(len(L) - 1 - i for L in sel)
            if Ri - k > comb(B, 2) - i * B:
                fallas.append('(1) en i=%d' % i)
            # pasos de la prueba
            ext = [len(L - L0) for L in sel]
            if any(e < len(L) - 1 for e, L in zip(ext, sel)):
                fallas.append('menos de m_L puntos exteriores')
            mult = {}
            for L in sel:
                for x in L - L0:
                    mult[x] = mult.get(x, 0) + 1
            if sum(v - 1 for v in mult.values()) > comb(B, 2):
                fallas.append('repeticiones > C(B,2)')
            if sum(len(L) - 1 for L in sel) > k + comb(B, 2):
                fallas.append('suma de m_L > k + C(B,2)')
        if b < k // 2 + comb(J, 2) + J:
            fallas.append('(2)')
        for L1 in [L for L in sec if len(L) == J + 2][:3]:
            a = len(L0 & L1)
            if a not in (0, 1):
                fallas.append('a fuera de {0,1}')
            if b < (K - a) * (J + 2 - a) + 1:
                fallas.append('b < (K-a)(J+2-a)+1')
            # las rectas por pares cruzados son distintas y distintas de L0 y L1
            pares = [(x, y) for x in L0 - L1 for y in L1 - L0]
            if len(pares) <= 400:
                rect = set()
                for (x, y) in pares:
                    for L in sec:
                        if x in L and y in L:
                            rect.add(L)
                            break
                if len(rect) != len(pares) or L1 in rect or L0 in rect:
                    fallas.append('rectas cruzadas repetidas')
        if b < (J + 1) ** 2 + 1 or b < k:
            fallas.append('cotas intermedias de (2)')
    return fallas
