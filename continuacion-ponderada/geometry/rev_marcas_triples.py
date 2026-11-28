"""Construcción independiente del ideal marcado, a partir de incidencias."""
from itertools import combinations, product
from random import Random
from collections import Counter
from nbc import href


def probar(grupos, triples, a, azar, resultados):
    W=sum(map(len, grupos))
    rayos=[set(g)|{W} for g in grupos]
    lineas=rayos+triples
    usados=Counter(e for L in lineas for e in combinations(sorted(L),2))
    assert max(usados.values())==1
    cubiertas=[set(e) for e in combinations(range(W+1),2) if e not in usados]
    lineas+=cubiertas
    azar.shuffle(grupos)
    E=set()
    h=0
    for g in grupos[:-1]:
        h+=len(g)
        E.update(product(range(W-h), range(h)))
    assert len(E)==sum(len(s)*len(t) for s,t in combinations(grupos,2))
    opuestos=sorted(u for u in E if (sum(u)+W-2)%2)
    m=len(triples)
    assert 3*m<=len(E)<=3*len(opuestos)+1
    huecos=set(azar.sample(opuestos,m))
    D=W+a-3
    G=set()
    for x,y in E-huecos:
        G.update(product(range(x+1),range(y+1),range(D-x-y+1)))
    hreal=href(lineas,[1]*W+[a])
    hh=Counter(map(sum,G))
    assert [hh[i] for i in range(D+1)]==hreal
    resultados['casos']+=1
    resultados['con_triples']+=bool(m)
    resultados['monomios']+=len(G)
    resultados['mayor_rayo']=max(resultados['mayor_rayo'],max(map(len,grupos)))


if __name__=='__main__':
    azar=Random(55714)
    resultados=Counter()
    for W in range(3,20):
        for j in range(9):
            g=[]
            for v in range(W):
                if not g or azar.random()<.22:
                    g.append([v])
                else:
                    azar.choice(g).append(v)
            if len(g)==1:g.append([g[0].pop()])
            ds={p:i for i,t in enumerate(g) for p in t}
            elegibles=[set(t) for t in combinations(range(W),3) if len({ds[p] for p in t})==3]
            azar.shuffle(elegibles)
            triples=[]
            for t in elegibles:
                if all(len(t&L)<=1 for L in triples) and azar.random()<.66:triples.append(t)
            probar(g,triples,azar.randint(1,9),azar,resultados)
    print(dict(resultados))
