"""Certificado de CTRX. Python 3.12, aserciones activas."""
from collections import Counter
from itertools import permutations, accumulate
from pathlib import Path
from random import Random
import sys
import json


def tabla():
    src = Path(__file__).with_name('AMPLIAR_EL_CICLO.md').read_text()
    lineas = iter(src.split('~~~text\n')[1].split('~~~')[0].splitlines())
    B = {}
    for n in range(10, 20):
        r, palabra = next(lineas).split()
        assert int(r)==len(palabra)==n and set(palabra)<=set('012345')
        A = []
        for fila in 'XYUV':
            f,*v = next(lineas).split()
            assert f==fila and len(v)==n
            A.append(list(map(int,v)))
        B[n] = palabra, A
    assert not list(lineas)
    return B


def roles(i, letra, n):
    return list(permutations([i, (i+1)%n, (i+3)%n]))[int(letra)]


def verificar_bloques(B):
    cnt = 0
    L = {}
    for n,(r,(X,Y,U,V)) in B.items():
        assert X[:3]==[0,13,21] and Y[:3]==[0,9,15]
        assert U[:3]==V[:3]==[0]*3
        assert max(map(abs,U+V))<=3
        Z = [x-y for x,y in zip(X,Y)]
        D = [u-v for u,v in zip(U,V)]
        L[n] = [(X,U,1),(Y,V,-1),(Z,D,2)]
        assert all(len(set(f))==n for f,d,g in L[n])
        x,y,u,v = X+X[:3],Y+Y[:3],U+[1]*3,V+[-1]*3
        for i,l in enumerate(r):
            c,a,b = roles(i,l,n+3)
            assert x[c]<x[a]<x[b] and y[c]<y[b]<y[a]
            assert x[a]-y[b]==x[c]-y[c] and u[a]-v[b]==u[c]-v[c]
            cnt += 1
    revisadas = iguales = 0
    for n in B:
        for (f,d,g),(a,b,h) in zip(L[n],L[10]):
            assert g==h
            for p,t in zip(f,d):
                for q,u in zip(a,b):
                    revisadas += 1
                    if p==q:
                        iguales += 1
                        assert t+u!=g
    print('Posiciones',cnt,'comparaciones',revisadas,'igualdades',iguales)


def retirar(r):
    n = len(r)
    S = {i:[(p,j) for j,p in enumerate(roles(i,l,n)[::-1])] for i,l in enumerate(r)}
    assert max(Counter(p for p,j in set(q for t in S.values() for q in t)).values())<=2
    salida = []
    rondas = 0
    while S:
        rondas += 1
        freq = Counter(q for t in S.values() for q in t)
        J = [i for i,t in S.items() if min(freq[q] for q in t)==1]
        assert J
        for i in J:
            t = S.pop(i)
            salida.append((i,t,next(q for q in t if freq[q]==1)))
    return salida, rondas


def finito(B):
    verificar_bloques(B)
    for r in range(10,20):
        P = [retirar(B[r][0]+B[10][0]*q)[1] for q in range(6)]
        assert max(P)<=5
        print('Rondas',r,*P)


