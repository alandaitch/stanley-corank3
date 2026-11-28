"""Verifica directamente la cota de incidencia y el comienzo de cada rayo en D."""
from itertools import combinations, product
from collections import Counter
from random import Random

def check(rays,external,stats):
    groups=sorted((len(v) for v in rays),reverse=True);W=sum(groups);ke=max(map(len,external));e=len(external)
    deg=Counter(x for L in external for x in L)
    L=frozenset(max(external,key=len))
    cutting=[row for row in external if frozenset(row)!=L and not L.isdisjoint(row)]
    dis=e-1-len(cutting);outside=sum(len(a) for a in rays if L.isdisjoint(a))
    assert (ke-1)*(e-W+ke-1)==(ke-1)*dis+sum(ke-len(a) for a in cutting)+outside
    maxg=groups[0]
    singular=sum(len(gr)==maxg and all(deg[v]==maxg for v in gr) for gr in rays)
    if groups.count(maxg)==1:assert e>=W-1
    else:assert e>=W-max(0,singular-1) and singular<=ke
    assert e>=W-ke+1
    stats.update(casos=1,igualdad=int(e==W-ke+1))
    if e==W-ke+1:
        assert (len(groups)==2 and groups[-1]==1 and ke==2) or (all(z==1 for z in groups) and e==1) or (
            len(groups)==ke and all(z==ke-1 for z in groups) and all(len(z)==ke for z in external)
        )
    if len(groups)<=2:return
    g=groups[2];sizes=sorted(list(map(len,external)),reverse=True)
    good=sum(max(0,l-g) for l in sizes[1:])>=sum(l<g for l in sizes[1:])
    degree_condition=sum(deg.values())-W*g>=(e-W-1)*(g-1)
    assert degree_condition or e>W+1
    if degree_condition:stats.update(grado_suficiente=1, pocas_rectas=int(e<=W+1))
    crossing=(ke-2)*(W-ke)+outside>=(g-2)*len(cutting)
    stats.update(criterio_cruces=int(crossing),solo_cruces=int(crossing and not (good or degree_condition)))
    if not (good or degree_condition or crossing):return
    stats.update(criterios_unidos=1,primer_criterio=int(good),rayo_tercero_grande=int(g>=4),con_compensacion=int(good and g>min(sizes[1:] or sizes)))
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
    for q in (2,3,5,7,11,13):
        groups=[[(i,a) for a in range(q)] for i in range(q+1)]
        lines=[[(i,(a+i*b)%q) for i in range(q)]+[(q,b)] for a,b in product(range(q),repeat=2)]
        check(groups,lines,stats)
    for g in range(1,26):
        rays=[list(range(g)),[g]];check(rays,[[i,g] for i in range(g)],stats)
    print(dict(stats))
if __name__=='__main__':main()
