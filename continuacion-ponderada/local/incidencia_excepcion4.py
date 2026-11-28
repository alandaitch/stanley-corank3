"""Familia geométrica fuera del caso anterior de triples secundarios."""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines
from rev_marcado4 import staircase

def run(q):
    W=5*q
    groups=[set(range(5*x,5*x+5)) for x in range(q)]
    L={5*x for x in range(q)}
    flats=[L]+[G|{W} for G in groups]
    for a in range(1,q):
        for b in range(q):
            Q={5*x+y for x in range(q) for y in (1,2,3,4) if (a*x+b-y)%q==0}
            assert len(Q)==4
            flats.append(Q)
    full=lines(W+1,flats)
    assert sum(comb(len(B),2) for B in full)==comb(W+1,2)
    E=staircase([5]*q)
    D=W-2
    d=Counter(D-x-y for x,y in E)
    sizes=[len(B) for B in full if W not in B]
    dem=[sum(max(l-1-j,0) for l in sizes) for j in range(q-1)]
    k=W-q
    w=[i%3 for i in range(k)]
    a1=sum(d[i] for i in range(k) if w[i]==1)
    a2=sum(d[i] for i in range(k) if w[i]==2)
    T=q*(q-1)
    if a1<2*T or a2<T:
        assert k%3==1
        w[-4:]=[0,1,0,1]
    w+=list(range(q-1))
    color=[{v for v in E if w[D-sum(v)]==j} for j in range(q-1)]
    fixed=set(); blank=set();rng=Random(5411)
    for j in reversed(range(1,q-1)):
        assert len(color[j])>=dem[j]>=len(fixed)
        S=fixed|set(rng.sample(sorted(color[j]-fixed),dem[j]-len(fixed)))
        blank|=S
        fixed={t for x,y in S for t in ((x+1,y),(x,y+1)) if t in E}
    dist={}
    for v in sorted(E,key=sum,reverse=True):
        x,y=v
        dist[v]=0 if v not in blank else 1+min(dist[t] for t in ((x+1,y),(x,y+1)) if t in E)
    assert Counter(dist.values())==Counter(dict(enumerate(dem)))
    return (q,k,T,len(E))
if __name__=='__main__':
    for q in [5,7,11,13,17,19,23]: print(run(q))
