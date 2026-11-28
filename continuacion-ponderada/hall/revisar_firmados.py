"""Test polinómico y de pureza para presupuestos firmados; sólo biblioteca estándar."""
from collections import Counter
from itertools import product,combinations
from random import Random
from math import comb
from pesos_firmados import lineas,datos,verificar_cadenas
from semilineal import matroidal,limpio


def gamma(n,k,cadenas):
    parts=[(i,len(c)+1) for i,c in enumerate(cadenas)]
    parts += [(None,1)]*(n-1-sum(w for _,w in parts))
    ideal=set()
    for s in range(1,k+1):
        total=sum(w for _,w in parts);assert total==n-s
        cut=0
        for _,w in parts[:-1]:
            cut+=w
            ideal.update((x,y,s-1) for x in range(total-cut) for y in range(cut))
        if s==k:break
        cambios=[j for j,(i,w) in enumerate(parts) if i is not None and s in cadenas[i]]
        if not cambios:parts.remove((None,1));continue
        nuevos=[]
        for j,(i,w) in enumerate(parts):
            if j in cambios:
                nuevos.append((None if w==2 else i,w-1))
                if j!=cambios[-1]:nuevos.append((None,1))
            else:nuevos.append((i,w))
        parts=nuevos
    return ideal


def controlar(a,L,stats):
    pasa,dato=datos(L,a)
    if not pasa:return
    n=sum(a);k=dato[1]
    ideal=gamma(n,k,verificar_cadenas(dato));h=Counter()
    for v in ideal:
        h[sum(v)]+=1;maximo=True
        for j in range(3):
            u=list(v);u[j]-=1
            assert u[j]<0 or tuple(u) in ideal
            u[j]+=2
            if tuple(u) in ideal:maximo=False
        if maximo:assert sum(v)==n-3
    num=Counter()
    for j,f in h.items():
        for i,c in enumerate((1,-3,3,-1)):num[j+i]+=f*c
    assert limpio(num)==matroidal(a,L)[0]
    stats['ideales']+=1;stats['monomios']+=len(ideal)
    stats['pesos_tres_o_mayores']+=max(a)>=3
    stats['beta_nula']+=min(dato[3][1:] or [1])==0


if __name__=='__main__':
    rng=Random(71423);stats=Counter()
    for _ in range(400):
        m=rng.randint(9,25);bloques=[]
        for _ in range(2*m):
            L=set(rng.sample(range(m),rng.choice((3,3,4,4,5))))
            if all(len(P&L)<=1 for P in bloques):bloques.append(L)
        a=[1]*m
        for i in rng.sample(range(m),rng.randint(1,5)):a[i]=rng.randint(2,6)
        controlar(a,lineas(m,bloques),stats)
    print(dict(sorted(stats.items())))
