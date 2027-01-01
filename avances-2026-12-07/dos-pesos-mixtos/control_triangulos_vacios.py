"""Dos búsquedas de recorridos en el triángulo entero."""
from functools import lru_cache
from itertools import combinations, product


def puntos(n):
    return [(a,b,n-a-b) for a in range(n+1) for b in range(n+1-a)]


def encima(v,b):
    return all(x>=y for x,y in zip(v,b))


def vacio(S,b):
    return not any(all(x>y for x,y in zip(v,b)) for v in S)


def contiguos(n,S,V):
    L = [(b,n-sum(b),frozenset(v for v in V if encima(v,b)))
         for r in range(1,n) for b in puntos(r) if vacio(S,b)]
    C = set()

    @lru_cache(None)
    def agregar(b,A,R):
        r = sum(b)
        if r==0:
            C.add(R)
            return
        for q,g,B in L:
            if g<=r and A & B:
                minimo = tuple(map(min,b,q))
                if sum(minimo)==r-g:
                    agregar(minimo,A|B,tuple(sorted((*R,g))))
    for b,g,B in L:
        agregar(b,B,(g,))
    return C


def caminos(n,S,V):
    @lru_cache(None)
    def brazo(v,i):
        if not v[i]:
            return {()}
        soluciones = set()
        for w in V:
            if w[i]>=v[i] or any(x<y for l,(x,y) in enumerate(zip(w,v)) if l!=i):
                continue
            if not vacio(S,tuple(map(min,v,w))):
                continue
            for T in brazo(w,i):
                soluciones.add(tuple(sorted((*T,v[i]-w[i]))))
        return soluciones
    R = set()
    for r in range(1,n+1):
        for b in puntos(r) if r<n else V:
            if not vacio(S,b):
                continue
            L = [{T for v in V if encima(v,b) and v[i]==b[i] for T in brazo(v,i)}
                 for i in range(3)]
            for A,B,C in product(*L):
                G = tuple(sorted(A+B+C+((n-r,) if r<n else ())))
                if len(G)>=2:
                    R.add(G)
    return R


if __name__=='__main__':
    for n in range(3,7):
        B = [v for v in puntos(n) if not min(v)]
        I = [v for v in puntos(n) if min(v)]
        cantidad = perfiles = 0
        for k in range(1,len(I)+1):
            for S in combinations(I,k):
                V = B+list(S)
                R = contiguos(n,S,V)
                assert R==caminos(n,S,V)
                cantidad += 1
                perfiles += len(R)
        print(n,cantidad,perfiles)
