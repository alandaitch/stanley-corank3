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
        pts=rng.sample(sorted(Q),rng.randint(0,2))
        L={i,j,*pts}
        if len(L)>2 and all(len(l&L)<=1 for l in big):big.append(L)
    for _ in range(20):
        if rng.randrange(2):L=set(rng.sample(sorted(Q),rng.randint(3,min(W-1,6))))
        else:L={rng.choice(sorted(B)),*rng.sample(sorted(Q),2)}
        if all(len(l&L)<=1 for l in big):big.append(L)
    ls=complete(big,B|Q)
    core=complete([l&Q for l in ls if len(l&Q)>=3],Q)
    ch,k=cadenas(W,core,Counter())
    G=ideal(W,k,ch,return_elements=True)
    a=[rng.randint(1,5) if i in B else 0 for i in range(3)]
    n=W+sum(a)
    # Arma separado cada ortante mediante todos sus monomios.
    gam={tuple(v[j]+a[j] for j in range(3)) for v in G}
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
        c=0
        for U in gr[:-1]:
            c+=len(U)
            for x,y,z in product(range(W-c),range(c),range(a[i])):
                v=[0,0,0];v[i]=z;v[eje[0]]=x+a[eje[0]];v[eje[1]]=y+a[eje[1]]
                gam.add(tuple(v))
    for (i,j),g in tam.items():
        l=next(iter(set(range(3))-{i,j}))
        for x,y,z in product(range(a[i]),range(a[j]),range(W-g)):
            v=[0,0,0];v[i]=x;v[j]=y;v[l]=z+a[l];gam.add(tuple(v))
        stats['g='+str(g)]+=1
    if m==3:gam.update(product(*(range(b) for b in a)))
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
    for W in range(4,16):
        for m in range(1,4):
            for _ in range(3):control(W,m,rng,stats)
    print(dict(stats))
