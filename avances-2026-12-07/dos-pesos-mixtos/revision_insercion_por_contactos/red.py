"""Comprobación de contactos mediante redes de transporte."""
from itertools import combinations
from collections import Counter
from pathlib import Path
from random import Random
import sys
import networkx as nx

sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from control_flujos_de_caras import podar, peso, datos, red, tri, terna


def ensayar(S,n,azar):
    F = podar(red(list(S),n),n)
    E = datos(F)
    antiguas = {r:peso(P,n) for r,P in enumerate(F)}
    lista = [tuple(P) for P in F]+[e for e in E if e[0]<e[1] or e[::-1] not in E]
    precios = [peso(P,n) for P in lista]
    indices = range(len(lista))
    contacto = nx.Graph()
    contacto.add_nodes_from(indices)
    for r,s in combinations(indices,2):
        if set(lista[r]) & set(lista[s]):
            contacto.add_edge(r,s)
    def elegir(inicio,t):
        if t==0:
            yield ()
        else:
            for i in range(inicio,len(lista)):
                if precios[i]<=t:
                    for R in elegir(i+1,t-precios[i]):
                        yield (i,)+R
    vistos = 0
    for R in elegir(0,n):
        if len(R)<2:
            continue
        U = {v for r in R for v in lista[r]}
        if any(min(x) for x in zip(*U)):
            continue
        if not nx.is_connected(contacto.subgraph(R)):
            continue
        vistos += 1
        if vistos>3:
            continue
        f = azar.choice((1,n,2*n+3))
        M = antiguas.copy()
        marca = {}
        for i in R:
            M[i] = f+precios[i]
            if i>=len(F):
                marca[lista[i]] = i
        internas = []
        borde = []
        for v,w in lista[len(F):]:
            d = peso((v,w),n)
            A = E[v,w]
            if (v,w) in marca:
                B = marca[v,w]
                internas.append((A,B,d))
                A = B
            if (w,v) in E:
                internas.append((A,E[w,v],d))
            else:
                borde.append((A,terna(v,w).index(d),d))
        for i,j in nx.minimum_spanning_edges(contacto.subgraph(R),data=False):
            internas.append((i,j,f))
        for c,i in enumerate((2,0,1)):
            r = next(r for r in R if any(v[i]==0 for v in lista[r]))
            borde.append((r,c,f))
        assert sum(M.values())-sum(d for _,_,d in internas)==n+f
        assert sum(m*m for m in M.values())-sum(d*d for _,_,d in internas)==(n+f)**2
        assert all(d<min(M[a],M[b]) for a,b,d in internas)
        for k in range(3):
            T = nx.DiGraph()
            for r,m in M.items():
                T.add_edge(r,'fin',capacity=m)
            for j,(a,b,d) in enumerate(internas):
                T.add_edge('inicio',('e',j),capacity=d)
                for r in (a,b):
                    T.add_edge(('e',j),r,capacity=d)
            for j,(a,c,d) in enumerate(borde):
                if k==c:
                    T.add_edge('inicio',('b',j),capacity=d)
                    T.add_edge(('b',j),a,capacity=d)
            assert nx.maximum_flow_value(T,'inicio','fin')==sum(M.values())
    return vistos


if __name__=='__main__':
    azar = Random(123)
    for n in range(3,6):
        V = [v for v in tri(n) if min(v)]
        datos_n = [ensayar(S,n,azar) for r in range(1,len(V)+1) for S in combinations(V,r)]
        print(n,len(datos_n),sum(datos_n),sum(min(3,x) for x in datos_n))
