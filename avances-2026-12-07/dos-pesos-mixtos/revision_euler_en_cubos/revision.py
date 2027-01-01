"""Euler por tablas de subconjuntos y órdenes en cuatro y cinco puntos."""
from collections import Counter
from itertools import product, combinations, permutations
from math import prod


def euler(dims):
    indice = {v:1<<i for i,v in enumerate(product(*map(range,dims)))}
    total = 1<<prod(dims)
    celdas = {}
    cubos = []
    for D in product(*(range(1,1<<h) for h in dims)):
        L = [[i for i in range(h) if (u>>i)&1] for h,u in zip(dims,D)]
        M = sum(indice[v] for v in product(*L))
        d = sum(len(v)-1 for v in L)
        celdas[M] = (-1)**d
        if max(map(len,L))<=2:
            cubos.append(M)
    # Transformada zeta en el retículo de vértices. Cada entrada es la característica
    # de la restricción inducida por el subconjunto dado.
    tabla = [celdas.get(i,0) for i in range(total)]
    for bit in indice.values():
        for j in range(0,total,2*bit):
            for i in range(j,j+bit):
                tabla[i+bit] += tabla[i]
    assert tabla[0]==0
    tabla[0] = 1
    prohibidos = set()
    if len(dims)==3:
        for M in cubos:
            vertices = [v for v,b in indice.items() if M&b]
            for u,v in combinations(vertices,2):
                d = sum(x!=y for x,y in zip(u,v))
                if d>=2 and len(vertices)==2**d:
                    K = indice[u]|indice[v]
                    prohibidos.add((M,K))
                    if d==3:
                        prohibidos.add((M,M-K))
    count = 0
    for V in range(total):
        A = all(tabla[V&M]==1 for M in cubos)
        B = all(tabla[V&M]==1 for M in celdas)
        assert A==B
        if len(dims)==3:
            assert A==(not any(V&M==K for M,K in prohibidos))
        count += A
    print("Euler",dims,total,count)


def K(S,V):
    if len(S)==3:
        return int(tuple(sorted(S)) in V)
    return sum(any(set(v)<=set(U) for v in V)*(-1)**(k-3)
               for k in range(3,len(S)+1) for U in combinations(S,k))


def ordenes(m,L):
    E = list(range(m))
    V = [v for v in combinations(E,3) if not set(v)<=set(L)]
    sumatoria = sum(K(S,V) for S in combinations(E,4))
    t = K(E,V)
    d = Counter()
    posibles = []
    for f in product(range(3),repeat=m):
        U = tuple(product(*[[i for i in E if f[i]==j] for j in range(3)]))
        if U and all(tuple(sorted(u)) in V for u in U):
            posibles.append((f,U))
    for A in product([V[0]],*(permutations(v) for v in V[1:])):
        d["órdenes"] += 1
        aristas = sum(sum(i!=j for i,j in zip(u,v))==1 for u,v in combinations(A,2))
        assert aristas<=sumatoria
        if aristas!=sumatoria:
            continue
        d["saturados"] += 1
        P = [f for f,U in posibles if all(u in A for u in U)]
        assert len(P)==t
        for f,g in combinations(P,2):
            assert any(all(o[i]<=o[j] for i,j in zip(f,g)) for o in permutations(range(3)))
        d["coloraciones"] += len(P)
    print("Orientaciones",m,L,sorted(d.items()))


if __name__=="__main__":
    for dimensiones in [(4,3),(2,2,2),(3,2,2),(3,3,2),(2,2,2,2)]:
        euler(dimensiones)
    ordenes(4,())
    ordenes(4,(0,1,2))
    ordenes(5,(0,1,2,3))
