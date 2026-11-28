"""Control de las tres tablas para cinco rectas. Reconstruye cajas y sus proyecciones."""
from collections import Counter
from itertools import combinations,accumulate,product
from math import comb
from random import Random
from rev_lapiz_transversal import verification

def test(mode,rng,stats):
    s,q,p,u,t,d=range(6);w=[rng.randint(1,4) for i in range(6)]
    w[u],w[t]=max(w[u],w[t]),min(w[u],w[t])
    def new():
        w.append(rng.randint(1,4));return len(w)-1
    v=new() if mode==1 else None
    z=new() if mode==1 else None
    A=[u]+[new() for i in range(rng.randrange(1,4))]
    B=([v] if mode==1 else [])+[new() for i in range(rng.randrange(1,4))]+([z] if mode==1 else [])+[t]
    if rng.randrange(2):w[d]=0  # intersección virtual de las dos rectas del núcleo
    G=[u]+([v] if mode==1 else [])
    S={s,p,t};U={s,q,*G};T={p,q,*([z] if mode==1 else [])}
    LA={d,*A,p};LB={d,*B,*([q] if mode==2 else [])};sides=[S,U,T];lines=[LA,LB,*sides]
    grp0=[G]+[[i] for i in B if i!=v and i!=t]+[[i] for i in A if i!=u]+[[d],[t]]
    grp1=[G]+[[i] for i in A if i!=u]+[[i] for i in B if i not in (v,z)]+[[d],[z]] if mode==1 else [[i] for i in A]+[[d,*B]]
    grp2=[[d,*A]]+[[i] for i in B if i!=z]+([[z]] if mode==1 else [])
    grps=[grp0,grp1,grp2];bases=[(1,2),(0,2),(0,1)]
    def cuts(g):
        arr=list(accumulate(sum(w[k] for k in u) for u in g))
        return [(t,arr[-1]-t) for t in arr[:-1] if 0<t<arr[-1]]
    walls=list(map(cuts,grps));W=sum(w[3:]);xs=list(accumulate(w[k] for k in A));ys=list(accumulate(w[k] for k in B))
    boxes=[]
    def appendbox(v):
        if min(v)>0:boxes.append(tuple(v))
    for x,y in product(xs,ys):
        z0=W-x-y
        if z0:
            for i,(e,f) in enumerate(bases):
                a=(x,y,z0);assert any(a[e]<=j and a[f]<=k for j,k in walls[i])
            appendbox((x+w[0],y+w[1],z0+w[2]))
    for i,(e,f) in enumerate(bases):
        for j,k in walls[i]:
            a=w[:3];a[e]+=j;a[f]+=k;appendbox(a)
    for side in sides:
        o=next(iter(set(range(3))-side));a=w[:3];a[o]+=W-sum(w[k] for k in side if k>=3);appendbox(a)
    appendbox(w[:3])
    # Detecta tanto máximos espurios como huecos en todas las regiones.
    boxes=[a for a in boxes if sum(a)==sum(w) or not any(a!=b and all(x<=y for x,y in zip(a,b)) for b in boxes)]
    verification(w,lines,boxes,stats)
    for i,S0 in enumerate(sides):
        o=next(iter(set(range(3))-S0));partner=next(iter(S0&set(range(3))-{i}))
        groups=grps[i] if bases[i][0]==o else grps[i][::-1]
        extra=S0-set(range(3))
        if extra:assert set(groups[-1])==extra;groups=groups[:-1]
        newgroups=[[o]]+[[v] for f in groups for v in f]+[list(S0)]
        assert sorted(v for f in newgroups for v in f)==list(range(len(w)))
        cs=cuts(newgroups)
        assert all(any(a[o]<=x and a[partner]<=y for x,y in cs) for a in boxes)
        stats['paredes']+=1
    stats['sistemas']+=1
if __name__=='__main__':
 rng=Random(59267);s=Counter()
 for m in (1,2):
  for i in range(95):test(m,rng,s)
 print(dict(s))
