"""Inventarios de dos clases dobles, reconstruidos sobre incidencias auténticas."""
from itertools import combinations
from math import comb
from random import Random
from collections import Counter
from perfil_simple import incidence
from prolongar_maxima import allocate


def inspect(W,full,x,y):
    masses=sorted((len(L)+(x in L)+(y in L) for L in full),reverse=True)
    H,H2=masses[:2];k=W+2-H;J=H2-2;e=sum(x not in L and y not in L for L in full)
    cols=[sorted((len(L)-1 for L in full if u in L and v not in L),reverse=True) for u,v in ((x,y),(y,x))]
    simple=any(len(G)<2 or G[1]<3 for G in cols)
    if J>=k:return 0,simple,True
    try:C=allocate([H]+[1]*k,[range(q) for q in masses[1:]])
    except (IndexError,AssertionError):return -1,simple,e>=k//2+comb(J,2)
    return 1,simple,e>=k//2+comb(J,2)

if __name__=='__main__':
    rng=Random(779801);res=Counter()
    for num in range(800):
        W=rng.randrange(7,50);long=[];used=set()
        for _ in range(4*W):
            L=tuple(sorted(rng.sample(range(W),rng.randrange(3,min(11,W-1)))))
            pairs=set(combinations(L,2))
            if pairs&used:continue
            long.append(L);used|=pairs
        full=incidence(W,long)
        for _ in range(5):
            x,y=rng.sample(range(W),2);result=inspect(W,full,x,y);res[result]+=1
            if result[0]<0:print('Falla de cadenas firmadas',W,x,y,sorted(long),flush=True)
    print(dict(res))
