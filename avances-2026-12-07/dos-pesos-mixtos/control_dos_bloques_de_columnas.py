"""Control de DBCO1. Python 3.10 o posterior, sin -O."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random


def listas(e, azar):
    """Los grupos se asignan a centros disjuntos o a rectas libres."""
    pares = set(combinations(range(e), 2))
    familias = []
    while pares:
        a,b = azar.choice(sorted(pares))
        grupo = {a,b}
        for x in range(e):
            if azar.randrange(2) and all(tuple(sorted([x,y])) in pares for y in grupo):
                grupo.add(x)
        pares.difference_update(combinations(sorted(grupo), 2))
        juntos = [i for i,(d,L) in enumerate(familias)
                  if d and all(not (g & grupo) for g in L)]
        if juntos and azar.randrange(2):
            familias[azar.choice(juntos)][1].append(grupo)
        else:
            familias.append((azar.choice([0,1,4,39,104]),[grupo]))
    return familias


def comprobar(x,y,c,m,n,azar,total):
    assert c<x<y and gcd(c,x)==gcd(c,y)==1
    e=m+n
    B=[x]*m+[y]*n
    X=[sum(B[:k+1]) for k in range(e)]
    familias=listas(e,azar)
    familias.sort(key=lambda L:not any(set(range(m))<=g for g in L[1]))
    D=2*y+1
    altura=[D]*e
    marcas=[set() for _ in range(X[-1]+1)]
    q=Counter()

    def rect(a,h,n=1):
        for i in range(a):
            for j in range(h):
                q[i+j]+=n

    for i,u in enumerate(X):
        marcas[u].add(D)
        rect(B[i],D)

    def subir(f,r):
        return f+(r-f)%c

    def ordinarios(i,h):
        assert h>=altura[i] and (h-altura[i])%c==0
        marcas[X[i]].update(range(altura[i]+c,h+1,c))
        altura[i]=h

    def fase(i):
        return (X[i]+altura[i])%c

    def operar(i,diagonal=False):
        assert B[i]==B[i+1]
        b=B[i]
        s=(fase(i)-fase(i+1))%c
        U=b+s-(b+s)%c
        v=(s-b)%c
        if (not diagonal and not s) or (diagonal and U==b+s):
            return
        if i+2==m:
            ajustar(m,(X[m]+altura[m-1])%c,e)
            assert (altura[m]-altura[m-1])%c==0
            total['guardias']+=1
        F=subir(max(altura)+3*y,altura[i+1])
        ordinarios(i,F+b+s-c)
        ordinarios(i+1,F)
        if diagonal:
            altura[i]=F+U
            altura[i+1]=F+b+s
            for p in range((b+s)%c,U,c):
                marcas[X[i]+p].add(F+b+s-p)
            marcas[X[i+1]].add(F+b+s)
            total['diagonales']+=1
        else:
            altura[i]=F+b+c
            altura[i+1]=F+b+v
            for p in range(s,b,c):
                marcas[X[i]+p].add(F+b)
            marcas[X[i]].add(altura[i])
            marcas[X[i+1]].add(altura[i+1])
            total['intercambios']+=1

    def ajustar(i,t,fin):
        for j in range(c):
            if fase(i)==t:
                return
            assert i<fin-1
            if i==fin-2:
                operar(i)
                operar(i,True)
            else:
                ajustar(i+1,(fase(i)-B[i])%c,fin)
                operar(i)
        raise AssertionError()

    def fijar(T):
        for i in range(m-1):
            ajustar(i,(X[i]+T[i])%c,m)
        for i in range(m,e-1):
            ajustar(i,(X[i]+T[i])%c,e)
        assert all((T[i]-altura[i])%c==0 for i in range(e))

    for d,L in familias:
        G=L+[{i} for i in range(e) if all(i not in h for h in L)]
        for grupo in G:
            masa=d
            for k in sorted(grupo):
                rect(B[k],masa)
                masa+=B[k]
        U,V=[],[]
        for grupo in G:
            i=sum(h<m for h in grupo)
            j=len(grupo)-i
            if i:
                U.append([l*x+j*y for l in reversed(range(i))])
            if j:
                V.append([l*y for l in reversed(range(j))])
        P=max(U)
        Q=max(V)
        U.remove(P)
        V.remove(Q)
        inc=sorted(sum(U,[]))+P+Q+sorted(sum(V,[]))
        i,J=len(P),len(Q)
        d1=azar.randrange(c) if i<m else D%c
        d2=azar.randrange(c) if J<n else D%c
        if P[-1]>Q[0]:
            total['iguales']+=1
            if i==m:
                d2=d1
            else:
                d1=d2
        T=[d1]*m+[d2]*n
        if i<m:
            T[0]+=sum(altura[:m])-m*d1
        if J<n:
            T[-1]+=sum(altura[m:])-n*d2
        fijar(T)
        D+=d
        z=max(altura)+3*y
        for k in reversed(range(e)):
            z=subir(z,altura[k])
            ordinarios(k,z)
            if d+inc[k]:
                altura[k]+=d+inc[k]
                marcas[X[k]].add(altura[k])

    T=[D+X[-1]-p for p in X]
    fijar(T)
    R=(max(altura)+3*y+c-D+c-1)//c
    for i,t in enumerate(T):
        ordinarios(i,t+R*c)
        rect(B[i],c,R)
    hist=[0]*(max(q)+1)
    v=[10**9]*(altura[0]+1)
    for j in reversed(range(e)):
        for u in range(X[j],X[j]-B[j],-1):
            t=10**9
            for h in range(altura[j],0,-1):
                t=0 if h in marcas[u] else min(t,v[h])+1
                v[h]=t
                hist[t]+=1
    assert hist==[q[i] for i in range(max(q)+1)]
    total.update(tableros=1,celdas=sum(hist),listas=len(familias))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    azar=Random(305)
    total=Counter()
    for c,x,y in [(1,2,4),(2,3,5),(3,4,5),(4,5,7),(5,6,7),(5,7,9),(5,8,16),(5,9,11)]:
        for m,n in [(2,2),(2,3),(3,2),(3,3),(4,2),(2,4)]:
            comprobar(x,y,c,m,n,azar,total)
    for k in sorted(total):
        print(k,total[k])
    print('Sin diferencias.')
