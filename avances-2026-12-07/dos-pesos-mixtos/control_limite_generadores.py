"""Controle los intervalos por rachas y todos los subconjuntos reconocidos."""
from itertools import combinations, groupby
from math import comb


def elementos(bits):
    return tuple(i for i in range(bits.bit_length()) if bits>>i&1)


def subconjuntos(mask):
    t = mask
    while t:
        yield t
        t = (t-1)&mask


def intervalos(r):
    E = (1<<(2*r-1))-1
    conocidos = bytearray(E+1)
    familias = []
    for D in subconjuntos(E):
        lista = elementos(D)
        if len(lista)%2==0 or any((x-y)%2==0 for x,y in zip(lista,lista[1:])):
            continue
        L = 0
        for x in elementos(E^D):
            siguiente = next((a for a in lista if a>x),lista[-1]+1)
            if (x-siguiente)%2==0:
                L |= 1<<x
        F = E^D^L
        assert F.bit_count()==L.bit_count()
        for K in (D, *(D|U for U in subconjuntos(L))):
            rachas = [list(g)[-1] for _,g in groupby(elementos(K),key=lambda i:i%2)]
            if len(rachas)%2==0:
                rachas.pop()
            assert tuple(rachas)==lista and not conocidos[K]
            conocidos[K] = 1
        familias.append((F,L))
    assert all(conocidos[1:])
    return familias


def prueba(r,q,familias):
    m = 2*r-1
    s = m+q
    E = (1<<m)-1
    Q = ((1<<q)-1)<<m
    cuenta = bytearray(1<<s)
    registros = 0
    for F,L in familias:
        h = r-F.bit_count()
        opciones = elementos(L|Q)
        if len(opciones)<h:
            continue
        for prefijo in combinations(opciones[:-1],h-1):
            fijos = F|sum(1<<x for x in prefijo)
            resto = sum(1<<x for x in opciones if not prefijo or x>prefijo[-1])
            assert fijos.bit_count()==r-1 and resto and not fijos&resto
            registros += 1
            for libres in subconjuntos(resto):
                W = fijos|libres
                assert cuenta[W]==0
                cuenta[W] += 1
    assert registros==comb(s-1,r-1)+(0 if q else (-1)**r)
    for W,v in enumerate(cuenta):
        assert v==int(W.bit_count()>=r and W&E!=E)
    return registros


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    print('Rango, intervalos, registros con cero, uno y dos puntos adicionales')
    for r in range(2,9):
        familias = intervalos(r)
        print(r,len(familias),*(prueba(r,q,familias) for q in range(3)))
