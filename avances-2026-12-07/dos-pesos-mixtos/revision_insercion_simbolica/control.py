"""Comparación del descenso con todas las elecciones de orígenes pequeños."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

I=range(3)


@lru_cache(None)
def nivel(n):
    return tuple((x,y,n-x-y) for x in range(n+1) for y in range(n+1-x))


def familias(n,a=1):
    if not n:
        yield ()
    for g in range(a,n+1):
        for cola in familias(n-g,g):
            yield (g,)+cola


@lru_cache(None)
def base(n):
    capas=[]
    sitio={}
    for j in range(n):
        capas.append(0)
        for u in nivel(j):
            sitio[u]=1<<len(sitio)
            capas[-1]|=sitio[u]
    P={}
    for v in nivel(n):
        for i in I:
            if any(not v[j] for j in I if j!=i):
                continue
            C=G=0
            for u,m in sitio.items():
                if all(u[j]<v[j] for j in I if j!=i):
                    C|=m
                    if u[i]<v[i]:
                        G|=m
            P[v,i]=(C,G)
    return capas,sitio,P


def exito(A,datos,perfil):
    capas,sitio,P=datos
    X=[0,0,0]
    Y=[0,0,0]
    for v,i in A:
        c,g=P[v,i]
        X[i]|=c
        Y[i]|=g
    if any((X[i]&X[j])&~(Y[i]&Y[j]) for i,j in combinations(I,2)):
        return None
    C=X[0]|X[1]|X[2]
    if any((C&z).bit_count()!=d for z,d in zip(capas,perfil)):
        return None
    return C


def meta(G):
    n=sum(G)
    I=[]
    for j in range(n-1):
        I.append((I[-1] if I else 0)+j+1-sum(max(0,j+1-n+g) for g in G))
    return I


def anterior(x,i):
    return x[:i]+(x[i]-1,)+x[i+1:]


def cortes(S,G,A,C,datos):
    n=sum(G)
    B=[]
    sitio=datos[1]
    for j in range(1,n):
        for u in nivel(j):
            if not (sitio.get(u,0)&C) and all(C&sitio[anterior(u,i)] for i in I if u[i]):
                B.append(u)
    T={b:set() for b in B}
    Q=Counter(n-sum(u) for u in B)
    positivo=[]
    etiquetas={}
    formas=set()
    def explorar(u,padre=None):
        yield u
        for w in T[u]:
            if w!=padre:
                yield from explorar(w,u)
    for v in S:
        for i in I:
            formas.update(v[i]-x[i] for x in [*S,(0,0,0)] if v[i]>x[i])
    activos={B[0]}
    while len(activos)<len(B):
        d,u,v=max((n-sum(map(max,zip(u,v))),u,v) for v in B if v not in activos for u in activos)
        assert d>=0
        activos.add(v)
        T[u].add(v)
        T[v].add(u)
        w=tuple(map(max,zip(u,v)))
        etiquetas[u,v]=w
        if d:
            assert d in formas
            positivo.append(d)
            Q[d]-=1
    assert len(positivo)<=len(S)
    assert sorted(Q.elements())==sorted(G)
    bordo=set()
    for (u,v),w in etiquetas.items():
        if sum(w)!=n or min(w):
            continue
        X=set(explorar(u,v))
        Y=set(B)-X
        b=tuple(map(min,zip(*X)))
        c=tuple(map(min,zip(*Y)))
        assert tuple(x+y for x,y in zip(b,c))==w
        for U,z in ((X,b),(Y,c)):
            val=n-sum(n-sum(x) for x in U)
            val+=sum(n-sum(q) for (a,d),q in etiquetas.items() if a in U and d in U)
            assert sum(z)==val and val>0
        bordo.add((w,w.index(0)))
    assert bordo=={(v,i) for v,i in A if min(v)==0}
    return len(positivo)


def soluciones(S,G,k):
    n=sum(G)
    sk=tuple(tuple(k*x for x in v) for v in S)
    gk=tuple(k*g for g in G)
    perfil=meta(gk)
    datos=base(k*n)
    bordes=[p for p in datos[2] if not min(p[0])]
    total=0
    pares=set()
    for mascaras in product(range(1,8),repeat=len(S)):
        Q=tuple((v,i) for v,m in zip(sk,mascaras) for i in I if m>>i&1)
        faltan=len(sk)+len(gk)-1-len(Q)
        if faltan<0:
            continue
        for b in combinations(bordes,faltan):
            total+=1
            A=frozenset(Q+b)
            C=exito(A,datos,perfil)
            if C is None:
                continue
            cortes(sk,gk,A,C,datos)
            assert all(all(x%k==0 for x in v) for v,i in A)
            pares.add(frozenset((tuple(x//k for x in v),i) for v,i in A))
    return total,pares


def matriz(n):
    V=[v for v in nivel(n) if min(v)]
    for k in (1,2,3):
        cuenta=admite=0
        if k==1:
            ref={}
        for h in range(1,len(V)+1):
            for S in combinations(V,h):
                for G in familias(n):
                    if len(G)<2:
                        continue
                    t,A=soluciones(S,G,k)
                    cuenta+=t
                    admite+=len(A)
                    if k==1:
                        ref[S,G]=A
                    else:
                        assert ref[S,G]==A
        print('masa',n,'factor',k,'candidatas',cuenta,'soluciones',admite)


def ejemplo():
    S=((1,5,2),(3,2,3),(2,1,5))
    for k in (1,2,3,4):
        W=tuple(tuple(k*x for x in v) for v in S)
        G=(4*k,4*k)
        A={(v,0) for v in W+((0,7*k,k),)}
        datos=base(8*k)
        C=exito(A,datos,meta(G))
        assert C
        assert cortes(W,G,A,C,datos)==3
    print('cuatro dilataciones de la inserción con masas 4,4')


if __name__=='__main__':
    for n in (3,4):
        matriz(n)
    ejemplo()
