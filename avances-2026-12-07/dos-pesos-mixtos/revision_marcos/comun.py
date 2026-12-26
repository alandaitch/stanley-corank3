"""Apoyo de la revisión de la §3.6 de CONO.md. Importa el código de ../segmentos."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))

import mezcla as mz          # noqa: E402
import induccion as ind      # noqa: E402


def carga(v):
    n, m, H3, C, H, V = v
    return 3 * H3 + 4 * C + 2 * H + 2 * V


def holgura(v):
    return v[0] * v[1] - carga(v)


def o(n):
    """Mayor entero <= n/3 con la paridad de n (INDUCCION, Lema 6)."""
    x = n // 3
    return x if x % 2 == n % 2 else x - 1


def en_X(v):
    n, m, H3, C, H, V = v
    return carga(v) == n * m and V == 0 and H3 > m * o(n)


def familia_D(m):
    """D_m por fuerza bruta: recorre H y V >= 0. No usa la fórmula del borrador."""
    n = 2 * m + 1
    out = []
    for V in range(0, n * m):
        for H in range(0, n * m):
            v = (n, m, 1, 1, H, V)
            s = holgura(v)
            if s >= 0 and s + 2 * V <= m - 4:
                out.append(v)
    return out


def controla(v, filas):
    """(R1) a (R5), (R3') y el conteo, con mezcla.verifica_grilla. Sin z3."""
    n, m = v[0], v[1]
    S = {j for j in range(n) if filas[m - 1][j] == 4}
    K = {j for j in range(n) if filas[m - 1][j] == 2 and j <= n - 3}
    mz.verifica_conteo(mz.verifica_grilla(n, m, filas, S, K), v)
    return True
