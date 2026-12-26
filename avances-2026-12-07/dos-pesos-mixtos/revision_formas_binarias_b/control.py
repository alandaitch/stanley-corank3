"""Verificación independiente de los criterios de las formas binarias."""
from functools import lru_cache
from itertools import accumulate, combinations
from math import gcd


def listas(maximo, r):
    for g in combinations(range(1,maximo+1), r):
        yield g[::-1]


def puede(g):
    for i in range(len(g)-1):
        cola = g[i+1:]
        if g[i] < sum(cola) and g[i] not in accumulate(cola):
            return False
    return True


@lru_cache(None)
def resto2(a,b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a


@lru_cache(None)
def coprimos2(a,b):
    return a==1 if b==0 else coprimos2(b,resto2(a,b))


def familias2(g, F=()):
    i = len(F)
    if i==len(g):
        yield F
        return
    for u in range(1,2**(g[i]+1)):
        if all(coprimos2(u,v) and (u>>g[i] or v>>g[j]) for j,v in enumerate(F)):
            yield from familias2(g, F+(u,))


def productos2(F):
    for i in range(len(F)):
        u = 1
        for v in F[:i]+F[i+1:]:
            w = 0
            while v:
                if v&1:
                    w ^= u
                u <<= 1
                v >>= 1
            u = w
        yield u


def pura2(g,F):
    G = sum(g)
    M = tuple(productos2(F))
    indices = set()
    for d in range(G):
        piv = {}
        for t,u in zip(g,M):
            for j in range(d-G+t+1):
                v = u << j
                while v:
                    k = v.bit_length()-1
                    if k not in piv:
                        piv[k] = v
                        break
                    v ^= piv[k]
                assert v
        indices.update((j,d-j) for j in range(d+1) if j not in piv)
    return all(x+y==G-2 or (x+1,y) in indices or (x,y+1) in indices
               for x,y in indices)


def ordinario():
    for r in range(2,6):
        cuenta = puras = 0
        for g in listas(5,r):
            posible = any(puede(g[:i]+g[i+1:]) for i in range(r))
            for F in familias2(g):
                cuenta += 1
                criterio = all(a==1 or a >> g[i] for i,a in enumerate(F) if i)
                criterio &= all(resto2(a,b)==1 for j,b in enumerate(F)
                                 for a in F[:j] if b >> g[j])
                assert pura2(g,F) == criterio
                if criterio:
                    puras += 1
                    assert posible
        print("F2", r, cuenta, puras)


def producto(pol):
    P = [1]
    for f in pol:
        Q = [0]*(len(P)+len(f)-1)
        for i,x in enumerate(P):
            if x:
                for j,y in enumerate(f):
                    Q[i+j] += x*y
        P = Q
    return P


def v2(a):
    return (abs(a)&-abs(a)).bit_length()-1


def columnas(g,F,anchos,valuado):
    G = sum(g)
    M = [producto(F[:i]+F[i+1:]) for i in range(len(F))]
    extr = list(accumulate(anchos, initial=0))
    for d in range(G-max(g), G):
        etapas = [(a,G-b) for a,b in zip(extr, extr[1:])]
        piv = [j for j in range(d+1) if any(j>=x and d-j>=z for x,z in etapas)]
        A = []
        for u in M:
            for i in range(d+2-len(u)):
                A.append([0]*i+u+[0]*(d+1-i-len(u)))
        assert len(A)==len(piv)
        for i,c in enumerate(piv):
            j = next(j for j in range(i,len(A)) if A[j][c])
            A[i],A[j] = A[j],A[i]
            for k,r in enumerate(A):
                if i==k or not r[c]:
                    continue
                tmp = [x*A[i][c] - r[c]*y for x,y in zip(r,A[i])]
                div = gcd(*tmp)
                assert div
                A[k] = [x//div for x in tmp]
        for r,j in zip(A,piv):
            assert r[j]
            if valuado:
                assert all(v2(x)>v2(r[j]) for i,x in enumerate(r) if x and i!=j)
            else:
                assert not any(r[j+1:])


def construye(g):
    F = [[0]*g[-1]+[1]]
    for i in reversed(range(len(g)-1)):
        d = g[i]
        m = 0
        while d>0 and m<len(F):
            d -= len(F[m])-1
            m += 1
        assert d>=0
        f = [0]*d+producto(F[:m])
        f[0] += 1
        F.insert(0,f)
    return F


def racionales():
    for r in range(2,6):
        exitos = 0
        for g in listas(10,r):
            for i in range(r):
                h = list(g[:i]+g[i+1:])
                if not puede(h):
                    continue
                F = construye(h)
                F.insert(i,[1]+[0]*g[i])
                columnas(g,F,h[::-1]+[g[i]],False)
                exitos += 1
        print("Q",r,exitos)
    exitos = 0
    for g in listas(10,4):
        a,b,c,d = g
        F = [[2]+[0]*(a-1)+[1], [0]*b+[1], [1]+[0]*(c-1)+[2], [1]+[0]*d]
        columnas(g,F,[b,a,c,d],True)
        exitos += 1
    print("Q valuada en dos",exitos)


if __name__ == '__main__':
    assert __debug__
    ordinario()
    racionales()
