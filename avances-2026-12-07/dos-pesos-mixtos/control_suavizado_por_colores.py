"""Control de §2 por pares de filas y de §3 por coste mínimo entero."""
from collections import Counter, defaultdict
from random import Random
from itertools import accumulate
import networkx as nx


def estado(x):
    return x[0] == 0 and all(b-a in (0, 1) for a, b in zip(x, x[1:]))


def equilibrar(A, B, tabla):
    assert estado(A) and estado(B)
    assert [a+sum(f) for a, f in zip(A, tabla)] == B
    origen = list(zip(*tabla))
    while True:
        cambio = False
        for r in range(1, len(A)):
            x, y = tabla[r-1:r+1]
            i = A[r]-A[r-1]
            for j, (a, b) in enumerate(zip(x, y)):
                u, v = divmod(a+b, 2)
                par = u+i*v, u+(1-i)*v
                i ^= v
                if par != (a, b):
                    x[j], y[j] = par
                    cambio = True
        if not cambio:
            break
    P = A
    for v, z in zip(zip(*tabla), origen):
        assert all(b <= a for a, b in zip(accumulate(sorted(z, reverse=True)),
                                          accumulate(sorted(v, reverse=True))))
        assert sum(z) == sum(v)
        P = [a+b for a, b in zip(P, v)]
        assert estado(P)
    assert P == B


def resolver(d, colores, grupos):
    # grupos[g] = [c_1,...,c_H]. Cada posición de colores es una letra.
    n = len(d)
    A = list(accumulate([0]+[int(y < x) for x, y in zip(d, d[1:])]))
    B = [x+y for x, y in zip(A, d)]
    M = len(colores)
    S = sum(map(len, grupos))
    pesos = Counter(i for i in d if i > 0)
    G = nx.MultiDiGraph()
    for r, v in enumerate(d):
        G.add_node(r, demand=-v)
    for g, c in enumerate(grupos):
        W = sum(sorted(pesos.values(), reverse=True)[:colores.count(g)+S-2])
        assert all(q >= W for q in c[:-1])
        for i in range(len(c)):
            G.add_node((g, i), demand=sum(c[i:]))
            if i > 0:
                G.add_edge((g, i-1), (g, i), weight=-1)
    for a, g in enumerate(colores, 1):
        for i in range(len(grupos[g])):
            for r in range(n):
                G.add_edge(r, (g, i), key=a, weight=2*(2*M*a*a+a), capacity=1)
    _, f = nx.network_simplex(G)
    R = nx.DiGraph()
    R.add_edges_from((-1, u, {'weight': 0}) for u in G)
    for v, w, a, dat in G.edges(keys=True, data=True):
        t = f[v][w][a]
        if isinstance(v, tuple):
            assert t == 0
        for x, y, habil, peso in [(v, w, t < 1, dat['weight']),
                                  (w, v, t > 0, -dat['weight'])]:
            if habil and (not R.has_edge(x, y) or R[x][y]['weight'] > peso):
                R.add_edge(x, y, weight=peso)
    pot = nx.single_source_bellman_ford_path_length(R, -1)
    clases = defaultdict(list)
    for a, g in enumerate(colores, 1):
        for i in range(len(grupos[g])):
            clases[2*(2*M*a*a+a)-pot[g, i]].append((a, g, i))
    Z = [[0]*M for _ in d]
    l = 0
    cruces = 0
    for _, E in sorted(clases.items()):
        cruces += len(set(g for a, g, i in E)) > 1
        x = [[f[r][g, i][a] for a, g, i in E] for r in range(n)]
        u = [a+min(v, l) for a, v in zip(A, d)]
        l += len(E)
        v = [a+min(y, l) for a, y in zip(A, d)]
        equilibrar(u, v, x)
        for fila, ys in zip(Z, x):
            for (a, g, i), e in zip(E, ys):
                if e:
                    assert fila[a-1] == i
                    fila[a-1] += 1
    P = A
    for col in zip(*Z):
        P = [a+x for a, x in zip(P, col)]
        assert estado(P)
    assert P == B
    for g, c in enumerate(grupos):
        hist = Counter(x for fila in Z for h, x in zip(colores, fila) if h == g and x)
        assert hist == Counter(dict(enumerate(c, 1)))
    return cruces


def main():
    rng = Random(70203)
    for n in (7, 14, 30, 60):
        for _ in range(100):
            A = list(accumulate([0]+[rng.randrange(2) for _ in range(n-1)]))
            B = list(accumulate([0]+[rng.randrange(2) for _ in range(n-1)]))
            A, B = list(map(min, A, B)), list(map(max, A, B))
            M = rng.randint(2, 9)
            tabla = [[0]*M for _ in A]
            for r in range(n):
                for _ in range(B[r]-A[r]):
                    tabla[r][rng.randrange(M)] += 1
            equilibrar(A, B, tabla)
        print("pares", n, 100)
    for q in (5, 7, 11):
        n = q*q
        for g in range(2, 4):
            colores = [a % g for a in range(q+1)]
            conjuntos = [[q*colores.count(i)]*(q-1) for i in range(g)]
            if min(L[0]-colores.count(i) for i, L in enumerate(conjuntos)) < g*(q-1)-2:
                continue
            rng.shuffle(colores)
            print("afin", q, g, resolver(list(range(n)), colores, conjuntos), flush=True)
    for m in (5, 7, 8, 9):
        # En d=0,...,3m y el regreso hay dos copias por columna y por nivel de fila.
        # Los valores 0,1,2,3 se reparten con las frecuencias dadas por pulsos.
        n = 3*m+1
        d = list(range(n))+list(range(n-1, -1, -1))
        u = m//2
        v = m-u
        pal = [0]*u+[1]*v
        rng.shuffle(pal)
        print("ida y vuelta", m, resolver(d, pal, [[u*n//2]*3, [v*n//2]*3]), flush=True)


if __name__ == '__main__':
    main()
