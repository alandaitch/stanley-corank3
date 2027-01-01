"""Control de repartos a partir de discos. Python 3.10 o posterior, NetworkX 3.6.1."""
from collections import Counter
from itertools import combinations, product
from random import Random

import networkx as nx

from control_redes_oblicuas import red, tri, minimo


def peso(L,n):
    return n-sum(minimo(L))


def lados(F):
    return zip(F,F[1:]+F[:1])


def datos(caras):
    return {(v,w):r for r,F in enumerate(caras) for v,w in lados(F)}


def podar(caras,n):
    while True:
        dueno = datos(caras)
        e = next(((v,w) for (v,w),r in dueno.items() if (w,v) in dueno and
                  peso((v,w),n)==peso(caras[r],n)),None)
        if e is None:
            return caras
        a,b = e
        i,j = dueno[a,b],dueno[b,a]
        F,G = caras[i],caras[j]
        k,l = F.index(b),G.index(a)
        H = (F[k:]+F[:k])[:-1]+(G[l:]+G[:l])[:-1]
        assert len(H)==len(set(H))
        caras = [A for r,A in enumerate(caras) if r not in (i,j)]+[H]


def terna(v,w):
    a,b = w[0]-v[0],w[1]-v[1]
    x = max(0,-a,b)
    return x,x-b,x+a


def comprobar(S,n):
    F = podar(red(S,n),n)
    M = [peso(P,n) for P in F]
    dueno = datos(F)
    internas = [(v,w) for v,w in dueno if (w,v) in dueno and v<w]
    borde = [(v,w) for v,w in dueno if (w,v) not in dueno]
    L = [peso(e,n) for e in internas]
    assert sum(M)-sum(L)==n
    assert sum(x*x for x in M)-sum(x*x for x in L)==n*n
    assert all(peso((v,w),n)<M[dueno[v,w]] for v,w in dueno if (w,v) in dueno)
    primal = nx.Graph()
    for v,w in dueno:
        primal.add_edge(v,w,weight=peso((v,w),n))
    for i in range(3):
        d = nx.multi_source_dijkstra_path_length(primal,[v for v in primal if not v[i]])
        assert all(d[v]==v[i] for v in primal)
        G = nx.DiGraph()
        for r,m in enumerate(M):
            G.add_edge(r,'fin',capacity=m)
        for e in internas+borde:
            v,w = e
            z = peso(e,n)
            if e in borde and not terna(v,w)[i]:
                continue
            G.add_edge('inicio',e,capacity=z)
            G.add_edge(e,dueno[v,w],capacity=z)
            if e in internas:
                G.add_edge(e,dueno[w,v],capacity=z)
        valor,f = nx.maximum_flow(G,'inicio','fin')
        assert valor==sum(M)
        for e in internas+borde:
            v,w = e
            assert f.get(e,{}).get(dueno[v,w],0)==terna(v,w)[i]
            if e in internas:
                assert f[e][dueno[w,v]]==terna(w,v)[i]
    return M,L


def uniforme(a):
    n = sum(a)
    C = [sum(a[:i]) for i in range(1,len(a))]
    S = [(p,q-p,n-q) for p,q in combinations(C,2)]
    M,L = comprobar(S,n)
    f = Counter(M)
    f.subtract(L)
    g = Counter(x+y for x,y in combinations(a,2))
    g.subtract(list(a)*(len(a)-2))
    assert f==g


def signo(i,j,k):
    if len({i,j,k})<3:
        return 0
    return 1 if i<j<k or j<k<i or k<i<j else -1


def probar_area(azar):
    for _ in range(500):
        l = azar.randint(3,10)
        M = azar.randint(1,15)
        q = [[0,0,0] for _ in range(l)]
        for i in range(3):
            for _ in range(M):
                q[azar.randrange(l)][i] += 1
        u = [(z-x,x-y) for x,y,z in q]
        A = sum(a*d-b*c for (a,b),(c,d) in combinations(u,2))
        T = 0
        for i,j,k in product(range(l),repeat=3):
            T += signo(i,j,k)*q[i][0]*q[j][1]*q[k][2]
        assert T==M*A
        assert M*A<=M**3-sum(M*(x*y+y*z+z*x)-2*x*y*z for x,y,z in q)


if __name__=='__main__':
    azar = Random(3223)
    probar_area(azar)
    print("Caminos de área orientada",500)
    for n in range(3,7):
        V = [v for v in tri(n) if min(v)]
        c = 0
        for k in range(1,len(V)+1):
            for S in combinations(V,k):
                T = list(S)
                azar.shuffle(T)
                comprobar(T,n)
                c += 1
        print("Masa",n,"discos",c)
    for m in range(3,10):
        for _ in range(24):
            uniforme([azar.randint(1,12) for i in range(m)])
        print("Uniformes",m,"casos",24)
