#!/usr/bin/env python3
"""Huella de las cadenas del motor Python. Debe coincidir con la del motor C++ (dprima_exh).

Uso: python3 huella.py AMAX
"""
import sys
from math import comb

import dprima as D
from numerico import multiconjuntos

M = (1 << 64) - 1
amax = int(sys.argv[1])
dig = 0
tot = 0
for k in range(2, amax):
    for K in range(3, amax):
        A = K * k + comb(k, 2)
        if A > amax:
            continue
        for big in multiconjuntos(min(K - 1, k), A):
            tot += 1
            est, cad = D.dprima_simple(K, k, big)
            if est == 'ok' and not D.verifica_cadenas(K, k, big, cad):
                h = 0
                for c in cad:
                    for (_, et, _) in c:
                        h = (h * 1000003 + et) & M
                    h = (h * 1000003 + 7) & M
                dig = (dig + h) & M
            else:
                cod = {'sin_fp': 1, 'sin_fila': 2}.get(est, 3)
                dig = (dig + 1000 + cod) & M
print("area <= %d | datos: %d | huella: %d" % (amax, tot, dig))
