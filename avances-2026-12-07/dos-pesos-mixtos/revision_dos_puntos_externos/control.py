"""Reducciones trivariadas sobre Q. Eliminación exacta sobre enteros."""
from collections import Counter
from math import gcd


def producto(grupos):
    a = [1]
    for g in grupos:
        for u in g:
            a = [r+u*s for r,s in zip(a+[0], [0]+a)]
    return a


def pivotes(partidas, monomios, valuado):
    filas = {}
    for fila in partidas:
        for i,v in filas.items():
            n = fila[i]
            if n:
                c = gcd(n,v[i])
                a,b = n//c,v[i]//c
                fila = [b*x - a*y for x,y in zip(fila,v)]
                c = gcd(*fila)
                assert c
                if c > 1:
                    fila = [x//c for x in fila]
        def prioridad(i):
            x,y,z = monomios[i]
            n = abs(fila[i])
            if not valuado:
                return x,y,z
            v = (n & -n).bit_length()-1
            return x+y-v,x,y,z
        j = max((i for i,x in enumerate(fila) if x), key=prioridad)
        filas[j] = fila
    return {monomios[i] for i in filas}


def resto(g, a, b, coincide, valuado):
    G = sum(g)
    c = [[u-v for u,v in zip(t,s)] for t,s in zip(a,b)] if coincide else b
    assert all(set(r).isdisjoint(s) for i,r in enumerate(a) for s in a[:i])
    assert all(set(r).isdisjoint(s) for i,r in enumerate(c) for s in c[:i])
    A = [producto(a[:i]+a[i+1:]) for i in range(len(g))]
    C = [producto(c[:i]+c[i+1:]) for i in range(len(g))]
    S = set()
    strict = 0
    for d in range(G):
        m = [(0,i,d-i) for i in range(d+1)]
        X = [(1,i-1,d-i) if coincide else (i,0,d-i) for i in range(1,d+1)]
        vectores = []
        binarios = []
        for u,v in zip(A,C):
            for j in range(d-len(u)+1):
                a1 = [0]*j+u+[0]*(d-j-len(u))
                c1 = [0]*j+v+[0]*(d-j-len(v))
                vectores.append([0]*(d+1)+c1)
                vectores.append([0]+a1+(a1 if coincide else [0]*d))
                binarios.append(a1)
        J = pivotes(vectores,m+X,valuado)
        I = pivotes(binarios,[(0,i,d-1-i) for i in range(d)],valuado)
        S.update(set(m+X)-J)
        lo = {i for i in range(d) if X[i] not in J}
        hi = {i for i in range(d) if m[i+1] not in J}
        T = {i for i in range(d) if (0,i,d-1-i) not in I}
        assert len(lo)+len(hi)==2*len(T)
        if coincide:
            assert lo<=T<=hi
            strict += lo!=hi
        else:
            assert hi==T
        assert len(set(m+X)-J) == 1+2*(d-sum(max(0,d-G+t) for t in g))
    assert len([p for p in S if sum(p)==G-1])==2*len(g)-1
    maximos = set(S)
    for x,y,z in S:
        for p in [(x-1,y,z),(x,y-1,z),(x,y,z-1)]:
            if min(p)>=0:
                assert p in S
                maximos.discard(p)
    niveles = Counter(sum(p) for p in maximos)
    assert len(niveles)>1
    return sorted(niveles.items()),strict


def main():
    for g,valuado in [([8,7,6,5],False), ([13,12,11,10,9],True)]:
        a = [[i-2]*t for i,t in enumerate(g)]
        b = [[2*i-4]*t for i,t in enumerate(g)]
        a[0][0], b[0][0] = 3, 6
        for coincide in (False,True):
            print(g, 'valuado' if valuado else 'ordinario',
                  'coincidentes' if coincide else 'distintos',
                  resto(g,a,b,coincide,valuado))


if __name__ == '__main__':
    main()
