"""Áreas relativas a una máxima exterior o a un rayo en espacios lineales reales."""
from math import comb
from itertools import combinations
from collections import Counter
from random import Random
from perfil_simple import incidence


def sample(rng,j):
    t=rng.randint(4,12);s=rng.randint(t+1,t+8)
    if j%2:rs=[rng.randint(s+1,s+9),rng.randint(t,s)]+[rng.randint(1,t) for _ in range(s-2)]
    else:rs=[rng.randint(t,s-1),t]+[rng.randint(1,t) for _ in range(s-2)]
    rs[2]=t;rs.sort(reverse=True);G=[];W=0
    for n in rs:G.append(list(range(W,W+n)));W+=n
    p=W;long=[[*q,p] for q in G if len(q)>1]
    groups=[tuple(sorted(rng.choice(q) for q in G))]
    taken={tuple(sorted(e)) for e in combinations(groups[0],2)}
    for _ in range(j%10):
        S=rng.sample(G,rng.randrange(3,s+1));B=tuple(sorted(rng.choice(q) for q in S))
        pairs=set(combinations(B,2))
        if pairs&taken:continue
        groups.append(B);taken|=pairs
    lines=incidence(W+1,long+groups)
    ls=sorted([len(B) for B in lines if p not in B],reverse=True)
    H=ls[0];r=rs[0];Q=max(H,r);U=W-H;V=W-r
    ordered=[rs[1],*rs[2:],rs[0]];prev=0;stat=Counter()
    for i,g in enumerate(ordered):
        start=prev+1;prev+=g
        if i in (0,len(rs)-1) or not(4<=g and start<=W-Q):continue
        R=sum(max(0,l-g+1) for l in ls+rs)-max(0,Q-g+1)
        if R>=start:continue
        n=sum(a>=g for a in rs);A=sum(comb(l,2) for l in ls if l<g)
        if H>=r:
            T=sum(max(0,l-g+1) for l in ls[1:])
            assert T<=(g-1)*n-r-g and U>=(g-1)*n+r+rs[1]-2*g
            assert 2*A>=2*(H-1)*U+U*(U-r)-(H+g*g)*T>=U*(U-2-g*g)
            stat['máxima exterior']+=1
        if H<=r:
            T=sum(max(0,l-g+1) for l in ls)
            assert T<=(g-1)*n-2*g+1<=V
            assert 2*A>=V*(max(V,r)-g*g)
            stat['máxima rayo']+=1
    return stat
if __name__=='__main__':
    rng=Random(203701);S=Counter();count=0
    for i in range(460):
        res=sample(rng,i);S.update(res);count+=bool(res)
    print('Geometrías 460; con al menos un fallo lateral',count,'comprobaciones',dict(S))
