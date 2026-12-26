"""Control independiente por grafos de árboles y ciclo exterior. Python + NetworkX."""

from collections import Counter
from itertools import combinations, product

import networkx as nx


def cycles(A,start,path):
    u = path[-1]
    for v in sorted(A[u]):
        if v==start and len(path)>=3 and path[1]<u:
            yield path
        elif v>start and v not in path:
            yield from cycles(A,start,path+[v])


def cover(rim,lines,S):
    # Tres tramos consecutivos pueden compartir los vértices extremos.
    r = len(rim)
    for a,b,c in combinations(range(r),3):
        arcs = [rim[a:b+1],rim[b:c+1],rim[c:]+rim[:a+1]]
        if all(set.union(*(lines[v] for v in J))==S for J in arcs):
            return [{p:next(v for v in J if p in lines[v]) for p in sorted(S)} for J in arcs]


def cuts(S,L,T,B):
    graph = nx.MultiGraph()
    v = len(L)
    edges = [(i,j,p) for p in T for i,j in T[p]]
    graph.add_edges_from((i,j) for i,j,_ in edges)
    graph.add_edges_from((i,v) for D in B for i in D.values())
    assert nx.is_biconnected(graph)
    for p in T:
        H = nx.Graph(T[p])
        for i,D in enumerate(B):
            H.add_edge(D[p],v+i)
        assert nx.is_tree(H)
        assert set(i for i in H if i<v)=={i for i,line in enumerate(L) if p in line}
        assert all(H.degree(i)>=2 for i in H if i<v)
    M = [sum(3**p for p in line) for line in L]
    for mask in range(1,1<<v):
        U = {i for i in range(v) if mask>>i&1}
        assert nx.cut_size(graph,U)>=3
        budget = sum(M[i] for i in U)-sum(3**p for i,j,p in edges if i in U and j in U)
        assert budget >= max(M[i] for i in U)
        for D in B:
            assert budget>=sum(3**p for p in S if D[p] in U)
    return (1<<v)-1


def evaluate(S):
    L = sorted({tuple(sorted({p,q,p^q}&S)) for p,q in combinations(S,2)})
    L = list(map(set,L))
    V = range(len(L))
    rho = next(k for k in range(1,len(L)+1) if any(
        set.union(*sub)==S for sub in combinations(L,k)))
    points = sorted(S)
    options = []
    for p in points:
        rows = [i for i in V if p in L[i]]
        options.append([E for E in combinations(combinations(rows,2),len(rows)-1)
                        if nx.is_tree(nx.Graph(E))])
    stats = Counter()
    witness = None
    for chosen in product(*options):
        T = dict(zip(points,chosen))
        G = nx.Graph([edge for row in chosen for edge in row])
        assert nx.is_biconnected(G)
        assert G.number_of_edges()==sum(map(len,chosen))
        stats["grafos"] += 1
        A = {i:set(G[i]) for i in V}
        bmin = 3*rho-3
        bmax = 3*len(L)-3-G.number_of_edges()
        rims = [cycle for i in V for cycle in cycles(A,i,[i]) if len(cycle)>=bmin]
        for rim in rims:
            B = cover(rim,L,S)
            if B is None:
                continue
            H = G.copy()
            H.add_edges_from((x,len(L)) for x in rim)
            if not nx.check_planarity(H)[0]:
                continue
            assert len(rim)<=bmax
            stats["positivos"] += 1
            stats["cortes"] += cuts(S,L,T,B)
            if not witness:
                witness = (T,rim,B)
            break
    print(tuple(points),len(L),"rectas",rho,"cubren",
          sorted(stats.items()),flush=True)
    if len(S)==6 and witness:
        print("Testigo de 6",L,witness,flush=True)


if __name__=="__main__":
    print("NetworkX",nx.__version__)
    for S in ({1,2,4},{1,2,3,4},{1,2,4,7},set(range(1,6)),set(range(1,7)),set(range(1,8))):
        evaluate(S)
