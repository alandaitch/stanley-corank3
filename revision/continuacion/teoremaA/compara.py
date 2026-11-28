#!/usr/bin/env python3
"""Comparacion final con el codigo del autor (controles/). Solo lectura de sus archivos.

Carga en memoria dos implementaciones de D' del paquete:
  controles/raiz/comprimido.py (funcion plan) y controles/hall/d_prima.py (funcion construir).
Cambia en memoria una linea para que devuelvan las cadenas. No toca los archivos.
Compara sus cadenas con las del motor propio.
Uso: python3 compara.py AMAX
"""
import os
import sys
from collections import Counter
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..', '..'))
CTRL = os.path.join(RAIZ, 'continuacion-2026-11-27', 'controles')
sys.path.insert(0, AQUI)

import dprima as D                    # noqa: E402
from numerico import multiconjuntos   # noqa: E402


def carga(ruta, viejo, nuevo, quita_import):
    src = open(ruta).read()
    for linea in quita_import:
        assert linea in src
        src = src.replace(linea, '')
    assert viejo in src
    src = src.replace(viejo, nuevo)
    ns = {'__name__': 'autor'}
    exec(compile(src, ruta, 'exec'), ns)
    return ns


A1 = carga(os.path.join(CTRL, 'raiz', 'comprimido.py'), "    return info", "    return cadenas",
           ["from sondeo import espacio\n"])
A2 = carga(os.path.join(CTRL, 'hall', 'd_prima.py'),
           "        assert all(a>b_ or a==b_==k for a,b_ in zip(cadena,cadena[1:]))",
           "        assert all(a>b_ or a==b_==k for a,b_ in zip(cadena,cadena[1:]))\n        stats.setdefault('cadenas', []).append(cadena)",
           ["from control_incidencias import espacios, perfil\n"])


def autor1(K, k, big):
    cad = A1['plan'](K, k, [m + 1 for m in big])
    return [[x for x in c if x] for c in cad]


def autor2(K, k, big):
    d = D.perfil(K, k, big)
    J = d['J']
    beta = d['beta'][:J + 1]
    R = [sum(beta[i:]) for i in range(J + 1)]
    stats = Counter()
    stats['cadenas'] = []
    A2['construir']((K, k, J, beta, R), stats)
    return stats['cadenas']


if __name__ == "__main__":
    amax = int(sys.argv[1])
    tot = dif1 = dif2 = err = 0
    casos = []
    for k in range(2, amax):
        for K in range(3, amax):
            A = K * k + comb(k, 2)
            if A > amax:
                continue
            for big in multiconjuntos(min(K - 1, k), A):
                h = D.hipotesis(K, k, big)
                if h['c1'] and h['c2']:
                    casos.append((K, k, list(big)))
    # perfiles grandes: planos, rectas concurrentes y posicion general
    for q in (3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23):
        casos.append((q + 1, q * q, [q] * (q * q + q)))
        casos.append((q, q * q - q, [q - 1] * (q * q + q - 1)))
        for c in range(3, min(q + 1, 7) + 1):
            casos.append((q + 1, (c - 1) * q, [q] * (c - 1) + [c - 1] * (q * q)))
    for c in range(4, 30):
        casos.append((c - 1, comb(c - 1, 2), [c - 2] * (c - 1)))
    for K, k, big in casos:
        if max(big) < 2:
            continue
        est, cad = D.dprima_simple(K, k, big)
        mias = D.etiquetas(cad)
        tot += 1
        try:
            if autor1(K, k, big) != mias:
                dif1 += 1
                if dif1 <= 3:
                    print("DISTINTO comprimido.py:", K, k, big)
            if autor2(K, k, big) != mias:
                dif2 += 1
                if dif2 <= 3:
                    print("DISTINTO d_prima.py:", K, k, big)
        except AssertionError as a:
            err += 1
            if err <= 3:
                print("ASSERT del autor:", K, k, big, a)
    print("casos comparados: %d | distintos con comprimido.py: %d | distintos con d_prima.py: %d | asserts del autor: %d"
          % (tot, dif1, dif2, err))
