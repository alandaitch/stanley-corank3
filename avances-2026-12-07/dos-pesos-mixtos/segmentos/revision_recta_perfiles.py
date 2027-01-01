"""Controles autónomos de RECTA_PERFILES. Ningún humano revisó este texto."""
from collections import Counter
from itertools import combinations, product
from math import comb
import sys


def completa(n, grupos):
    dados = {p for grupo in grupos for p in grupo}
    assert len(dados) == sum(map(len, grupos))
    return grupos + tuple((p,) for p in range(1, n + 1) if p not in dados)


def espacio(n, rayos, extras):
    m = len(rayos)
    t = tuple(range(n + 1, n + m + 1))
    rectas = [t, *extras]
    for p, grupos in zip(t, rayos):
        rectas.extend((p,) + g for g in completa(n, grupos))
    pares = set(combinations(range(1, n + m + 1), 2))
    for linea in rectas:
        for par in combinations(sorted(linea), 2):
            pares.remove(par)
    return rectas + sorted(pares)


def serie(rectas, w, n, pesos):
    # Cuenta independientes del dual por complementos generadores.
    a = [0] + [w] * n + pesos
    M = sum(a)
    grados = Counter(p for l in rectas for p in l)
    masas = [sum(a[p] for p in l) for l in rectas]
    h = [0] * (M - 2)
    for j in range(M - 2):
        t = M - j
        f = comb(M, t) - sum(comb(x, t) for x in masas)
        f += sum((g - 1) * comb(a[p], t) for p, g in grados.items())
        for r in range(M - 2 - j):
            h[j + r] += (-1) ** r * comb(M - 3 - j, r) * f
    return h


def brazo(n, w, lista, pesos):
    D = sum(pesos[p] for p, _ in lista)
    s = 0
    for p, partes in lista:
        assert sum(partes) == n
        x = 0
        for b in partes:
            fin = x + w * b
            yield from product(range(x, fin), range(n*w-fin+D-s-pesos[p]), range(s, s+pesos[p]))
            x = fin
        s += pesos[p]


def prueba(n, rayos, extras, w, pesos, I, J, omitidos, rango3):
    lineas = espacio(n, rayos, extras)
    assert sorted(p for p, _ in I + J) == list(range(len(rayos)))
    for p, partes in I + J:
        assert sorted(partes) == sorted(map(len, completa(n, rayos[p])))
    A, B = (sum(pesos[p] for p, _ in lista) for lista in (I, J))
    G = set(product(range(n*w), range(B), range(A)))
    G.update((x, y+B, z) for x, y, z in brazo(n, w, I, pesos))
    G.update((x, z, y+A) for x, y, z in brazo(n, w, J, pesos))
    if rango3:
        K = max(map(len, extras), default=2)
        for x, y, z in product(range(n-2), repeat=3):
            if x+y+z <= n-3 and x < n-K and (x, y, z) not in omitidos:
                G.update((w*x+i, B+w*y+j, A+w*z+k) for i,j,k in product(range(w), repeat=3))
    h = serie(lineas, w, n, pesos)
    assert Counter(map(sum, G)) == dict(enumerate(h))
    for x, y, z in G:
        assert not x or (x-1,y,z) in G
        assert not y or (x,y-1,z) in G
        assert not z or (x,y,z-1) in G
        assert x+y+z == len(h)-1 or (x+1,y,z) in G or (x,y+1,z) in G or (x,y,z+1) in G
    print(n, w, pesos, [p for p,_ in I], [p for p,_ in J], omitidos, len(G))


def main():
    if not __debug__:
        sys.exit('Ejecutar sin -O')
    for n, rayos, rango3 in [(1, [(), ()], False), (3, [((1,2,3),), ()], False),
                               (3, [(), ()], True)]:
        primero = (n,) if rayos[0] else (1,) * n
        for w in (1, 3):
            prueba(n, rayos, [], w, [1,2], [(0,primero)], [(1,(1,)*n)], [], rango3)
            prueba(n, rayos, [], w, [1,2], [(1,(1,)*n),(0,primero)], [], [], rango3)
    for a in [1,3]:
        prueba(6, [((1,2,3),(4,5,6)), ((1,4),(2,5),(3,6))], [], 3, [1,a],
               [(0,(3,3))], [(1,(2,2,2))], [(0,3,0),(3,0,0)], True)
    rayos = [((1,4),(2,5),(3,6),(7,8)), ((1,5,7),(2,4),(3,8)), ((1,2,3),(4,5,6))]
    espacio(8, rayos, [])
    for n in [8,11]:
        extra = [(8,9,10,11)] if n == 11 else []
        fin = (1,)*(n-8)
        for sig, partes in [(0,(3,2,2,1)), (2,(2,3,2,1))]:
            for w in [3,4]:
                prueba(n, rayos + [((1,6),(2,8))], extra, w, [w,w+1,2,1],
                       [(3,(2,1,2,1,1,1)+fin),(2,(3,3,1,1)+fin)],
                       [(0,(2,2,2,2)+fin),(1,partes+fin)],
                       [(0,n-3,0),(3,n-6,0),(sig,0,n-3-sig)], True)
    for n in range(1,9):
        perfiles = [(t,t+b) for t in range(n//3+1) for b in range((n-3*t)//2+1)]
        triples = [(a,b,c) for a,b,c in combinations(perfiles,3) if a[1]>b[1]>c[1]]
        assert triples == ([] if n<8 else [((0,4),(1,3),(2,2))])
        print(n, triples)


if __name__ == '__main__':
    main()
