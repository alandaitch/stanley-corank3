"""Revisión independiente de MBEX1 y MBEX2. Python 3.12."""
from itertools import accumulate, combinations
from functools import lru_cache
from random import Random
from bisect import bisect_left
from collections import Counter


@lru_cache(None)
def filas(n):
    F = {}
    for h in range(1,n):
        p = 1<<h.bit_length()
        def clave(t):
            bloque = t[0]//p
            return (bloque,t[bloque%2])
        F[h] = sorted([(i,i^h) for i in range(n) if i<i^h],key=clave)
        assert len(F[h])==n//2 and len(set(v for t in F[h] for v in t))==n
    return F


def cotas(a):
    n = len(a)
    F = filas(n)
    G = {}
    antes = None
    for h in range(1,n):
        pref = list(accumulate((a[i]+a[j] for i,j in F[h]),initial=0))
        if h>1:
            avance = [u-v for u,v in zip(pref,antes)]
            u = h&-h
            b = 1<<(h.bit_length()-1)
            estimado = [0]*(n//2+1)
            if h==b:
                for i in range(0,n,2*h):
                    d = 0
                    for j in range(h//2):
                        d += a[i+h+j]-a[i+h-1-j]
                        estimado[i//2+j+1] = estimado[i//2+h-j-1] = d
            else:
                for p in range(0,n//2,2*u):
                    bloque = p//b
                    B = sorted(t[1-bloque%2] for t in F[h][p:p+2*u])
                    assert B==list(range(B[0],B[0]+2*u))
                    d = 0
                    for j in range(u):
                        d += a[B[u+j]]-a[B[u-1-j]]
                        estimado[p+j+1] = estimado[p+2*u-j-1] = d
            assert min(avance)>=0 and avance==estimado
            G[h] = max(avance)
            assert G[h]<=n//4*(a[-1]-a[0])
        antes = pref
    return G


def proyeccion(P,ejes,W):
    C = list(accumulate(W))
    for p in P:
        x,y = [p[e] for e in ejes]
        assert y<=C[-1]-C[bisect_left(C,x)]


def exterior(a):
    n = len(a)
    m = n//2
    orden = [x for i in reversed(range(m)) for x in (i,n-1-i)]
    borrar = [m-1]+[i for i in range(n-1) if i not in (m-1,m)]
    S = sum(a)
    P = set()
    x = 0
    for i in borrar:
        x += a[i]
        orden.remove(i)
        for z in list(accumulate(a[k] for k in orden))[:-1]:
            P.add((x,S-x-z,z))
    assert len(P)==(n-1)*(n-2)//2
    proyeccion(P,(0,1),a)
    proyeccion(P,(2,1),[a[i]+a[j] for i,j in reversed(filas(n)[n-1])])
    return P


def ampliar(P,w,n):
    H = w[1:n]
    A = w[n:2*n]
    D,S = sum(A),sum(H)
    R = {(x+S,y,z) for x,y,z in exterior(A)}
    # Construir cada losa en su posición definitiva.
    x = 0
    for h in range(1,n):
        x += w[h]
        Z = list(accumulate(A[p]+A[q] for p,q in reversed(filas(n)[h])))
        for z in Z:
            if D+S-x-z>0:
                R.add((x,D+S-x-z,z))
    U = {(x,y) for x,y,z in R if z==D}
    assert U=={(s,S-s) for s in list(accumulate(H))[:-1]}
    proyeccion(P,(0,1),H)
    R.update((x,y,z+D) for x,y,z in P)
    proyeccion(R,(0,1),H+A)
    return R


def serie(P,W):
    D = sum(W)
    N = len(W)-1
    esperado = Counter({0:1})
    for i in range(1,N+1):
        esperado[D-W[i]] += (N-3)//2
    lineas = 0
    for i,j in combinations(range(1,N+1),2):
        k = i^j
        if k>j:
            esperado[D-W[i]-W[j]-W[k]] -= 1
            lineas += 1
    K = 1-N+2*lineas
    assert len(P)==K
    esperado[D] -= K
    assert all(sum(t)==D and min(t)>0 for t in P)
    # Sumar por columnas de alturas.
    grupos = [[] for i in range(D+1)]
    for x,y,z in P:
        grupos[x].append((y,z))
    altas = [0]*(D+1)
    dif = [0]*(D+1)
    for x in range(D-1,0,-1):
        for y,z in grupos[x]:
            altas[y] = max(altas[y],z)
        v = 0
        for y in range(D-x-1,0,-1):
            v = max(v,altas[y])
            if v:
                dif[x+y-2] += 1
                dif[x+y-2+v] -= 1
    for _ in range(2):
        dif = [a-b for a,b in zip(dif,[0]+dif)]
    assert dif==[esperado[i] for i in range(D+1)]


def ensayar(w):
    n = 4
    P = set()
    puntos = pasos = ajustados = 0
    while n<len(w):
        G = cotas(w[n:2*n])
        assert all(w[t]>=G[t] for t in G)
        ajustados += min(w[2:n])<n//4*(w[2*n-1]-w[n])
        P = ampliar(P,w,n)
        serie(P,w[:2*n])
        puntos += len(P)
        pasos += 1
        n *= 2
    return pasos,puntos,ajustados


def ejecutar():
    V = 0
    for d in range(2,8):
        n = 2**d
        for h in range(n):
            cotas([int(i>=h) for i in range(n)])
            V += 1
    print('Vectores escalón de longitudes 4 a 128',V)
    rng = Random(139)
    E = []
    for r in range(3,8):
        N = 1<<r
        m = N//2
        E.append(ensayar([0]+[1]*(N-1)))
        for j in (1,m//2,m-1):
            afuera = [1]*j+[2]*(m-j)
            b = max(1,max(cotas(afuera).values()))
            w = [0,3]+[b]*(m-2)+afuera
            E.append(ensayar(w))
        if r<=5:
            E.append(ensayar([0]+[N*N//16+i for i in range(1,N)]))
            for _ in range(5):
                w = [0]+[1]*(N-1)
                n = m
                while n>=4:
                    w[n:2*n] = [w[n]+v for v in sorted(rng.choices([0,1,2],k=n))]
                    G = cotas(w[n:2*n])
                    w[2:n] = [max(1,max(G.values()))]*(n-2)
                    n //= 2
                E.append(ensayar(w))
    print('Ejemplos',len(E),'pasos, sitios y pasos fuera de la cota uniforme',tuple(map(sum,zip(*E))))


if __name__=='__main__':
    ejecutar()
