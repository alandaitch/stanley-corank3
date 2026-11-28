"""Genera las secantes exteriores desde grafos y reconstruye el tablero perforado."""
from collections import Counter
from itertools import combinations
from bisect import bisect_left
from random import Random
from math import comb

def solve(gs,ext):
    gs=sorted(map(len,gs),reverse=True);ext=sorted(map(len,ext),reverse=True)
    K=ext[0];r=gs[0];k=sum(gs)-r;J=K-2
    holes={sum(max(0,x-j) for x in gs[1:]) for j in range(1,gs[1])}
    rows=[x for x in range(1,k) if x not in holes]+[k]*r
    needs=[sum(max(0,v-i-1) for v in ext) for i in range(1,J+1)]
    rounds=0;edge=False
    while any(needs):
        while not needs[-1]:needs.pop()
        p=len(needs);assert len(rows)>p
        hs=[min(k,rows[-p-1]+p-i) for i in range(1,p+1)]
        if rounds==0:edge=(k-hs[0]==1 and r+gs[1]==len(ext)+1)
        q=next((i for i in range(p) if needs[i]<hs[i]),p)
        if q:del rows[-q-1:]
        for i in range(q,p):
            for _ in range(1+(i==0)):
                w=bisect_left(rows,needs[i]);assert w<len(rows);rows.pop(w)
        needs=[v-h for v,h in zip(needs[:q],hs)];rounds+=1
    return rounds,edge

def design(m,nmatch,prob,rnd,st):
    top=set(range(m+nmatch));groups=[{m+i} for i in range(nmatch)]+[{i} for i in range(m)]
    ext=[{i} for i in range(m)];names=list(range(m));pt=len(top)
    for i in range(nmatch):
        for u,v in zip(names[:m//2],reversed(names[m//2:])):
            if rnd.random()>prob:continue
            groups[i].add(pt);ext[u].add(pt);ext[v].add(pt);pt+=1
        names=[names[0],names[-1],*names[1:-1]]
    if min(map(len,ext))<3:return
    ext.append(top)
    assert max(map(len,ext))==len(top)
    assert {x for g in groups for x in g}==set(range(pt))
    for l in ext:
        assert all(len(l & g)<=1 for g in groups)
    assert all(len(l & m)<=1 for l,m in combinations(ext,2))
    assert all(sum(z in l for l in ext)==2 for z in range(len(top),pt))
    rounds,edge=solve(groups,ext)
    assert rounds<=3
    st['geometrias']+=1;st['borde']+=edge;st['rondas_maximas']=max(rounds,st['rondas_maximas'])
    st['parejas']=st['parejas']+comb(pt+1,2)
def run():
    r=Random(150);st=Counter()
    for m in range(4,29,2):
        for q in range(2,m):
            for p in (.60,.80,1.0):design(m,q,p,r,st)
    print(dict(st))
if __name__=='__main__':run()
