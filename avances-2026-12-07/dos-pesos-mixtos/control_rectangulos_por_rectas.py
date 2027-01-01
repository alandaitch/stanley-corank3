"""Controles de Rectángulos por rectas. Python 3.12."""
from itertools import combinations, product, accumulate
from collections import Counter
from functools import lru_cache


def espacios(n):
    e = (1 << n)-1
    pares = [p for p in range(1, e) if p.bit_count() == 2]
    largas = [p for p in range(1, e) if p.bit_count() > 2]

    def construir(k, elegidas, libres):
        yield elegidas + tuple(libres)
        for i in range(k, len(largas)):
            l = largas[i]
            if all((l & r).bit_count() <= 1 for r in elegidas):
                yield from construir(i+1, elegidas+(l,), [p for p in libres if p & l != p])

    yield from construir(0, (), pares)


@lru_cache(None)
def arboles(m, ordenar):
    if m.bit_count() == 1:
        return [()]
    lista = []
    a = (m-1) & m
    while a:
        b = m ^ a
        if not ordenar or a.bit_length() <= (b & -b).bit_length()-1:
            for l, r in product(arboles(a, ordenar), arboles(b, ordenar)):
                lista.append(((a, b),)+l+r)
        a = (a-1) & m
    return lista


def masas(pesos):
    return [sum(x for i, x in enumerate(pesos) if a >> i & 1) for a in range(1 << len(pesos))]


def tablero(pesos):
    n = sum(pesos)
    return tuple((x, n-x) for x in list(accumulate(pesos))[:-1])


def verificar(lista, valores, pesos):
    real = [(valores[x], valores[y], valores[p], valores[q]) for x, y, p, q in lista]
    pol = Counter()
    def agregar(x, y, b, d, signo):
        pol[x, y] += signo
        pol[x+b, y] -= signo
        pol[x, y+d] -= signo
        pol[x+b, y+d] += signo

    for r in real:
        agregar(*r, 1)
    prev = 0
    for u, v in tablero(pesos):
        agregar(prev, 0, u-prev, v, -1)
        prev = u
    assert not any(pol.values())
    for x, y, b, d in real:
        for X, Y, B, D in real:
            if x+b+y+d <= X+B+Y+D:
                continue
            if x+b == X and y < Y+D and Y < y+d:
                return False
            if y+d == Y and x < X+B and X < x+b:
                return False
    return True


def inventario(n):
    pesos = tuple(128-2**i for i in range(n))
    m = masas(pesos)
    ident = {a: i for i, a in enumerate(m)}
    assert len(ident) == 1 << n
    pruebas = [pesos, (1,)*n, tuple(3**i for i in range(n))]
    valores = [masas(w) for w in pruebas]
    estructura = Counter()
    for lineas in espacios(n):
        estructura['espacios'] += 1
        for ramas in product(*(arboles(l, n >= 5) for l in lineas)):
            estructura['bosques'] += 1
            pares = sum(ramas, ())
            piezas = tuple((m[p], m[q], p, q) for p, q in pares)
            for r in recorrer(piezas, pesos):
                estructura['coberturas'] += 1
                lista = [(ident[x], ident[y], p, q) for x, y, p, q in r]
                for x, y, p, q in lista:
                    assert p.bit_length() < (q & -q).bit_length()
                    assert (x | y | p | q) == x+y+p+q
                for i, w in enumerate(pruebas):
                    estructura['monótonas '+str(i)] += verificar(lista, valores[i], w)
    print(n, dict(estructura))


def recorrer(piezas, pesos):
    # Frente formado por tramos libres hasta su altura máxima.
    ventanas = tablero(pesos)
    def llenar(libres, resto, hechos):
        if not resto:
            assert all(v == h for u, v, h in libres)
            yield hechos
            return
        y, x, indice = min((v, u, i) for i, (u, v, h) in enumerate(libres) if v < h)
        punta = ventanas[-1][0]
        for k, (b, d, p, q) in enumerate(resto):
            if x+b > punta:
                continue
            j = indice
            while j < len(libres) and libres[j][0] < x+b:
                if libres[j][1] != y or libres[j][2] < y+d:
                    break
                j += 1
            fin = libres[j][0] if j < len(libres) else punta
            if x+b > fin:
                continue
            nuevos = libres[:indice]+[(u, v+d, h) for u, v, h in libres[indice:j]]
            if fin > x+b:
                nuevos.append((x+b, y, libres[j-1][2]))
            nuevos += libres[j:]
            yield from llenar(nuevos, resto[:k]+resto[k+1:], hechos+((x, y, p, q),))
    entrada = [(0 if i == 0 else ventanas[i-1][0], 0, h) for i, (_, h) in enumerate(ventanas)]
    yield from llenar(entrada, piezas, ())


if __name__ == '__main__':
    for n in range(3, 6):
        inventario(n)
