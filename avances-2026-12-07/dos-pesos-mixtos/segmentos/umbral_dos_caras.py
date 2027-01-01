"""Dos caras entre 200 y 4095 puntos. Solo enteros.

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.
Uso: python3 umbral_dos_caras.py
"""
from collections import Counter
from math import isqrt

from umbral_cara import admite


def piso(v, j):
    return v - 2 - j * (j + 1)


def minimo_L(v, K, d):
    """Desde este L hay margen con d pisos de tantos doses como sea posible."""
    k = piso(v, d) - K
    ganancia = sum(piso(v, j) // 2 - 1 for j in range(1, d + 1))
    return 2 * v - 2 + k // 2 + (K - 1) * (K - 2) // 2 - ganancia


def testigo(v, K, A, U, d, variable):
    """Un mismo testigo para el intervalo A <= L <= U."""
    k = piso(v, d) - K
    if k < 2 * K:
        return False
    margen = A - 2 * v + 2
    for j in range(1, d + 1):
        W = piso(v, j)
        for h in range(W // 2, -1 if variable else W // 2 - 1, -1):
            # Este piso usa W-h partes de tamaño 2j y h de tamaño 2j+1.
            # Cada piso posterior usa una parte más de ambos tamaños.
            def cubre(i, uso):
                pedido = uso + d - j + max(1, (k + i - 1) // (i + 1))
                return not admite(v, K, K - 2, U, i, pedido - 1)

            if W - h >= 2 and cubre(2 * j, W - h) and cubre(2 * j + 1, h):
                margen += h - 1
                break
        else:
            return False
    return margen >= k // 2 + (K - 1) * (K - 2) // 2


def main():
    cuenta = Counter()
    for v in range(200, 4096):
        for K in range(3, isqrt(12 * v) + 1):
            q = v - K
            P = K * (K - 1)
            A = max(v, (v * (v - 1) + P - 1) // P, 1 + (K * K * q + v - 2) // (v - 1))
            U = min(5 * v - 1, minimo_L(v, K, 0) - 1)
            for d in range(1, 5):
                if A > U:
                    break
                lo = max(A, minimo_L(v, K, d))
                if lo <= U:
                    if testigo(v, K, lo, U, d, False):
                        cuenta['intervalo', d] += 1
                    else:
                        for L in range(lo, U + 1):
                            for e in range(d, 5):
                                if testigo(v, K, L, L, e, True):
                                    cuenta['individual', e] += 1
                                    break
                            else:
                                raise ValueError((v, K, L))
                U = lo - 1
            if A <= U:
                raise ValueError((v, K, A, U))
    for clase, n in sorted(cuenta.items()):
        print(*clase, n)
    print('Sin cubrir', 0)


if __name__ == '__main__':
    main()
