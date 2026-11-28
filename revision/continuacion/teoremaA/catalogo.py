#!/usr/bin/env python3
"""Todos los espacios lineales de 3 a 10 puntos, de punta a punta. Revisor adversario.

Lee solo datos: el catalogo catalog3_10.pkl de la carpeta principal (rectas grandes por clase).
Verifica cada espacio con codigo propio. Compara Gamma contra el vector h por definicion.
Uso: python3 catalogo.py [NMAX]
"""
import os
import pickle
import random
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..', '..'))
sys.path.insert(0, AQUI)

import espacios as E     # noqa: E402
import reales            # noqa: E402

if __name__ == "__main__":
    t0 = time.time()
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    cat = pickle.load(open(os.path.join(RAIZ, 'catalog3_10.pkl'), 'rb'))
    rng = random.Random(7)
    T = {}
    vistos = set()
    por_n = {}
    for n in sorted(cat):
        if n > nmax:
            continue
        for big in cat[n]:
            esp = E.completa(n, [list(B) for B in big])
            assert esp is not None, "catalogo con dos rectas que comparten dos puntos"
            if any(len(L) == n for L in esp[1]):
                continue                      # colineal: no tiene rango 3
            reales.examina('catalogo', esp, rng, T, nmax_def=nmax, nmax_gamma=nmax, vistos=vistos)
            por_n[n] = por_n.get(n, 0) + 1
    print("catalogo de espacios lineales no colineales por cantidad de puntos:", por_n)
    reales.informe(T, t0)
