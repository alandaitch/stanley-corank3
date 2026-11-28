"""Pega módulos apuntados y verifica la distancia de cada sitio y el h-vector completo."""
from random import Random
from itertools import combinations,accumulate,product
from collections import Counter
from dos_pesos_mixtos import hgeo,lineas_completas

def E(gs):
    W=sum(gs);return {(x,y) for k in list(accumulate(gs))[:-1] for x in range(W-k) for y in range(k)}

def local(k,r):
    if k==7:L=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    else:
        V=list(range(k));used=set();big=[]
        for _ in range(12*k):
            g=sorted(r.sample(V,3));ps=set(combinations(g,2))
            if used.isdisjoint(ps):used|=ps;big.append(set(g))
        L=lineas_completas(k,big)
    t=sum(len(v)==3 and 0 not in v for v in L);gs=[len(v)-1 for v in L if 0 in v];B=E(gs);eligible=[p for p in B if (p[0]+1,p[1]) in B or (p[0],p[1]+1) in B]
    half=max(([p for p in eligible if sum(p)%2==d] for d in (0,1)),key=len);assert len(half)>=t
    return L,gs,B-set(r.sample(half,t))

def test(mod,r):
    widths=[(len(gs) and sum(gs))*b for L,gs,U,b in mod];n=len(mod);W=sum(widths);Eall=E([b*g for L,gs,U,b in mod for g in gs]);marks=set();geos=[];pre=1;cls=[];w=[r.randrange(1,8)]
    for i,(L,gs,U,b) in enumerate(mod):
        offX=sum(widths[i+1:]);offY=sum(widths[:i]);marks.update((offX+(x+1)*b-1,offY+(y+1)*b-1) for x,y in U)
        for j,(L2,g2,U2,b2) in enumerate(mod):
            if i<j:marks.update((x,y) for x in range(sum(widths[j+1:])+b2-1,sum(widths[j:]),b2) for y in range(offY+b-1,offY+widths[i],b))
        ix={0:0,**{v:pre+v-1 for v in range(1,1+sum(gs))}};new=set(ix.values())-{0};geos.extend({ix[x] for x in q} for q in L)
        for other in cls:geos.extend({x,y} for x in new for y in other)
        cls.append(new);pre+=len(new);w.extend([b]*len(new))
    dist={}
    for x,y in sorted(Eall,key=sum,reverse=True):dist[x,y]=0 if (x,y) in marks else 1+min(dist[q] for q in ((x+1,y),(x,y+1)) if q in Eall)
    F=Counter()
    for L in geos:
        if 0 not in L:
            wg=[w[i] for i in sorted(L)];M=sum(wg);F.update(M-2-x-y for x,y in E(wg))
    assert Counter(dist.values())==F;D=W+w[0]-3;H=Counter()
    for (x,y),d in dist.items():
        for z in range(D-x-y-d+1):H[x+y+z]+=1
    ref=hgeo(geos,w);assert [H[d] for d in range(D+1)]==ref;return len(Eall),sum(ref)

def main():
    rng=Random(6663);stats=Counter()
    for rep in range(64):
        m=rng.randrange(2,6);mods=[(*local(rng.randrange(4,9),rng),rng.randrange(1,6)) for _ in range(m)];B,v=test(mods,rng);stats.update(sistemas=1,tablero=B,monomios=v)
    print(dict(stats))
if __name__=='__main__':main()
