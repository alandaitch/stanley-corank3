"""Árbol de solapes. Comprobación por cilindros y por traslaciones."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from random import Random

I=range(3)


@lru_cache(None)
def nivel(t):
    return [(x,y,t-x-y) for x in range(t+1) for y in range(t-x+1)]


def sube(v,i,f=1):
    return v[:i]+(v[i]+f,)+v[i+1:]


def fuera(v,i):
    return v[:i]+v[i+1:]


def domina(a,b):
    return all(x>=y for x,y in zip(a,b))


def actua(v,E):
    return any(fuera(v,i) in E[i] for i in I)


def origenes(n,E):
    return [v for t in range(1,n) for v in nivel(t)
            if not actua(v,E) and all(actua(sube(v,i,-1),E) for i in I if v[i])]


def proyecta(n,B):
    return [{(x,y) for x in range(n-1) for y in range(n-1-x)
             if not any(domina((x,y),fuera(b,i)) for b in B)}
            for i in I]


def etiquetas(n,B):
    padre={v:v for v in B}
    def raiz(x):
        while padre[x]!=x:
            x=padre[x]
        return x
    las=[(tuple(map(max,zip(u,v))),u,v) for u,v in combinations(B,2)]
    A=[]
    for l,u,v in sorted(las,key=lambda x:sum(x[0])):
        if raiz(u)!=raiz(v):
            assert sum(l)<=n
            A.append(l)
            padre[raiz(u)]=raiz(v)
    assert len(A)==len(B)-1
    assert sum(map(sum,B))==sum(map(sum,A))
    return A


def condiciones(n,B,A):
    P=[]
    for u,mult in Counter(A).items():
        d=n-sum(u)
        L=[{i for i in I if v[i]<u[i]} for v in B if domina(u,v)]
        K=set().union(*L)
        zonas=[]
        for i in K:
            U=next((s for s in zonas if i in s),None)
            if U is None:
                U={i}
                zonas.append(U)
            while any(U&s and s-U for s in L):
                U.update(set().union(*(s for s in L if s&U)))
        assert len(zonas)==mult+1
        if not d:
            P.append(('cero',[{u}]))
        elif len(K)==2:
            k=next(i for i in I if i not in K)
            P.append(('dos',[{sube(u,k,d)},{x for x in nivel(n) if domina(x,u) and x[k]==u[k]}]))
        elif len(zonas)==2:
            par=next(L for L in zonas if len(L)==2)
            P.append(('mixto',[{sube(u,i,d)} for i in par]))
        else:
            P.append(('tres',[{sube(u,i,d)} for i in I]))
    return P


def test(n,S,P):
    return all(any(not min(v) or v in S for v in T) for _,partes in P for T in partes)


def ideal(S):
    return set().union(*(set(product(*(range(x) for x in v))) for v in S))


def numerador(A):
    N=Counter()
    for v in A:
        for j,x in enumerate((1,-3,3,-1)):
            N[sum(v)+j]+=x
    return N


def directo(X,E,n,G,f):
    N=numerador(X)
    M=Counter({k+f:x for k,x in N.items()})
    M[0]+=1
    M[f]-=1
    for g in G:
        M[n-g]-=1
        M[n+f-g]+=1
    M[n]+=len(G)-1
    M[n+f]-=len(G)-1
    J=set(X)
    for i in I:
        for u in E[i]:
            a=u[:i]+(0,)+u[i:]
            while a in X:
                a=sube(a,i)
            J.update(sube(a,i,k) for k in range(f))
    H=numerador(J)
    puro=all(sum(v)==n+f-3 or any(sube(v,i) in J for i in I) for v in J)
    return H==M,puro


def diagramas(n):
    def amplia(x,alt,U):
        if alt==0 or x==n-1:
            yield frozenset(U)
        else:
            for a in range(min(n-1-x,alt)+1):
                yield from amplia(x+1,a,U|{(x,k) for k in range(a)})
    return list(amplia(0,n-1,set()))


def prueba(n):
    Y=diagramas(n)
    cilindros=casos=admitidos=0
    tipos=Counter()
    for E in product(Y,repeat=3):
        if not any(E):
            continue
        if any(sum(fuera(v,i) in E[i] for i in I)>1 for v in nivel(n-2)):
            continue
        B=origenes(n,E)
        A=etiquetas(n,B)
        assert proyecta(n,B)==list(E)
        neto=Counter(n-sum(v) for v in B)
        neto.subtract(n-sum(v) for v in A)
        if any(t and x<0 for t,x in neto.items()):
            continue
        G=tuple(neto.elements())
        if len(G)<2:
            continue
        assert sum(G)==n and neto[0]==1-len(G)
        cilindros+=1
        P=condiciones(n,B,A)
        V=[tuple(x+1 for x in v) for v in nivel(n-3) if actua(v,E)]
        for t in range(1,len(V)+1):
            for S in combinations(V,t):
                casos+=1
                ok=test(n,S,P)
                X=ideal(S)
                for f in (1,3):
                    assert all(directo(X,E,n,G,f))==ok
                if ok:
                    admitidos+=1
                    tipos.update(k for k,_ in P)
    print('masa',n,'cilindros',cilindros,'casos',casos,'positivos',admitidos,'tipos',dict(tipos))


def escalera(W):
    return [(sum(W[:i]),sum(W[i:])) for i in range(1,len(W))]


def rectas(a,L,V,k):
    r=sum(L)
    P,B=a+r,sum(V)
    n=P+B
    b,c=sum(V[:k]),sum(V[k:])
    h=next(j for j in range(1,k+1) if sum(V[:j])>=r)
    assert sum(V[:h])<=r+V[0] and V[-1]>=r-L[0]
    assert len(L)==1 or r-L[-1]<=V[0]<=r
    S={(a,x,y) for x,y in escalera(V[:k]+[r]+V[k:])}
    for j in range(1,len(L)+1):
        p=sum(L[:j])
        for u,v in escalera(V)+([(0,B)] if p<r else []):
            S.add((a+r-p+u,p,v))
    X=ideal(S)
    N=Counter({0:1,n:1-(len(L)+1)*len(V)})
    N[P]-=1
    N[B]-=1
    for w in [a]+L:
        N[n-w]+=len(V)
        for u in V:
            N[n-u-w]-=1
    for u in V:
        N[n-u]+=len(L)+1
    assert numerador(X)==N
    Z=[(n-r,0,0),(a,r,0),(0,b,c)]
    E=proyecta(n,Z)
    assert not E[0] and E[1] and E[2]
    assert sorted(origenes(n,E))==sorted(Z)
    assert all(actua(tuple(x-1 for x in v),E) for v in S)
    assert test(n,S,condiciones(n,Z,etiquetas(n,Z)))
    for f in (1,3):
        assert all(directo(X,E,n,[P,B],f))
    if min(b,c)>P and V[-1]>max(r,a+r-L[0]) and V[0]!=r:
        for i in I:
            for j in (P,B):
                if any(v[i]>j for v in S):
                    continue
                for v in nivel(n):
                    if v[i]==j and (not min(v) or v in S):
                        assert sube(v,i,-j) in X
            T={fuera(u,i) for u in X}
            for j in range(1,n):
                Y=T|set(product(range(j),range(n-j)))
                assert Counter(map(sum,Y))!=Counter(x+y for x in range(P) for y in range(B))
        return 1
    return 0


def familias():
    azar=Random(417)
    parejas=separados=0
    for l in range(1,5):
        for _ in range(15):
            L=[azar.randint(1,3) for _ in range(l)]
            a=azar.randint(1,4)
            r=sum(L)
            inicial=[r] if r==1 else [r-1,azar.randint(1,2)]
            V=inicial+[a+3]+[a+r+2]
            separados+=rectas(a,L,V,len(V)-1)
            separados+=rectas(a,L,[r,a+3,r+2],1)
            parejas+=2
    for a,r in product(range(1,5),repeat=2):
        separados+=rectas(a,[r],[a+r+1,a+r+2],1)
        parejas+=1
    print('dos rectas',parejas,'separaciones verificadas',separados)


def triple():
    n=7
    B=list(set(permutations((1,2,2)))|set(permutations((0,3,3))))
    E=proyecta(n,B)
    S={v for v in nivel(n) if min(v)}
    G=[1,2,2,2]
    P=condiciones(n,B,etiquetas(n,B))
    assert test(n,S,P)
    T=S-{(3,2,2)}
    assert not test(n,T,P)
    for f in range(1,10):
        assert directo(ideal(S),E,n,G,f)==(True,True)
        assert directo(ideal(T),E,n,G,f)==(True,False)
    print('solape triple, dos familias a nueve pesos')


if __name__=='__main__':
    for n in range(3,6):
        prueba(n)
    familias()
    triple()
