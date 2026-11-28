"""Audita celdas mixtas disjuntas en tres bloques de tamaños y pesos distintos."""
from itertools import combinations,accumulate
from collections import Counter
from math import comb
from random import Random
from rev_dos_bloques import allowed,lines

def patch(h,l,t1,t2,rng):
    g=h//2;k=min(t2,g);counts=[1]*k+[0]*(g-k)
    rem=t2-k
    for i in range(k):u=min(rem,l-1);counts[i]+=u;rem-=u
    assert rem==0
    rng.shuffle(counts);deep=[];light=[]
    for i,d in enumerate(counts):
        i*=2
        for j in range(d):deep.append((i,h+j))
        if d:
            for j in range(d,l):light.append((i+int((j-d)%2==0),h+j))
        else:
            light.extend((s,h+j) for s in [i,i+1] for j in range(1,l,2))
    if h%2:light.extend((h-1,h+j) for j in range(1,l,2))
    return deep,rng.sample(light,t1)
def run(rng,st):
    sizes=[rng.randint(1,8) for i in range(3)];c,a,l=sizes;h=c+a;n=h+l
    groups=[set(range(c)),set(range(c,h)),set(range(h,n))]
    w0=sorted(rng.sample(range(1,14),3));ws=[w0[1],w0[2],w0[0]]
    w=[v for v,k in zip(ws,sizes) for _ in range(k)]
    long=[];used=set()
    for H in groups:
        if len(H)>3 and rng.randrange(3)==1:
            f=set(rng.sample(sorted(H),rng.randint(4,len(H))));long.append(f);used.update(combinations(sorted(f),2))
    tr=list(combinations(range(n),3));rng.shuffle(tr)
    for F in tr:
        s=set(F);pairs=set(combinations(F,2))
        if len([g for g in groups if g&s])<3 and not pairs&used and rng.randrange(3):
            long.append(s);used|=pairs
    L=lines(n,long);drop={};limits=[0,c,h]
    for pos,(H,size) in enumerate(zip(groups,sizes)):
        ok=allowed(H,L)
        for s,t in combinations(range(1,size),2):
            if (s,t) not in ok:drop[limits[pos]+s-1,limits[pos]+t]=None
    for i,j in ((1,0),(0,2),(1,2)):
        G,R=groups[i],groups[j]
        count=[sum(len(F&G)==k and len(F&R)==3-k for F in long if len(F)==3) for k in (1,2)]
        for T,z in zip(patch(len(G),len(R),*count,rng),(ws[i],ws[j])):
            for u,v in T:
                if j==0:key=h-1-v,h-1-u
                else:key=limits[i]+u,limits[j]+v-len(G)
                assert key not in drop;drop[key]=z
    P=list(accumulate(w));total=P[-1];he={};num=Counter()
    for D in range(2,n):
        for i in range(n-D):
            j=i+D;full=P[j-1]-P[i];height=full
            if (i,j) in drop:height=max(he.get((i+1,j),0),he.get((i,j-1),0))
            if drop.get((i,j)) is not None:assert full-height==drop[i,j]
            he[i,j]=height;offset=P[i]-w[i]+total-P[j]
            for q in range(4):
                for z in combinations((w[i],height,w[j]),q):num[offset+sum(z)]+=(-1)**q
    goal=Counter({0:1})
    for f in L:goal[total-sum(w[k] for k in f)]-=1
    for i,v in enumerate(w):goal[total-v]+=sum(i in f for f in L)-1
    assert all(goal[z]==num[z] for z in range(total-2))
    st['espacios']+=1;st['rectas_largas']+=len(long);st['monomios']+=sum(v*comb(total-j,3) for j,v in goal.items() if total-j>=3)
if __name__=='__main__':
 rng=Random(37981);s=Counter()
 for i in range(230):run(rng,s)
 print(dict(s))
