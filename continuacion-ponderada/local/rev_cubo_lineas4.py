"""Reconstruye las perforaciones y las tres proyecciones sobre geometrías de rango tres."""
from itertools import combinations,permutations
from random import Random
from collections import Counter
from math import comb
rng=Random(474811)
def shell(d):
    return [(x,y,d-x-y) for x in range(d+1) for y in range(d-x+1)]
def children(u):
    return {tuple(x+(i==j) for j,x in enumerate(u)) for i in range(3)}
def run(m,st):
    core=set(range(m));B=list(range(m,m+3));sp=set(B)|core;long=[]
    unused=set(combinations(sorted(sp),2))
    for mode,num in [(0,m//2),(1,m),(2,5*m),(1,7*m),(2,3*m)]:
        for _ in range(num):
            if mode==0:f={*rng.sample(B,2),*rng.sample(sorted(core),rng.choice((1,2)))}
            elif mode==1:f={rng.choice(B),*rng.sample(sorted(core),3)}
            else:f=set(rng.sample(sorted(core),rng.choice((3,4))))
            pairs=set(combinations(sorted(f),2))
            if pairs<=unused:unused-=pairs;long.append(frozenset(f))
    L=long+[frozenset(f) for f in unused]
    Q={f&core for f in L if len(f&core)>=2}
    q=sum(len(f)==4 for f in Q);t=sum(len(f)==3 for f in Q)
    D=m-3;face=[]
    for s,p in enumerate(B):
        j,k=(s+1)%3,(s+2)%3
        U=next(f for f in L if p in f and B[j] in f)
        V=next(f for f in L if p in f and B[k] in f)
        other=[f for f in L if p in f and f!=U and f!=V];rng.shuffle(other)
        # La orientación asigna el extremo compartido a la misma coordenada en las dos caras.
        ordered=[U,*other,V]; cuts=[];g=0
        for f in ordered:
            g+=len(f&core)
            if 0<g<m:cuts.append(g)
        assert g==m
        E={(x,y) for c in cuts for x in range(m-c) for y in range(c)}
        face.append((j,k,E))
    top=set(shell(D));forced={u for u in top if any((u[j],u[k]) not in E for j,k,E in face)}
    assert len(forced)<=t
    mid=set(shell(D-1))
    avail=[u for u in mid if min(u)>0 and u[0]%2 and u[2]%2]
    S=set(rng.sample(avail,q));forbid=forced|set().union(*(children(u) for u in S))
    free=[u for u in top-forbid if min(u)>0 and u[2]%2]
    assert len(free)>=t-len(forced)
    forbid.update(rng.sample(free,t-len(forced)))
    top-=forbid;mid-=S
    assert all(children(u)&top for u in mid)
    assert all(children(u)&mid for u in shell(D-2))
    for u in top:
        assert all((u[j],u[k]) in E for j,k,E in face)
    cnt=Counter({0:1})
    for f in Q:cnt[m-len(f)]-=1
    for p in core:cnt[m-1]+=sum(p in f for f in Q)-1
    for k in range(D+1):
        h=sum(v*comb(k-i+2,2) for i,v in cnt.items() if i<=k)
        expect=len(top) if k==D else len(mid) if k==D-1 else comb(k+2,2)
        assert h==expect;st['monomios']+=h
    st['espacios']+=1;st['cuadruples']+=q;st['huecos_forzados']+=len(forced)
if __name__=='__main__':
    s=Counter()
    for m in range(25,48):
        for j in range(3):run(m,s)
    print(dict(s))
