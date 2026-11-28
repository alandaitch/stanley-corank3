"""Control de octantes con tres, dos o una multiplicidad especial."""
from itertools import combinations,product
from pathlib import Path
from random import Random
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from geometry import complete
from revision_simple import cadenas,ideal
from nbc import href


def control(W,m,rng,stats):
    B=set(range(m))
    Q=set(range(m,m+W))
    # Priorizamos rectas con pares especiales y hasta dos exteriores.
    big=[]
    for i,j in combinations(B,2):
        pts=rng.sample(sorted(Q),rng.randint(0,3))
        L={i,j,*pts}
        if len(L)>2 and all(len(l&L)<=1 for l in big):big.append(L)
    for _ in range(20):
        if rng.randrange(2):L=set(rng.sample(sorted(Q),3))
        else:L={rng.choice(sorted(B)),*rng.sample(sorted(Q),rng.randint(2,3))}
        if all(len(l&L)<=1 for l in big):big.append(L)
    ls=complete(big,B|Q)
    core=complete([l&Q for l in ls if len(l&Q)>=3],Q)
    a=[rng.randint(1,5) if i in B else 0 for i in range(3)]
    n=W+sum(a)
    # Arma separado cada ortante mediante todos sus monomios.
    gam=set(); paredes={}
    tam={}
    def ray(i,j):
        return set(next(l for l in ls if i in l and j in l))&Q
    for i,j in combinations(B,2):tam[i,j]=len(ray(i,j))
    for i in B:
        eje=[j for j in range(3) if j!=i]
        gr=[set(l)&Q for l in ls if i in l and l&Q]
        rng.shuffle(gr)
        if eje[1] in B:
            seleccion=ray(i,eje[1])
            if seleccion:gr.remove(seleccion);gr.insert(0,seleccion)
        if eje[0] in B:
            seleccion=ray(i,eje[0])
            if seleccion:gr.remove(seleccion);gr.append(seleccion)
        c=0;paredes[i]=set()
        for U in gr[:-1]:
            c+=len(U)
            for x,y,z in product(range(W-c),range(c),range(a[i])):
                v=[0,0,0];v[i]=z;v[eje[0]]=x+a[eje[0]];v[eje[1]]=y+a[eje[1]]
                gam.add(tuple(v));paredes[i].add((x,y))
    for (i,j),g in tam.items():
        l=next(iter(set(range(3))-{i,j}))
        for x,y,z in product(range(a[i]),range(a[j]),range(W-g)):
            v=[0,0,0];v[i]=x;v[j]=y;v[l]=z+a[l];gam.add(tuple(v))
        stats['g='+str(g)]+=1
    if m==3:gam.update(product(*(range(b) for b in a)))
    d=W-3
    grilla={(x,y,d-x-y) for x in range(d+1) for y in range(d-x+1)}
    t=sum(len(L)==3 for L in core)
    oblig={v for v in grilla for i in B if v[i]==0 and tuple(v[j] for j in range(3) if j!=i) not in paredes[i]}
    assert len(oblig)<=t
    prev=[(x,y,d-1-x-y) for x in range(d) for y in range(d-x)]
    def hijos(v):
        return {tuple(c+(j==i) for j,c in enumerate(v)) for i in range(3)}
    libres=grilla-oblig
    # Buscamos directamente un transversal de la familia de hijos, por color.
    reservas=[]
    for c in range(3):
        R={u for u in libres if (u[0]+2*u[1])%3==c}
        for v in prev:
            H=hijos(v)
            if not H&R:R.add(min(H&libres))
        reservas.append(R)
    reserv=min(reservas,key=len)
    assert len(grilla-reserv)>=t
    huecos=oblig|set(rng.sample(sorted(grilla-reserv-oblig),t-len(oblig)))
    G={(x,y,z) for x in range(d+1) for y in range(d-x+1) for z in range(d-x-y+1) if (x,y,z) not in huecos}
    for u in G:
        for i in B:
            assert tuple(u[j] for j in range(3) if j!=i) in paredes[i]
        gam.add(tuple(u[j]+a[j] for j in range(3)))
    stats['obligatorios']+=len(oblig)
    hh=Counter(map(sum,gam))
    w=a[:m]+[1]*W
    assert [hh[j] for j in range(n-2)]==href(ls,w)
    for u in gam:
        sal=False
        for j in range(3):
            v=list(u);v[j]-=1
            assert u[j]==0 or tuple(v) in gam
            v[j]+=2;sal|=tuple(v) in gam
        assert sal or sum(u)==n-3
    stats['m='+str(m)]+=1
    stats['monomios']+=len(gam)


if __name__=='__main__':
    rng=Random(481938);stats=Counter()
    for W in range(4,18):
        for m in range(1,4):
            for _ in range(5):control(W,m,rng,stats)
    print(dict(stats))
