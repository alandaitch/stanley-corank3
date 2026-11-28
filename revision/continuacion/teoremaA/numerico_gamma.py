#!/usr/bin/env python3
"""Seccion 4 sobre datos puramente numericos. Revisor adversario.

Para cada dato (K, k, m_L) con las conclusiones del Lema 1 y area <= AMAX:
corre D', arma los pisos con orden al azar y chequea cortes, anidamiento, pureza
y cantidades por grado contra la formula por tamanos.
Uso: python3 numerico_gamma.py AMAX [PROCESOS]
"""
import os
import random
import sys
import time
from math import comb
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..', '..'))
sys.path.insert(0, AQUI)
sys.path.append(RAIZ)

import dprima as D                         # noqa: E402
from dorig import d_simple                 # noqa: E402
import gamma as G                          # noqa: E402
from numerico import multiconjuntos        # noqa: E402
from virtual_check import hvec_from_sizes  # noqa: E402


def tarea(arg):
    K, k = arg
    n = K + k
    A = K * k + comb(k, 2)
    rng = random.Random(1000 * K + k)
    hechos = celdas = 0
    contra = []
    conD = [0, 0]
    for big in multiconjuntos(min(K - 1, k), A):
        h = D.hipotesis(K, k, big)
        if not (h['c1'] and h['c2']):
            continue
        est, cad = D.dprima_simple(K, k, big)
        if est != 'ok' or D.verifica_cadenas(K, k, big, cad):
            contra.append(('D\' falla', K, k, list(big)))
            continue
        cads = D.etiquetas(cad)
        unos = A - sum(comb(m + 1, 2) for m in big)
        tams = [K] + [m + 1 for m in big] + [2] * unos
        hs = G.h_por_tamanos(n, tams)
        try:
            pisos = G.arma_pisos(n, k, cads, rng=rng, quita=2)
            G.chequea_pisos(n, k, cads, pisos)
            if G.hilbert_por_perfiles(n, k, pisos) != hs:
                raise G.FallaGamma("cantidades por grado distintas")
            G.chequea_pureza_perfiles(n, k, pisos)
            if hechos % 50 == 0:
                if hs != hvec_from_sizes(n, tams):
                    raise G.FallaGamma("formulas por tamanos distintas")
                G.chequea_gamma(n, G.arma_gamma(n, k, pisos), hs)
                celdas += 1
        except G.FallaGamma as f:
            contra.append(('seccion 4', K, k, list(big), str(f)))
        hechos += 1
        # la seccion 4 vale para cualquiera de los dos algoritmos: cadenas de D original
        est, cad = d_simple(K, k, big)
        if est == 'ok' and not D.verifica_cadenas(K, k, big, cad):
            cadsD = D.etiquetas(cad)
            if cadsD != cads:
                try:
                    pisos = G.arma_pisos(n, k, cadsD, rng=rng, quita=2)
                    G.chequea_pisos(n, k, cadsD, pisos)
                    if G.hilbert_por_perfiles(n, k, pisos) != hs:
                        raise G.FallaGamma("cantidades por grado distintas")
                    G.chequea_pureza_perfiles(n, k, pisos)
                    conD[0] += 1
                except G.FallaGamma as f:
                    contra.append(('seccion 4 con cadenas de D', K, k, list(big), str(f)))
        else:
            conD[1] += 1
    return hechos, celdas, contra, conD


if __name__ == "__main__":
    t0 = time.time()
    amax = int(sys.argv[1])
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    pares = [(K, k) for k in range(2, amax) for K in range(3, amax) if K * k + comb(k, 2) <= amax]
    pares.sort(key=lambda t: -(t[0] * t[1] + comb(t[1], 2)))
    tot = cel = 0
    contra = []
    dd = [0, 0]
    with Pool(procs) as pool:
        for h, c, co, cd in pool.imap_unordered(tarea, pares, chunksize=1):
            tot += h
            cel += c
            contra += co
            dd[0] += cd[0]
            dd[1] += cd[1]
    print("area <= %d | datos con (1) y (2): %d | ideales por perfiles: %d | ademas por celdas: %d"
          % (amax, tot, tot, cel))
    print("cadenas de D original distintas de las de D': %d ideales mas | D original sin cadenas validas: %d"
          % (dd[0], dd[1]))
    print("contraejemplos: %d" % len(contra))
    for c in contra[:10]:
        print("  CONTRA:", c)
    print("segundos: %.1f" % (time.time() - t0))
