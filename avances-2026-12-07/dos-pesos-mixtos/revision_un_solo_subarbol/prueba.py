"""Control independiente de USS1 y USS4. No requiere bibliotecas externas."""

from functools import cache
from itertools import combinations


def transversal(q, n):
    # Los puntos de cada rayo numeran valores de formas lineales.
    def suma(a, b):
        return a ^ b if q == 4 else (a + b) % q

    def producto(a, b):
        if q != 4:
            return a * b % q
        v = (b if a & 1 else 0) ^ (2 * b if a & 2 else 0)
        return v ^ 7 if v >= 4 else v

    for a in range(q):
        for b in range(q):
            yield sum(1 << (q * i + (a if i == q else suma(producto(i, a), b)))
                      for i in range(n))


def submascaras(m):
    v = m
    while v:
        yield v
        v = (v - 1) & m


def verificar(q, a, b):
    n = a + b
    assert n <= q + 1
    rayos = [((1 << q) - 1) << (q * i) for i in range(n)]
    rectas = list(transversal(q, n))
    for x, y in combinations(rayos, 2):
        assert len({L & (x | y) for L in rectas}) == q * q
    A, B = sum(rayos[:a]), sum(rayos[a:])
    total = A | B
    primeras = hijas = cruces = 0
    for u in submascaras(A):
        for v in submascaras(B):
            w = total ^ u ^ v
            if not w or any(L & u and L & v and L & w for L in rectas):
                continue
            primeras += 1
            assert len({(L & (u | v)).bit_count() for L in rayos}) == 1
            assert 0 < (rayos[0] & u).bit_count() < q
            for origen, destino, intacto in ((A ^ u, v, B), (B ^ v, u, A)):
                soporte = origen | intacto
                for x in submascaras(origen):
                    for y in submascaras(destino):
                        z = soporte ^ x ^ y
                        assert z
                        cruces += 1
                        if not any(L & x and L & y and L & z for L in rectas):
                            hijas += 1
    assert primeras > 0 and hijas == 0
    print('q, rayos, primeras, cruces, hijas', q, (a, b), primeras, cruces, hijas)


@cache
def arboles(pesos):
    if len(pesos) == 1:
        return ((),)
    lista = []
    for j in range(1, len(pesos)):
        i, d = pesos[:j], pesos[j:]
        y, z = sum(i), sum(d)
        for l in arboles(i):
            for r in arboles(d):
                nodos = ((0, 0, y, z),)
                nodos += tuple((u, v + z, h, k) for u, v, h, k in l)
                nodos += tuple((u + y, v, h, k) for u, v, h, k in r)
                lista.append(nodos)
    return tuple(lista)


def lateral(pesos, b):
    c = sum(pesos)
    union = set()
    for j in range(1, len(pesos)):
        t = sum(pesos[:j])
        union.update((y, z) for y in range(b, b + t) for z in range(c - t))
    for rama in arboles(pesos):
        assert len(rama) == len(pesos) - 1
        cubierto = set()
        for y0, z0, h, k in rama:
            for y in range(y0 + b, y0 + b + h):
                for z in range(z0, z0 + k):
                    assert (y, z) not in cubierto
                    cubierto.add((y, z))
        assert cubierto == union
    return len(arboles(pesos))


if __name__ == '__main__':
    assert __debug__
    for caso in ((3, 2, 2), (4, 2, 2), (4, 2, 3)):
        verificar(*caso)
    total = 0
    for n in range(1, 10):
        for b in (1, 4):
            total += lateral(tuple(1 + (j * j + b) % 5 for j in range(n)), b)
    print('árboles binarios comprobados', total)
