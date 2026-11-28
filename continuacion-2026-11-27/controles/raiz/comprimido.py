"""Revisión independiente de la variante comprimida. Requiere sondeo.py solamente."""
from bisect import bisect_left
from collections import Counter
from itertools import chain
from math import comb
from random import Random
from sondeo import espacio

def plan(K,k,otras):
    J=max(otras,default=2)-2
    r=[sum(max(t-1-i,0) for t in otras) for i in range(1,J+1)]
    original=r.copy()
    libres=list(range(1,k))+[k]*K
    cadenas=[]
    holgura=K*k+comb(k,2)-sum(r)-sum(r[:1])
    gastado=0
    info=Counter()
    while any(r):
        p=len(r)
        assert len(libres)>=p+1,(K,k,otras,r,'escasez')
        oferta=[min(k,libres[-p-1]+p-i) for i in range(1,p+1)]
        nreg=next((v for v in range(p) if r[v]<oferta[v]),p)
        fila=oferta[:nreg]+r[nreg:]
        assert all(a>b or a==b in (0,k) for a,b in zip(fila,fila[1:]))
        assert all(r[i]<oferta[i] for i in range(nreg,p))
        if nreg:
            gastado+=sum(libres[-1-nreg:])-sum(fila[:nreg])-fila[0]
            del libres[-1-nreg:]
        for i in range(nreg,p):
            if r[i]:
                for _ in range(1+(i==0)):
                    pos=bisect_left(libres,r[i])
                    assert pos<len(libres)
                    gastado+=libres.pop(pos)-r[i]
        cadenas.append(fila)
        r=[r[i]-fila[i] for i in range(nreg)]
        info['rondas']+=1
        if any(r):
            assert gastado <= k//2+comb(J,2),(K,k,otras,r,gastado)
    for i,valor in enumerate(original):
        assert valor==sum(fila[i] for fila in cadenas if len(fila)>i)
    activos=[l for fila in cadenas for l in fila+fila[:1] if l]
    for s in set(activos):
        assert sum(l>=s for l in activos)<=K+k-s
    return info

if __name__=='__main__':
    rng=Random(82741)
    info=Counter()
    for _ in range(4000):
        num=rng.randint(3,22)
        K=rng.randint(5,40)
        sizes=sorted([K]+[rng.randint(3,K) if rng.random()<0.38 else K for _ in range(num-1)],reverse=True)
        n,L=espacio(sizes,rng)
        info.update(plan(K,n-K,sizes[1:]))
        info['espacios']+=1
    print(dict(info))
