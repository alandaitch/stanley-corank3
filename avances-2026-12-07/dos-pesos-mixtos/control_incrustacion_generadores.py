"""Árboles de reconocimiento. Python 3.10 o posterior."""

from collections import Counter
from itertools import combinations, product
from math import comb


def parte(lista):
    return sum(1 << i for i in lista)


def nodo(partes):
    return tuple(partes), (None,)*len(partes)


def elevar(arbol, z, previo=None, registro=None):
    if arbol is None:
        return None
    partes, hijos = arbol
    if registro and sum(partes) == sum(registro):
        assert previo is None
        previo = nodo(registro)
    resto = tuple(elevar(h, z, None, registro) for h in hijos)
    return partes+(1 << z,), resto+(previo,)


def uniforme(r, orden):
    if len(orden) < r:
        return None
    z, resto = orden[0], orden[1:]
    if r == 2:
        return (1 << z, parte(resto)), (uniforme(2, resto), None)
    return elevar(uniforme(r-1, resto), z, uniforme(r, resto))


def incrustar(r, nucleo, lista):
    arbol = None
    puntos = list(nucleo)
    for registro in lista:
        z = max(puntos)+1
        soporte = sum(registro)
        orden = sorted(puntos, key=lambda x: bool(soporte >> x & 1))
        arbol = elevar(uniforme(r-1, orden), z, arbol, registro)
        puntos.append(z)
    return puntos, arbol


def subconjuntos(s):
    t = s
    while t:
        yield t
        t = (t-1) & s


def aportes(mapa, registro):
    for datos in product(*(subconjuntos(s) for s in registro)):
        mapa[sum(datos)] += 1


def verificar(r, puntos, arbol):
    mapa = Counter()
    nodos = hojas = 0

    def visitar(etiqueta, a):
        nonlocal nodos, hojas
        if a is None:
            hojas += 1
            return
        nodos += 1
        partes, hijos = a
        assert len(partes) == len(hijos) == r
        assert all(x > 0 for x in partes)
        assert all(not (x & y) for x, y in combinations(partes, 2))
        assert sum(partes) == etiqueta
        aportes(mapa, partes)
        for x, hijo in zip(partes, hijos):
            visitar(etiqueta ^ x, hijo)

    visitar(parte(puntos), arbol)
    assert hojas == (r-1)*nodos+1
    return nodos, mapa


def comprobar_lista(r, nucleo, lista):
    puntos, arbol = incrustar(r, nucleo, lista)
    nodos, mapa = verificar(r, puntos, arbol)
    inicial = Counter()
    for registro in lista:
        aportes(inicial, registro)
    assert nodos-len(lista) == comb(len(puntos)-1, r-1)-comb(len(nucleo)-1, r-1)
    exteriores = parte(puntos) ^ parte(nucleo)
    for b in subconjuntos(parte(puntos)):
        esperado = int(b.bit_count() >= r) if b & exteriores else inicial[b]
        assert mapa[b] == esperado
    return puntos, arbol


def fallas(puntos, arbol, esperado):
    nodos, mapa = verificar(3, puntos, arbol)
    assert nodos == comb(len(puntos)-1, 2)
    errores = {b: mapa[b] for b in subconjuntos(parte(puntos))
               if mapa[b] != int(b.bit_count() >= 3)}
    assert errores == esperado
    print("Puntos", len(puntos), "nodos", nodos)
    for b in sorted(errores):
        print("Conjunto", [x for x in puntos if b >> x & 1], "reconocimientos", errores[b])


def ciclos(m):
    nucleo = list(range(m+1))
    lista = []
    for i in range(m):
        a = (i+1) % m
        b = (i+2) % m
        resto = [j for j in nucleo if j not in (i, a, b)]
        lista.append((1 << a, 1 << b, parte(resto)))
    for i, j in combinations(range(m), 2):
        if j-i not in (1, m-1):
            lista.append((1 << i, 1 << j, 1 << m))
    p, a = comprobar_lista(3, nucleo, lista)
    fallas(p, a, {parte(range(m)): 0, parte(nucleo): 0})


def unir(A, B, a, b):
    def segunda(x, D, previo=None):
        if len(D) < 2:
            return None
        y, resto = D[0], D[1:]
        return (1 << x, 1 << y, parte(resto)), (previo, segunda(x, resto), None)

    def primera(D, previo=None):
        if len(D) == 1:
            return segunda(D[0], B, b if D[0] == A[0] else None)
        x, resto = D[0], D[1:]
        return (1 << x, parte(resto), parte(B)), (primera(resto), primera([x]), previo)

    return primera(A, a)


def dos_cuaternas():
    lista = [tuple(1 << i for i in t) for t in combinations(range(4), 3)]
    A, a = comprobar_lista(3, range(4), lista)
    lista = [(1 << 8, 1 << 9, parte((10, 11))), (1 << 10, 1 << 11, parte((8, 9)))]
    B, b = comprobar_lista(3, range(8, 12), lista)
    arbol = unir(A, B, a, b)
    fallas(A+B, arbol, {parte(range(4)): 0, parte(range(8, 12)): 2})


def otros_rangos(r):
    nucleo = list(range(r+2))
    lista = []
    for soporte in [nucleo, nucleo[:-1], nucleo[1:]]:
        lista.append(tuple(1 << x for x in soporte[:r-1])+(parte(soporte[r-1:]),))
    puntos, arbol = comprobar_lista(r, nucleo, lista)
    n, _ = verificar(r, puntos, arbol)
    print("Rango", r, "núcleo", len(nucleo), "lista", len(lista), "nodos finales", n)


if __name__ == "__main__":
    for r in range(3, 7):
        otros_rangos(r)
    ciclos(4)
    ciclos(5)
    dos_cuaternas()
