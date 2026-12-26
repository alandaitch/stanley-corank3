"""Controles independientes de las pruebas a mano sobre árboles."""
from itertools import combinations, product
from math import comb
import networkx as nx


def limites():
    for n in range(2, 6):
        pares = list(combinations(range(n), 2))
        U = [set(a) for r in range(1, n+1) for a in combinations(range(n), r)]
        ensayos = pasan = enteros = 0
        for k in range(1, n+1):
            # En escala dos, n-k vértices de masa fraccionaria.
            masa = [2]*k+[1]*(n-k)
            for d in product(*(range(1+min(masa[i], masa[j])) for i,j in pares)):
                if d.count(2) != k-1 or d.count(1) != n-k:
                    continue
                ensayos += 1
                internas = [(i,j,w) for (i,j),w in zip(pares,d) if w]
                if not all(sum(w for i,j,w in internas if i in A and j in A)
                           <= sum(masa[i] for i in A)-max(masa[i] for i in A) for A in U):
                    continue
                pasan += 1
                g = nx.Graph()
                g.add_nodes_from(range(k))
                g.add_edges_from((i,j) for i,j,w in internas if w == 2)
                assert nx.is_tree(g)
                if k < n:
                    # La cara fraccionaria máxima pediría una arista entre dos enteras.
                    assert not any(i < k and j < k and w == 1 for i,j,w in internas)
                else:
                    enteros += 1
        assert enteros == n**(n-2)
        print('límites',n,'perfiles',ensayos,'cortes',pasan,'enteros',enteros)


def uniforme(s):
    c = lambda i,j: (min(i,j),max(i,j))
    arcos = [[(p,c(0,max(p,1))) for p in range(s)],
             [(p,c(min(s-2,p),s-1)) for p in range(s)],
             [(p,c(min(p,s-2),min(p+1,s-1))) for p in reversed(range(s))]]
    return {p:[c(i,p) for i in range(s) if i != p] for p in range(s)}, arcos


def pincel(s):
    # Punto s-1 fuera de la recta 0,...,s-2.
    F = tuple(range(s-1))
    e = [(i,s-1) for i in range(s-1)]
    g = {i:[F,L] for i,L in enumerate(e)}
    g[s-1] = e
    arcos = [[(i,F) for i in range(s-1)] + [(s-1,e[0])],
             [(i,L) for i,L in enumerate(e)] + [(s-1,e[-1])],
             [(s-1,e[-1])] + [(i,F) for i in range(s-1)]]
    return g, arcos


def verificar(s, construir, cortes):
    g, arcos = construir(s)
    V = sorted({L for camino in g.values() for L in camino})
    G = nx.Graph()
    G.add_nodes_from(V)
    for p, camino in g.items():
        assert set(camino) == {L for L in V if p in L}
        for U,W in zip(camino,camino[1:]):
            assert not G.has_edge(U,W)
            G.add_edge(U,W,p=p)
    H = G.copy()
    exterior = []
    for i,A in enumerate(arcos):
        assert sorted(p for p,_ in A) == list(range(s))
        for p,L in A:
            assert p in L
            x = (i+1)*(-s)+p
            exterior.append(x)
            H.add_edge(x,L)
    nx.add_cycle(H,exterior)
    # La rueda suplementaria impone el orden de los contactos.
    H.add_edges_from(('fuera',x) for x in exterior)
    assert nx.check_planarity(H)[0]
    J = G.copy()
    J.add_edges_from(('fuera',L) for A in arcos for p,L in A)
    assert nx.is_biconnected(J)
    if not cortes:
        return
    a = [1 << i for i in range(s)]
    for l in range(1,len(V)+1):
        for S in combinations(V,l):
            U = set(S)
            pesos = [sum(a[p] for p in L) for L in S]
            D = sum(a[p] for L,R,p in G.edges.data('p') if L in U and R in U)
            holgura = sum(pesos)-D
            assert holgura >= max(pesos)
            for A in arcos:
                assert sum(a[p] for p,L in A if L in U) <= holgura


def plano(q):
    V = [v for v in product(range(q),repeat=3) if next((a for a in v if a),0)==1]
    lineas = [sum(1<<i for i,v in enumerate(V) if sum(x*y for x,y in zip(w,v))%q == 0)
              for w in V]
    n = len(V)
    assert n == q*q+q+1 and all(l.bit_count() == q+1 for l in lineas)
    # Número de cobertura de cada subconjunto por recurrencia.
    cubierta = [0]*(1<<n)
    alcanzado = descartados = 0
    for U in range(1,1<<n):
        p = U&-U
        rho = 1+min(cubierta[U&~l] for l in lineas if l&p)
        cubierta[U] = rho
        if rho == 1:
            continue
        inter = [l&U for l in lineas]
        L = [l for l in inter if l.bit_count()>=2]
        k = U.bit_count()
        e = sum(l.bit_count() for l in L)-k
        s1 = sum(l.bit_count()==1 for l in inter)
        assert e == q*k-s1
        if e > 3*(len(L)-rho):
            descartados += 1
        else:
            alcanzado = max(alcanzado,k)
            assert k <= 3*q+2
    assert cubierta[-1] == q+1
    print('plano',q,'subconjuntos descartados',descartados,'mayor tamaño no descartado',alcanzado)


if __name__ == '__main__':
    limites()
    for f in uniforme,pincel:
        total = 0
        for s in range(3,17):
            v = comb(s,2) if f == uniforme else s
            verificar(s,f,v <= 15)
            if v <= 15:
                total += (1<<v)-1
        print(f.__name__,'grafos',14,'subconjuntos para cortes',total)
    for q in (2,3):
        plano(q)
