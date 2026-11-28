"""Construye el ideal tridimensional, recorriendo incidencias de tres colores."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from dos_pesos_mixtos import hgeo,lineas_completas
from sonda_modulos_pares import seq
def verify(col,w,lines):
    S=[{i for i,v in enumerate(col) if v==x} for x in range(3)]
    H,B,C=S;be=w[min(B)];ga=w[min(C)]
    f=lambda g,p,q:len(g)==2 and bool(g&p) and bool(g&q)
    def matching(center,rest):
        groups=[L&rest for L in lines if center in L and L&rest]
        t=sum(f(g,B,C) for g in groups)
        sb=sum(len(g)==2 and g<=B for g in groups)
        sc=sum(len(g)==2 and g<=C for g in groups)
        return groups,(t,sb,sc)
    alive=set(range(len(w)));N=sum(w);depth=0;last=[];apices=[];steps=0
    horder=sorted(H,key=lambda p:matching(p,alive-{p})[1][:2],reverse=True)
    while not any(alive<=L for L in lines):
        if H&alive:p=horder.pop(0)
        elif B&alive:p=max(B&alive,key=lambda x:matching(x,alive-{x})[1][0])
        else:p=min(C&alive)
        alive.remove(p);groups,data=matching(p,alive)
        k=len(alive&B);m=len(alive&C)
        if p in H or p in B:
            cuts=list(seq(k,m,data,be,ga))
            hh=[sum(w[i] for i in g) for g in groups if g<=H]
            bc=k*be+m*ga
            if hh:cuts.extend(accumulate(hh,initial=bc));cuts.pop()
        else:cuts=list(accumulate(sum(w[i] for i in g) for g in groups))[:-1]
        V=sum(w[i] for i in alive);depth+=w[p]
        assert Counter(b-a for a,b in zip([0]+cuts,cuts+[V]))==Counter(sum(w[i] for i in g) for g in groups)
        if steps:assert all(any(a<=b<=a+w[p] for b in last) for a in cuts)
        last=cuts;steps+=1;apices.extend((a,V-a,depth) for a in cuts)
    height={};d=Counter()
    for X,Y,Z in apices:
        assert X+Y+Z==N
        for x in range(X):
            for y in range(Y):height[x,y]=max(height.get((x,y),0),Z)
    for pos,z in height.items():d[sum(pos)]+=1;d[sum(pos)+z]-=1
    h=list(accumulate(d[i] for i in range(N-2)))
    assert h==hgeo(lines,w)
    return steps,sum(h)
def main():
    rng=Random(7329);stats=Counter()
    for trial in range(180):
        h,n,m=(rng.randint(1,8) for _ in range(3));counts=(h,n,m)
        col=[v for v,k in enumerate(counts) for _ in range(k)]
        weights=sorted(rng.choices(range(1,7),k=3),reverse=True);w=[weights[v] for v in col]
        candidates=list(combinations(range(h+n+m),3));rng.shuffle(candidates)
        taken=set();trip=[]
        for t in candidates:
            c=sorted(col[i] for i in t);pairs=set(combinations(t,2))
            if c.count(0)==2:continue
            if c==[0,1,1] and (trial%2==0 or t[0]==0):continue
            if c==[0,1,2] and trial%2 and t[0]==0:continue
            if taken.isdisjoint(pairs) and rng.randrange(5):trip.append(t);taken|=pairs
        if h+n+m==3 and trip:continue
        lines=lineas_completas(h+n+m,trip)
        s,v=verify(col,w,lines);stats.update(geometrias=1,pisos=s,monomios=v,
            con_HBB=int(any(sorted(col[i] for i in L)==[0,1,1] for L in trip)))
    print(dict(stats))
if __name__=='__main__':main()
