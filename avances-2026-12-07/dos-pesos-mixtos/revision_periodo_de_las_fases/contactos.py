"""Comprobación de contactos en PTFX1 con tres fases absolutas."""
from collections import Counter
from itertools import product
from math import gcd


def escribir(v, c, i, u, signo):
    j = u % c
    if 2 * j != c and j:
        v[i, min(j, c - j)] += signo * (1 if 2 * j < c else -1)


def camino(c, medio, t, fases, pasos):
    fases = list(fases)
    cuenta = Counter()
    for i, etiqueta in pasos:
        ancho = (medio, t)[i]
        m = (fases[i] - fases[i + 1] - ancho * etiqueta) % c
        if m == 0:
            continue
        if i == 0:
            altura = 1 + (fases[2] - fases[1] - 1) % c
            n = (medio - m + c - 1) // c
            assert altura + t >= m + n * c
        escribir(cuenta, c, i, m, 1)
        fases[i] = (fases[i] - m) % c
        fases[i + 1] = (fases[i + 1] + m) % c
    return tuple(fases), cuenta


def conmutador(c, k, r, y, n):
    p, t = c + 1, c + k
    l = n * k
    fases = ((1 + r) % c, 0, y % c)
    a = [(0, 1), (0, 0)]
    b = [(1, 1), (1, 0)] * n
    dos = a + b + a[::-1] + b[::-1]
    previsto = Counter()
    for u, signo in ((r, 1), (r + l, -1)):
        escribir(previsto, c, 0, u, signo)
        escribir(previsto, c, 0, u - 1, -signo)
    for j in range(n):
        for u, signo in ((y - 1, 1), (y, -1)):
            escribir(previsto, c, 1, u + (2*j + 2) * k, signo)
            escribir(previsto, c, 1, u + (2*j + 1) * k, -signo)
    for camino_actual, signo in ((dos, 1), (dos[::-1], -1)):
        final, cuenta = camino(c, p, t, fases, camino_actual)
        assert final == fases
        for llave in set(cuenta) | set(previsto):
            assert cuenta[llave] == signo * previsto[llave]


def trenza(c, k, r, medio):
    fases = (r + k, k, 0)
    final, cuenta = camino(c, medio, c + k, fases, [(0, 0), (1, 0)] * 3)
    assert final == fases
    previsto = Counter()
    for i, signo in ((0, 1), (1, -1)):
        escribir(previsto, c, i, r, signo)
        escribir(previsto, c, i, k, signo)
        escribir(previsto, c, i, r + k, -signo)
    assert cuenta == previsto


def repeticiones(c, k, d):
    return next(i for i in range(1, c + 1) if (k * i - d) % c == 0)


if __name__ == '__main__':
    pruebas = trenzas = 0
    for c in range(2, 21):
        for k in range(2, 2 * c + 2):
            d = gcd(c, k)
            for r in range(c):
                conmutador(c, k, r, r - k, 1)
                pruebas += 1
                if d < k:
                    n = repeticiones(c, k, d)
                    for e in (d, d + 1):
                        conmutador(c, k, r, r - e, n)
                        pruebas += 1
                elif k < c and 2 <= r <= k:
                    conmutador(c, k, r, r - k - 1, 1)
                    pruebas += 1
            if d == k < c:
                for r, medio in product(range(k, c - 2 * k + 1),
                                        range(c + 1, c + k + 1)):
                    trenza(c, k, r, medio)
                    trenzas += 1
    print('Conmutadores en dos sentidos', pruebas)
    print('Trenzas', trenzas)
