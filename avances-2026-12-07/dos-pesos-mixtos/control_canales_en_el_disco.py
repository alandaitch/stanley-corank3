"""Controles de la descomposición de FC en canales."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from math import comb
from random import Random

import networkx as nx
from control_flujos_de_caras import datos, peso, podar, red, terna, tri

I = range(3)


@lru_cache(None)
def malla(h):
    G = nx.Graph()
    for r in (1,2):
        for b in tri(h-r):
            G.add_node((r,b),tipo=r)
            if r==2:
                for i in I:
                    a = tuple(x+(i==j) for j,x in enumerate(b))
                    G.add_edge((2,b),(1,a),color=i)
    return G


def redes(S,n):
    F = podar(red(S,n),n)
    M = [peso(P,n) for P in F]
    dueno = datos(F)
    C = []
    for (v,w),a in dueno.items():
        b = dueno.get((w,v))
        if b is not None and a>b:
            continue
        q = terna(v,w)
        i,j,k = sorted(I,key=lambda i:-q[i])
        assert q[k]==0 and q[i]==peso((v,w),n)
        e = (v,w) if b is not None else None
        C.extend([(a,b,i,e)]*(q[i]-q[j]))
        C.extend([(b,a,k,e)]*q[j])
    return M,C


def organizar(M,C,modo,azar,totales,n):
    llega = defaultdict(list)
    sale = defaultdict(list)
    G = nx.Graph()
    G.add_nodes_from(range(len(C)))
    for k,(a,b,i,e) in enumerate(C):
        sale[a,i].append(k)
        if b is not None:
            llega[b,i].append(k)
    origen = {}
    fin = {}
    tramos = {}
    for a,m in enumerate(M):
        T = [llega[a,i] for i in I]
        U = [sale[a,i] for i in I]
        for l in T+U:
            azar.shuffle(l)
        s = min(map(len,T+U))
        extra = (0,s,azar.randint(0,s))[modo]
        for i in I:
            z = min(len(T[i]),len(U[i]))-extra
            for _ in range(z):
                x,y = T[i].pop(),U[i].pop()
                G.add_edge(x,y)
                tramos[x]=y
        assert len(set(map(len,T)))==len(set(map(len,U)))==1
        assert len(U[0])+2*len(T[0])+sum(1 for x in tramos if C[x][1]==a)==m
        for pos,op in ((U,origen),(T,fin)):
            for A in zip(*pos):
                for x in A:
                    op[x]=A
                    if x!=A[0]:
                        G.add_edge(x,A[0])
    partes = []
    for grupo in nx.connected_components(G):
        esqueleto = nx.Graph()
        V = defaultdict(Counter)
        D = Counter()
        usados = set()
        fuentes = set(origen[x] for x in grupo if x in origen)
        pozos = set(fin[x] for x in grupo if x in fin)
        borde = Counter()
        mapas = defaultdict(set)
        for A in fuentes:
            a = C[A[0]][0]
            V[a][1]+=1
            esqueleto.add_node(A,tipo=1)
            ramas = set()
            for i,x in enumerate(A):
                camino = {a}
                while True:
                    assert x not in usados
                    usados.add(x)
                    u,v,k,e=C[x]
                    assert k==i and (u in camino)
                    if v is None:
                        borde[i]+=1
                        break
                    D[e]+=1
                    assert v not in camino
                    camino.add(v)
                    if x in fin:
                        B = fin[x]
                        esqueleto.add_node(B,tipo=2)
                        assert not esqueleto.has_edge(A,B)
                        esqueleto.add_edge(A,B,color=i)
                        assert not mapas[B]&(camino-{v})
                        mapas[B].update(camino-{v})
                        break
                    V[v][3]+=1
                    x=tramos[x]
                assert not ramas&(camino-{a})
                ramas.update(camino-{a})
        assert usados==grupo
        for B in pozos:
            V[C[B[0]][1]][2]+=1
        b = len(pozos)
        h = len(fuentes)-b
        assert h>=1 and h-1<=b<=comb(h,2)
        assert all(borde[i]==h for i in I)
        W = {a:c[1]+2*c[2]+c[3] for a,c in V.items()}
        assert sum(W.values())-sum(D.values())==h
        assert sum(x*x for x in W.values())-sum(x*x for x in D.values())==h*h
        q = defaultdict(lambda:[0]*3)
        for x in grupo:
            a,z,i,e=C[x]
            if e:
                q[a,e][i]+=1
                for j in I:
                    q[z,e][j]+=(i!=j)
        A = {a:w*w for a,w in W.items()}
        for (a,e),(i,j,k) in q.items():
            A[a]-=i*j+j*k+k*i
        for a,L in V.items():
            p,z,r=L[1],L[2],L[3]
            assert A[a]>=p*p+z*z+p*z+r*(p+z)
        if b==comb(h,2):
            assert all(sum(c.values())==1 for c in V.values())
            assert nx.is_isomorphic(malla(h),esqueleto,
                         node_match=lambda a,b:a['tipo']==b['tipo'],
                         edge_match=lambda a,b:a['color']==b['color'])
            totales['malla',h]+=1
        totales['componentes']+=1
        partes.append((W,D,h))
    for (X,A,h),(Y,B,k) in combinations(partes,2):
        assert sum(x*Y.get(v,0) for v,x in X.items())-sum(x*B[e] for e,x in A.items())==h*k
    assert sum(h for X,A,h in partes)==n
    assert all(m==sum(X.get(a,0) for X,A,h in partes) for a,m in enumerate(M))


def capas():
    # Tres rectas F_i={i,i+1} con índices cíclicos, un árbol por punto.
    # La fuente i está en F_i y el tránsito de ese árbol en F_{i-1}.
    casos=0
    for orden in permutations(I):
        for l in (1,2,3):
            if l==3:
                cortes=[(1,2,3)]
            elif l==2:
                cortes=[(1,3),(2,3)]
            else:
                cortes=[(3,)]
            for J in cortes:
                for u in [tuple([1]*l),tuple(range(2,2+l)),tuple([0]*(l-1)+[1])]:
                    w=[sum(a for j,a in zip(J,u) if i in orden[:j]) for i in I]
                    q=Counter()
                    arcos=Counter()
                    d=Counter()
                    for j,a in zip(J,u):
                        for p in orden[:j]:
                            otro=(p-1)%3
                            d[p]+=a
                            q[p,otro]+=a
                            arcos[p,p]+=a
                            arcos[p,(p+1)%3]+=a
                            arcos[otro,otro]+=a
                            for i in I:
                                q[otro,i]+=a*(i!=otro)
                    for p in I:
                        assert d[p]==w[p]
                        assert all(q[p,i]+arcos[p,i]==w[p]+w[(p+1)%3] for i in I)
                        assert sum(arcos[i,p] for i in I)==sum(w)
                    casos+=1
    print('casos de capas sobre tres puntos',casos)


if __name__=='__main__':
    azar=Random(1437)
    for n in range(3,7):
        V=[v for v in tri(n) if min(v)]
        totales=Counter()
        for l in range(1,len(V)+1):
            for S in combinations(V,l):
                M,C=redes(S,n)
                for modo in range(3):
                    organizar(M,C,modo,azar,totales,n)
        print('masa',n,'discos',2**len(V)-1,'componentes',totales['componentes'],
              'extremas por peso',tuple(totales['malla',h] for h in range(1,n+1)))
    n=9
    V=[v for v in tri(n) if min(v) and len(set(x%3 for x in v))==1]
    M,C=redes(V,n)
    totales=Counter()
    organizar(M,C,1,Random(0),totales,n)
    assert totales['malla',3]==2
    print('masa nueve, retícula congruente, mallas de peso tres',totales['malla',3])
    capas()
