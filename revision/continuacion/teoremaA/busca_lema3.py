#!/usr/bin/env python3
"""Busca datos donde falle la conclusion del Lema 3 (nu_(i-1) <= nu_i con nivel i activo).

No pide la identidad de area ni (1) ni (2). Solo pide (F3).
Sirve para ver si el chequeo del Lema 3 puede fallar.
Uso: python3 busca_lema3.py SEMILLA CANTIDAD
"""
import random
import sys
from math import comb

import dprima as D

semilla, cant = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(semilla)
tabla = {}
cu = {}
ejemplos = []
viol = 0
for _ in range(cant):
    k = rng.randint(3, 40)
    J = rng.randint(2, k - 1)
    K = J + 2 + rng.choice([0, 0, 0, 1, 2, 5, 10])
    modo = rng.random()
    if modo < 0.4:
        # pocas rectas largas
        big = [J + 1] * rng.randint(1, 8)
        big += [rng.randint(2, J + 1) for _ in range(rng.randint(0, 6))]
    elif modo < 0.7:
        # perfil casi constante en los niveles profundos
        B = rng.randint(2, 12)
        big = [rng.randint(max(2, J - 2), J + 1) for _ in range(B)] + [J + 1]
        big += [rng.randint(2, max(2, J // 2)) for _ in range(rng.randint(0, 30))]
    else:
        big = [J + 1] + [rng.randint(2, J + 1) for _ in range(rng.randint(1, 40))]
    big.sort(reverse=True)
    h = D.hipotesis(K, k, big)
    try:
        r = D.corre(K, k, big, cuenta=cu)
    except D.Violacion as v:
        viol += 1
        print("VIOLACION", v)
        continue
    clave = (('F1' if h['F1'] else '--'), ('m3' if h['min3'] else '--'), r['estado'], 'lema3' in r['notas'])
    tabla[clave] = tabla.get(clave, 0) + 1
    if 'lema3' in r['notas'] and len(ejemplos) < 10:
        ejemplos.append((K, k, big, r['estado'], D.verifica_cadenas(K, k, big, r['cadenas']) if r['estado'] == 'ok' else None))
print("semilla %d | datos: %d | violaciones mecanicas: %d" % (semilla, cant, viol))
for a, b in sorted(tabla.items()):
    print("  area=%s vida=%s estado=%-9s falla_lema3=%s : %d" % (a + (b,)))
print("holgura minima de c < beta_(i-1):", cu.get('min holgura c < beta_(i-1)'))
print("holgura minima de c < beta_(i-1) con c >= 1:", cu.get('min holgura c < beta_(i-1) con c>=1'))
print("chequeos del lema 3 con c >= 1:", cu.get('lema 3 con c>=1', 0))
for e in ejemplos:
    print("  ejemplo:", e)
