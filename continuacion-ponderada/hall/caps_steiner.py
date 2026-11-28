"""Subsistemas verdaderos de Steiner, pesos libres incluso debajo del fondo."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from random import Random
from dos_pesos_mixtos import hgeo
from rev_nucleo_comun import volumeboxes


def systems():
    for d in (3,4,5):
        n=2**d-1;lines=set()
        for i,j in combinations(range(1,n+1),2):lines.add(tuple(x-1 for x in sorted((i,j,i^j))))
        yield f'PG({d-1},2)',n,list(map(frozenset,lines)),[x-1 for x in range(1,n+1) if x&1]
    for d in (2,3):
        vs=list(product(range(3),repeat=d));dots={v:i for i,v in enumerate(vs)};ls=set()
        for x,y in combinations(vs,2):
            z=tuple((-a-b)%3 for a,b in zip(x,y))
            ls.add(tuple(sorted((dots[x],dots[y],dots[z]))))
        cap=[i for i,v in enumerate(vs) if v[-1]==sum(a*a for a in v[:-1])%3]
        yield f'AG({d},3)',len(vs),list(map(frozenset,ls)),cap


def solve(r,n,lines,E,stats):
    b=r.randrange(2,9);F=set(range(n))-set(E);w=[r.randrange(1,2*b+1) if i in E else b for i in range(n)]
    r.shuffle(E);E.sort(key=lambda i:-w[i]);m=len(F);t=len(E);W=sum(w)
    assert all(not line<=set(E) for line in lines)
    seen=set()
    for line in lines:
        pairs=set(combinations(sorted(line),2));assert len(pairs)==3 and not seen&pairs;seen|=pairs
    assert len(seen)==comb(n,2)
    previous=[];boxes=[];bottom=0;s=(m-t+1)//2
    for i,p in enumerate(E):
        later=E[i+1:];alive=F|set(later);bottom+=w[p];parts=[];used=0
        for v in reversed(later):
            match=next(L for L in lines if {p,v}<=L)
            fused=bool((match-{p,v})&F)
            assert fused
            if fused:parts.append(w[v]+b);used+=1
            else:parts.extend(sorted((w[v],b),reverse=True));used+=1
        parts.extend([b]*(m-used-2*s));parts.extend([2*b]*s)
        actual=sorted(sum(w[v] for v in line&alive) for line in lines if p in line and line&alive)
        assert sorted(parts)==actual
        cuts=list(accumulate(parts))[:-1];T=sum(parts)
        if i:assert all(any(a<=z<=a+w[p] for z in previous) for a in cuts)
        boxes.extend((bottom,z,T-z) for z in cuts);previous=cuts
    if not any(F<=l for l in lines):
        tr=sum(l<=F for l in lines);deg=m-3
        top=[(x,y,deg-x-y) for x in range(deg+1) for y in range(deg-x+1)]
        holes=set(r.sample([v for v in top if (v[0]+v[1]*2)%3],tr))
        for v in top:
            if v in holes:continue
            x,y,z=[(i+1)*b for i in v]
            assert any(y<=a<=m*b-z for a in previous);boxes.append((x+bottom,y,z))
    else:stats['fondo_colineal']+=1
    h=volumeboxes(boxes,W);assert h==hgeo(lines,w)
    stats.update(casos=1,monomios=sum(h),excepcionales=t,ligeros=sum(w[e]<b for e in E))
    stats['maximos_excepcionales']=max(stats['maximos_excepcionales'],t)


def main():
    r=Random(55461);stats=Counter()
    for name,n,ls,cap in systems():
        for i in range(12):
            size=len(cap) if i%3==0 else r.randint(2,len(cap))
            solve(r,n,ls,r.sample(cap,size),stats)
        print(name,len(ls),len(cap),flush=True)
    print(dict(stats))
if __name__=='__main__':main()
