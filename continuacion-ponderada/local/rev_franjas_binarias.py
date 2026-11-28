"""Mosaico diádico por filas físicas y comparación contra distancias en toda la escalera."""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random

def folded(a,r):
    u=min(a%r,r-1-a%r);tri=lambda t:t*(t+1)//2
    return tri(u)+(tri(a)-tri(u))%r

def test(groups,lines):
    amax=max(map(len,lines))-1;D=1<<(amax-1).bit_length();W=sum(groups)
    demand=Counter(j for l in lines for j in range(1,len(l)))
    native=defaultdict(list);height=0;domain=set()
    for g in groups:
        x=W-height-g;rem=g
        while rem:
            r=min(D,1<<(rem.bit_length()-1));rem-=r
            rows=[(x,y) for y in reversed(range(height))]
            native[r]+=rows
            domain.update((i,j) for i in range(x,x+r) for j in range(height))
            x+=r
        height+=g
    stages=[1<<z for z in range(D.bit_length()-1,-1,-1)]
    criterion=True
    for r in stages[:-1]:
        small=sum((g%r)*sum(groups[:i]) for i,g in enumerate(groups))
        criterion&=small<=sum(folded(len(L)-1,r) for L in lines)
    marked=set();pool=[]
    for r in stages:
        pool+=native[r]
        labels=[(r,)]*demand[r];demand[r]=0
        for i in range(1,r//2):
            n=demand[r-i];labels.extend([(i,r)]*n)
            demand[i]-=n;demand[r-i]=0;assert demand[i]>=0
        if len(labels)>len(pool):
            assert not criterion;return False,len(domain)
        for ((x,y),cs) in zip(pool,labels):
            marked.update((x+c-1,y) for c in cs)
        pool=pool[len(labels):]
        if r>1:pool=pool+[(x+r//2,y) for x,y in pool]
    assert criterion and not pool and not any(demand.values())
    dist={}
    for x,y in sorted(domain,reverse=True):
        dist[x,y]=0 if (x,y) in marked else 1+min(dist.get((x+1,y),W),dist.get((x,y+1),W))
    req=Counter(j for L in lines for t in range(1,len(L)) for j in range(t))
    assert req==Counter(dist.values())
    return True,len(dist)

def pencils(rng):
    g=[rng.randrange(1,14) for _ in range(rng.randint(5,13))]
    if rng.randrange(3)==0:g=[1,5,7,8]*rng.randint(2,4)
    offsets=[sum(g[:i]) for i in range(len(g))]
    cells=set(combinations(range(sum(g)),2))
    for m,o in zip(g,offsets):cells.difference_update(combinations(range(o,o+m),2))
    lines=[]
    for _ in range(150):
        ids=sorted(rng.sample(range(len(g)),rng.randint(3,min(12,len(g)))))
        L=tuple(offsets[i]+rng.randrange(g[i]) for i in ids);pairs=set(combinations(L,2))
        if pairs<=cells:cells-=pairs;lines.append(L)
    return g,lines+list(cells)
if __name__=='__main__':
    for a in range(1,513):
        ds=set(range(1,a+1))
        for e in reversed(range(1,10)):
            r=1<<e;ds.discard(r)
            for x in range(r//2+1,r):
                if x in ds:assert r-x in ds;ds-=set((x,r-x))
            assert sum(ds)==folded(a,r)
    rng=Random(446677);st=Counter()
    for _ in range(120):
        g,lines=pencils(rng);ok,n=test(g,lines);st['geometrias']+=1
        if ok:st['con_mosaico']+=1;st['distancias']+=n
    for q in (2,3,5,7,11):
        g=[q]*(q+1);L=[tuple((i*q+(i*x+y)%q) for i in range(q))+(q*q+x,) for x in range(q) for y in range(q)]
        ok,n=test(g,L);print('PG',q,'mosaico',ok)
        if q==3:assert not ok
    print('512 triángulos controlados en nueve anchos.',dict(st))
