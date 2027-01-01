"""Control de teselaciones con tamaño variable y del árbol en cada grado n−2."""
from functools import lru_cache
from itertools import combinations
from math import comb

import networkx as nx
from control_flujos_de_caras import datos, podar, red


@lru_cache(None)
def nivel(d):
    return tuple((x,y,d-x-y) for x in range(d+1) for y in range(d-x+1))


def contiene(a,b):
    return all(x>=y for x,y in zip(a,b))


def fondo(V):
    return tuple(map(min,zip(*V)))


def perfil(n,S):
    caras = podar(red(list(S),n),n)
    etiquetas = [fondo(F) for F in caras]
    H = datos(caras)
    E = [(fondo((v,w)),(a,H[w,v])) for (v,w),a in H.items() if (w,v) in H and v<w]
    assert 2*len(E)==sum((w,v) in H for v,w in H)
    return etiquetas,E


def teselaciones(n):
    U = set(nivel(n-2))
    candidatos = {}
    for m in range(3,n):
        for b in nivel(n-m):
            candidatos[b] = {u for u in U if contiene(u,b)}
    total = 0
    def rec(B,T):
        nonlocal total
        total+=1
        E=B+sorted(T)
        S = {tuple(x+1 for x in u) for u in nivel(n-3)
             if not any(contiene(u,b) for b in B)}
        assert len(S)==comb(n-1,2)-sum(comb(n-sum(b)-1,2) for b in B)>0
        F,D = perfil(n,S)
        assert sorted(F)==sorted(E)
        assert all(sum(b)==n-1 for b,_ in D)
        for k in range(n-1):
            for u in nivel(k):
                aus = not any(all(x<y for x,y in zip(u,v)) for v in S)
                assert aus==any(contiene(u,b) for b in E)
        for b,P in candidatos.items():
            if (not B or b>B[-1]) and P<=T:
                rec(B+[b],T-P)
    rec([],U)
    return total


def arboles(n):
    V = [u for u in nivel(n) if min(u)]
    arboles=sin=total=0
    for m in range(1,len(V)+1):
        for S in combinations(V,m):
            total+=1
            F,E = perfil(n,S)
            G = nx.MultiGraph()
            G.add_nodes_from(range(len(F)))
            for b,(i,j) in E:
                if sum(b)<=n-2:
                    G.add_edge(i,j)
            if not len(G.edges):
                sin+=1
            for u in nivel(n-2):
                T = nx.MultiGraph()
                T.add_nodes_from(i for i,b in enumerate(F) if contiene(u,b))
                for b,(i,j) in E:
                    if contiene(u,b):
                        assert i in T and j in T
                        T.add_edge(i,j)
                assert nx.is_tree(T)
                arboles+=1
            for m in range(3,n+1):
                grandes = [i for i,b in enumerate(F) if n-sum(b)>=m]
                P = [max(set(c)&set(grandes)) for c in nx.connected_components(G) if set(c)&set(grandes)]
                assert len(P)>=len(grandes)-len(G.edges)
                for i,j in combinations(P,2):
                    assert sum(map(max,zip(F[i],F[j])))>n-2
    return total,sin,arboles


def independientes(n):
    # Se recorre en el orden de las coordenadas x,y.
    # El centro b de una pieza excluye solo sus seis vecinos.
    V = nivel(n-3)
    vec = [sum(1<<j for j,w in enumerate(V) if j!=i and
               sum(abs(a-b) for a,b in zip(v,w))==2) for i,v in enumerate(V)]
    @lru_cache(None)
    def opt(mask):
        if not mask:
            return 0
        i = mask.bit_length()-1
        menor = mask^(1<<i)
        return max(opt(menor),1+opt(menor&~vec[i]))
    a = opt((1<<len(V))-1)
    opt.cache_clear()
    return comb(n,2)-3*a


if __name__=='__main__':
    for n in range(3,8):
        print('masa',n,'teselaciones',teselaciones(n))
    for n in range(3,7):
        print('masa',n,'discos, sin cancelaciones, árboles',arboles(n))
    for n in range(6,20):
        H=independientes(n)
        assert H>=n-4 and (n<8 or H>=n-3)
        print('masa',n,'mínimo de huecos por ternas',H)
