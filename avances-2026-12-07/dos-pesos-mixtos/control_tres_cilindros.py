"""Verificación de los tres numeradores de TRCI1."""
from collections import Counter
from fractions import Fraction


def patrones(c, u):
    W = 3*c
    yield W, [(W, 0), (W, c+u), (W-u, 2*c+u), (2*c+u, c),
              (2*c, 2*c), (2*c, u)], [
        (0, 6), (c, -10), (W, 4), (c+u, 1), (2*c-u, 1), (2*c+u, -1), (W-u, -1)]
    yield W-u, [(W, 0), (W-u, c), (2*c, c-u), (2*c-u, 2*c-u), (c, c)], [
        (0, 5), (c, -7), (2*c, -3), (W, 2), (c+u, 1), (2*c-u, 1),
        (W-u, 2), (2*c-2*u, -1)]
    yield W, [(W, 0), (W, c), (W-u, 2*c), (2*c, 2*c-u),
              (2*c-u, W-u), (c, c-u)], [
        (0, 6), (c, -8), (2*c, -2), (W, 1), (2*c-u, -1), (2*c+u, 3),
        (W-u, 2), (c+2*u, -1)]


def verificar(c, u):
    cajas = 0
    for H, marcas, formula in patrones(c, u):
        assert len(set(marcas)) == len(marcas)
        assert all(c <= x <= 3*c and 0 <= y < H for x, y in marcas)
        X = sorted({0, 3*c} | {x for x, y in marcas})
        Y = sorted({0, H} | {y for x, y in marcas})
        totales = Counter()
        for x0, x in zip(X, X[1:]):
            for y0, y in zip(Y, Y[1:]):
                p = min(i+j+H*(j < y) for i, j in marcas if i >= x)
                assert p >= x+y and p-x0-y0 <= 3*c
                totales[p-x-y] += 1
                totales[p-x0-y] -= 1
                totales[p-x-y0] -= 1
                totales[p-x0-y0] += 1
                cajas += 1
        for i, v in formula:
            totales[i] -= v
        assert not any(totales.values()), (c, u, H, totales)
    return cajas


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    puntos = sorted({Fraction(i, j) for j in range(1, 11) for i in range(1+j//2)})
    interiores = [(x+y)/2 for x, y in zip(puntos, puntos[1:])]
    pruebas = sorted(puntos[1:]+interiores)
    cajas = sum(verificar(p.denominator, p.numerator) for p in pruebas)
    print('Extremos positivos', len(puntos)-1, 'intervalos', len(interiores))
    print('Razones', *(str(p) for p in pruebas))
    print('Cilindros', 3*len(pruebas), 'cajas', cajas)
    print('Sin diferencias.')
