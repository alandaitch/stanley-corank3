"""Control independiente de las cajas borradas por triples con mínimo común."""
from collections import Counter
from itertools import combinations,accumulate,pairwise
from math import comb
from random import Random

def validate(order,w,triples,removed,stats):
    assert sorted(order)==list(range(len(w)))
    n=sum(w);m=len(w);cuts=list(accumulate(w[i] for i in order))
    assert len(removed)==len(triples)
    # Columnas de celdas cortadas, con altura por DP de todos los intervalos propios.
    heights={};difference=Counter()
    for sep in range(2,m):
        for i in range(m-sep):
            j=i+sep
            top=cuts[j-1]-cuts[i]
            if (i,j) in removed:
                height=max(heights.get((i+1,j),0),heights.get((i,j-1),0))
                assert top-height==removed[i,j]
            else:height=top
            heights[i,j]=height
            start=(cuts[i]-w[order[i]])+(n-cuts[j])
            sides=[w[order[i]],height,w[order[j]]]
            for k in range(4):
                for v in combinations(sides,k):difference[start+sum(v)]+=(-1)**k
    L=[];unused=set(combinations(range(m),2))
    for t in triples:
        f=tuple(sorted(t));pairs=set(combinations(f,2))
        assert pairs<=unused;L.append(f);unused-=pairs
    L+=list(unused)
    num=Counter({0:1})
    for f in L:num[n-sum(w[v] for v in f)]-=1
    for i,v in enumerate(w):num[n-v]+=sum(i in f for f in L)-1
    assert all(num[i]==difference[i] for i in range(n-2))
    stats['espacios']+=1;stats['triples']+=len(removed)
    stats['monomios']+=sum(v*comb(n-i,3) for i,v in num.items() if i<=n-3)

def test(rng,mode,stats):
    c=rng.randrange(4);h=c+[0,1,3][mode]+rng.randrange(2)
    if h==0:h=1
    m=rng.randrange(4,18)+h+c
    H=list(range(h));C=list(range(h,h+c));R=list(range(h+c,m));rng.shuffle(C);rng.shuffle(H);rng.shuffle(R)
    paths=[]
    while R:
        lim=[1,2,9][mode];k=rng.randint(1,min(lim,len(R)))
        paths.append(R[:k]);del R[:k]
    edges=[(u,v) for path in paths for u,v in pairwise(path)]
    # Colour the true triples with proper edge colours, independent of their charged sites.
    blocked=[set() for _ in H];tr=[]
    for u,v in edges:
        choices=[j for j in range(h) if not {u,v}&blocked[j]]
        if not choices:return False
        j=rng.choice(choices);blocked[j].update((u,v));tr.append((H[j],u,v))
    covered=set()
    for ind,x in enumerate(H):
        pool=list(set(range(h,m))-blocked[ind]);rng.shuffle(pool)
        for u,v in zip(pool[::2],pool[1::2]):
            f=frozenset((u,v))
            if f.intersection(C) and f not in covered:tr.append((x,u,v));covered.add(f)
    b=rng.randrange(1,5);w=[b]*h+[rng.randrange(b,10+b) for _ in range(m-h)]
    order=[u for s in zip(C,H) for u in s];loss={}
    if any(len(path)>=3 for path in paths):
        g=[max((path[j] for path in paths for j in range(k,len(path)-1,2)),key=lambda v:w[v]) for k in range(2)]
        hp=H[c:c+3];order.extend([hp[0],g[0],hp[1],g[1],hp[2]])
        order.extend(v for path in paths for v in path if v not in g)
        for path in paths:
            for j,(u,v) in enumerate(pairwise(path)):
                if {u,v}&set(g):
                    first,last=sorted((u,v),key=order.index)
                    loss[first,last]=b
                else:loss[hp[j%2],v]=w[u]
    elif edges:
        e=sorted(edges,key=lambda t:-w[t[0]])
        order.append(H[c]);order.extend(x for pair in e for x in pair)
        loss.update({(H[c],v):w[u] for u,v in e})
    order.extend(x for x in range(m) if x not in order)
    for f in covered:
        i,j=sorted(f,key=order.index);loss[i,j]=b
    removed={(order.index(u),order.index(v)):a for (u,v),a in loss.items()}
    validate(order,w,tr,removed,stats)
    return True

def tricolor(rng,stats):
    g=[rng.randint(2,9) for _ in range(3)];sizes=g[:];h,a,d=g
    H=list(range(h));A=list(range(h,h+a));D=list(range(h+a,h+a+d));rng.shuffle(H);rng.shuffle(A)
    b=rng.randint(1,6);w=[b]*h+[rng.randint(b,11)]*a+[rng.randint(b,13)]*d
    triples=[];seen=set()
    for i in range(3*h*a*d):
        f=(rng.choice(H),rng.choice(A),rng.choice(D));v=set(combinations(f,2))
        if not v&seen:triples.append(f);seen.update(v)
    k=min(h,a);order=[x for t in zip(A,H) for x in t]+A[k:]+H[k:]+D
    slots=[(order.index(u),order.index(v)) for u in A[:k] for v in D]
    validate(order,w,triples,dict.fromkeys(rng.sample(slots,len(triples)),b),stats)
if __name__=='__main__':
    rng=Random(72741);s=Counter()
    for m in range(3):
        for i in range(80):test(rng,m,s)
    for i in range(80):tricolor(rng,s)
    print(dict(s))

def arcoiris_varios(rng,stats):
    h,na,nd=[rng.randint(3,10) for _ in range(3)];n=h+na+nd
    H=list(range(h));A=list(range(h,h+na));D=list(range(h+na,n))
    b=rng.randint(1,4);w=[b]*h+[rng.choice([b+1,b+2,b+5]) for i in A]+[rng.choice([b+2,b+3]) for i in D]
    triples=[];used=set();counts=Counter()
    for _ in range(2*n):
        f=(rng.choice(H),rng.choice(A),rng.choice(D));pairs=set(combinations(f,2))
        if pairs&used:continue
        used.update(pairs);triples.append(f);counts[w[f[1]],w[f[2]]]+=1
    ng=Counter(w[i] for i in D);starts=[]
    for a in {w[i] for i in A}:
        qty=max((counts[a,d]+m-1)//m for d,m in ng.items())
        starts.extend([x for x in A if w[x]==a][:qty])
    if len(starts)>h:return
    order=[v for pair in zip(starts,H) for v in pair];order.extend(v for v in H+A if v not in order);order+=D
    r={}
    for (a,d),t in counts.items():
        slots=[(order.index(x),order.index(y)) for x in starts for y in D if w[x]==a and w[y]==d]
        for slot in rng.sample(slots,t):r[slot]=b
    validate(order,w,triples,r,stats)
if __name__=='__main__':
    other=Counter()
    for i in range(150):arcoiris_varios(rng,other)
    print('Arcoíris por multiplicidad',dict(other))
