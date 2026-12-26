"""Comprobá los registros por emparejamientos del ciclo impar. Python 3.12."""
from itertools import combinations
from math import comb


def retroceso(K,m):
    punto = (K & -K).bit_length()-1
    aristas = 0
    for paso in range(m):
        i = (punto-paso)%m
        if not K & 1<<i and not aristas & 1<<i:
            aristas |= 1<<((i-1)%m)
    return aristas


def submascaras(A):
    tope = A
    while A:
        yield A
        A = (A-1)&tope


def intervalos(m):
    E = (1<<m)-1
    vistos = bytearray(1<<m)
    for L in range(1<<m):
        F = ((L<<1)&E) | (L>>(m-1))
        if F & L:
            continue
        D = E^(F|L)
        assert D and D.bit_count()%2
        for U in [0]+list(submascaras(L)):
            K = D|U
            assert retroceso(K,m)==L and not vistos[K]
            vistos[K] = 1
            # Compará con el criterio por paridades del manuscrito.
            xs = [i for i in range(m) if K & 1<<i]
            larga = [x for x,y in zip(xs,xs[1:]) if (x-y)%2]+[xs[-1]]
            if len(larga)%2==0:
                larga.pop()
            assert sum(1<<x for x in larga)==D
        yield F,L
    assert sum(vistos)==E


def ensayo(r,q,formas):
    m = 2*r-1
    E = (1<<m)-1
    B = (1<<(m+q))-1
    Q = B^E
    cuentas = bytearray(B+1)
    total = 0
    for F,L in formas:
        opcionales = [1<<i for i in range(m+q) if (L|Q) & 1<<i]
        k = r-F.bit_count()-1
        # Elegí los opcionales de mayor índice como partes individuales.
        for T in combinations(opcionales,k):
            ultimos = (L|Q) & (min(T,default=B+1)-1)
            if not ultimos:
                continue
            total += 1
            fijos = F | sum(T)
            assert fijos.bit_count()==r-1 and not fijos&ultimos
            for X in submascaras(ultimos):
                cuentas[fijos|X] += 1
    for W,c in enumerate(cuentas):
        assert c==int(W.bit_count()>=r and W&E!=E)
    assert total==comb(m+q-1,r-1)+(0 if q else (-1)**r)
    return total


if __name__=='__main__':
    print('r, intervalos, registros con 0 a 2 puntos adicionales')
    for r in range(2,9):
        formas = list(intervalos(2*r-1))
        print(r,len(formas),*(ensayo(r,q,formas) for q in range(3)))
