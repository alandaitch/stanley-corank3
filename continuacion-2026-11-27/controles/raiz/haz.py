"""Auditoría independiente para haces ponderados. Verifica caras mediante soportes."""
from itertools import product
from math import comb
from random import Random
from collections import Counter

def caras(W, grupos):
    n=sum(W)
    poly=[0]*(n+1)
    for bits in product([0,1],repeat=len(W)):
        fuera=sum(any(bits[x] for x in g) for g in grupos)
        if fuera<2 or sum(bits)<3: continue
        # Con dos ramas representadas y tres puntos, el conjunto genera.
        # En (1-y)^3 H cada soporte genera producto de (1-y^a) por clase.
        term={sum(a for a,inc in zip(W,bits) if not inc):1}
        for a,inc in zip(W,bits):
            if inc:
                for e,v in list(term.items()):
                    term[e+a]=term.get(e+a,0)-v
        for e,v in term.items(): poly[e]+=v
    return [sum(poly[s]*comb(t-s+2,2) for s in range(t+1)) for t in range(n-2)]

def probar(W,G):
    n=sum(W)
    acumulado=0
    ideal=set()
    for u,g in enumerate(G[:-1]):
        for v,p in enumerate(g):
            otros=list(sum(G[u+1:],[]))
            partes=[W[0]+sum(W[x] for x in g[v+1:])]+[W[x] for x in otros]
            w=sum(partes)
            esquina=0
            for l in partes[:-1]:
                esquina+=l
                for x in range(w-esquina):
                    for y in range(esquina):
                        for z in range(acumulado,acumulado+W[p]):
                            ideal.add((x,y,z))
            acumulado+=W[p]
    for m in ideal:
        for e in range(3):
            if m[e]:
                vecino=list(m); vecino[e]-=1
                assert tuple(vecino) in ideal
        if sum(m)<n-3:
            assert any(tuple(x+(i==e) for i,x in enumerate(m)) in ideal for e in range(3))
    f=Counter(map(sum,ideal))
    assert max(f)==n-3 and [f[t] for t in range(n-2)]==caras(W,G)
    return len(ideal)

if __name__=='__main__':
    rng=Random(812)
    total=0
    for _ in range(100):
        grupos=[]
        s=1
        for a in range(rng.randint(2,4)):
            num=rng.randint(1,3)
            grupos.append(list(range(s,s+num)))
            s+=num
        total+=probar([rng.randint(1,4) for a in range(s)],grupos)
    print('Haces ponderados:',100,'monomios controlados:',total)
