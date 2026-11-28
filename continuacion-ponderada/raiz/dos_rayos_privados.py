"""Admite puntos privados en la primera y última de las rectas por p."""
from collections import Counter
from itertools import accumulate
from random import Random
from dos_rectas_todas import ronda
from lapiz_transversal import agregar,comprobar
from tres_rectas_libres import verifica_vector


def caso(R,modo,por_cruce=False):
    w=[R.randint(1,7),R.randint(0,6),R.randint(0,6),R.randint(0,6)]
    W0={0,2,3}
    for _ in range(R.randint(1,7)):
        W0.add(len(w));w.append(R.randint(1,6))
    L={1,2};T={1,3};otros=[[i] for i in sorted(W0-{0,2,3})]
    rayos=[W0]
    gx=[[0],[3],*otros,[2,1]];gy=[[0],[2],*otros,[3,1]]
    grupos=[gx,gy]
    seq=[2,*sorted(W0-{2,3}),3]
    s=list(accumulate(w[v] for v in seq))[:-1];r=sum(w[u] for u in W0)
    ap=[(x,r-x,w[1]) for x in s if 0<x<r and w[1]]
    if por_cruce:
        w=[R.randint(1,6) for _ in range(R.randint(3,8))]
        W0=set(range(len(w)));rayos=[W0];L={1};T={1}
        grupos=[[[0],*([v] for v in range(1,len(w)))] for _ in range(2)]
        ap=[]
    for i in (0,1):comprobar(ap,w,grupos[i],i)
    cantidad=verifica_vector(ap,w,[L,T,*rayos])
    for i in range(R.randint(2,7)):
        v=len(w)
        a=R.randint(0,7);b=R.randint(0,7)
        if i==0 or modo: a=max(a,1);b=max(b,1)
        # Guardamos la composición antes de incorporar la última pareja.
        antigua=[g[:] for g in grupos[0]]
        ap=ronda(w,ap,grupos,[L,T],(a,b))
        rayos.append({0,v,v+1})
        cantidad+=verifica_vector(ap,w,[L,T,*rayos])
    comp=[[0,v,v+1],*([t] for g in antigua[1:] for t in g)]
    comprobar(ap,w,comp,0)
    for _ in range(R.randint(1,6)):
        u=len(w);z=R.randint(1,8)
        ap=agregar(ap,w,comp,0,z);w.append(z);comp[0].append(u);rayos[-1].add(u)
        cantidad+=verifica_vector(ap,w,[L,T,*rayos])
    return cantidad


if __name__=='__main__':
    R=Random(11117);v=sum(caso(R,n%2) for n in range(100))
    extra=sum(caso(R,1,True) for _ in range(50))
    print('espacios',100,'monomios',v,'por el cruce',50,'monomios',extra)
