"""Verificación de las condiciones finitas y la inserción desde peso cero."""
from functools import lru_cache
from itertools import combinations, product


def nivel(n,c):
    if c==1:
        yield n,
    else:
        for i in range(n+1):
            for cola in nivel(n-i,c-1):
                yield (i,)+cola


def multiconjuntos(n,b=1):
    if n==0:
        yield ()
    else:
        for i in range(b,n+1):
            for cola in multiconjuntos(n-i,i):
                yield (i,)+cola


@lru_cache(None)
def caja(v):
    return frozenset(product(*(range(x) for x in v)))


def desplazar(v,i,f):
    return tuple(x+f*(j==i) for j,x in enumerate(v))


def serie(A,h):
    B = [0]*(h+1)
    for u in A:
        B[sum(u)] += 1
    return tuple(B)


def contraccion(n,c):
    if c==2:
        yield (1,)*n
    elif c==3:
        for G in multiconjuntos(n):
            if len(G)>=2:
                yield tuple(i+1-sum(max(0,i+1-n+g) for g in G) for i in range(n-1))
    else:
        assert n==c==4
        # N=cuatro puntos independientes, el soporte del nuevo punto
        # tiene entre dos y cuatro elementos.
        for j in (1,2,3):
            yield 1,j


def objetivo(H,R,f):
    B = [0]*f+list(H)
    for a in range(f):
        for i,x in enumerate(R):
            B[a+i]+=x
    return tuple(B)


def ensayar(n,c):
    D = n-c+1
    I = [v for v in nivel(n,c) if min(v)]
    borde = [(v,v.index(0)) for v in nivel(n,c) if v.count(0)==1]
    F = list(range(1,D+3))+[D+5]
    total = aceptados = fallas = 0
    for l in range(1,len(I)+1):
        for S in combinations(I,l):
            G = set().union(*(caja(v) for v in S))
            H = serie(G,D-1)
            pares = list(product(S,range(c)))+borde
            cilindro = {(v,i):caja(desplazar(v,i,D+1-v[i])) for v,i in pares}
            for R in contraccion(n,c):
                metas = {f:objetivo(H,R,f) for f in F}
                for A in combinations(pares,l+R[-1]):
                    total+=1
                    U,C = [set() for _ in range(c)],[set() for _ in range(c)]
                    for v,i in A:
                        U[i].update(caja(v))
                        C[i].update(cilindro[v,i])
                    cobertura = set().union(*U)==G
                    cruces = all((C[i]&C[j])<=(U[i]&U[j])
                                 for i,j in combinations(range(c),2))
                    union = set().union(*C)
                    cil = serie(union,c*D)
                    perfil = (cil[0],)+tuple(cil[j]-cil[j-1] for j in range(1,D+1)) == R
                    perfil &= all(sum(u)<D for i,j in combinations(range(c),2) for u in C[i]&C[j])
                    correcto = cobertura and cruces and perfil
                    @lru_cache(None)
                    def exito(f):
                        T = set().union(*(caja(desplazar(v,i,f)) for v,i in A))
                        return serie(T,D+f-1)==metas[f]
                    assert exito(D+2)==exito(D+5)==correcto
                    if correcto:
                        aceptados+=1
                        assert all(map(exito,F))
                    elif exito(D+1):
                        assert any(C[i] and not U[i] for i in range(c))
                        fallas+=1
    print('rango',c,'masa',n,'elecciones',total,'positivas',aceptados,'solo umbral inferior',fallas)


def dilataciones():
    S = ((1,5,2),(3,2,3),(2,1,5))
    for k in range(1,9):
        n = 8*k
        V = [tuple(k*x for x in v) for v in S]
        A = V+[(0,7*k,k)]
        H = serie(set().union(*(caja(v) for v in V)),n-3)
        num = [0]*(n+1)
        for i,z in enumerate(H):
            for j,c in enumerate((1,-3,3,-1)):
                num[i+j]+=z*c
        assert {i:x for i,x in enumerate(num) if x}=={0:1,3*k:-2,4*k:-2,6*k:4,7*k:2,8*k:-3}
        R = tuple(min(i+1,n-i-1) for i in range(n-1))
        for f in (1,n-1,n,2*n):
            T = set().union(*(caja(desplazar(v,0,f)) for v in A))
            assert serie(T,n+f-3)==objetivo(H,R,f)
        candidatos = [u for u in nivel(4*k,3)
                      if not any(all(x<y for x,y in zip(u,v)) for v in V)]
        for u,v in combinations(candidatos,2):
            if any(min(x,y) for x,y in zip(u,v)):
                continue
            p = tuple(max(x,y) for x,y in zip(u,v))
            assert sum(p)==n and min(p)>0 and p not in V
    print('separación, dilataciones 1 a 8, cuatro pesos por dilatación')


if __name__=='__main__':
    for c,nmax in ((2,5),(3,4),(4,4)):
        for n in range(c,nmax+1):
            ensayar(n,c)
    dilataciones()
