"""Materializa la pila de caminos con excepcionales sobre un fondo homogéneo."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from dos_pesos_mixtos import lineas_completas,hgeo
from rev_nucleo_comun import volumeboxes


def instance(r):
    m=r.randint(4,10);n=r.randint(5,16);b=r.randint(2,7)
    base=list(range(n,n+m));prev=set();lines=[];path=set()
    def add(trip):
        es=set(combinations(sorted(trip),2))
        if not prev.isdisjoint(es):return False
        prev.update(es);lines.append(tuple(sorted(trip)));return True
    for i in range(n-1):
        if r.random()<.82:
            opts=base[:];r.shuffle(opts)
            assert any(add([i,i+1,x]) for x in opts)
            path.add(i)
    tris=list(combinations(base,3));r.shuffle(tris)
    for tri in tris:
        if r.randrange(5)==0:add(tri)
    realcore=sum(min(tri)>=n for tri in lines)
    for i in range(n):
        pairs=list(combinations(base,2));r.shuffle(pairs)
        for x,y in pairs:
            if r.randrange(4)==0:add((i,x,y))
    s=[sum(i in tri and sum(v>=n for v in tri)==2 for tri in lines) for i in range(n)]
    mass=[r.randint(1,12) if i==0 or s[i-1]<=s[i] else r.randint(b,2*b) for i in range(n)]
    w=mass+[b]*m;W=sum(w);space=lineas_completas(n+m,lines)
    boxes=[];prev_cuts=None;bottom=0
    for p in range(n):
        bottom+=mass[p];qv=mass[p+1:][::-1];delta=p in path
        if delta:qv[-1]+=b
        u=m-2*s[p]-delta
        assert u>=0
        parts=qv+[b]*u+[2*b]*s[p];full=sum(parts)
        trueparts=[sum(w[i] for i in L if i>p) for L in space if p in L and max(L)>p]
        assert sorted(parts)==sorted(trueparts)
        cuts=list(accumulate(parts))[:-1]
        if prev_cuts is not None:
            assert all(any(j<=c<=j+mass[p] for c in prev_cuts) for j in cuts)
        boxes.extend((bottom,x,full-x) for x in cuts)
        prev_cuts=cuts
    d=m-3
    core=[(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
    # Borrar un solo color deja cada monomio de grado d-1 con un sucesor.
    omit=r.sample([v for v in core if (v[0]+2*v[1])%3!=0],realcore)
    main=[tuple((a+1)*b for a in v) for v in core if v not in omit]
    for i,j,k in main:
        assert any(j<=c<=m*b-k for c in prev_cuts)
        boxes.append((bottom+i,j,k))
    polynomial=volumeboxes(boxes,W)
    assert polynomial==hgeo(space,w)
    return dict(casos=1,monomios=sum(polynomial),transiciones=n-1,
                aristas=len(path),sucesores_ligeros=sum(x<b for x in mass[1:]),
                caidas=sum(s[i]>s[i+1] for i in range(n-1)))


def main():
    r=Random(97089);summary=Counter()
    for _ in range(130):summary.update(instance(r))
    print(dict(summary))
if __name__=='__main__':main()
