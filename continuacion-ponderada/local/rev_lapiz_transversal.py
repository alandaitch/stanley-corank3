"""Control independiente por secciones del lápiz y su recta transversal."""
from collections import Counter
from itertools import accumulate,combinations
from math import comb
from random import Random
def verification(w,blocks,base,stats):
    n=sum(w);u=set(combinations([j for j,x in enumerate(w) if x],2));L=[]
    for f in blocks:
        f=sorted(x for x in f if w[x])
        if len(f)<2:continue
        pairs=set(combinations(f,2));assert pairs<=u;u-=pairs;L.append(f)
    L+=list(u);G={i for i,v in enumerate(w) if v}
    if any(G<=set(l) for l in L) or len(G)<3:assert not base;return
    target=Counter({0:1})
    for l in L:target[n-sum(w[i] for i in l)]-=1
    for i in G:target[n-w[i]]+=sum(i in f for f in L)-1
    # Integración de alturas sobre rectángulos constantes, por diferencias tridimensionales.
    X=sorted({0,*[v[0] for v in base]});Y=sorted({0,*[v[1] for v in base]});nums=Counter()
    for x,X1 in zip(X,X[1:]):
        for y,Y1 in zip(Y,Y[1:]):
            z=max((v[2] for v in base if v[0]>=X1 and v[1]>=Y1),default=0)
            for k in range(4):
                for d in combinations((X1-x,Y1-y,z),k):nums[x+y+sum(d)]+=(-1)**k
    assert all(nums[j]==target[j] for j in range(n-2))
    assert all(sum(v)==n for v in base)
    stats['ideales']+=1;stats['monomios']+=sum(z*comb(n-j,3) for j,z in target.items() if n-j>=3)
def sample(rng,stats,step):
    w=[rng.randint(1,7),0,0];L={1,2};long=[L];base=[];cx=[[0],[1,2]];cy=[[0],[1],[2]]
    def corners(groups,axis):
        total=sum(w);p=0
        for g in groups[:-1]:
            p+=sum(w[j] for j in g)
            if 0<p<total:yield (p,total-p)
    def project(groups,axis):
        es=list(corners(groups,axis))
        assert all(any(u[1-axis]<=a and u[2]<=b for a,b in es) for u in base)
        stats['proyecciones']+=1
    def add(groups,axis,wt):
        nonlocal base
        project(groups,axis);es=list(corners(groups,axis))
        base=[tuple(d+(wt if i==axis else 0) for i,d in enumerate(v)) for v in base]
        if wt:base+=[(wt,c,k) if axis==0 else (c,wt,k) for c,k in es]
        w.append(wt);return len(w)-1
    for t in range(rng.randint(2,6)):
        v=add(cx,0,rng.choice((0,1,2,3,5,7)));L.add(v);next(g for g in cx if 1 in g).append(v)
        ray={0,v};long.append(ray);cy[0]=[0,v];project(cy,1)
        if step:verification(w,long,base,stats)
        for i in range(rng.randrange(5)):
            u=add(cy,1,rng.randint(1,6));cy[0].append(u);ray.add(u);cx.insert(1,[u])
            project(cx,0)
            if step:verification(w,long,base,stats)
        n=cy.pop(0);rng.shuffle(n[1:]);cy[:0]=[[s] for s in n]
    verification(w,long,base,stats);stats['geometrias']+=1
if __name__=='__main__':
    rng=Random(92623);s=Counter()
    for j in range(150):sample(rng,s,j<20)
    print(dict(s))
