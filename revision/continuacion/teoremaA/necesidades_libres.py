#!/usr/bin/env python3
"""Lema 2 y Proposicion 4 con necesidades arbitrarias. Revisor adversario.

La prueba del Lema 2 no usa de donde vienen las necesidades R_i. Solo usa el tablero,
J <= min(K-2, k-1) y la definicion b = area - demanda ponderada inicial.
Este script corre D' con vectores R arbitrarios: no monotonos, con ceros, enormes.
Todas las afirmaciones mecanicas deben valer igual. Una Violacion marca un supuesto oculto.
Uso: python3 necesidades_libres.py exh | python3 necesidades_libres.py azar SEMILLA CANTIDAD
"""
import itertools
import random
import sys
from math import comb

import dprima as D
from dorig import corre_D


def prueba(K, k, R, T, rng):
    d = D.perfil_libre(K, k, R)
    for e in (0, 1, 2):
        try:
            r = D.corre(K, k, list(R), estrategia=e, rng=rng, cuenta=T['chequeos'], perfil_dado=d)
        except D.Violacion as v:
            T['violaciones'] += 1
            if len(T['ejemplos']) < 5:
                T['ejemplos'].append(str(v)[:400])
            return
    T['datos'] += 1
    T['estados'][r['estado']] = T['estados'].get(r['estado'], 0) + 1
    umbral = k // 2 + comb(d['J'], 2) + d['J']
    # D original con los chequeos del Lema 2
    for e in (0, 1):
        try:
            ro = corre_D(K, k, list(R), estrategia=e, rng=rng, cuenta=T['chequeos'], perfil_dado=d)
        except D.Violacion as v:
            T['violaciones'] += 1
            if len(T['ejemplos']) < 5:
                T['ejemplos'].append(str(v)[:400])
            return
    T['estadosD'][ro['estado']] = T['estadosD'].get(ro['estado'], 0) + 1
    if d['b'] >= umbral and ro['estado'] == 'sin_fp':
        T['contra'] += 1
        if len(T['ejemplos']) < 5:
            T['ejemplos'].append(('D original sin f_p con (2)', K, k, list(R)))
    if d['b'] >= umbral:
        T['con (2)'] += 1
        if r['estado'] == 'sin_fp':
            T['contra'] += 1
            if len(T['ejemplos']) < 5:
                T['ejemplos'].append(('sin f_p con (2)', K, k, list(R)))


if __name__ == "__main__":
    T = dict(datos=0, violaciones=0, contra=0, estados={}, estadosD={}, chequeos={}, ejemplos=[])
    T['con (2)'] = 0
    rng = random.Random(5)
    if sys.argv[1] == 'exh':
        for k in range(2, 7):
            for J in range(1, k):
                for K in range(J + 2, J + 5):
                    tope = 2 * k + 3
                    if J > 3:
                        continue
                    for R in itertools.product(range(0, tope + 1), repeat=J):
                        if not any(R):
                            continue
                        prueba(K, k, R, T, rng)
        print("exhaustivo: k <= 6, J <= 3, K <= J + 4, necesidades entre 0 y 2k + 3")
    else:
        semilla, cant = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(semilla)
        for _ in range(cant):
            k = rng.randint(2, 45)
            J = rng.randint(1, k - 1)
            K = J + 2 + rng.choice([0, 0, 0, 1, 2, 6, 15])
            A = K * k + comb(k, 2)
            forma = rng.random()
            if forma < 0.25:           # decreciente y convexa, como las de rectas
                inc = sorted((rng.randint(1, 12) for _ in range(J)), reverse=True)
                R, t = [], 0
                for x in reversed(inc):
                    t += x
                    R.append(t)
                R.reverse()
            elif forma < 0.5:          # decreciente cualquiera
                R = sorted((rng.randint(0, 4 * k) for _ in range(J)), reverse=True)
            elif forma < 0.75:         # sin orden
                R = [rng.randint(0, 3 * k) for _ in range(J)]
            else:                      # con ceros y picos
                R = [rng.choice([0, 0, 1, k - 1, k, k + 1, 2 * k, 5 * k]) for _ in range(J)]
            if not any(R):
                R[0] = 1
            # escala para quedar cerca del area
            peso = 2 * R[0] + sum(R[1:])
            if rng.random() < 0.6 and peso > 0:
                f = (A * rng.uniform(0.6, 1.05)) / peso
                R = [int(x * f) for x in R]
                if not any(R):
                    R[0] = 1
            prueba(K, k, R, T, rng)
        print("al azar: semilla %d" % semilla)
    print("vectores de necesidades: %d | con (2): %d | violaciones mecanicas: %d | sin f_p con (2): %d"
          % (T['datos'], T['con (2)'], T['violaciones'], T['contra']))
    print("estados:", dict(sorted(T['estados'].items())))
    print("estados de D original:", dict(sorted(T['estadosD'].items())))
    for e in T['ejemplos']:
        print("  EJEMPLO:", e)
    for a in ('ronda fallida', 'cota por reserva', 'reservas intermedias', 'salida con desperdicio',
              'ronda elegida', 'cargos posteriores', 'min holgura cota por reserva',
              'min holgura demanda en ronda fallida', "min holgura W + X'"):
        print("  %-40s %s" % (a, T['chequeos'].get(a)))
