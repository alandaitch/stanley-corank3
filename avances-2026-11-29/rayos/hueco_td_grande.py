"""Barrido dirigido de la familia TD(s, g) con dos exteriores aisladas, para g grande.

Busca espacios fuera de todos los criterios probados. Uso: python3 hueco_td_grande.py
"""
from collections import Counter

import rayos as R
import hueco_td as HT

fuera = []
total = 0
for g in (23, 29, 31, 37):
    for s in range(max(4, g // 3), (3 * g) // 4 + 1, 2):
        for c2 in (2, 3, 5):
            for c1 in sorted({g - s - c2, (g - s - c2) * 3 // 4, (g - s) // 2}):
                if c1 < c2 or c1 + c2 > g - s:
                    continue
                m, rectas = HT.construir(g, s, c1, c2)
                rayos = tuple(sorted((len(L) - 1 for L in rectas if 0 in L), reverse=True))
                exts = tuple(sorted((len(L) for L in rectas if 0 not in L), reverse=True))
                cr = HT.criterios(rayos, exts)
                T = R.tablero_rayos(rayos[0], rayos[1:], exts) is not None
                total += 1
                if not cr:
                    fuera.append((m, g, s, c1, c2, T))
    print("g <= %d | probados %d | fuera de todos los criterios: %d" % (g, total, len(fuera)), flush=True)
for x in sorted(fuera)[:8]:
    print("   fuera: %d puntos, g=%d s=%d c1=%d c2=%d | algoritmo T termina: %s" % x)
