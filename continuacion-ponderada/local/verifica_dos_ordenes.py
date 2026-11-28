"""Calcula h mediante todas las rectas del uniforme, comprobando el certificado por columnas."""
from itertools import accumulate,combinations
from math import comb
from collections import Counter
from random import Random

def verify(pi,t,w,stats):
    m=len(w);P=list(accumulate(w[i] for i in pi));T=list(accumulate(w[i] for i in t));W=P[-1];num=Counter()
    # Las posiciones positivas se conocen por el lema. Reconstruimos ahora el ideal por las cajas.
    boxes=[(P[i],T[j]-P[i],W-T[j]) for i,j in combinations(range(m-1),2) if min(P[i],T[j]-P[i],W-T[j])>0]
    xx=sorted({0,*[p[0] for p in boxes]});zz=sorted({0,*[p[2] for p in boxes]})
    for a,A in zip(xx,xx[1:]):
        for z,Z in zip(zz,zz[1:]):
            y=max((v[1] for v in boxes if v[0]>=A and v[2]>=Z),default=0)
            for k in range(4):
                for u in combinations((A-a,y,Z-z),k):num[a+z+sum(u)]+=(-1)**k
    pos=[v for v in w if v];cnt=Counter({0:1})
    for x,y in combinations(pos,2):cnt[W-x-y]-=1
    for x in pos:cnt[W-x]+=len(pos)-2
    assert all(cnt[j]==num[j] for j in range(W-2))
    stats['sistemas']+=1;stats['cajas']+=len(boxes);stats['monomios']+=sum(v*comb(W-j,3) for j,v in cnt.items() if W-j>=3)
if __name__=='__main__':
    rng=Random(419635);s=Counter()
    for m in range(4,31):
        for _ in range(8):
            pi=list(range(m));rng.shuffle(pi);tau=[]
            for x in pi[::-1]:tau.insert(rng.randrange(2) if tau else 0,x)
            assert all(sum(tau.index(v)<tau.index(u) for v in pi[i+1:])<=1 for i,u in enumerate(pi))
            w=[rng.randint(1,8) for i in pi]
            if m>=7 and rng.randrange(2):w[0]=w[1]=0
            verify(pi,tau,w,s)
    print(dict(s))
