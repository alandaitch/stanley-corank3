"""Pérdida de volumen, Euler y familias sin intercambio. Python 3.12."""
from collections import Counter
from itertools import combinations, product


def complejos(dims):
    A = sorted(product(*(range(1,1<<j) for j in dims)),
               key=lambda x:sum(v.bit_count() for v in x))
    pesos = [(-1)**sum(v.bit_count()-1 for v in x) for x in A]
    caras = [sum(1<<i for i,x in enumerate(A) if all(a&b==a for a,b in zip(x,y))) for y in A]
    mascaras = [v^(1<<i) for i,v in enumerate(caras)]
    vertices = sum(1<<i for i,x in enumerate(A) if all(v.bit_count()==1 for v in x))
    def rec(i,K):
        if i==len(A):
            yield K
            return
        yield from rec(i+1,K)
        if K&mascaras[i]==mascaras[i]:
            yield from rec(i+1,K|(1<<i))

    info = {}
    for K in rec(0,0):
        celdas = [i for i in range(len(A)) if K>>i&1]
        tamanos = {tuple(e.bit_count() for e in A[i]) for i in celdas}
        # Todas las caras están disponibles, así que los tamaños dan la unión de cajas.
        d = (K&vertices).bit_count()-len(tamanos)
        assert d>=0
        info[K] = d,sum(pesos[i] for i in celdas)
    tot = Counter()
    for K,(d,_) in info.items():
        tot["complejos"] += 1
        if d==0:
            tot["igualdad"] += 1
        euler = True
        for C in caras:
            L = K&C
            v,chi = info[L]
            assert v<=d
            euler &= chi==int(bool(L))
            if d==0 and L&vertices==C&vertices:
                assert L==C
        assert euler==(d==0)
    print("Complejos",dims,sorted(tot.items()))


def muestras():
    # Letras y filas numeradas desde cero, cardinales directos de ambas uniones.
    A = list(product(range(1,4),repeat=2))
    tot = Counter()
    for P in combinations(A,3):
        X = set.union(*[{(x,y) for x,y in product(range(2),repeat=2) if a>>x&1 and b>>y&1}
                        for a,b in P])
        def volumen(w):
            u = sum(w[x]*w[2+y] for x,y in X)
            cajas = set()
            for a,b in P:
                s = sum(w[x] for x in range(2) if a>>x&1)
                t = sum(w[2+x] for x in range(2) if b>>x&1)
                cajas.update(product(range(s),range(t)))
            return u-len(cajas)
        d = {}
        for w in product(range(4),repeat=4):
            v = volumen(w)
            d[w] = v
            assert v>=0
            if min(w)>0:
                assert (v==0)==(d[(1,)*4]==0)
            for k,t in enumerate(w):
                if t:
                    u = w[:k]+(t-1,)+w[k+1:]
                    assert d[u]<=v
                    tot["incrementos"] += 1
            tot["pesos"] += 1
    print("Pesos",sorted(tot.items()))


def series(B,P,w):
    puntos = set()
    for f in P:
        lados = [sum(w[j] for j,c in enumerate(f) if c==i) for i in range(3)]
        puntos.update(product(*map(range,lados)))
    H = Counter(map(sum,puntos))
    total = Counter()
    for k,m in H.items():
        for i,c in enumerate([1,-3,3,-1]):
            total[k+i] += c*m
    for b in product((0,1),repeat=len(w)):
        U = {i for i,h in enumerate(b) if h}
        if any(A<=U for A in B):
            for e in product((0,1),repeat=len(U)):
                grado = sum(w)-sum(w[i] for i,z in zip(sorted(U),e) if z)
                total[grado] -= (-1)**(len(U)-sum(e))
    return not any(total.values())


def sin_intercambio():
    E = range(5)
    V = {p:tuple(product(*[[j for j,c in enumerate(p) if i==c] for i in range(3)]))
         for p in product(range(3),repeat=5) if len(set(p))==3}
    A = list(V)
    datos = Counter()
    for P in combinations(A,3):
        X = {v for p in P for v in V[p]}
        B = {frozenset(v) for v in X}
        if len(B)!=len(X):
            continue
        puntos = set()
        for p in P:
            puntos.update(product(*(range(p.count(i)) for i in range(3))))
        if len(B)!=len(puntos):
            datos["falla"] += 1
            continue
        datos["pasan"] += 1
        if any(not any((a-{i})|{j} in B for j in b-a)
               for a in B for b in B for i in a-b):
            datos["sin intercambio"] += 1
        for w in [(1,)*5,(2,1,2,3,1),(1,2,3,4,5)]:
            assert series(B,P,w)
            datos["series"] += 1
    print("Tres coloraciones",sorted(datos.items()))


if __name__=="__main__":
    for d in [(4,),(2,2),(3,2),(2,2,2)]:
        complejos(d)
    muestras()
    sin_intercambio()
