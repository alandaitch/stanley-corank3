#!/usr/bin/env python3
"""Perfiles numericos de disenos 2-(v, m, 1) y de planos. Revisor adversario.

Solo usa los parametros. No construye la incidencia. Corre D' con instrumentos.
Uso: python3 disenos.py VMAX QMAX
"""
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..', '..'))
sys.path.insert(0, AQUI)
sys.path.append(RAIZ)

import dprima as D                        # noqa: E402
from virtual_labels import check_labels   # noqa: E402

t0 = time.time()
vmax, qmax = int(sys.argv[1]), int(sys.argv[2])
casos = []
m = 3
while m * m - m + 1 <= vmax:
    for v in range(m * m - m + 1, vmax + 1):
        if (v - 1) % (m - 1) == 0 and (v * (v - 1)) % (m * (m - 1)) == 0:
            lineas = v * (v - 1) // (m * (m - 1))
            casos.append(('diseno', m, v - m, [m - 1] * (lineas - 1)))
    m += 1
for q in range(3, qmax + 1):
    casos.append(('plano proyectivo', q + 1, q * q, [q] * (q * q + q)))
    casos.append(('plano afin', q, q * q - q, [q - 1] * (q * q + q - 1)))
cu = {}
ok = 0
nmax = 0
for nombre, K, k, big in casos:
    if max(big) < 2:
        continue
    h = D.hipotesis(K, k, big)
    assert h['F1'] and h['F3'] and h['c1'] and h['c2'], (nombre, K, k, h)
    r = D.corre(K, k, big, cuenta=cu)
    assert r['estado'] == 'ok' and not r['notas'], (nombre, K, k)
    assert not D.verifica_cadenas(K, k, big, r['cadenas'])
    check_labels(K + k, K, [x + 1 for x in big], D.etiquetas(r['cadenas']))
    ok += 1
    nmax = max(nmax, K + k)
print("perfiles de disenos con v <= %d y planos de orden <= %d: %d | D' termina bien en todos | mayor n: %d"
      % (vmax, qmax, ok, nmax))
print("chequeos del lema 3 con c >= 1: %d | holgura minima ahi: %s | segundos: %.1f"
      % (cu.get('lema 3 con c>=1', 0), cu.get('min holgura c < beta_(i-1) con c>=1'), time.time() - t0))
