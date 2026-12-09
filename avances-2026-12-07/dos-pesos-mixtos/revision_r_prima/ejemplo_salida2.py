"""Ejemplos del control (a): m par, x_q + delta_q <= 1 y salida 2 antes de la quita.

Fuera de las hipótesis del Lema S, que pide m impar.
Uso: python3 ejemplo_salida2.py N m
"""
import sys
import itertools
from controles import cajas_par
from rp_lib import resolver_pmas, armar, estado_info

N, m = int(sys.argv[1]), int(sys.argv[2])
vistos = 0
for comb in itertools.combinations_with_replacement(cajas_par(m), N):
    K = sum(q[0] for q in comb)
    Hs = sum(q[1] for q in comb)
    Vp = sum(q[2] for q in comb)
    if K % 2 or Hs % 2 or Hs + Vp == 0:
        continue
    perfil = list(comb)
    reg = {}
    sol, d = resolver_pmas(N, m, perfil, 'no_dador', reg)
    if d['sal_antes'] >= 2:
        est, _ = armar(m, perfil)
        inf = estado_info(m, est)
        print('perfil', perfil)
        print('   estados tras el Paso 2', [(e, i['tipo'], i['x'], i['out']) for e, i in zip(est, inf)])
        print('   tipos finales', d['tipos_fin'], '| salida antes de la quita', d['sal_antes'],
              '| última', d['ult_antes'], '| registro', reg)
        vistos += 1
        if vistos >= 3:
            break
