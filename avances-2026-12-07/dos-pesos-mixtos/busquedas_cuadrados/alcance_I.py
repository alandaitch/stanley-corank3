"""Mide el alcance del Teorema I sobre el modelo por punto.

Recorre los vectores (n, m, H, C, V, V3) con 3 <= n <= 8, 3 <= m <= 10,
C >= 1, V3 >= 1 y holgura nm - 4C - 3V3 - 2H - 2V <= 1.
Filtra con barrido.factible (modelo por punto, sin espacio lineal).
Cuenta los vectores con K >= C (forma fina, reparto voraz del programa)
y los que cumplen la hipótesis del corolario.
Imprime por n: total, forma fina y corolario. Luego la suma.

8 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch.
Ningún humano revisó este código.
"""
import os
import sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..'))
from barrido import factible  # noqa: E402
from control_cuadrados_uno_tres import disposicion_B, conversiones_disponibles  # noqa: E402

dmax = 1
tot = Counter()
cub = Counter()
corol = Counter()
for n in range(3, 9):
    for m in range(3, 11):
        for C in range(1, n * m // 4 + 1):
            for V3 in range(1, n * (m // 3) + 1):
                for H in range(0, m * (n // 2) + 1):
                    resto = n * m - 4 * C - 3 * V3 - 2 * H
                    if resto < 0:
                        break
                    for V in range(max(0, (resto - dmax + 1) // 2), resto // 2 + 1):
                        if not factible(n, m, H, C, V, V3):
                            continue
                        tot[n] += 1
                        r, ew, c, v, rama = disposicion_B(n, m, H + 2 * C, V3, V)
                        if conversiones_disponibles(r, ew, n // 2) >= C:
                            cub[n] += 1
                        if H >= 2 * (n // 2) + 2 * (n % 2):
                            corol[n] += 1
for n in sorted(tot):
    print(n, tot[n], cub[n], corol[n])
print("total", sum(tot.values()), sum(cub.values()), sum(corol.values()))
