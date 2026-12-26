"""Control de la aplicación al rango tres."""
from functools import lru_cache
from itertools import combinations,product

from control import nivel,bajos,histograma,sube,elimina


@lru_cache(None)
def caja(v):
    return set(bajos(tuple(x-1 for x in v)))


def alarga(A,E,f):
    B=set(A)
    for i,Y in enumerate(E):
        for u in Y:
            r=u[:i]+(0,)+u[i:]
            while r in A:
                r=sube(r,i)
            B.update(sube(r,i,j) for j in range(f))
    return B


def maximales(B):
    return {x for x in B if not any(sube(x,i) in B for i in range(3))}


def verifica(A,B,G,f):
    n=sum(G)
    H=histograma(B)
    c=histograma(A)
    R=[i+1-sum(max(0,i+1-n+g) for g in G) for i in range(n-1)]
    for j in range(n+f):
        assert H[j]==c[j-f]+sum(R[i] for i in range(len(R)) if i<=j<i+f)
    assert max(H)==n+f-3


def domina(a,b):
    return all(x>=y for x,y in zip(a,b))


def contactos(n):
    V=list(nivel(n,3))
    P=[v for v in V if min(v)]
    total=0
    for t in range(1,len(P)+1):
        for S in combinations(P,t):
            A=set().union(*(caja(v) for v in S))
            W=[v for v in V if not min(v) or v in S]
            C=[b for j in range(1,n) for b in nivel(j,3) if b not in A]
            incid={b:{x for x in W if domina(x,b)} for b in C}
            pendientes={(b,) for b in C}
            for m in range(1,n+1):
                anteriores=pendientes
                pendientes=set()
                for T in anteriores:
                    suma=m*n-sum(map(sum,T))
                    if suma<n:
                        usados=set().union(*(incid[b] for b in T))
                        for b in C:
                            if b not in T and usados&incid[b] and sum(b)>=suma:
                                pendientes.add(tuple(sorted(T+(b,))))
                    elif suma==n and all(min(b[i] for b in T)==0 for i in range(3)):
                        total+=1
                        E=[{x for k in range(n-1) for x in nivel(k,2)
                            if not any(domina(x,elimina(b,i)) for b in T)} for i in range(3)]
                        G=[n-sum(b) for b in T]
                        B=alarga(A,E,1)
                        verifica(A,B,G,1)
                        assert all(sum(x)==n-2 for x in maximales(B))
    return total


def ejemplo(a,b,c):
    S=((2*a,b,c),(a,a+b,c),(a,b,a+c))
    A=set().union(*(caja(v) for v in S))
    E=[caja(v) for v in [(b,c),(a,a+c),(a,b)]]
    for f in (1,3,8):
        B=alarga(A,E,f)
        verifica(A,B,[a+b,a+c],f)
        sitios={tuple(x+1 for x in v) for v in maximales(B)}
        assert sitios=={sube(S[h],i,f) for h,i in ((0,0),(1,1),(2,1),(2,2))}
    return A,E


def defectos():
    A,E=ejemplo(1,1,2)
    F=set().union(*(caja(v) for v in [(1,1,3),(1,2,2),(3,1,1)]))
    assert histograma(A)==histograma(F)
    Y={x for j in range(4) for x in nivel(j,2)}|{(0,4),(1,3),(2,2)}
    G={x for j in range(4) for x in nivel(j,3)}-{(3,0,0)}
    for f in range(1,13):
        B=alarga(F,E,f)
        verifica(F,B,[2,3],f)
        assert (f,0,1) in maximales(B)
        C=alarga(G,[set(),set(),Y],f)
        verifica(G,C,[2,2,1,1],f)
        assert (3,0,f-1) in maximales(C)


if __name__=='__main__':
    for n in range(3,6):
        print('masa',n,'familias',contactos(n))
    for a,b,c in product(range(1,6),repeat=3):
        ejemplo(a,b,c)
    defectos()
    print('125 ejemplos interiores, dos defectos a doce pesos')
