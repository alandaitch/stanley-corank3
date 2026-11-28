"""Prueba del autómata rectangular y la construcción simultánea sobre un conjunto común."""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random

def automaton(r,k,g):
    cur={(r*(g,),g*(0,))}
    for _ in range(k):
        nxt=set()
        for north,hist in cur:
            for mask in range(1<<r):
                row=[];east=g
                for i in range(r):
                    east=0 if mask>>i&1 else 1+min(east,north[i])
                    row.append(east)
                if max(row)>=g:continue
                nxt.add((tuple(row),tuple(h+row.count(d) for d,h in enumerate(hist))))
        cur=nxt
    return {v for row,v in cur}

def direct(r,k,g):
    points=[(x,y) for x in range(r) for y in range(k)];cur=set()
    optimal=[[(i,a+b-x-y) for i,(a,b) in enumerate(points) if a>=x and b>=y] for x,y in points]
    for mask in range(1<<(r*k-1),1<<(r*k)):
        dist=[min(d for i,d in md if mask>>i&1) for md in optimal]
        if max(dist)<g:cur.add(tuple(dist.count(i) for i in range(g)))
    return cur

def realize(rng,r,k,g):
    used=defaultdict(set);count=0
    for _ in range(r):
        avail=list(range(k));rng.shuffle(avail);G=[]
        while avail:
            w=rng.randrange(1,g+1);G.append(avail[:w]);del avail[:w]
        while True:
            conflict=next(((u,v) for u in G for v in u if used[v]&(set(u)-{v})),None)
            if conflict is None:break
            u,v=conflict
            other=next((c,w) for c in G if c!=u and not set(c)&used[v] for w in c if not used[w]&(set(u)-{v}))
            c,w=other;u[u.index(v)],c[c.index(w)]=w,v;count+=1
        assert sorted(x for z in G for x in z)==list(range(k))
        for c in G:
            for x,y in combinations(c,2):
                assert y not in used[x];used[x].add(y);used[y].add(x)
    return count

if __name__=='__main__':
    tot=0
    for r in (1,2,3):
        for k in range(1, min(7,16//r+1)):
            for g in (2,3,4):
                assert automaton(r,k,g)==direct(r,k,g);tot+=1
    rng=Random(822551);fix=0
    for trial in range(100):
        g=rng.randrange(2,9);r=rng.randrange(2,8);K=g+(2*g-1)*(r-1)*(g-1)
        fix+=realize(rng,r,K+rng.randint(1,20),g)
    print('Autómatas contra máscaras completas',tot,'geometrías superpuestas',100,'intercambios',fix)