def centros(n,B):
    r = 10+n%10
    H = [r]+[10]*((n-r)//10)
    K = 64**len(H)
    P = []
    for i,h in enumerate(H):
        s,t = 64**i,64**((i+1)%len(H))
        P.extend((K*x+s+u*(t-s),K*y-s+v*(t-s)) for x,y,u,v in zip(*B[h][1]))
    assert all(len(set(f))==n for f in zip(*[(x,y,x-y) for x,y in P]))
    R = ''.join(B[h][0] for h in H)
    for i,l in enumerate(R):
        c,a,b = roles(i,l,n)
        x,y = zip(*P)
        assert x[c]<x[a]<x[b] and y[c]<y[b]<y[a] and x[a]-y[b]==x[c]-y[c]
    return P,R


def ordenes(r,F,E):
    L = {}
    retiros,d = retirar(r)
    assert d<=5
    for i,t,piv in reversed(retiros):
        assert piv not in L
        for p,j in t:
            if (p,j)!=piv:
                L.setdefault((p,j),F[p])
        a,b = [q for q in t if q!=piv]
        T = sorted(E[i],key=lambda e:L[a].index(e[a[0]]),reverse=True)
        R = [e[piv[0]] for e in T]
        L[piv] = R+[u for u in F[piv[0]] if u not in R]
    return L


def interno(f,p,L):
    m = len(f)
    ausente = next(j for j in range(3) if (p,j) not in L)
    a,b = (ausente+1)%3,(ausente+2)%3
    P = []
    for h in f:
        # Las formas y,-x,x-y suman cero. Se usan por orden creciente.
        A = [0,0,0]
        A[a] = (m+1)*L.get((p,a),f).index(h)
        A[b] = L.get((p,b),f).index(h)
        A[ausente] = -sum(A)
        P.append((-A[1],A[0]))
    for j in range(3):
        orden = [t for _,t in sorted(((y,-x,x-y)[j],t) for (x,y),t in zip(P,f))]
        assert L.setdefault((p,j),orden)==orden
    return P


def construir(pesos, filas=None, colineales=()):
    from asignar_tres_rayos import central, esquinas, lugares, verificar
    n = len(pesos)
    assert n>=10 and all(pesos)
    w = [v for f in pesos for v in f]
    assert all(type(v)==int and v>0 for v in w)
    W = list(map(sum,pesos))
    s = list(accumulate(map(len,pesos),initial=0))
    F = [list(range(i,j)) for i,j in zip(s,s[1:])]
    P,r = centros(n,tabla())
    assert set(colineales)<=set(range(n))
    if filas is None:
        filas = [[[0,0,0]] for _ in F]
    assert len(filas)==n
    E = []
    for i,T in enumerate(filas):
        I = (i,(i+1)%n,(i+3)%n)
        assert all(len(t)==3 for t in T)
        for j,g in enumerate(I):
            assert len({t[j] for t in T})==len(T)
            assert all(type(t[j])==int and 0<=t[j]<len(F[g]) for t in T)
        E.append([{g:F[g][k] for g,k in zip(I,t)} for t in T])
    L = ordenes(r,F,E)
    centros_locales = [interno(f,p,L) for p,f in enumerate(F)]
    lineas = [tuple(e.values()) for T in E for e in T]
    for p in colineales:
        if len(F[p])>=3:
            lineas.append(F[p])
    pedidos = {tuple(sorted(e.values())) for T in E for e in T}
    V = set()
    for p,rayos,fijos in lugares(P):
        b = tuple(sum(W[j] for j in f) for f in fijos)
        if p is None:
            X = [L.get((u[0],j),F[u[0]]) if u else [] for j,u in enumerate(rayos)]
            A = []
            if all(X):
                for t in list(pedidos):
                    if all(set(t).intersection(g) for g in X):
                        pedidos.remove(t)
                        A.append(tuple(next(g.index(h) for h in t if h in g) for g in X))
            V.update(central(b,X,w,A))
        elif p in colineales:
            V.update(esquinas(b,W[p],(0,0,0)))
        else:
            for i,U,J in lugares(centros_locales[p]):
                a = tuple(c+sum(w[F[p][h]] for h in u) for c,u in zip(b,J))
                if i is not None:
                    V.update(esquinas(a,w[F[p][i]],(0,0,0)))
                else:
                    V.update(central(a,[[F[p][h] for h in u] for u in U],w,[]))
    assert not pedidos
    return verificar(w,lineas,{v for v in V if min(v)>0})


def ejemplos(B):
    rng = Random(10127)
    for n in range(10,201):
        centros(n,B)
    print('Centros verificados de 10 a 200')
    total = casos = 0
    for n in range(10,31):
        for m in [1,2,3]:
            w = [[rng.randint(1,5) for j in range(m)] for i in range(n)]
            T = [list(zip(*(rng.sample(range(m),m) for j in range(3)))) for i in range(n)]
            if m==3:
                T = [u[:rng.randint(0,m)] for u in T]
            z = construir(w,T,list(range(0,n,3)))
            total += len(z['maximales'])
            casos += 1
    print('Ejemplos completos',casos,'maximales',total)


if __name__=='__main__':
    if sys.argv[1:]==['--entrada']:
        print(json.dumps(construir(**json.load(sys.stdin))))
    else:
        B = tabla()
        finito(B)
        if sys.argv[1:]!=['--finito']:
            ejemplos(B)
