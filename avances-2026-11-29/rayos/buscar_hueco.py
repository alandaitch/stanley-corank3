"""Busca los menores ejemplos de la familia construida fuera de todos los criterios probados.

Orden de los criterios: pegado (L0 maxima), exterior (Corolario 22), (B), cadena forzada (Teorema 24), (B') (Teorema 26).

Recorre g primo y todos los pares c1 >= c2 >= 2 con c1 + c2 <= g - 2 (dos exteriores aisladas).
Uso: python3 buscar_hueco.py gmax
"""
import sys
from collections import Counter

import rayos as R
import hueco
from exp_forzada import clasificar, perfil_de

gmax = int(sys.argv[1])
cuenta = Counter()
fuera = []
for g in (7, 11, 13, 17, 19, 23, 29, 31):
    if g > gmax:
        break
    for c2 in range(2, (g - 2) // 2 + 1):
        for c1 in range(c2, g - 1 - c2):
            m, rectas = hueco.construir_doble(g, c1, c2=c2)
            rayos, exts = perfil_de(rectas, 0)
            B, P1, P2, qh, qc = clasificar(rayos, exts)
            T = R.tablero_rayos(rayos[0], rayos[1:], exts) is not None
            B1 = R.presupuesto_ronda1(rayos[0], rayos[1:], exts)
            clave = "pegado" if P1 else "exterior" if P2 else "(B)" if B else "forzada" if qh is not None else "(B')" if B1 else "ninguno"
            cuenta[clave] += 1
            assert T, "el algoritmo T falla"
            if clave == "ninguno":
                fuera.append((m, g, c1, c2, qc))
    print("g <= %d | primer criterio que vale: %s" % (g, dict(sorted(cuenta.items()))), flush=True)
for x in sorted(fuera)[:10]:
    print("   fuera de todos los criterios: %d puntos, g=%d c1=%d c2=%d; la cadena forzada termina con q=%s" % x)
