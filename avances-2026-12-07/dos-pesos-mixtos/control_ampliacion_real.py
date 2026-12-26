#!/usr/bin/env python3
"""AMPLIACION_REAL.md. Ningún humano revisó este archivo.

Uso: python3 -B control_ampliacion_real.py
Geometrías etiquetadas y órdenes fijos. Verificación formal de cada corte.
"""
from collections import Counter, defaultdict
from itertools import combinations


def sistemas(n):
    puntos = range(n)
    candidatas = [L for k in range(3, n) for L in combinations(puntos, k)]
    pares = [set(combinations(L, 2)) for L in candidatas]

    def rec(inicio, usados, elegidas):
        yield tuple(elegidas)
        for j in range(inicio, len(pares)):
            if usados.isdisjoint(pares[j]):
                yield from rec(j+1, usados | pares[j], elegidas+[candidatas[j]])

    yield from rec(0, set(), [])


def ampliar(n, lineas):
    """El índice de peso de un punto original es él mismo."""
    indice = list(range(n))
    nuevas, lista, sobrantes = [], [], []
    inicio, peticion = {}, {}

    def copia(x):
        indice.append(x)
        return len(indice)-1

    for L in lineas:
        inicio[L] = len(lista)
        petidas = []
        for i in range(L[1]+1, L[-1]):
            if i not in L:
                grupo = tuple(copia(x) for x in L if x < i)
                peticion[L, i] = grupo
                nuevas.append((i,)+grupo)
                petidas.append(grupo)
        largo = petidas.pop() if petidas else ()
        lista.extend(largo)
        lista.extend(copia(x) for x in L[len(largo):-1])
        for grupo in petidas:
            sobrantes.extend(grupo)
    lista.extend(sobrantes)
    assert sorted(lista) == list(range(n, len(indice)))
    return indice, nuevas, lista, inicio, peticion


def modular(n, lineas):
    assert all(len(L) == 3 for L in lineas)
    m = n-3
    indice = list(range(n))
    nuevas, lista = [], []
    inicio, peticion, copias, h = {}, {}, {}, Counter()
    for L in lineas:
        inicio[L] = len(lista)
        a, b, c = L
        for x in (a, b):
            if x not in copias:
                copias[x] = list(range(len(indice), len(indice)+m))
                indice.extend([x]*m)
            lista.append(copias[x][h[x]])
        for i in range(b+1, c):
            grupo = tuple(copias[x][(i+1+h[x]) % m] for x in (a, b))
            nuevas.append((i,)+grupo)
            peticion[L, i] = grupo
        h.update((a, b))
    for x in sorted(copias):
        lista.extend(copias[x][h[x]:])
    assert len(lista) <= n*(n-3)
    return indice, nuevas, lista, inicio, peticion


def construir(n, lineas, indice, nuevas, lista, inicio, peticion):
    orden = lista + list(range(n))
    disposiciones = []
    for j, i in enumerate(orden):
        if i >= n:
            cantidad = next((L.index(i)-1 for L in nuevas if len(L) > 3 and i in L), 0)
            partes = [(x,) for x in orden[:j-cantidad]]
            if cantidad:
                partes.append(tuple(orden[j-cantidad:j]))
        else:
            libres = defaultdict(list)
            for x in orden[:j]:
                libres[indice[x]].append(x)
            grupos = {}
            for L in lineas:
                if L[1] < i <= L[-1]:
                    grupo = tuple(x for x in L if x < i) if i in L else peticion[L, i]
                    grupos[inicio[L]] = grupo
                    for x in grupo:
                        libres[indice[x]].remove(x)
            partes = []
            k = 0
            while k < j:
                bloque = grupos[k] if k in grupos else (libres[indice[orden[k]]].pop(),)
                k += len(bloque)
                partes.append(bloque)
        disposiciones.append(partes)
    return orden, disposiciones


def verificar(n, lineas, datos):
    indice, nuevas, lista, inicio, peticion = datos
    orden, filas = construir(n, lineas, *datos)
    m = len(orden)
    assert m == len(indice) and sorted(orden) == list(range(m))
    assert 3*len(lista) <= n*(n-1)*max(1, n-3)
    rectas = list(lineas)+nuevas
    pares = set()
    for L in rectas:
        assert 3 <= len(set(L)) == len(L) < m
        assert len(L) <= max(map(len, lineas))
        for par in combinations(sorted(L), 2):
            assert par not in pares
            pares.add(par)
    assert set(tuple(sorted(x for x in L if x < n)) for L in rectas
               if sum(x < n for x in L) >= 3) == set(lineas)
    ventanas = 0
    antes = set()
    for k, (i, fila) in enumerate(zip(orden, filas)):
        exigidos = [frozenset(antes.intersection(L)) for L in rectas if i in L and antes.intersection(L)]
        sueltos = antes.difference(*exigidos)
        exigidos.extend(frozenset([x]) for x in sueltos)
        assert Counter(map(frozenset, fila)) == Counter(exigidos)
        total = [0]*n
        cortes = {tuple(total)}
        for bloque in fila:
            for x in bloque:
                total[indice[x]] += 1
            cortes.add(tuple(total))
        if k:
            for p in viejos:
                q = list(p)
                q[indice[orden[k-1]]] += 1
                assert p in cortes or tuple(q) in cortes
                ventanas += 1
        antes.add(i)
        viejos = cortes
    return ventanas


if __name__ == '__main__':
    assert __debug__
    for n in range(3, 8):
        casos = pilas = ventanas = ternas = varias = mod = vmod = 0
        for lineas in sistemas(n):
            casos += 1
            if all(len(L) == 3 for L in lineas):
                datos2 = modular(n, lineas)
                if len(datos2[0]) <= 12:
                    mod += 1
                    vmod += verificar(n, lineas, datos2)
            datos = ampliar(n, lineas)
            if len(datos[0]) <= 12:
                pilas += 1
                ternas += any(len(L) >= 4 for L in datos[1])
                varias += len(datos[4]) > len({L for L, i in datos[4]})
                ventanas += verificar(n, lineas, datos)
        print(f'n={n}, sistemas={casos}, ampliados hasta 12 puntos={pilas}, '
              f'con ternas de copias={ternas}, con peticiones repetidas para una recta={varias}, '
              f'ventanas formales={ventanas}, modulares={mod}, ventanas modulares={vmod}')
