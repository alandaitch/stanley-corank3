"""Conteo de HI con enteros y determinante de Gram. Ningún humano revisó este texto."""
from math import comb, factorial, prod, isqrt
import signal


def det_gram(n, q):
    # Las filas de B corresponden a z=1,...,q+n-2. Se forma la matriz entera
    # B transpuesta por B. Sus menores principales son positivos por rango pleno.
    k = n - 1
    columnas = [[comb(z, j) for z in range(q+k-1)] for j in range(k)]
    M = [[sum(a*b for a, b in zip(c, d)) for d in columnas] for c in columnas]
    # Eliminación sin fracciones. Divisiones exactas por el pivote anterior.
    ant = 1
    for j in range(k-1):
        p = M[j][j]
        assert p > 0
        for h in range(j+1, k):
            for i in range(h, k):
                a, b = divmod(p*M[h][i] - M[h][j]*M[j][i], ant)
                assert b == 0
                M[h][i] = M[i][h] = a
        ant = p
    return M[-1][-1]


def control(n, q):
    assert n % 2 == 0 and q > 2*(n-2)
    k = n-1
    inferior = prod((q-2*r)**(n//2) for r in range(k))
    gram = det_gram(n, q)
    # Se admiten todas las filas superiores débiles y todos los órdenes.
    factor = factorial(n)*factorial(q)*prod(factorial(m) for m in range(1, k+1))
    cuadrado = factor**2 * comb(q+k-1, k) * gram
    assert inferior**2 > cuadrado
    print('n, q =', n, q)
    print('Bits del determinante exacto de Gram =', gram.bit_length())
    print('Piso del cociente entre cotas =', isqrt(inferior**2 // cuadrado))


if __name__ == '__main__':
    signal.alarm(30)
    control(54, 186)
