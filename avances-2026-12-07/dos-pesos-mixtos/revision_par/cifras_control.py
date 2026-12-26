"""Punto 7: reproduce los dos conteos del control de la codificación (TEOREMA_PAR, §2).

Cuenta las elecciones (F, Z*) y los vectores a1 o a2 con los rangos que describe la nota.
Los rangos de los bucles siguen la lectura más directa del texto:
- hipótesis: s de 0 a C, h de 0 a H, nu en {0, 2}, toda F;
- candidatos: V en {0, 1} y V3 >= max(1, M), con Delta >= 0, sin (H1) ni (H2).
"""
from lib_par import holgura, caso, todas_F


def elecciones():
    tot = 0
    for n in (5, 7):
        for m in (4, 8, 10):
            for C in range(1, 7):
                for H in range(0, 7):
                    for V in range(0, 3):
                        for V3 in range(1, 10):
                            if not 0 <= holgura(n, m, H, C, V, V3) <= 2:
                                continue
                            for alto in (m - 2, m):
                                tot += len(list(todas_F(alto))) * (C + 1) * (H + 1) * 2
    return tot


def vectores_a():
    tot = 0
    for n in (5, 7, 9):
        for m in range(4, 17, 2):
            M = m // 3
            for C in range(1, n * m // 4 + 1):
                for H in range(0, (n * m - 4 * C) // 2 + 1):
                    for V in (0, 1):
                        for V3 in range(max(1, M), (n * m - 4 * C - 2 * H - 2 * V) // 3 + 1):
                            if caso(n, m, H, C, V, V3):
                                tot += 1
    return tot


print('elecciones (F, Z*):', elecciones())
print('vectores a1 o a2 con n <= 9 y m <= 16, sin (H1) ni (H2):', vectores_a())
