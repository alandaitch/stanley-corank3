"""Empaqueta exteriores largas y paga triples sobre geometrías genuinas de dos direcciones."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from tercer_rayo_cuatro import vertices, desplazar


def juntar(entries, d):
    work=entries.copy()
    while len(work)>=3:
        trio=work[-3:]
        del work[-3:]
        grado=sum(g-d for g,_ in trio)+d
        work.append((grado,vertices(grado,trio)))
    return work


def colocar(sizes,t,H,r):
    choose=sizes.copy()
    base=[]
    d=t-3
    if H>=r:
        choose.remove(H)
        base=[(-1,H-2,0,0)]
    leaves=[(ell-2,[(i,ell-2,0,0)]) for i,ell in enumerate(choose) if ell>=2*t-3]
    if H>=r:
        if len(leaves) and len(leaves)%2==0:
            small=leaves.pop()
            assert small[0]<=H-2
            base+=desplazar(small[1],H-1,0)
        group=juntar(leaves,d)
        if group:base+=desplazar(group[0][1],0,H-1)
    elif leaves:
        group=juntar(leaves,d)
        total=sum(g-d for g,_ in leaves)
        base+=vertices(total+2*d+1,group)
    return base


def auditar(q, rng, stats):
    g=q//2
    rays=[g]*(2*q)
    W=q*q
    nonordinary=[[y*q+x for x in range(q)] for y in range(q)]
    nonordinary += [[((x+offset)%q)*q+x for x in range(q)] for offset in range(q-12)]
    def group(pt):
        y,x=divmod(pt,q)
        return 2*x+y//g
    edges=set()
    for line in nonordinary:
        assert len({group(a) for a in line})==len(line)
        row=set(combinations(sorted(line),2))
        assert row.isdisjoint(edges)
        edges|=row
    triples=0
    while triples<W//3:
        candidate=sorted(rng.sample(range(W),3))
        if len({group(p) for p in candidate})<3:continue
        row=set(combinations(candidate,2))
        if row & edges:continue
        edges.update(row);triples+=1
    lengths=[len(line) for line in nonordinary]+[3]*triples
    horizontal=q
    triangle=colocar(lengths,g,horizontal,g)
    ceil=[W-g*(1+x//g) for x in range(W-g)]
    area=sum(ceil)
    assert area==comb(W,2)-sum(comb(l,2) for l in rays)
    covered=set()
    holes=set()
    for _,level,x,y in triangle:
        for i in range(level+1):
            for j in range(level+1-i):
                u,v=x+i,y+j
                assert 0<=u<len(ceil) and 0<=v<ceil[u] and (u,v) not in covered
                covered.add((u,v))
                if i+j<level:holes.add((u,v))
    assigned=0
    for u,h in enumerate(ceil):
        if assigned==triples:break
        for v in range((u%2),h,2):
            if (u,v) in covered:continue
            if v+1==h and (u+1==len(ceil) or v>=ceil[u+1]):continue
            holes.add((u,v));assigned+=1
            if assigned==triples:break
    assert assigned==triples
    dist={}
    for u,v in sorted(holes,key=sum,reverse=True):
        options=[(u,v+1)] if v+1<ceil[u] else []
        if u+1<len(ceil) and v<ceil[u+1]:options.append((u+1,v))
        assert options
        dist[u,v]=1+min(dist.get(p,0) for p in options)
    goal=Counter()
    for l in lengths:
        for level in range(1,l-1):goal[level]+=l-1-level
    assert Counter(dist.values())==goal
    orig=area-len(edges)
    assert orig>=0
    assert area-len(dist)==orig+sum(ell-1 for ell in lengths)
    R3=(2*q-13)*(q-g+1)+2*q
    assert R3<W-3*g+1<=W-q
    assert sum(ell-2 for ell in lengths if ell>=4)>W-g-1
    stats['espacios']+=1
    stats['celdas_del_tablero']+=area
    stats['rectas_largas']+=len(triangle)
    stats['triples']+=triples
    stats['distancias_positivas']+=len(dist)


if __name__=='__main__':
    stats=Counter();rng=Random(68430)
    for q in (16,18,20,24,28,32,40,48,64):auditar(q,rng,stats)
    print(dict(stats))
