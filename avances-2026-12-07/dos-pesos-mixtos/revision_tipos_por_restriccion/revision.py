"""Control de TUPX1–3. Python 3.12 con aserciones activas."""
from collections import Counter
from itertools import combinations, product, permutations


def aciclica(P,Q):
    return any(all(r[x]<=r[y] for x,y in zip(P,Q)) for r in permutations(range(3)))


def familias(n):
    lista = [p for p in product(range(3),repeat=n) if len(set(p))==3]
    vecinos = []
    for i,p in enumerate(lista):
        vecinos.append(sum(1<<j for j,q in enumerate(lista) if j>i and aciclica(p,q)))

    def rec(F,m):
        while m:
            b = m&-m
            m -= b
            j = b.bit_length()-1
            G = F+(lista[j],)
            yield G
            yield from rec(G,m&vecinos[j])

    yield from rec((),(1<<len(lista))-1)


def restriccion(F,S):
    return sorted({p for P in F if len(set(p:=tuple(P[i] for i in S)))==3})


def regla3(F):
    for P,Q in combinations(F,2):
        for x in range(3):
            if not any(p==x!=q for p,q in zip(P,Q)) or not any(q==x!=p for p,q in zip(P,Q)):
                continue
            pide = [x if x in (p,q) else p if p==q else None for p,q in zip(P,Q)]
            if not any(all(k is None or k==a for k,a in zip(pide,R)) for R in F):
                return False
    return True


def sitios(F,w):
    return {tuple(sum(a for a,h in zip(w,P) if h==j) for j in range(3)) for P in F}


def comparar(F,B,w):
    """Comparación íntegra del numerador por subconjuntos y por cajas."""
    n = len(w)
    K = Counter()
    for t in range(3,n+1):
        for S in combinations(range(n),t):
            if not any(p in B for p in combinations(S,3)):
                continue
            A = Counter({sum(w)-sum(w[i] for i in S):1})
            for i in S:
                for k,c in list(A.items()):
                    A[k+w[i]] -= c
            K.update(A)
    cajas = sitios(F,w)
    for i in range(1,len(cajas)+1):
        for U in combinations(cajas,i):
            a,b,c = (min(v) for v in zip(*U))
            for k in (0,a+b,b+c,c+a):
                K[k] += (-1)**i
            for k in (a,b,c,a+b+c):
                K[k] -= (-1)**i
    return not any(K.values())


def recorrer(n):
    datos = Counter()
    E = tuple(range(n))
    ternas = frozenset(combinations(E,3))
    ensayos = [(s,frozenset(combinations(s,3))) for t in range(4,n+1)
               for s in combinations(E,t)]
    vistos = set()
    for F in familias(n):
        datos["familias"] += 1
        B = frozenset(S for S in ternas if any(len({p[i] for i in S})==3 for p in F))
        if not B or any(len(B&T) not in (0,3,4) for S,T in ensayos if len(S)==4):
            continue
        datos["geometrías"] += 1
        pasa = all(len(sitios(restriccion(F,S),[1]*len(S)))==(len(S)-1)*(len(S)-2)//2
                   for S,T in ensayos if T<=B)
        assert regla3(F)==pasa
        if not pasa:
            continue
        datos["universales"] += 1
        if F in vistos:
            continue
        datos["órbitas"] += 1
        for r in permutations(range(3)):
            for I in permutations(E):
                vistos.add(tuple(sorted(tuple(r[p[j]] for j in I) for p in F)))
        for w in [(1,)*n,tuple(2**i for i in E),tuple(1+i%3 for i in E)]:
            assert comparar(F,B,w)
            datos["series"] += 1
    print(n,sorted(datos.items()))


def minimo():
    E = tuple(permutations(range(3),2))
    cambios = [[i] for i in range(6)]+[[i for i,(a,b) in enumerate(E) if b==k] for k in range(3)]
    F = [tuple(pair[int(i in hit)] for i,pair in enumerate(E)) for hit in cambios]
    assert len(set(F))==9 and all(aciclica(p,q) for p,q in combinations(F,2))
    assert not regla3(F) and (2,2,2) not in sitios(F,[1]*6)
    datos = Counter()
    for t in range(3,7):
        B = set(combinations(range(t),3))
        for S in combinations(range(6),t):
            G = restriccion(F,S)
            assert regla3(G)==(t<6)
            datos[t] += len(G)
            for w in product((1,2),repeat=t):
                assert comparar(G,B,w)==(t<6)
                datos["series" if t<6 else "discrepancias"] += 1
    print("Seis",dict(datos))


if __name__=='__main__':
    for n in (3,4,5):
        recorrer(n)
    minimo()
