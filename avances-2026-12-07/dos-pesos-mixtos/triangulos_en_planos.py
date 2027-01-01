"""Controles TPLNX1. Python 3.12 con aserciones activas."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial
from random import Random


def plano(q):
    """Puntos afines 0..q²-1 e infinitos q²..q²+q. Orden primo."""
    V = tuple(range(q*q+q+1))
    L = [frozenset([x*q+(a*x+b)%q for x in range(q)]+[q*q+a])
         for a,b in product(range(q),repeat=2)]
    L.extend(frozenset([x*q+y for y in range(q)]+[q*q+q]) for x in range(q))
    L.append(frozenset(range(q*q,q*q+q+1)))
    J = {(x,y):A for A in L for x,y in permutations(A,2)}
    assert len(L)==len(V) and len(J)==len(V)*(len(V)-1)
    return V,L,J


def compatibles(P,Q):
    G = {3*a+b for a,b in zip(P,Q) if a!=b}
    return all(not (3*a+b in G and 3*b+a in G) for a,b in combinations(range(3),2)) and \
        not ({1,5,6}<=G or {2,3,7}<=G)


def construir(V,J,A,orden):
    H = set()
    for i in range(3):
        j,k = sorted(set(range(3))-{i})
        L = J[A[j],A[k]]
        W = orden[i]
        assert set(W)==L-{A[j],A[k]}
        B = {A[j]}
        rayo = {x:next(iter(J[A[i],x]&L)) for x in V if x!=A[i]}
        for m in range(len(W)+1):
            if m:
                B.add(W[m-1])
            H.add(tuple(i if x not in L else j if x in B else k for x in V))
            H.add(tuple(i if x==A[i] else j if rayo[x] in B else k for x in V))
    return sorted(H)


def revisar(q,V,L,J,F):
    assert len(F)==6*(q-1)
    assert all(len(set(P))==3 and all(len({P[x] for x in R})<=2 for R in L) for P in F)
    assert all(compatibles(P,Q) for P,Q in combinations(F,2))
    A = [next(x for x in V if all(P[x]==i for P in F)) for i in range(3)]
    assert A[2] not in J[A[0],A[1]]
    orden = []
    for i in range(3):
        j,k = sorted(set(range(3))-{i})
        R = J[A[j],A[k]]
        G = [P for P in F if P.count(i)==q*q]
        assert len(G)==q
        B = sorted(({x for x in R if P[x]==j} for P in G),key=len)
        orden.append([next(iter(D-C)) for C,D in zip(B,B[1:])])
    assert construir(V,J,A,orden)==sorted(F)


def completo(q):
    V,L,J = plano(q)
    F = [P for P in product(range(3),repeat=len(V)) if len(set(P))==3
         and all(len({P[x] for x in R})<=2 for R in L)]
    vecinos = [0]*len(F)
    for i,j in combinations(range(len(F)),2):
        if compatibles(F[i],F[j]):
            vecinos[i] |= 1<<j
            vecinos[j] |= 1<<i

    def indices(bits):
        while bits:
            t = bits&-bits
            bits -= t
            yield t.bit_length()-1

    def paso(A,R,X):
        if not R|X:
            yield A
            return
        pivote = max(indices(R|X),key=lambda i:(R&vecinos[i]).bit_count())
        for j in indices(R&~vecinos[pivote]):
            yield from paso(A+[F[j]],R&vecinos[j],X&vecinos[j])
            R ^= 1<<j
            X |= 1<<j

    K = Counter()
    for H in paso([], (1<<len(F))-1,0):
        revisar(q,V,L,J,H)
        K[len(H)] += 1
    assert K[6*(q-1)]==len(V)*(len(V)-1)*q*q*factorial(q-1)**3
    print(q,"vértices",len(F),"maximales",sorted(K.items()))


def muestra(q):
    V,L,J = plano(q)
    g = Random(271+q)
    for _ in range(40):
        A = g.sample(V,2)
        A.append(g.choice(sorted(set(V)-J[A[0],A[1]])))
        W = []
        for i in range(3):
            j,k = sorted(set(range(3))-{i})
            W.append(g.sample(sorted(J[A[j],A[k]]-{A[j],A[k]}),q-1))
        H = construir(V,J,A,W)
        revisar(q,V,L,J,H)
    print(q,"muestra",40,"cardinal",len(H))


if __name__=='__main__':
    for q in (2,3):
        completo(q)
    for q in (5,7):
        muestra(q)
