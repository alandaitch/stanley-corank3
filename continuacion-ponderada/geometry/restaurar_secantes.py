"""Reconstruye reinserciones con secantes ordinarias, triples y grupos largos presupuestados."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from revision_simple import cadenas,ideal
from rev_una_doble import all_lines
from rev_muchos_centros import H

def append(boxes,pieces,a):
    N=sum(pieces);edges=list(accumulate(pieces))[:-1]
    assert edges and all(any(Z<=v<=N-X for v in edges) for X,Y,Z in boxes)
    return [(X,Y+a,Z) for X,Y,Z in boxes]+[(N-v,a,v) for v in edges]
def simple_core(v,ls):
    lines=all_lines(v,ls)
    cs,k=cadenas(v,lines,Counter())
    S=ideal(v,k,cs,return_elements=True)
    return [(x+1,y+1,z+1) for x,y,z in S if x+y+z==v-3]
def input_lines(n,core,extra,rng):
    seen=set();ls=[]
    def add(L):
        es=set(combinations(sorted(L),2))
        if len(L)>2 and not es&seen:ls.append(set(L));seen.update(es)
    for _ in range(8):
        L=rng.sample(range(core),rng.randint(3,core-1));add(L)
    for _ in range(6*n):
        L=rng.sample(range(n),3)
        if min(L)<core<=max(L):add(L)
    return ls
def cap_test(rng,st):
    core=rng.randint(5,10);n=core+rng.randint(3,11)
    w=[1]*core+sorted(rng.choices(range(2,11),k=n-core));ls=input_lines(n,core,n-core,rng)
    boxes=simple_core(core,[l for l in ls if max(l)<core])
    for p in range(core,n):
        actual=all_lines(n,ls)
        groups=[[j for j in l if j<p] for l in actual if p in l]
        parts=[sum(w[j] for j in g) for g in groups if g];rng.shuffle(parts)
        assert max(parts)<=w[p-1]+1
        boxes=append(boxes,parts,w[p])
    st['caps']+=1;st['masas_repetidas']+=any(x==y for x,y in zip(w[core:],w[core+1:]))
    st['monomios']+=H(boxes,w,ls)
def rays_test(rng,st):
    # Semilla mínima p, x, y. Se completan los rayos por tamaño inicial decreciente.
    group_sizes=rng.choices(range(1,7),k=rng.randint(3,8))
    a=rng.randrange(1,25);n=1+sum(group_sizes)
    groups=[[1],[2]]+[[] for _ in group_sizes[2:]];idx=3
    for g,d in zip(groups,group_sizes):
        for j in range(d-len(g)):g.append(idx);idx+=1
    long=[{0,*g} for g in groups if len(g)>1];seen={tuple(sorted(e)) for l in long for e in combinations(l,2)}
    t=0
    for _ in range(5*n):
        tri=tuple(sorted(rng.sample(range(1,n),3)));es=set(combinations(tri,2))
        if not seen&es:seen|=es;long.append(set(tri));t+=1
    complete=all_lines(n,long);w=[a]+[1]*(n-1);boxes=[(a,1,1)]
    for p in range(3,n):
        ls=[set(l)&set(range(p)) for l in complete if p in l]
        last=next(l for l in ls if 0 in l)
        pieces=[len(l) for l in ls if l and 0 not in l]
        assert max(pieces)<=2
        rng.shuffle(pieces);pieces.append(sum(w[i] for i in last))
        boxes=append(boxes,pieces,1)
    st['rayos']+=1;st['triples_restauradas']+=t;st['monomios']+=H(boxes,w,long)
def run():
    r=Random(636);st=Counter()
    for _ in range(80):cap_test(r,st);rays_test(r,st)
    print(dict(st))
if __name__=='__main__':run()
