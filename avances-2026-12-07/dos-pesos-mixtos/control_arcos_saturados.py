"""Comparación de los cortes y el barrido con recorridos de subconjuntos."""
from itertools import combinations
from collections import Counter
from random import Random
import networkx as nx


def control(G, masa, n, caras, hist, verificar):
    k = len(G)
    pesos = {(a,b): G[a][b]['peso'] for a,b in G.edges}
    assert all(0 < d < min(masa[a],masa[b]) for (a,b),d in pesos.items())
    assert sum(masa)-sum(pesos.values()) == n > max(masa)
    assert sum(x*x for x in masa)-sum(x*x for x in pesos.values()) == n*n
    universo = (1 << k)-1
    W = []
    for s in range(universo+1):
        w = sum(masa[j] for j in range(k) if s>>j & 1)
        W.append(w-sum(d for (a,b),d in pesos.items() if (s>>a & s>>b & 1)))
    assert not min(W)
    R = W.copy()
    for b in range(k):
        for s in range(universo+1):
            R[s] = min(R[s], R[s | (1<<b)])
    assert R[universo] == n
    def conexo(s):
        return nx.is_connected(G.subgraph([j for j in range(k) if s>>j & 1]))
    malos = [s for s in range(1,universo) if W[s]<n and conexo(s)
             and conexo(universo ^ s)]
    H = nx.DiGraph()
    for j,m in enumerate(masa):
        H.add_edge(j,'fin',capacity=m)
    inf = sum(masa)+sum(pesos.values())+1
    for e,d in pesos.items():
        H.add_edge('inicio',e,capacity=d)
        for j in e:H.add_edge(e,j,capacity=inf)
    def corte(s):
        for j in range(k):
            H.add_edge('inicio',j,capacity=inf if (s>>j & 1) else 0)
        return nx.minimum_cut_value(H,'inicio','fin')-sum(pesos.values())
    for c in caras:
        p = len(c)
        hist['paseos']+=1
        if p>len(set(c)):hist['con repetición']+=1
        for s in malos:
            assert sum(((s>>c[j])^(s>>c[j-1]))&1 for j in range(p))<=2
        estados = {}
        for i in range(p):
            s=0
            for j in range(i,i+p):
                s |= 1<<c[j%p]
                estados[i,j%p]=R[s]
                assert (R[s]<n)==any((t&s)==s for t in malos)
                hist['intervalos']+=1
                if verificar:
                    assert corte(s)==R[s]
                    hist['cortes']+=1
                if R[s]==n:
                    vector=[0]*k
                    z=0
                    for b in range(i,j+1):
                        y=z | (1<<c[b%p])
                        vector[c[b%p]]+=R[y]-R[z]
                        z=y
                    assert min(vector)>=0 and sum(vector)==n
                    assert all(sum(vector[b] for b in set(c) if l>>b & 1)<=W[l]
                               for l in range(universo+1))
        sig=[]
        j=0
        for i in range(p):
            j=max(j,i+1)
            while j<i+p and estados[i,j%p]<n:j+=1
            sig.append(j)
        for r in (3,4):
            directo=any(all(estados[a[l-1],a[l]]==n for l in range(r))
                        for a in combinations(range(p),r))
            voraz=False
            for i in range(p):
                q=i
                for _ in range(r):
                    q=q-q%p+sig[q%p]
                if q<=i+p:voraz=True
            assert directo==voraz
            hist['divisiones '+str(r)]+=int(voraz)
            if r==4:assert not voraz


def main():
    rng=Random(61752)
    hist=Counter()
    for num in range(600):
        m=rng.choice([3,4,5,5,6])
        puntos=range(m)
        w=[rng.randint(1,20) for _ in puntos]
        libres=set(combinations(puntos,2))
        L=[]
        for _ in range(6):
            r=sorted(rng.sample(list(puntos),rng.randrange(3,m))) if m>3 else []
            if r and set(combinations(r,2))<=libres and rng.random()<.55:
                libres.difference_update(combinations(r,2))
                L.append(tuple(r))
        L+=sorted(libres)
        if len(L)>9:continue
        masa=[sum(w[i] for i in l) for l in L]
        G=nx.Graph()
        G.add_nodes_from(range(len(L)))
        for x in puntos:
            v=[j for j,l in enumerate(L) if x in l]
            rng.shuffle(v)
            for i in range(1,len(v)):
                G.add_edge(v[i],rng.choice(v[:i]),peso=w[x])
        planar,E=nx.check_planarity(G)
        if not planar:continue
        vistos=set()
        caras=[]
        for a,b in E.edges:
            if (a,b) not in vistos:
                caras.append(E.traverse_face(a,b,vistos))
        hist['grafos']+=1
        control(G,masa,sum(w),caras,hist,hist['grafos']<=40)
    assert 0<hist['divisiones 3']<hist['paseos']
    print(sorted(hist.items()))


if __name__=='__main__':
    assert __debug__
    main()
