"""Revisión de DSUPX. Python 3.10 o posterior, -B, aserciones activas."""
from collections import Counter
from itertools import combinations, permutations, product
from math import lcm
from random import Random

R = Random(39081)
tot = Counter()


def orientaciones(P):
    return tuple(tuple(orden[i] for i in P) for orden in permutations(range(3)))


def compatible(P,Q):
    return any(all(i <= j for i,j in zip(X,Y))
               for X,Y in zip(orientaciones(P),orientaciones(Q)))


def geometria(puntos, no_bases):
    # Construir las líneas con todas las ternas no cubiertas.
    L = set()
    for x,y in combinations(puntos,2):
        L.add(frozenset([x,y]+[z for z in puntos-{x,y} if frozenset((x,y,z)) in no_bases]))
    if any(len(A & B) > 1 for A,B in combinations(L,2)):
        return None
    return L


def valor(L,S):
    if len(S) < 3:
        return 0
    return 1-len(S)+sum(max(0,len(B & S)-1) for B in L)


def comprobar(n,F,reales=()):
    E = frozenset(range(n))
    pares = list(combinations(E,2))
    L = set(map(frozenset,reales))
    for i,j in pares:
        if not any(i in A and j in A for A in L):
            L.add(frozenset((i,j)))
    assert all(len(A&B) <= 1 for A,B in combinations(L,2))
    assert all(len({P[i] for i in L0}) < 3 for P in F for L0 in L)
    subconj = [frozenset(U) for k in range(n+1) for U in combinations(E,k)]
    b = {}
    d = {}
    for S in subconj:
        palabras = {tuple(P[i] for i in S) for P in F}
        b[S] = sum(len(set(u)) == 3 for u in palabras)
        d[S] = valor(L,S)-b[S]
        assert d[S] >= 0
    ausentes = {S for S in subconj if len(S) == 3 and b[S] == 0}
    escala = lcm(*range(1,n+1))
    cota = 0
    exacto = True
    for x,y in pares:
        A = next(L0 for L0 in L if x in L0 and y in L0)
        resto = {z for z in E-A if frozenset([x,y,z]) in ausentes}
        cota += 2*escala//len(A)-2*escala//(len(A)+len(resto))
        for S in subconj:
            if x in S or y in S:
                continue
            def D(g):
                return g[S|{x,y}]-g[S|{x}]-g[S|{y}]+g[S]
            esperado = int(bool(S) and not (S & (A|resto)))
            assert D(b) <= esperado and D(d) >= 0
            exacto &= D(b) == esperado
            tot['segundas diferencias'] += 1
    assert escala*d[E] >= cota
    igualdad = escala*d[E] == cota
    assert igualdad == exacto
    if F:
        G = geometria(E,ausentes)
        assert igualdad == (G is not None and all(valor(G,S) == b[S] for S in subconj))
    else:
        assert igualdad
    if len(L) == len(pares):
        assert n*d[E] >= 3*len(ausentes)
    tot['igualdad' if igualdad else 'desigualdad estricta'] += 1


def exhaustivo(n):
    # Una representación por la acción de S3 sobre los nombres de colores.
    representantes = sorted({min(orientaciones(P)) for P in product(range(3),repeat=n)
                              if len(set(P)) == 3})
    grupos = list(map(orientaciones,representantes))
    G = [u for g in grupos for u in g]
    ady = {p:set(q for q in G if q > p and compatible(p,q)) for p in G}
    def visitar(F,U):
        comprobar(n,F)
        tot['cliques n='+str(n)] += 1
        while U:
            p = min(U)
            U.remove(p)
            visitar(F+[p],U & ady[p])
    comprobar(n,[])
    for i,g in enumerate(grupos):
        p = representantes[i]
        visitar([p],set(x for h in grupos[i+1:] for x in h if x in ady[p]))


def muestras(n,L):
    B = [L0 for L0 in L if len(L0) >= 3]
    libres = [p for p in product(range(3),repeat=n) if len(set(p))==3
              and all(len({p[i] for i in l}) < 3 for l in B)]
    comprobar(n,[],L)
    for _ in range(45):
        F = []
        for p in R.sample(libres,min(len(libres),200)):
            if all(compatible(p,q) for q in F):
                F.append(p)
        comprobar(n,F,L)
        if F:
            comprobar(n,F[:-1],L)


if __name__ == '__main__':
    exhaustivo(3)
    exhaustivo(4)
    muestras(5,[(0,1,2)])
    muestras(6,[(0,1,2,3),(3,4,5)])
    muestras(7,[(x-1,y-1,z-1) for x,y,z in combinations(range(1,8),3) if x^y==z])
    muestras(7,[])
    for n in range(5,9):
        F = [(0,)*i+(1,)*(j-i)+(2,)*(n-j) for i,j in combinations(range(1,n),2)]
        comprobar(n,F)
        for p in F:
            comprobar(n,[z for z in F if z != p])
    for k in sorted(tot):
        print(k,tot[k])


def fano():
    L = [(i,j,k) for i,j,k in combinations(range(7),3) if (i+1)^(j+1)==k+1]
    V = [p for p in product(range(3),repeat=7) if len(set(p)) == 3
         and all(len({p[i] for i in l}) < 3 for l in L)]
    assert len(V) == 126
    A = {p:{q for q in V if q != p and compatible(p,q)} for p in V}
    C = Counter()
    def maximales(F,U,B):
        if not U and not B:
            r = [l for l in combinations(range(7),3) if l not in L
                 and all(len({p[i] for i in l}) < 3 for p in F)]
            t = Counter(z for l in r for z in combinations(l,2))
            assert len(F) == 6 and len(r) == 3
            assert sorted(t.values()) == [1,1,1,2,2,2]
            assert sum(20-60//(3+v) for v in t.values()) == 39
            C['maximales'] += 1
        while U:
            p = U.pop()
            maximales(F+[p],U&A[p],B&A[p])
            B.add(p)
    maximales([],set(V),set())
    assert C['maximales'] == 168
    print('Fano vértices', len(V))
    print('Fano cliques maximales', C['maximales'])


if __name__ == '__main__':
    fano()
