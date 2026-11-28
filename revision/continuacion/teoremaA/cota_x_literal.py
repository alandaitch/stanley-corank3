#!/usr/bin/env python3
"""Mide la cota literal W + X <= piso(k/2) + C(J,2) - C(p,2) en rondas normales.

La prueba la afirma solo en la ronda hipotetica de escasez. Aca se mide donde vale.
Uso: python3 cota_x_literal.py AMAX
"""
import sys
from math import comb

import dprima as D
from numerico import multiconjuntos

amax = int(sys.argv[1])
rondas = con_res = falla = aplica = aplica_falla = 0
for k in range(2, amax):
    for K in range(3, amax):
        A = K * k + comb(k, 2)
        if A > amax:
            continue
        for big in multiconjuntos(min(K - 1, k), A):
            h = D.hipotesis(K, k, big)
            if not (h['c1'] and h['c2']):
                continue
            # corrida simple con el estado al inicio de cada ronda
            J = max(big) - 1
            nu = [0] + [sum(m - i for m in big if m > i) for i in range(1, J + 1)]
            libres = [k] * K + list(range(k - 1, 0, -1))
            p, W, res = J, 0, []
            while any(nu):
                rondas += 1
                if res:
                    con_res += 1
                    g = [D.cuantas_mayores(libres, r) for r in res]
                    X = sum(g)
                    cota = k // 2 + comb(J, 2) - comb(p, 2)
                    if W + X > cota:
                        falla += 1
                    if all(x <= p for x in g):
                        aplica += 1
                        if W + X > cota:
                            aplica_falla += 1
                fp = libres[p]
                u = [min(k, fp + p - i) for i in range(p + 1)]
                q = 0
                while q < p and nu[q + 1] >= u[q + 1]:
                    q += 1
                if q:
                    W += sum(libres[:q + 1]) - 2 * u[1] - sum(u[2:q + 1])
                    for i in range(1, q + 1):
                        nu[i] -= u[i]
                    del libres[:q + 1]
                for i in range(q + 1, p + 1):
                    v = nu[i]
                    if v:
                        for _ in range(2 if i == 1 else 1):
                            j = D.cuantas_mayores(libres, v - 1) - 1
                            W += libres[j] - v
                            res.append(libres[j])
                            del libres[j]
                        nu[i] = 0
                p = q
print("area <= %d | rondas: %d | rondas con reservas: %d" % (amax, rondas, con_res))
print("cota literal con X completo falla en %d rondas normales" % falla)
print("rondas donde cada reserva tiene a lo sumo p filas mayores: %d | fallas ahi: %d" % (aplica, aplica_falla))
