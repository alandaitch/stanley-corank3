"""Verifica directamente la cota de incidencia y el comienzo de cada rayo en D."""
from itertools import combinations, product
from collections import Counter
from random import Random

def check(rays,external,stats):
    groups=sorted((len(v) for v in rays),reverse=True);W=sum(groups);ke=max(map(len,external));e=len(external)
    deg=Counter(x for L in external for x in L)
    maxg=groups[0]
    singular=sum(len(gr)==maxg and all(deg[v]==maxg for v in gr) for gr in rays)
    if groups.count(maxg)==1:assert e>=W-1
    else:assert e>=W-max(0,singular-1) and singular<=ke
    assert e>=W-ke+1
    stats.update(casos=1,igualdad=int(e==W-ke+1))
    if len(groups)<=2:return
    g=groups[2];sizes=sorted(list(map(len,external)),reverse=True)
    good=sum(max(0,l-g) for l in sizes[1:])>=sum(l<g for l in sizes[1:])
    if not good:return
    stats.update(criterio=1,rayo_tercero_grande=int(g>=4),con_compensacion=int(g>min(sizes[1:] or sizes)))
    K=max(ke,maxg);k=W-K
    all_lines=sizes+[v for v in groups if v>=2];all_lines.remove(K)
    start=1
    for h in groups[1:]+groups[:1]:
        if start<=k and h>=3:
            assert start<=sum(max(v-h+1,0) for v in all_lines)
        start+=h

def plane(q,rng,stats):
    pts=list(product(range(q),repeat=2));zero=(0,0);all_lines=[]
    for a,b in product(range(q),repeat=2):all_lines.append(frozenset((x,(a*x+b)%q) for x in range(q)))
    all_lines += [frozenset((a,y) for y in range(q)) for a in range(q)]
    for it in range(165):
        dens=rng.uniform(.3,1);chosen={x for x in pts if rng.random()<dens}|{zero}
        rays=[(L&chosen)-{zero} for L in all_lines if zero in L and len(L&chosen)>1]
        if len(rays)<2:continue
        external=[L&chosen for L in all_lines if zero not in L and len(L&chosen)>=2]
        check(rays,external,stats)

def main():
    stats=Counter();rng=Random(173584)
    for q in (3,5,7,11,13,17):plane(q,rng,stats)
    for g in range(1,26):
        rays=[list(range(g)),[g]];check(rays,[[i,g] for i in range(g)],stats)
    print(dict(stats))
if __name__=='__main__':main()
