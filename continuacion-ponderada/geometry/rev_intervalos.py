"""Revisión del ejemplo racional de rayos con intervalo fusionado."""
from itertools import combinations,product,accumulate
from collections import Counter
from nbc import href


def prueba():
    pts=[(0,0),(2,0),(11,0),(37,0),(0,3),(0,13),(0,47),(5,5),(19,19),(53,53),
         (1489,3217),(2976,6434),(4463,9651),(5950,12868),(7437,16085),
         (1631,4260),(3260,8520),(1138,3380),(2276,6757),(1914,4622),(3809,9225)]
    pts=[(5*x,5*y) for x,y in pts];pts[9]=(6,6)
    L=set()
    for i,j in combinations(range(len(pts)),2):
        x,y=pts[i];a,b=pts[j]
        L.add(frozenset(t for t,(u,v) in enumerate(pts) if (a-x)*(v-y)==(b-y)*(u-x)))
    ex=[ell for ell in L if 0 not in ell];M=set(range(10,21));rays=[[1,2,3],[4,5,6],[7,8,9]]
    w=[17,2,11,5,7,3,19,13,23,29]+[1]*11
    assert [sorted(ell) for ell in ex if len(ell&set(range(1,10)))>2]==[[1,4,9]]
    ys=0;marcadas=set();todas=set();ahorro=0
    for i,G in enumerate(rays):
        fut=[x for g in reversed(rays[i+1:]) for x in g]
        for v in G:
            lineas=[ell for ell in ex if v in ell]
            pequenos=[len(ell&M) for ell in lineas if ell&M]
            anchos=list(reversed(sorted(pequenos)));j=0
            while j<len(fut):
                ell=next(e for e in lineas if fut[j] in e)
                stop=j+1
                while stop<len(fut) and fut[stop] in ell:stop+=1
                blo=fut[j:stop];assert len(set(fut)&ell)==len(blo)
                ahorro=max(ahorro,sum(w[x] for x in blo[1:]))
                if len(blo)>1:assert sum(w[x] for x in blo[1:])<=w[v+1]
                anchos.append(sum(w[x] for x in blo));j=stop
            for right in accumulate(anchos):marcadas.add((right-1,ys+w[v]-1))
            todas.update(product(range(sum(anchos)),range(ys,ys+w[v])));ys+=w[v]
    K=max(len(ell&M) for ell in ex)
    for x in range(10):
        for y in range(10-x):
            todas.add((x,y+ys))
            if x+y>=K-2:marcadas.add((x,y+ys))
    dist={};hist=Counter()
    for u in sorted(todas,key=sum,reverse=True):
        x,y=u
        dist[u]=0 if u in marcadas else 1+min(dist[v] for v in ((x+1,y),(x,y+1)) if v in dist)
        for z in range(sum(w)-2-sum(u)-dist[u]):hist[sum(u)+z]+=1
    assert [hist[i] for i in range(sum(w)-2)]==href(L,w)
    print('rectas',len(L),'ahorro máximo',ahorro,'monomios',sum(hist.values()))
if __name__=='__main__':prueba()
