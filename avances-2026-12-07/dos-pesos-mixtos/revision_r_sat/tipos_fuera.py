"""Vectores saturados que DS′ resuelve sin los nueve bloques: ¿qué tienen?

Uso: python3 tipos_fuera.py [NS MMIN MMAX]
Sin argumentos: rangos de la tarea 2. Para cada vector con solución de DS′ (solver exacto propio) y sin orden
exacto de los nueve bloques, cuenta delta, H y el tipo de los pares con déficit de la solución hallada.
"""
from collections import Counter
import nucleo as N
import ds_exacto as D
import sys
from tarea2_construccion import saturados, RANGOS

if len(sys.argv) > 1:
    RANGOS = [(n, m) for n in map(int, sys.argv[1].split(','))
              for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1) if m % 2 == 1]
est = Counter()
for n, m in RANGOS:
    mu = m // 2
    for H, C, V, V3, delta, Dh in saturados(n, m):
        v = (n, m, H, C, V, V3)
        if N.tuplas_exactas(*v):
            continue
        sol = D.resolver_saturado(*v)
        if sol is None:
            continue
        est['vectores'] += 1
        est['delta=%d' % delta] += 1
        est['H=0' if H == 0 else 'H>=1'] += 1
        tipos = set()
        for k in range(n // 2):
            s, h = sol['s'][k], sol['h'][k]
            if s == mu - 2:
                tipos.add('par con s = mu - 2')
            elif s == mu - 1 and h >= 1:
                tipos.add('par con s = mu - 1 y h >= 1')
            elif s == mu - 1:
                tipos.add('par con s = mu - 1 y h = 0')
        if sol['es'] == 0:
            tipos.add('sin cadena (modo %s)' % ('ew' if sol['ew'] else 'plano'))
        est['usa: ' + ', '.join(sorted(tipos))] += 1
for k, x in sorted(est.items()):
    print(k, x)
