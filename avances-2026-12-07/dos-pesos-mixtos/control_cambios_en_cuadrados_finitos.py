"""Ensayos de CAMBIOS_EN_CUADRADOS_FINITOS. Python 3.10+, sin -O."""

from collections import Counter
from math import lcm


def hist(a, w, marcas, exterior=False):
    """Contar las edades por propagación en filas binarias."""
    alto = len(marcas)
    total = (1 << w)-1
    v = marcas[:]
    assert all(x & total == x for x in v)
    alcanzadas = v[:]
    h = Counter({0: sum(x.bit_count() for x in v)})
    for j in range(1, 2*a-1):
        actuales = []
        for i, x in enumerate(v):
            z = x >> 1
            if i+1 < alto:
                z |= v[i+1]
            if exterior and j == 1:
                z |= total if i+1 == alto else 1 << (w-1)
            z &= ~alcanzadas[i]
            alcanzadas[i] |= z
            actuales.append(z)
        v = actuales
        h[j] = sum(x.bit_count() for x in v)
    assert all(x == total for x in alcanzadas)
    if not exterior:
        assert all(h[j] == (j+1)*h[0] for j in range(a))
    return h


def ocho(a):
    w, n = 2*a+1, 4*a-1
    marcas = [0]*n
    for x, ys in [(a-1, (a-1, 3*a-2, 4*a-2)), (a, (2*a-2,)),
                  (2*a-1, (3*a-1,)), (2*a, (a-1, 2*a-1, 4*a-2))]:
        for y in ys:
            marcas[y] |= 1 << x
    h = hist(a, w, marcas)
    assert h[0] == 8
    assert a*a*h[0]-w*n == 1-2*a
    assert 1-2*a - 2*(2*a*a-(a+1)*(2*a-1)) == -1


def banda(a, marcas, x, w, y, r):
    """Repetir en horizontal bloques de ancho a+r."""
    assert w % (a+r) == 0
    mascara = sum(1 << k for k in range(x+a-1, x+w, a+r))
    marcas[y+a-1] |= mascara
    if r:
        marcas[y+2*a-r-1] |= mascara << r


def regular(a, marcas, x, w, y, fin):
    assert (fin-y) % a == 0
    for z in range(y, fin, a):
        banda(a, marcas, x, w, z, 0)


def cubrir(a, marcas, x, w, y, fin):
    """Cubrir la zona fija con filas de altura a o 2a−1."""
    while (fin-y) % a:
        assert fin-y >= 2*a-1
        banda(a, marcas, x, w, y, 1)
        y += 2*a-1
    regular(a, marcas, x, w, y, fin)


def montaje(a, d, epsilon):
    u = 2*a*(a+1)
    v = lcm(u, a+d)
    p = max(2*u + v, 6*u)
    w = p-u-v
    b = p//2
    h = 2*a-d
    m = [0]*p

    # Izquierda.
    cubrir(a, m, 0, u, 0, b-6*a)
    regular(a, m, 0, u, b-6*a, b)
    banda(a, m, 0, u, b, 1)
    regular(a, m, 0, u, b+2*a-1, b+8*a-1)
    cubrir(a, m, 0, u, b+8*a-1, p)

    # Centro.
    fijo = b+1-h-6*a
    movil = b+1-h-epsilon
    cubrir(a, m, u, v, 0, fijo)
    regular(a, m, u, v, fijo, movil)
    banda(a, m, u, v, movil, d)
    regular(a, m, u, v, movil+h, b+1+6*a)
    cubrir(a, m, u, v, b+1+6*a, p)

    # Derecha.
    cubrir(a, m, u+v, w, 0, b+1-6*a)
    regular(a, m, u+v, w, b+1-6*a, b+1+6*a)
    cubrir(a, m, u+v, w, b+1+6*a, p)
    return m


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    for a in range(2, 71):
        ocho(a)
    print("Rectángulos de ocho marcas para a de dos a 70.")
    n = area = 0
    for a in range(3, 13):
        for d in range(1, a-1):
            u = montaje(a, d, 0)
            v = montaje(a, d, a)
            p = len(u)
            for exterior in [False, True]:
                x = hist(a, p, u, exterior)
                y = hist(a, p, v, exterior)
                x.subtract(y)
                assert x == Counter({a+d:1, a:-1}), (a, d, x)
            n += 1
            area += 2*p*p
    print("Transferencias en pares de cuadrados", n)
    print("Área total de los cuadrados", area)
    print("Ensayos con todas las marcas exteriores", n)
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
