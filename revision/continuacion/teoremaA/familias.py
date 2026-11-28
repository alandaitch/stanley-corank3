#!/usr/bin/env python3
"""Familias reales con estructura: planos, rectas concurrentes, posicion general, espacios de dimension 3.

Cada espacio se arma con incidencias explicitas. Pasa por el mismo examen que reales.py.
Uso: python3 familias.py [NMAX_GAMMA]
"""
import os
import random
import sys
import time
from itertools import combinations

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import espacios as E   # noqa: E402
import reales          # noqa: E402


def pg3(q):
    """Puntos y rectas de PG(3,q), q primo."""
    pts = []
    for v in ((a, b, c, d) for a in range(q) for b in range(q) for c in range(q) for d in range(q)):
        if any(v):
            lider = next(x for x in v if x)
            if lider == 1:
                pts.append(v)
    idx = {P: i for i, P in enumerate(pts)}

    def norm(v):
        lider = next(x for x in v if x)
        inv = pow(lider, q - 2, q) if q > 2 else 1
        return tuple((x * inv) % q for x in v)
    lineas = set()
    for i, j in combinations(range(len(pts)), 2):
        P, Q = pts[i], pts[j]
        L = {i, j}
        for t in range(1, q):
            L.add(idx[norm(tuple((x + t * y) % q for x, y in zip(P, Q)))])
        lineas.add(frozenset(L))
    return pts, [tuple(sorted(L)) for L in lineas]


def casos(rng):
    for q in (2, 3, 5, 7, 11, 13):
        pts, lin = E.pg2(q)
        N = len(pts)
        yield 'plano proyectivo', E.inducido(lin, range(N))
        yield 'plano afin', E.inducido(lin, set(range(N)) - set(lin[0]))
        for s in range(1, q + 1):                      # plano pinchado y plano afin extendido
            yield 'plano pinchado', E.inducido(lin, set(range(N)) - set(lin[0][:s]))
        centro = pts.index((0, 0, 1))
        por = [L for L in lin if centro in L]
        for c in range(2, q + 2):                      # c rectas concurrentes completas
            S = set()
            for L in por[:c]:
                S |= set(L)
            yield 'concurrentes del plano', E.inducido(lin, S)
            yield 'concurrentes sin centro', E.inducido(lin, S - {centro})
        for c in range(3, min(q + 1, 8) + 1):          # c rectas sin tres concurrentes, si las hay
            for _ in range(60):
                sel = rng.sample(lin, c)
                cruces = {}
                ok = True
                for a, b in combinations(sel, 2):
                    P = (set(a) & set(b)).pop()
                    if P in cruces:
                        ok = False
                        break
                    cruces[P] = 1
                if ok:
                    S = set()
                    for L in sel:
                        S |= set(L)
                    yield 'posicion general del plano', E.inducido(lin, S)
                    break
    for c in range(3, 31):                             # posicion general abstracta
        for e in (0, 1, 2):
            yield 'posicion general abstracta', E.posicion_general([e] * c)
    for c in range(2, 9):                              # haces abstractos
        for a in (1, 2, 3, 5, 8, 13):
            yield 'haz abstracto', E.haz([a] * c)
            yield 'haz abstracto', E.haz([a + 3] + [a] * (c - 1))
    for q in (2, 3):                                   # dimension 3: rectas alabeadas
        pts, lin = pg3(q)
        N = len(pts)
        yield 'PG(3,q)', E.inducido(lin, range(N))
        for _ in range(150):
            S = set(rng.sample(range(N), rng.randint(5, N)))
            n, L = E.inducido(lin, S)
            if len(L) >= 2:
                yield 'subconjunto de PG(3,q)', (n, L)


if __name__ == "__main__":
    t0 = time.time()
    nmax_gamma = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    rng = random.Random(99)
    T = {}
    vistos = set()
    for fam, esp in casos(rng):
        if esp is None:
            continue
        reales.examina(fam, esp, rng, T, 11, nmax_gamma, vistos)
    reales.informe(T, t0)
