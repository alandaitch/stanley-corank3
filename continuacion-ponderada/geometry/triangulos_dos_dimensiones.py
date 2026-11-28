"""Empaqueta triángulos separados sobre la escalera de un único centro excepcional."""
from itertools import combinations,accumulate
from collections import Counter
from math import isqrt
from random import Random

def casar(caps,formas):
    M=max(caps);W=sum(caps);D=W-M-1
    # Prueba primero estantes cuadrados de anchuras crecientes.
    formas=sorted(formas,reverse=True)
    for width in range(max(formas),D+2):
        x=y=alt=0;out=[]
        for q in formas:
            if x+q>width:x=0;y+=alt;alt=0
            if x+y+q-2>D:break
            out.append((x,y,q-2));x+=q;alt=max(alt,q)
        else:return out
    return None

def verificar(gs,ext,tri,rng):
    W=sum(gs);C=list(accumulate(gs));E={(x,y) for a in C[:-1] for x in range(W-a) for y in range(a)}
    lab={};D=[]
    for a,b,m in tri:
        for i in range(m+1):
            for j in range(m-i+1):
                v=(a+i,b+j);assert v in E and v not in lab
                lab[v]=m-i-j
        D.append(m)
    hist=Counter(map(len,ext));assert Counter(D)==Counter({l-2:q for l,q in hist.items() if l>=4})
    t=hist[3]
    def successors(v):
        x,y=v;return [(p,q) for p,q in ((x+1,y),(x,y+1)) if (p,q) in E]
    pool=[v for v in E if v not in lab and any(lab.get(u,0)==0 for u in successors(v))]
    interior=lambda v:any(lab.get(u,0)>0 for u in successors(v))
    bad=[v for v in E if v not in lab and successors(v) and all(lab.get(u,0)>0 for u in successors(v))]
    assert not bad
    assert len(pool)>=2*t
    a=[v for v in pool if sum(v)%2];b=[v for v in pool if not sum(v)%2]
    remove=set(rng.sample(max((a,b),key=len),t))
    marked={v for v in E if v not in remove and lab.get(v,0)==0}
    dist={}
    for v in sorted(E,key=sum,reverse=True):
        dist[v]=0 if v in marked else 1+min(dist[u] for u in successors(v))
    expected=Counter()
    for ell in ext:
        for j in range(len(ell)-1):expected[j]+=len(ell)-1-j
    assert Counter(dist.values())==expected
    return len(E),len(bad),sum(D)

def cruce(r,rng):
    edges=list(combinations(range(r),2));n=len(edges)
    allg=[{i} for i in range(n)]
    for j in range(3):
        allg.append(set(range(n,n+2*r)));n+=2*r
    long=[]
    for i in range(r):
        pts={j for j,e in enumerate(edges) if i in e}
        pts.update(min(g)+i for g in allg[-3:]);long.append(pts)
    # Incorporamos además triples que crean incidencias con puntos privados.
    triples=[];owned=set()
    for ell in long+allg:
        for p in combinations(sorted(ell),2):
            assert p not in owned;owned.add(p)
    for _ in range(4*n):
        v=sorted(rng.sample(range(n),3));pairs=set(combinations(v,2))
        if not (pairs&owned):triples.append(set(v));owned.update(pairs)
    others=[set(e) for e in combinations(range(n),2) if e not in owned]
    gs=list(map(len,allg));ext=long+triples+others
    assert sum(len(l)*(len(l)-1)//2 for l in ext+allg)==n*(n-1)//2
    tri=casar(gs,list(map(len,long)));assert tri
    return gs,ext,tri

if __name__=='__main__':
    rnd=Random(891731)
    for r in (9,10,11,13,16,19,21):
        gs,ext,tri=cruce(r,rnd);area,bad,sumlen=verificar(gs,ext,tri,rnd)
        print('rectas largas',r,'grupos',len(gs),'puntos exteriores',sum(gs),'capacidad horizontal',
              sum(gs)-max(gs)-1,'suma de lados',sumlen,'sitios malos',bad,'área',area,flush=True)
