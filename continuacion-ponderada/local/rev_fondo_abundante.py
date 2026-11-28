"""Control independiente de alturas para el fondo de multiplicidad común."""
from collections import Counter
from itertools import combinations, accumulate
from math import comb
from random import Random


def check(w,hs,lines,rng):
    n=len(w);l=n-hs;b=w[-1];tail=list(range(2*hs,n));k=len(tail)
    centers=list(range(0,2*hs,2));base=[p for p in range(n) if p not in centers]
    tr=[L for L in lines if len(L)==3];cntss=Counter()
    for L in tr:
        es=sorted(set(L)&set(centers))
        if len(es)==2:cntss[tuple(es)]=b
    for e in centers:
        count=sum(e in L and len(set(L)&set(centers))==1 for L in tr)
        for j in rng.sample(tail[1:],count):cntss[e,j]=b
    inner=[(i,j) for i in tail[::2] for j in tail if i+2<=j]
    need=sum(not set(L)&set(centers) for L in tr)
    for z in rng.sample(inner,need):cntss[z]=b
    # Hilbert por pérdidas de altura reales de las columnas uniformes.
    total=sum(w);prefix=[0,*accumulate(w)];height={};num=Counter()
    for dist in range(2,n):
        for i in range(n-dist):
            j=i+dist;full=prefix[j]-prefix[i+1]
            short=max(height.get((i+1,j),0),height.get((i,j-1),0))
            height[i,j]=short if (i,j) in cntss else full
            if (i,j) in cntss:assert full-short==b
            off=total-prefix[j+1]+prefix[i]
            for q in range(4):
                for s in combinations((w[i],height[i,j],w[j]),q):num[off+sum(s)]+=(-1)**q
    mat=Counter({0:1})
    for L in lines:mat[total-sum(w[x] for x in L)]-=1
    for i,x in enumerate(w):mat[total-x]+=sum(i in L for L in lines)-1
    assert all(mat[d]==num[d] for d in range(total-2))
    return sum(c*comb(total-d,3) for d,c in mat.items() if total-d>=3)


if __name__=='__main__':
    rng=Random(663801);z=Counter()
    for rep in range(120):
        t=rng.randrange(1,8);l=6*(t+1)+rng.randrange(8) if rep%2==0 else 2*t+8
        n=t+l;centers=set(range(0,2*t,2));b=rng.randrange(2,12)
        w=[rng.randrange(1,22) if i in centers else b for i in range(n)]
        avail=set(combinations(range(n),2));tr=[];candidates=list(combinations(range(n),3));rng.shuffle(candidates)
        for s in candidates:
            pairs=set(combinations(s,2))
            if not set(s)<=centers and pairs<=avail and rng.randrange(3):
                tr.append(s);avail-=pairs
        k=l-t;smax=max(sum(e in L and len(set(L)&centers)==1 for L in tr) for e in centers)
        Tb=sum(not set(L)&centers for L in tr)
        if max(0,smax)>k-1 or Tb>(k-1)**2//4:continue
        z['sistemas']+=1;z['triples']+=len(tr);z['monomios']+=check(w,t,list(avail)+tr,rng)
        z['con_menor_especial']+=int(min(w[i] for i in centers)<b)
    print(dict(z))
