#!/usr/bin/env python3
"""Controles locales de PAQUETES.md. Ningún humano revisó este archivo.

Uso: python3 -B control_paquetes.py
Pruebas de las operaciones. No construye los umbrales de Dickson.
"""
from itertools import product


def perfiles(v):
    if not v:
        yield {}
        return
    i, *resto = v
    for d in perfiles(resto):
        yield d
    for j in resto:
        for d in perfiles([x for x in resto if x != j]):
            yield {i: j, j: i, **d}


def disposicion(orden, p):
    salida = []
    usados = set()
    for i in orden:
        if i not in usados:
            par = (i, p[i]) if i in p else (i,)
            assert usados.isdisjoint(par)
            salida.append(par)
            usados.update(par)
    assert usados == set(orden)
    return salida


def idavuelta(p, q, a, g=None):
    vivos = set(range(len(a)))
    primero, segundo = [], []
    if g is not None:
        assert g not in p
    while vivos:
        extremos = sorted(i for i in vivos if i not in p or i not in q or p[i] == q[i])
        ciclo = not extremos
        if ciclo:
            x = min(vivos, key=lambda i: (a[i], i))
        else:
            x = g if g in extremos else extremos[0]
        recorrido = []
        while x is not None:
            vivos.remove(x)
            recorrido.append(x)
            x = next((l[x] for l in (p, q) if l.get(x) in vivos), None)
        if g in recorrido:
            assert recorrido[0] == g
            recorrido.reverse()
        rota = recorrido[1:]+recorrido[:1] if ciclo else recorrido
        h = disposicion(recorrido, p)
        r = disposicion(rota, q)
        if g in recorrido:
            assert h[-1] == (g,)
            h.pop()
        primero[0:0] = h
        segundo[0:0] = r
    return primero, segundo


def cortes(fila, a):
    t = 0
    c = [0]
    for bloque in fila:
        t += sum(a[i] for i in bloque)
        c.append(t)
    return c


def sirve(b, c, w):
    return all(any(x <= y <= x+w for y in c) for x in b)


def prueba(n):
    # Todas las parejas de perfiles etiquetados, con tres listas de pesos.
    formas = list(perfiles(list(range(n))))
    datos = [(1,)*n, tuple(range(1, n+1)), tuple(1+(71*i+19) % 31 for i in range(n))]
    total = cambios = 0
    for a in datos:
        w = max(a)
        g = a.index(w)
        for p, q in product(formas, repeat=2):
            u, v = idavuelta(p, q, a)
            x, y = cortes(u, a), cortes(v, a)
            assert x[-1] == y[-1] == sum(a)
            assert sirve(x, y, w)
            assert sirve(y, [s+w for s in x], w)
            total += 1
            if g not in p:
                u, v = idavuelta(p, q, a, g)
                x, y = cortes(u, a), cortes(v, a)
                assert x[-1]+w == y[-1] == sum(a)
                assert sirve(x, y, w)
                cambios += 1
    print(f'{n} letras, {len(formas)} perfiles etiquetados, {total} idas y vueltas, {cambios} cambios de clase')


def permutar():
    total = 0
    for w in range(1, 65):
        for u, v in product(range(1, 2*w+1), repeat=2):
            x, y = [0, u, u+v], [0, v, v+u]
            assert sirve(x, y, w) or sirve(x, [t+w for t in y], w)
            if u == w:
                assert sirve(x, y, w)
            total += 1
    print(f'{total} transposiciones')


if __name__ == '__main__':
    assert __debug__
    print('Ningún humano revisó este registro. Son controles locales.')
    for n in range(1, 7):
        prueba(n)
    permutar()
