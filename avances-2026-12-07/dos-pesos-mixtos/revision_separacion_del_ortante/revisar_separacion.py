"""Verificación de los tres centros cíclicos y del impedimento del ortante."""
from functools import cache
from math import comb
from itertools import product,combinations

I = (0,1,2)


def capa(l):
    return {(x,y,l-x-y) for x in range(l+1) for y in range(l+1-x)}


@cache
def paso(v,i,m=1):
    t = list(v)
    t[i] += m
    return tuple(t)


def ideal(T):
    d = sum(next(iter(T)))
    G = [set() for i in range(d+1)]
    G[d] = set(T)
    for j in range(d,0,-1):
        G[j-1] = {paso(t,i,-1) for t in G[j] for i in I if t[i]}
    return G


def serie_previa(D,r):
    H = [0]*(D-2)
    for k in range(3,D+1):
        n = comb(D,k)-sum(comb(a,k) for a in r)
        for j in range(k-2):
            H[D-k+j] += n*(-1)**j*comb(k-3,j)
    return H


def cae(v,A):
    return any(all(x>=a for x,a in zip(v,u)) for u in A)


def previo(r,m,A):
    n = m+6
    T = capa(n-3)
    centros = []
    longitudes = [2,2,2]
    for i in I:
        v = A[i]
        for j in range(i+1,3):
            v = paso(v,j-1,2-r[j])
        assert min(v)>=0
        centros.append(v)
        for _ in range(r[i]-2):
            longitudes[i] += 1
            n += 1
            if i:
                centros[:i] = [paso(u,i-1) for u in centros[:i]]
            assert all(sum(u)==n-l for u,l in zip(centros,longitudes))
            assert all(sum(map(max,u,t))>=n for u,t in combinations(centros,2))
            U = {t for t in capa(n-3) if not cae(t,centros)}
            assert list(map(len,ideal(U)))==serie_previa(n,longitudes)
            for t in capa(n-4):
                eje = i-1 if i else int(t[0]<v[0])
                assert (paso(t,eje) in U)==(t in T)
            T = U
    assert centros==A
    return T


def caso(r,m):
    D = sum(r)+m
    d = D-3
    a,b,c,z = (r[1],r[2],r[0]+m-1,m-1) if m else (r[1]-1,r[2]-1,r[0],1)
    q = a,b,c
    A = [(a+1,b,z),(0,b+1,c),(a,0,c+1)]
    def etiqueta(v):
        posibles = [i for i in I if v[i]>=q[i] and v[(i+1)%3]<q[(i+1)%3]]
        assert len(posibles)<=1
        return posibles[0] if posibles else 0
    T = previo(r,m,A)
    U = {v for v in capa(d+1) if not cae(v,A)}
    G = ideal(T)
    J = ideal(U)
    H = serie_previa(D,r)
    assert list(map(len,G))==H and J[:-1]==G
    for V in (T,U) if m else (T,):
        for v in V:
            i = etiqueta(v)
            assert not cae(paso(v,i),A)
            for j in I:
                if j!=i and v[j]:
                    u = paso(v,j,-1)
                    assert etiqueta(u)==i
                    if V is T:
                        assert paso(u,i) in V and etiqueta(paso(u,i))==i
    for i in I:
        t = paso(q,(i+2)%3,d-sum(q))
        assert t in T and t[i]==q[i]
        assert A[i] not in G[sum(A[i])]
        assert all(x>=e for x,e in zip(paso(t,i),A[i]))
    R = [j+1-sum(max(0,j+1-D+k) for k in r) for j in range(d+2)]
    for w in (1,2,5):
        esperado = [0]*w+H
        for i in range(w):
            for j,n in enumerate(R):
                esperado[i+j] += n
        if m or w==1:
            K = J if w==1 else ideal({paso(v,etiqueta(v),w-1) for v in U})
            assert list(map(len,K))==esperado
        else:
            assert q in U and all(cae(paso(q,i),A) for i in I)
            for j in range(D):
                assert esperado[j]==sum(not cae(v,A) for v in capa(j))
    return 1


if __name__=='__main__':
    assert __debug__
    for m in (0,1,3,8):
        print("m",m,"ternas de longitudes probadas",
              sum(caso(r,m) for r in product(range(3,6),repeat=3)))
