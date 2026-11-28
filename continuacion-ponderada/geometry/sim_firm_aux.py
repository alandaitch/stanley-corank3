from bisect import bisect_left
from math import comb
from random import Random
from collections import Counter

def sim(K,k,r):
    R=list(r)
    libres=list(range(1,k))+[k]*K
    chains=[]
    while any(r):
        p=len(r);n=len(libres)
        assert n>p
        f0=libres[n-p-1]+p
        oferta=[min(k,f0-i) for i in range(1,p+1)]
        q=next((i for i,(x,h) in enumerate(zip(r,oferta)) if x<h),p)
        fila=oferta[:q]+r[q:]
        assert all(x>y or x==y in (0,k) for x,y in zip(fila,fila[1:]))
        assert all(x<h for x,h in zip(r[q:],oferta[q:]))
        if q: del libres[-q-1:]
        for i in range(q,p):
            if r[i]:
                for _ in range(1+(i==0)):
                    libres.pop(bisect_left(libres,r[i]))
        r=[r[i]-fila[i] for i in range(q)]
        chains.append([x for x in fila if x])
    assert all(sum(c[j] for c in chains if j<len(c))==x for j,x in enumerate(R))
    return chains
