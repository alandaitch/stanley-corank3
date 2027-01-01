"""MHRX. Construcción con módulo explícito, ceros y ternas opcionales. Python 3.12."""
from collections import defaultdict
from itertools import combinations, permutations
from math import gcd
from random import Random
import sys
import json
from asignar_tres_rayos import verificar

I = range(3)


def mover(v, i, j):
    u = list(v)
    u[i] += 1
    u[j] -= 1
    return tuple(u)


def malla(m):
    hexagonos, rombos, triangulos = [], [], {}
    for x in range(m+1):
        for y in range(x%3, m-x+1, 3):
            v = x,y,m-x-y
            vecinos = {mover(v,i,j) for i,j in permutations(I,2) if v[j]}
            if len(vecinos)==6:
                hexagonos.append((v,vecinos))
                continue
            i = next(i for i in I if not v[i-1])
            S = i*m+v[(i+1)%3]
            assert (S+m)%3==0
            p = (S+m)//3%m
            assert p not in triangulos
            if len(vecinos)==2:
                triangulos[p] = vecinos|{v}
            else:
                assert len(vecinos)==4
                j,k = (i+1)%3,(i+2)%3
                triangulos[p] = {v,mover(v,j,i),mover(v,k,i)}
                rombos.append({v,mover(v,k,i),mover(v,i,j),mover(v,k,j)})
    assert set(triangulos)==set(range(m))
    assert len(rombos)==m-gcd(m,3)
    assert 3*len(hexagonos)+len(rombos)==m*(m-1)//2
    return triangulos,rombos,hexagonos


def lados(T,i):
    l = min(u[i] for u in T)
    r = max(u[i] for u in T)
    return [tuple(sorted(u for u in T if u[i]==v)) for v in (l,r)]


def trasladar(malla, w):
    triangulos,rombos,hexagonos = malla
    ar = {}
    for p,T in triangulos.items():
        for i in I:
            ar[lados(T,i)[0]] = p
    for i in I:
        for T in sorted(rombos+[u for v,u in hexagonos],key=lambda t:-max(u[i] for u in t)):
            A,B = lados(T,i)
            if len(A)==2:
                assert A not in ar
                ar[A] = ar[B]
        assert sorted(h for (u,v),h in ar.items() if u[i]==v[i]==0)==list(range(len(w)))
    G = defaultdict(dict)
    for (u,v),p in ar.items():
        G[u][v] = G[v][u] = w[p]
    cola = [(len(w),0,0)]
    X = {cola[0]:(sum(w),0,0)}
    for u in cola:
        for v,a in G[u].items():
            z = tuple(X[u][j]+a*(v[j]-u[j]) for j in I)
            if v in X:
                assert X[v]==z
            else:
                X[v] = z
                cola.append(v)
    assert len(X)==len(G) and all(min(t)>=0 and sum(t)==sum(w) for t in X.values())
    return ar,X


def construir(pesos, ternas=None):
    w = pesos
    m = len(w)
    assert m>=4 and all(type(a)==int and a>=0 for a in w)
    P = [i for i,a in enumerate(w) if a]
    assert len(P)>=3
    J = {p:j for j,p in enumerate(P)}
    pedidas = None
    if ternas is not None:
        pedidas = {tuple(sorted(t)) for t in ternas}
        assert len(pedidas)==len(ternas)
    M = malla(m)
    ar,X = trasladar(M,w)
    vistos = set()
    for T in M[1]:
        A,B = [ar[l] for i in I if len(l:=lados(T,i)[0])==2]
        assert (2*A+B)%m==0 or (2*B+A)%m==0
        vistos.add(tuple(sorted((A,B))))
    lineas = []
    V = set(X.values())
    for v,T in M[2]:
        b = [ar[lados(T,i)[0]] for i in I]
        assert b==[(((i+1)*m+v[(i+1)%3]-v[i-1])//3)%m for i in I]
        t = tuple(sorted(b))
        assert sum(t)%m==0 and len(set(t))==3
        for e in combinations(t,2):
            assert e not in vistos
            vistos.add(e)
        if min(w[p] for p in t)==0:
            continue
        if pedidas is None or t in pedidas:
            lineas.append(tuple(J[p] for p in t))
            if pedidas is not None:
                pedidas.remove(t)
        else:
            # Se deshace este hexágono en tres rombos.
            V.add(tuple(min(X[u][i] for u in T)+w[b[(i+1)%3]] for i in I))
    assert not pedidas and len(vistos)==m*(m-1)//2
    assert len(P)>3 or not lineas
    z = verificar([w[p] for p in P],lineas,{v for v in V if min(v)>0})
    z['residuos'] = P
    z['modulo'] = m
    return z


def ensayos():
    rng = Random(200127)
    total = [0]*4
    for m in range(4,81):
        for k in range(4):
            w = [1 if k==0 else rng.randint(1,6) for i in range(m)]
            if k>=2:
                for i in rng.sample(range(m),rng.randint(0,m-4)):
                    w[i] = 0
            P = [i for i,a in enumerate(w) if a]
            U = [e for e in combinations(P,3) if sum(e)%m==0]
            if k==3:
                U = rng.sample(U,rng.randint(0,len(U)))
            z = construir(w,U if k==3 else None)
            assert sorted(tuple(P[i] for i in t) for t in z['largas'])==sorted(U)
            total[k] += len(z['maximales'])
    print('De 4 a 80, cuatro casos por tamaño. Maximales por régimen',*total)
    print('Casos',77*4,'maximales',sum(total))
    for m in range(4,11):
        cuenta = 0
        for P in combinations(range(m),3):
            w = [i+1 if i in P else 0 for i in range(m)]
            z = construir(w,[])
            assert len(z['maximales'])==1
            cuenta += 1
        print('Solo tres puntos, sin ternas. Módulo',m,'casos',cuenta)


if __name__=='__main__':
    if sys.argv[1:]==['--entrada']:
        print(json.dumps(construir(**json.load(sys.stdin))))
    else:
        ensayos()
