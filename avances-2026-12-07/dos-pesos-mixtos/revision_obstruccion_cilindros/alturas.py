"""Compruebe los ejemplos mediante alturas y la serie exacta del exceso."""
from collections import Counter
from itertools import product
from math import comb


def histograma(exponentes):
    r, = set(map(sum, exponentes))
    tabla = [[0]*(r+2) for _ in range(r+2)]
    for x, y, z in exponentes:
        assert min(x, y, z) >= 0
        tabla[y][z] = max(tabla[y][z], x+1)
    diferencia = [0]*(r+2)
    for y in range(r, -1, -1):
        for z in range(r-y, -1, -1):
            alto = max(tabla[y][z], tabla[y+1][z], tabla[y][z+1])
            tabla[y][z] = alto
            diferencia[y+z] += 1
            diferencia[y+z+alto] -= 1
    for i in range(1, r+2):
        diferencia[i] += diferencia[i-1]
    assert diferencia[-1] == 0
    return diferencia[:-1]


def cubiertas(a):
    m = 4*a
    d = m-1
    niveles = [(x, y, d-x-y) for x in range(d+1) for y in range(d-x+1)]
    etiquetas = Counter('x' if y <= a else 'y' for x, y, z in niveles)
    assert etiquetas['x'] == comb(m+1, 2)-comb(3*a, 2)
    assert etiquetas['y'] == comb(3*a, 2)
    for limite in ((2, 0, 0), (1, 1, 0), (1, 0, 1)):
        region = [p for p in niveles if all(x >= y for x, y in zip(p, limite))]
        assert len(region) == comb(m-1, 2)
        assert len(region)-max(etiquetas.values()) >= 2*a*a


def probar(a, f):
    m = 4*a
    d = m-1
    r = f+d-1
    primero = [(r-z, 0, z) for z in range(d+1)]
    primero += [(f-1, j, d-j) for j in range(1, a+1)]
    primero += [(i, f+a, d-a-1-i) for i in range(d-a)]
    segundo = [(0, j, r-j) for j in range(d+1)]
    segundo += [(i, d-i, f-1) for i in range(1, d+1)]
    formal = [0]*(r+1)
    for j, i in product(range(f), range(m)):
        formal[j+i] += i+1
    for i in range(m-1):
        formal[f+i] += i+1
    assert histograma(segundo) == formal
    obtenido = histograma(primero)
    exceso = [u-v for u, v in zip(obtenido, formal)]
    formula = [0]*(r+1)
    for j, i in product(range(a), range(3*a-1-f)):
        formula[f+1+j+i] += i+1
    assert exceso == formula
    assert bool(sum(exceso)) == (f < 3*a-1)
    assert sum(exceso) == a*comb(max(0, 3*a-f), 2)
    return sum(formal)+sum(obtenido), int(any(exceso))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    conteo = Counter()
    for a in range(5, 16):
        cubiertas(a)
        for f in range(1, 8*a+1):
            total, falla = probar(a, f)
            conteo['ideales'] += 2
            conteo['celdas'] += total
            conteo['excesos'] += falla
    for k, v in conteo.items():
        print(k, v)
