"""Dos cadenas. Control de perfiles y ejemplos independientes de todas las caras."""
from itertools import accumulate, product
from math import comb


def coste(perfil):
    return sum(2 * i - 3 for i in perfil)


def perfiles(s):
    # Enumerar composiciones mediante cortes, y refinamientos por inclusión.
    dic = {}
    for mask in range(1 << (s - 1)):
        cortes = [0] + [i + 1 for i in range(s - 1) if mask & (1 << i)] + [s]
        dic[mask] = tuple(sorted(b - a for a, b in zip(cortes, cortes[1:]) if b - a > 1))
    tipos = set(dic.values())
    refina = {q: set() for q in tipos}
    for a, p in dic.items():
        for b, q in dic.items():
            if a | b == b:
                refina[p].add(q)
    # Todos los perfiles. Por separado, una cadena y una fila libre.
    total = {()}
    cadena = {((), p) for p in tipos}
    for u in range(1, 11):
        total = {tuple(sorted(x + y)) for x in total for y in tipos
                 if coste(x) + coste(y) <= 2 * s}
        if u >= 3:
            cierre = {tuple(sorted(x + y)) for x, _ in cadena for y in tipos
                      if coste(x) + coste(y) <= 2 * s}
            assert cierre == total
            yield len(total)
        cadena = {(tuple(sorted(x + p)), q) for x, p in cadena if coste(x) + coste(p) <= 2 * s
                  for q in refina[p]}


def divisores(maximos, r):
    h = []
    for i in range(r, -1, -1):
        assert all(min(x) >= 0 and sum(x) == i for x in maximos)
        h.append(len(maximos))
        maximos = {(a - 1, b, c) for a, b, c in maximos if a} | {
            (a, b - 1, c) for a, b, c in maximos if b} | {
            (a, b, c - 1) for a, b, c in maximos if c}
    return h[::-1]


def muestra(s, g, x, y, libres, prohibidos, a, b):
    # x, y dan las filas de cada cadena. Se omiten los unos finales.
    d = g + s
    u = len(x) + len(y)
    n = u * a + d * b
    r = n - 3
    partes = [p + (1,) * (s - sum(p)) for p in x + y]
    assert all(sum(p) == s for p in partes)
    assert sum(coste(tuple(k for k in p if k > 1)) for p in partes) + 2 * sum(
        k - 2 for k in libres) <= 2 * s
    rectas = [u * a + g * b] + [a + b * k for p in partes for k in p]
    pares = comb(d, 2) - comb(g, 2) - sum(comb(k, 2) for p in partes for k in p)
    pares -= sum(comb(k, 2) for k in libres)
    assert pares >= 0
    rectas += [b * k for k in libres] + [2 * b] * pares
    # Numerador hasta el rango, incluidos los términos de puntos de pesos grandes.
    rc = sum(map(len, partes))
    ro = g + sum(k for p in partes for k in p) + sum(libres) + 2 * pares - d
    h = [comb(2 + i, 2) - sum(comb(max(0, i + 2 - n + k), 2) for k in rectas)
         + rc * comb(max(0, i + 2 - n + a), 2)
         + ro * comb(max(0, i + 2 - n + b), 2) for i in range(r + 1)]
    # Solo se generan maximales para luego tomar todos sus divisores.
    maximos = set()
    for i in range(d - 2):
        for j in range(d - 2 - i):
            k = d - 3 - i - j
            if not any(i >= p and j >= q and k >= v for p, q, v in prohibidos):
                maximos.add((b * (i + 1) - 1, b * (j + 1) - 1, b * (k + 1) - 1))
    for t, p in enumerate(partes):
        eje = int(t >= len(x))
        maximos = {(i + a * (1 - eje), j + a * eje, k) for i, j, k in maximos}
        for c in accumulate((g * b + t * a,) + tuple(b * k for k in p[:-1])):
            if c:
                z = d * b + t * a - c - 1
                maximos.add((c - 1, a - 1, z) if eje else (a - 1, c - 1, z))
    assert divisores(maximos, r) == h


total = 0
for s in range(1, 11):
    lista = list(perfiles(s))
    total += sum(lista)
    print('s', s, 'perfiles para u de 3 a 10', lista)
print('total', total)
for a, b in product((1, 2, 4, 7), (1, 2, 3, 5)):
    # Núcleo vacío, cono compartido, dos caras tras un traslado y desbordes.
    muestra(1, 0, [(), ()], [(), (), ()], [], [], a, b)
    muestra(5, 3, [(3,), (2,), ()], [(3,), ()], [], [(0, 0, 5), (0, 3, 2), (3, 0, 2)], a, b)
    muestra(6, 0, [(1, 1, 1, 3), (1, 1, 1, 3)], [(3, 3), ()], [], [(0, 0, 3), (0, 3, 0), (3, 0, 0), (1, 2, 0)], a, b)
    muestra(7, 0, [(3,), ()], [(1, 1, 1, 1, 3), ()], [3] * 4,
            [(0, 0, 4), (4, 0, 0)] + [(j, 4 - j, 0) for j in range(4)], a, b)
    muestra(7, 0, [(), ()], [(), ()], [3] * 7,
            [(0, 0, 4), (2, 0, 2)] + [(j, 4 - j, 0) for j in range(5)], a, b)
    muestra(7, 1, [(), ()], [(), ()], [3] * 7,
            [(0, 0, 5)] + [(j, 5 - j, 0) for j in range(6)], a, b)
print('Comprobaciones de todos los divisores', 6 * 16)
