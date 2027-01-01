"""Árboles en las dos capas y construcción sin dibujo."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache


@lru_cache(None)
def T(n):
    return [(a,b,n-a-b) for a in range(n+1) for b in range(n+1-a)]


def sub(x,y):
    return all(a<=b for a,b in zip(x,y))


def suprimir(u,i):
    return tuple(a-int(j==i) for j,a in enumerate(u))


def arboles(n,S):
    ausente = lambda u: min(u)>=0 and not any(all(x>y for x,y in zip(v,u)) for v in S)
    V=[]
    E=[]
    for k in range(n):
        for u in T(k):
            if not ausente(u):
                continue
            L=[i for i in range(3) if ausente(suprimir(u,i))]
            if not L:
                assert k<=n-2
                V.append(u)
                continue
            C=[]
            for i in L:
                P={j for j,v in enumerate(V) if sub(v,suprimir(u,i))}
                assert P
                fusion=[Q for Q in C if P & Q]
                C=[Q for Q in C if not P & Q]+[P.union(*fusion)]
            for Q in C[1:]:
                a,b=min(C[0]),min(Q)
                assert tuple(map(max,V[a],V[b]))==u
                E.append((a,b,u))
    return V,E


def conteo(n,V,E,u):
    a={i for i,v in enumerate(V) if sub(v,u)}
    r={i:i for i in a}
    for i,j,b in E:
        if sub(b,u):
            assert i in a and j in a and r[i]!=r[j]
            x,y=r[i],r[j]
            r={z:(x if t==y else t) for z,t in r.items()}
    assert len(set(r.values()))<=1
    return bool(a)


def verificar(n,S):
    V,E=arboles(n,S)
    p=Counter(n-sum(v) for v in V)
    p.subtract(n-sum(b) for i,j,b in E)
    assert sum(p[d]*d for d in p)==n
    assert sum(p[d]*d*d for d in p)==n*n
    for k in range(n):
        for u in T(k):
            cubierto=conteo(n,V,E,u)
            assert cubierto!=any(all(x>y for x,y in zip(v,u)) for v in S)
    return len(V),len(E)


def criterio(n,V,E,grados):
    for k in grados:
        for u in T(k):
            A={i for i,v in enumerate(V) if sub(v,u)}
            if len(A)<2:
                continue
            B={min(A)}
            while True:
                C=B.union(*(set((i,j)) for i,j,b in E if (i in B or j in B) and sub(b,u)))
                if C==B:
                    break
                B=C
            if B!=A:
                return False
    return True


if __name__=='__main__':
    for n in range(3,7):
        I=[v for v in T(n) if min(v)]
        t=a=b=0
        for k in range(1,len(I)+1):
            for S in combinations(I,k):
                x,y=verificar(n,S)
                a+=x
                b+=y
                t+=1
        print(n,t,a,b)
    for z in ((0,2,2),None):
        A=[(2,0,1),(2,1,0),(3,0,0)]
        V=A+[x for x in T(4) if x!=z and not any(sub(b,x) for b in A)]
        E=[]
        for (i,v),(j,w) in combinations(enumerate(V),2):
            b=tuple(map(max,v,w))
            if sum(b)<=5 and (z is None or (i,j)!=(0,1)):
                E.append((i,j,b))
        if z is not None:
            borrar=[(7,8),(9,10)]
        else:
            borrar=[(8,9),(9,10),(10,11),(1,9),(1,10),(3,4)]
        assert all((i,j) in [(a,b) for a,b,u in E if sum(u)==5] for i,j in borrar)
        E=[(i,j,u) for i,j,u in E if (i,j) not in borrar]
        p=Counter(6-sum(v) for v in V)
        p.subtract(6-sum(b) for i,j,b in E)
        assert p==Counter({3:3,2:6,1:-15})
        for k in (4,5):
            assert criterio(6,V,E,[k])==((k==4)==(z is None))
        assert not any(sub(b,(2,0,0)) for b in V)
        print(z,len(V),len(E),criterio(6,V,E,[4]),criterio(6,V,E,[5]))
