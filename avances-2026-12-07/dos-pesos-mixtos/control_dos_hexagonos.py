"""Verificación finita de la sustitución en DOS_HEXAGONOS.md."""
from collections import Counter
from itertools import product
from math import comb


def suma(a, b):
    return tuple(x + y for x, y in zip(a, b))


def doble(a):
    return tuple(2 * x for x in a)


def triangulo(n, inicio):
    return {(i, j, n - i - j) for i in range(inicio, n - 2 * inicio + 1)
            for j in range(inicio, n - i - inicio + 1)}


def divisores(sitios):
    grados = Counter(map(sum, set().union(*(set(product(*map(range, p))) for p in sitios))))
    return [grados[d] for d in range(max(grados) + 1)]


def con_sombra(sitios, d):
    capa = sitios
    h = []
    for i in range(d, -1, -1):
        assert all(sum(p) == i + 3 and min(p) >= 1 for p in capa)
        h.append(len(capa))
        capa = {tuple(v - int(j == k) for j, v in enumerate(p))
                for p in capa for k in range(3) if p[k] > 1}
    return h[::-1]


def dilatacion(h):
    res = [0] * (2 * len(h) + 2)
    for i, v in enumerate(h):
        for j in range(4):
            res[2 * i + j] += v * comb(3, j)
    return res


fijos = {(1, 1, 6), (1, 2, 5), (1, 5, 2), (1, 6, 1), (3, 1, 4), (4, 2, 2)}
vuelta = [(1, 3, 4), (1, 4, 3), (2, 4, 2), (3, 3, 2), (4, 3, 1),
          (5, 2, 1), (5, 1, 2), (4, 1, 3), (3, 2, 3), (2, 2, 4)]
centro = (2, 3, 3)
ciclo = {suma(vuelta[i - 1], vuelta[i]): vuelta[i] for i in range(10)}
diagonal = suma(vuelta[3], vuelta[8])
moviles = set(ciclo) | {diagonal}
sitios = set(map(doble, fijos)) | moviles
reparado = fijos | set(vuelta) | {centro}
assert len(sitios) == len(reparado) == 17
vecinos = lambda p: {x for x in triangulo(8, 1)
                      if max(abs(2 * v - w) for v, w in zip(x, p)) < 2}
assert all(len(vecinos(p)) == 2 for p in moviles)
assert set().union(*map(vecinos, moviles)) == set(vuelta)
assert all(destino in vecinos(p) for p, destino in ciclo.items())
assert max(abs(2 * v - w) for v, w in zip(centro, diagonal)) == 2
for z in range(1, 13):
    seccion = [max((y for x, y, w in sitios if x >= i and w >= z), default=0)
               for i in range(1, 13)]
    print(z, *[j for j in seccion if j])
print('Lista original', divisores(sitios))
print('Lista corregida', divisores(reparado))
assert divisores(sitios) == dilatacion(divisores(reparado))
for k in range(7):
    n = 7 * k + 8
    q = comb(k + 2, 2)
    m = 2 * k + 2
    lineas = [(i, m + j, 2 * m + (i + j) % m) for i, j in product(range(m), repeat=2)][:4*q]
    pares = {tuple(t[i] for i in range(3) if i != a) for a in range(3) for t in lineas}
    assert len(pares) == 12 * q and 3 * m <= n
    toda = triangulo(n, 1)
    a = set(map(doble, toda))
    b = toda.copy()
    for t in triangulo(k, 0):
        u = tuple(7 * x for x in t)
        extraer = {suma(u, x) for x in triangulo(8, 1)}
        assert extraer <= b and set(map(doble, extraer)) <= a
        b -= extraer
        a -= set(map(doble, extraer))
        a.update(suma(doble(u), x) for x in sitios)
        b.update(suma(u, x) for x in reparado)
    esperado = [comb(i + 2, 2) for i in range(n - 2)]
    esperado[-1] -= 4 * q
    assert con_sombra(b, n - 3) == esperado
    assert con_sombra(a, 2 * n - 3) == dilatacion(esperado)
    print('k', k, 'puntos', n, 'regiones', q, 'sitios', len(a))
