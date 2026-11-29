"""Realizacion en posicion general por programa lineal (C1 del coordinador), con asignacion de roles.

Uso: python3 pg_lp.py NOMBRE_OBJETIVO SEGUNDOS
Para cada asignacion de roles (E, N, SO) a las ternas: LP con margenes >= 1.
Punto interior: promedio de soluciones con objetivos al azar. Se escala, se redondea y se controla
la funcion de Hilbert de Gamma_A con los pesos del objetivo (rapido.hilbert).
"""
import itertools
import json
import os
import random
import sys
import time

import numpy as np
from scipy.optimize import linprog

import estres
import rapido

AQUI = os.path.dirname(os.path.abspath(__file__))
nom, seg = sys.argv[1], float(sys.argv[2])
m, big, w = estres.OBJETIVOS[nom]
h = rapido.hvec_num(m, big, w)
rng = random.Random(0)
V = 2 * m  # x_0..x_{m-1}, y_0..y_{m-1}


def X(p):
    return p


def Y(p):
    return m + p


roles = list(itertools.permutations(range(3)))
asign = list(itertools.product(range(6), repeat=len(big)))
rng.shuffle(asign)
t_fin = time.time() + seg
probadas = factibles = 0
for A in asign:
    if time.time() > t_fin:
        break
    probadas += 1
    Aub, bub, Aeq, beq = [], [], [], []

    def lt(i, j):  # v_i - v_j <= -1
        row = [0] * V
        row[i] += 1
        row[j] -= 1
        Aub.append(row)
        bub.append(-1)
    for T, r in zip(big, A):
        E, N, S = (T[k] for k in roles[r])
        lt(X(S), X(N))
        lt(X(N), X(E))
        lt(Y(S), Y(E))
        lt(Y(E), Y(N))
        row = [0] * V
        row[X(S)] += 1
        row[Y(S)] -= 1
        row[X(N)] -= 1
        row[Y(E)] += 1
        Aeq.append(row)
        beq.append(0)
    # fijar traslacion
    row = [0] * V
    row[X(0)] = 1
    Aeq.append(row)
    beq.append(0)
    row = [0] * V
    row[Y(0)] = 1
    Aeq.append(row)
    beq.append(0)
    bounds = [(-50, 50)] * V
    sols = []
    for _ in range(6):
        c = [rng.uniform(-1, 1) for _ in range(V)]
        res = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method='highs')
        if res.status != 0:
            break
        sols.append(res.x)
    if len(sols) < 6:
        continue
    factibles += 1
    z = np.mean(sols, axis=0)
    for esc in (1, 3, 7, 13):
        zz = np.round(z * esc).astype(int)
        arr = [(int(zz[X(p)]), int(zz[Y(p)]), w[p]) for p in range(m)]
        hil = rapido.hilbert(arr)
        if hil == h:
            out = {"nombre": nom, "pesos": w, "n": sum(w), "h": h, "evaluados": probadas, "reinicios": 0,
                   "mejor_dist": 0, "arreglo": arr, "segundos": 0, "semilla": "pg_lp", "roles": A}
            with open(os.path.join(AQUI, 'r7_pg.jsonl'), 'a') as f:
                f.write(json.dumps(out) + "\n")
            print(nom, "HALLADO en PG", arr, "asignaciones probadas", probadas, "factibles", factibles)
            sys.exit(0)
print(nom, "no", "asignaciones probadas", probadas, "de", len(asign), "factibles", factibles)
