"""Búsqueda independiente por monomios en cajas acotadas."""
from itertools import product
from collections import Counter
from functools import lru_cache

def puntos(n,c):
    if c==1:
        yield (n,)
    else:
        for j in range(n+1):
            for x in puntos(n-j,c-1):
                yield (j,)+x

@lru_cache(None)
def caja(v,i,f):
    return set(product(*(range(a+f*(i==j)) for j,a in enumerate(v))))

def union(V,f):
    return set().union(*(caja(v,i,f) for v,i in V))

def acepta(V,f,G,R):
    A=Counter(sum(x) for x in union(V,f))
    A.subtract(f+sum(x) for x in G)
    for k,r in enumerate(R):
        for j in range(f):
            A[k+j]-=r
    return not any(A.values())

def control(c,D):
    n=c+D-1
    S=[x for x in puntos(n,c) if min(x)]
    origen=[(x,i) for x in puntos(n,c) for i in range(c)
            if all(x[j] for j in range(c) if i!=j)]
    tot=ok=ex=0
    for m in range(1,2**len(origen)):
        V=[v for k,v in enumerate(origen) if (m>>k)&1]
        ocupados={v for v,i in V if v in S}
        if len(S)>2 and not ocupados:
            continue
        restantes=[v for v in S if v not in ocupados]
        ejes=set(i for v,i in V)
        A={i:[p for p in V if p[1]==i] for i in ejes}
        B={i:union(A[i],0) for i in ejes}
        C={i:union(A[i],D+1) for i in ejes}
        cruces=all(C[i]&C[j]<=B[i]&B[j] for i in ejes for j in ejes if i<j)
        cuenta=Counter(sum(x) for x in union(V,D+1))
        R=[cuenta[k]-cuenta[k-1] for k in range(D+1)]
        for z in range(2**len(restantes)):
            T=ocupados|{v for k,v in enumerate(restantes) if (z>>k)&1}
            if not T:
                continue
            G=union([(v,0) for v in T],0)
            valido=cruces and T==ocupados
            assert acepta(V,D+2,G,R)==valido
            if acepta(V,D+1,G,R)!=valido:
                assert not valido and not all(B.values())
                ex+=1
            if valido:
                assert all(acepta(V,f,G,R) for f in (*range(1,D+1),3*n))
                ok+=1
            tot+=1
    print(c,D,tot,ok,ex,flush=True)

def ejemplo():
    S=[(1,5,2),(3,2,3),(2,1,5)]
    V=[(x,0) for x in S+[(0,7,1)]]
    G=union(V,0)
    numerador=Counter()
    for x in G:
        for i,a in enumerate([1,-3,3,-1]):
            numerador[sum(x)+i]+=a
    assert numerador==Counter({0:1,3:-2,4:-2,6:4,7:2,8:-3})
    assert all(acepta(V,f,G,[1,2,3,4,3,2,1]) for f in range(1,41))
    vacios=[b for b in puntos(4,3) if b not in G]
    contactos=S+[x for x in puntos(8,3) if not min(x)]
    assert not any(all(min(x,y)==0 and max(x,y)<=z for x,y,z in zip(b,a,w))
                   for b,a,w in product(vacios,vacios,contactos))
    print('4+4',len(G),len(vacios),len(contactos))

if __name__=='__main__':
    for c,D in [(2,1),(2,2),(2,3),(2,4),(3,1),(4,1),(3,2)]:
        control(c,D)
    ejemplo()
