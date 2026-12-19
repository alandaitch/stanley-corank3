#!/usr/bin/env python3
"""Controles locales de TODOS_LOS_TIPOS.md y ANCLAS.md.

Ningún humano revisó este archivo. Uso: python3 -B control_todos_los_tipos.py
Se comprueban las operaciones de anclas y las cuentas de capacidades.
No se evalúa el umbral del teorema ni se recorre una clase grande.
"""
from itertools import product, accumulate
from bisect import bisect_left


def comprueba(antes, despues, w):
    def cortes(p):
        return [0, *accumulate(p)]

    x, y = cortes(antes), cortes(despues)
    assert y[-1]-x[-1] in (0, w)
    for c in x:
        assert y[bisect_left(y, c)] <= c+w, (antes, despues, w, c)


def prueba(objetivo, x, w):
    """Cada cero del objetivo marca una pareja que debe reingresar."""
    U = x+w
    n = len(objetivo)
    c = objetivo.count(0)
    objetivo_final = [v or U for v in objetivo]
    i = objetivo.index(0)
    l = [v for v in objetivo[:i] if w < v < U]
    g = [v for v in objetivo[:i] if v <= w or v >= U]
    cola = [v for v in objetivo[i:] if v]
    p = [x]+[U]*(c-1)+l+g+cola
    pasos = 0

    def cambio(i, antes, despues):
        nonlocal p, pasos
        assert p[i:i+len(antes)] == antes
        nuevo = p[:i]+despues+p[i+len(antes):]
        comprueba(p, nuevo, w)
        p = nuevo
        pasos += 1

    for j in range(c-1):
        cambio(j, [x, U], [U, x])
    for h in range(c-1, 0, -1):
        # Los destinos ya llenados están a la derecha del que se procesa.
        destino = [j for j, v in enumerate(objetivo) if not v][h]
        j = h-1
        while j+1 < destino:
            v = p[j+2]
            if v >= U:
                cambio(j, [U, x, v], [v, x, U])
                cambio(j+1, [x, U], [U, x])
            elif v <= w:
                cambio(j+1, [x, v], [v, x])
                cambio(j, [U, v], [v, U])
            else:
                cambio(j+1, [x, v], [v, x])
                cambio(j, [U, v, x], [x, v, U])
                cambio(j, [x, v], [v, x])
                cambio(j+1, [x, U], [U, x])
            j += 1
        antes = p[h-1:j+2]
        cambio(h-1, antes, [x]+antes[:-1])
        assert p[destino:] == objetivo_final[destino:]
    for j, v in enumerate(l):
        cambio(j, [x, v], [v, x])
    cambio(len(l), [x], [U])
    for j, v in enumerate(objetivo[:i]):
        if w < v < U:
            assert p[j] == v
        else:
            k = j
            while p[k] != v:
                k += 1
            while k > j:
                cambio(k-1, [p[k-1], v], [v, p[k-1]])
                k -= 1
    assert p == objetivo_final and pasos <= 10*(n+1)**2+1
    return pasos


def capacidades():
    casos = 0
    for a in range(2, 13):
        n = a-1
        for marcas in product((0, 1), repeat=n):
            disponibles = 0
            for j in range(1, (a-1)//2, 2):
                t = [j, j+1, a-j-1, a-j]
                assert len(set(t)) == 4
                if not any(marcas[z-1] for z in t):
                    disponibles += 4
                    assert sum(a-z for z in t) == 2*a
                    assert (a-t[1])+(a-t[3]) == a-1
            assert disponibles >= n-3-4*sum(marcas)
            casos += 1
    print('Conjuntos de turnos marcados hasta a=12:', casos)


if __name__ == '__main__':
    assert __debug__
    print('Controles locales. Ningún humano revisó este registro.')
    for w, limite in ((1, 5), (2, 5), (3, 5), (4, 4)):
        casos = pasos = 0
        for x in range(1, w+1):
            for n in range(1, limite+1):
                for objetivo in product(range(2*w+1), repeat=n):
                    if 0 in objetivo:
                        pasos += prueba(objetivo, x, w)
                        casos += 1
        print(f'w={w}, hasta {limite} bloques. Objetivos: {casos}. Pasos: {pasos}.')
    capacidades()
