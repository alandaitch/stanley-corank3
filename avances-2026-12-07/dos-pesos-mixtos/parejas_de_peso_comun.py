"""Control y constructor para parejas por tipos de peso. Python 3.12."""
import sys
import json
from collections import Counter
from itertools import accumulate, combinations
from bisect import bisect_left
from random import Random

from mosaicos_de_rombos import malla, trasladar
from asignar_tres_rayos import verificar


def uniforme(pesos):
    d = sum(pesos)
    s = list(accumulate(pesos))[:-1]
    sitios = {(j-i, d-j, i) for i,j in combinations(s,2)}
    return pesos, [], sitios


def proyeccion(sitios, W, eje):
    c = list(accumulate(W))
    for p in sitios:
        assert p[eje]<=c[-1]
        assert p[1]<=c[-1]-c[bisect_left(c,p[eje])]


def revisar(T):
    U,L,P = T
    assert all(isinstance(a,int) and a>0 for a in U)
    proyeccion(P,U,0)
    if not P:
        assert len(U)<=2 or len(L)==1 and set(L[0])==set(range(len(U)))
        return None
    return verificar(U,L,P)


def pegar(T,Q,aristas,fusiones):
    U,L,P = T
    W,J,G = Q
    r,k = len(U),len(W)
    A,D = sum(U),sum(W)
    assert len(aristas)==len(fusiones)==r
    revisar(T)
    revisar(Q)
    R = {(x,y,z+D) for x,y,z in P}|{(x+A,y,z) for x,y,z in G}
    rectas = list(L)+[tuple(r+p for p in l) for l in J]
    reales = Counter()
    virtuales = Counter()
    prev = None
    for i,(X,unidas,pares) in enumerate(zip(accumulate(U),fusiones,aristas)):
        a = U[i]
        for p,q in pares:
            assert 0<=p<k and 0<=q<k and p!=q
            reales[a,max(W[p],W[q]),min(W[p],W[q])] += 1
            rectas.append((i,r+p,r+q))
        V = []
        j = 0
        while j<k:
            if j in unidas:
                assert j+1<k and j+1 not in unidas and W[j]>=W[j+1]
                virtuales[a,W[j],W[j+1]] += 1
                V.append(W[j]+W[j+1])
                j += 2
            else:
                V.append(W[j])
                j += 1
        assert len(V)+len(unidas)==k
        for Z in accumulate(V):
            if prev is not None:
                assert prev[bisect_left(prev,Z)]<=Z+a
            y = A+D-X-Z
            if y>0:
                R.add((X,y,Z))
        prev = list(accumulate(V))
    assert reales==virtuales
    proyeccion(G,V,2)
    salida = U+W,rectas,R
    revisar(salida)
    return salida


def circular(w):
    r = len(w)
    assert r>=5 and r%2
    ar,X = trasladar(malla(r),w)
    orden = [a for (p,q),a in sorted(ar.items()) if p[2]==q[2]==0]
    assert sorted(orden)==list(range(r))
    U = [w[i] for i in orden]
    L = [t for t in combinations(range(r),3) if sum(orden[i] for i in t)%r==0]
    P = {v for v in X.values() if min(v)>0}
    T = U,L,P
    revisar(T)
    return T,orden


def duplicar(T,w,v):
    r = len(T[0])
    assert r>=3 and r%2
    W = [max(v,w),min(v,w)]+[w]*(r-1)
    e = 0 if v>=w else 1
    A = [i for i in range(r+1) if i!=e]
    aristas = []
    for i in range(r):
        M = [(e,A[i])]+[(A[i-j],A[(i+j)%r]) for j in range(1,(r+1)//2)]
        aristas.append(M)
    d = len({tuple(sorted(a)) for M in aristas for a in M})
    assert 2*d==r*(r+1)
    return pegar(T,uniforme(W),aristas,[set(range(0,r,2)) for _ in range(r)])


def constructor(pesos,capas):
    if len(pesos)==3:
        T = pesos,[(0,1,2)],set()
        orden = list(range(3))
    else:
        T,orden = circular(pesos)
    viejas = len(pesos)*(len(pesos)-1)//2-3*len(T[1])
    for w,v in capas:
        T = duplicar(T,w,v)
        m = len(T[0])
        assert m*(m-1)//2-3*len(T[1])==viejas
    d = revisar(T)
    assert d is not None
    d['orden_inicial'] = orden
    d['ordinarias'] = viejas
    return d


def aleatorio(rng,redistribuir):
    r = rng.randint(2,7)
    U = [rng.randint(1,6) for _ in range(r)] if not redistribuir else [1]*r
    W = []
    aristas = [[] for _ in U]
    fusiones = [set() for _ in U]
    for v in range(2,rng.randint(3,5)+1):
        u = v+6
        k = rng.randint(r,r+2)
        inicio = len(W)
        W.extend([u,v]*k)
        h = []
        for a in U:
            bajo = h[-1] if h and a<v and not redistribuir else 0
            h.append(rng.randint(bajo,k))
        for i,t in enumerate(h):
            for j in range(t):
                aristas[i].append((inicio+2*j,inicio+2*((j+i)%k)+1))
        if redistribuir:
            h.sort()
        for i,t in enumerate(h):
            fusiones[i].update(inicio+2*j for j in range(t))
    return pegar(uniforme(U),uniforme(W),aristas,fusiones)


def recta_interior(k,w):
    # k-1 puntos en una recta y un punto exterior.
    W = [w]*k
    G = {(w,j*w,(k-1-j)*w) for j in range(1,k-1)}
    Q = W,[tuple(range(k-1))],G
    U = [1+(i%4) for i in range(k-1)]
    return pegar(uniforme(U),Q,[[(i,k-1)] for i in range(k-1)],[{0} for i in U])


def ensayos():
    rng = Random(31701)
    grupos = {}
    for r in range(3,18,2):
        for j in range(1,4):
            pesos = [rng.randint(1,8) for _ in range(r)]
            capas = [(rng.randint(1,5),rng.randint(1,6)) for _ in range(j)]
            w = constructor(pesos,capas)
            grupos.setdefault('Steiner' if r==3 else 'Círculo',[]).append(len(w['maximales']))
    for k in range(4,17):
        grupos.setdefault('Recta interior',[]).append(len(recta_interior(k,2+k%4)[2]))
    for t in (False,True):
        for _ in range(30):
            G = aleatorio(rng,t)
            grupos.setdefault('Redistribución' if t else 'Varios tipos',[]).append(len(G[2]))
    for nombre,g in grupos.items():
        print(nombre,'ensayos',len(g),'maximales',sum(g))


if __name__=='__main__':
    if sys.argv[1:]==['--entrada']:
        print(json.dumps(constructor(**json.load(sys.stdin))))
    else:
        assert len(sys.argv)==1
        ensayos()
