"""Busca desacuerdos al concatenar módulos apuntados con escalas distintas."""
from collections import Counter
from itertools import combinations,accumulate
from math import comb
from random import Random

def partidos(V,prescritas):
    pares=set(combinations(sorted(V),2));ls=[]
    for G in prescritas:
        if len(G)<2:continue
        es=set(combinations(sorted(G),2));assert es<=pares
        pares-=es;ls.append(set(G))
    return ls+[set(pair) for pair in pares]

def pared(gs):
    W=sum(gs)
    return {(x,y) for c in list(accumulate(gs))[:-1] for y in range(c) for x in range(W-c)}

def marcas_q(gs,ext,R):
    W=sum(gs);E=pared(gs)
    F=[sum(max(len(g)-j-1,0) for g in ext) for j in range(4)]
    assert len(E)==sum(F)
    for w in ('012010123','012301201','010123012'):
        C=[{v for v in E if int(w[(W-2-sum(v))%9])==j} for j in range(4)]
        if all(len(C[j])>=F[j] for j in (1,2,3)):break
    else:raise AssertionError
    S=set();arr=set()
    for j in (3,2,1):
        D={(x+dx,y+dy) for x,y in S for dx,dy in ((1,0),(0,1)) if (x+dx,y+dy) in E}
        S=D|set(R.sample(sorted(C[j]-D),F[j]-len(D)));arr.update(S)
    return E-arr

def modulo(R,mode):
    if mode==2:
        v=R.randrange(1,5);m=R.choices(range(1,8),k=v);V=set(range(v))
        axis=list(accumulate(m))
        return m,[V],[],set(),axis,axis
    if mode==0:
        # Geometría afín sobre F5 con una recta quíntuple asegurada.
        pts=[(x,y) for x in range(5) for y in range(5) if y==0 or R.randrange(2)]
        v=len(pts);V=set(range(v));rays=[{i for i,(x,y) in enumerate(pts) if x==a} for a in range(5)]
        ext=[{i for i,(x,y) in enumerate(pts) if (y-k*x)%5==c} for k in range(5) for c in range(5)];ext=[g for g in ext if len(g)>=2]
        b=R.randrange(2,5);m=[b]*v
        R.shuffle(rays);U=marcas_q(list(map(len,rays)),ext,R)
        U={(b*x+b-1,b*y+b-1) for x,y in U}
    else:
        # Rayo de ramas ponderadas: todas las exteriores son ordinarias.
        v=R.randrange(5,13);V=set(range(v));m=R.choices(range(1,8),k=v)
        rays=[];remaining=list(V)
        while remaining:
            n=R.randrange(1,min(3,len(remaining))+1);rays.append(set(remaining[:n]));del remaining[:n]
        if len(rays)<3:return modulo(R,mode)
        ext=partidos(V,rays)[len([g for g in rays if len(g)>=2]):]
        ws=[[m[i] for i in sorted(g)] for g in rays]
        E=pared(list(map(sum,ws)))
        ey=list(accumulate(k for row in ws for k in row))
        ex=list(accumulate(k for row in reversed(ws) for k in row))
        U={(x-1,y-1) for x in ex for y in ey if (x-1,y-1) in E}
        return m,rays,ext,U,ex,ey
    axis=list(range(b,sum(m)+1,b))
    return m,rays,ext,U,axis,axis

def test(R,n,join):
    mods=[modulo(R,2 if join==2 and 0<i<n-1 else i%2) for i in range(n)]
    W=sum(sum(m) for m,*_ in mods);ms=[];rays=[];L=[];anchors=set()
    offx=W;offy=0;mass=[];cuts=[]
    for m,rs,ext,U,px,py in mods:
        offx-=sum(m);ids=len(ms)
        if rays and join:cuts.append(len(rays))
        rays.extend([{p+ids for p in g} for g in rs]);L.extend([{p+ids for p in g} for g in ext]);ms.extend(m)
        anchors|={(offx+x,offy+y) for x,y in U}
        for off_old,prev in mass:anchors|={(offx+x-1,off_old+y-1) for x in px for y in prev}
        mass.append((offy,py));offy+=sum(m)
    blocks=[]
    for at,g in enumerate(rays):
        if at in cuts:blocks[-1]|=g
        else:blocks.append(set(g))
    rays=blocks
    p=len(ms);N=partidos(range(p+1),[g|{p} for g in rays]+L)
    E=pared([sum(ms[i] for i in g) for g in rays]);anchors&=E
    depths={};ov=Counter()
    for x,y in sorted(E,key=sum,reverse=True):
        if (x,y) in anchors:d=0
        else:d=1+min(depths[t] for t in ((x+1,y),(x,y+1)) if t in E)
        depths[x,y]=d;ov[d]+=1
    # Referencia por el numerador de rango tres, incluyendo incidencias ordinarias.
    a=R.randrange(1,15);ns=W+a;weights=ms+[a];target=Counter({0:1})
    deg=Counter(i for g in N for i in g)
    for g in N:target[ns-sum(weights[i] for i in g)]-=1
    for i in deg:target[ns-weights[i]]+=deg[i]-1
    expected=[sum(z*comb(k-off+2,2) for off,z in target.items() if off<=k) for k in range(ns-2)]
    first=Counter()
    for v,d in depths.items():
        first[sum(v)]+=1;first[ns-2-d]-=1
    got=list(accumulate(first[k] for k in range(ns-2)));assert got==expected
    return len(E),sum(got)
if __name__=='__main__':
    R=Random(20261128);st=[test(R,n,j) for n in range(2,7) for j in (0,1,2) for _ in range(2)]
    print('espacios',len(st),'sitios de pared',sum(x for x,_ in st),'monomios',sum(y for _,y in st))
