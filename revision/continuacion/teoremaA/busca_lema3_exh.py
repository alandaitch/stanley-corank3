#!/usr/bin/env python3
"""Busqueda dirigida de una falla de la conclusion del Lema 3 en D'.

Familia: B rectas iguales de m = M y pocas rectas extra. Solo pide (F3). No pide area, (1) ni (2).
Marca el primer momento con nu_(i-1) <= nu_i, nivel i >= 2 activo y nu_i > 0.
Uso: python3 busca_lema3_exh.py KMAX
"""
import sys
from math import comb

import dprima as D

kmax = int(sys.argv[1])
tot = fallas = sin_fp = 0
ejemplos = []
min_dif = 10 ** 9
for k in range(3, kmax + 1):
    for M in range(3, k + 1):
        J = M - 1
        for K in range(J + 2, J + 5):
            for B in range(1, 13):
                for e1 in range(2, M + 1):
                    for c1 in (0, 1, 3, 8, 20):
                        if c1 == 0 and e1 > 2:
                            continue
                        big = [M] * B + [e1] * c1
                        big.sort(reverse=True)
                        tot += 1
                        nu = [0] + [sum(m - i for m in big if m > i) for i in range(1, J + 1)]
                        libres = [k] * K + list(range(k - 1, 0, -1))
                        p = J
                        while any(nu):
                            for i in range(2, p + 1):
                                if nu[i] > 0:
                                    min_dif = min(min_dif, nu[i - 1] - nu[i])
                            if any(nu[i] > 0 and nu[i - 1] <= nu[i] for i in range(2, p + 1)):
                                fallas += 1
                                if len(ejemplos) < 8:
                                    h = D.hipotesis(K, k, big)
                                    ejemplos.append((K, k, big, nu[1:p + 1], h))
                                break
                            if len(libres) <= p:
                                sin_fp += 1
                                break
                            fp = libres[p]
                            u = [min(k, fp + p - i) for i in range(p + 1)]
                            q = 0
                            while q < p and nu[q + 1] >= u[q + 1]:
                                q += 1
                            if q:
                                for i in range(1, q + 1):
                                    nu[i] -= u[i]
                                del libres[:q + 1]
                            stop = False
                            for i in range(q + 1, p + 1):
                                v = nu[i]
                                if v:
                                    for _ in range(2 if i == 1 else 1):
                                        j = D.cuantas_mayores(libres, v - 1) - 1
                                        if j < 0:
                                            stop = True
                                            break
                                        del libres[j]
                                    nu[i] = 0
                                if stop:
                                    break
                            if stop:
                                break
                            p = q
print("k <= %d | datos: %d | fallas de la conclusion del Lema 3: %d | cortes por falta de f_p: %d | menor diferencia vista: %d"
      % (kmax, tot, fallas, sin_fp, min_dif))
for e in ejemplos:
    print("  ejemplo:", e)
