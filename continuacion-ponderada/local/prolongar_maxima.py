"""Certificados por cadenas después de prolongaciones privadas de una máxima."""
from bisect import bisect_left
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from perfil_simple import incidence,numerator


def rows(rays):
    r,*rest=sorted(rays,reverse=True)
    cap=sum(rest)
    omit={sum(max(0,v-j) for v in rest) for j in range(1,max(rest))}
    return [j for j in range(1,cap) if j not in omit]+[cap]*r


def demands(external):
    return [sum(max(0,len(L)-j-1) for L in external)
            for j in range(1,max(map(len,external))-1)]


def allocate(rs,external):
    free=rows(rs);k=free[-1];E=demands(external);chains=[]
    while E:
        n=len(E);assert len(free)>=n+1
        offered=[min(k,free[-n-1]+n-1-i) for i in range(n)]
        q=next((i for i in range(n) if offered[i]>E[i]),n)
        C=offered[:q]+E[q:];chains.append(C)
        if q:del free[-q-1:]
        for j in range(q,n):
            for _ in range(1+(j==0)):
                free.pop(bisect_left(free,C[j]))
        E=[E[j]-C[j] for j in range(q)]
        while E and E[-1]==0:E.pop()
    return chains


def verify(rs,external,chains):
    free=rows(rs);k=free[-1];E=demands(external)
    assert list(map(sum,zip(*[C+[0]*(len(E)-len(C)) for C in chains])))==E
    for C in chains:
        assert C and all(a>b or a==b==k for a,b in zip(C,C[1:]))
    need=sorted(x for C in chains for x in [C[0],*C])
    for x in need:free.pop(bisect_left(free,x))


def direct(n,external,rays,p,a,chs):
    full=incidence(n+1,external+[(p,*R) for R in rays if len(R)>1])
    weights=[1]*(n+1);weights[p]=a;N=sum(weights)
    num=numerator(weights,full,0);expected=[num[j] for j in range(N-2)]
    for _ in range(3):expected=list(accumulate(expected))
    r,*rest=sorted(map(len,rays),reverse=True);k=sum(rest)
    holes=[sum(max(0,v-j) for v in rest) for j in range(1,max(rest))]
    # Un piso depende solamente del multiconjunto de sus partes.
    by_degree=Counter()
    for s in range(1,k+1):
        parts=[a+sum(h>=s for h in holes)]
        for C in chs:
            active=sum(x>=s for x in C)
            if active:parts.append(1+active)
        parts+=[1]*(N-s-sum(parts))
        base=0
        for A in parts[:-1]:
            stop=base+A
            for x in range(base,stop):
                by_degree[s-1+x]+=1;by_degree[s-1+x+N-s-stop]-=1
            base=stop
    hist=list(accumulate(by_degree[j] for j in range(N-2)))
    assert hist==expected
    return sum(hist)


def example(rng):
    n=rng.randrange(7,22);p=n
    L=list(range(rng.randint(3,min(n-2,8))))
    chosen=[L];seen=set(combinations(L,2))
    for _ in range(4*n):
        q=rng.randint(3,min(len(L),n))
        B=tuple(sorted(rng.sample(range(n+1),q)))
        edges=set(combinations(B,2))
        if edges&seen:continue
        chosen.append(B);seen|=edges
    # A second maximum containing p is harmless.
    lines=incidence(n+1,chosen)
    rays=[sorted(set(B)-{p}) for B in lines if p in B]
    ext=[list(B) for B in lines if p not in B]
    li=next(i for i,B in enumerate(ext) if set(B)==set(L))
    C=allocate(list(map(len,rays)),ext)
    a=rng.randint(1,32);mon=0;n0=n;inside=0
    for _ in range(rng.randint(2,6)):
        verify(list(map(len,rays)),ext,C)
        mon+=direct(n,ext,rays,p,a,C)
        new=n+1
        r2=sorted(map(len,rays),reverse=True)[1]
        options=[i for i,G in enumerate(rays) if len(G)<r2 and not set(G)&set(ext[li])]
        chosen=rng.choice(options) if options and rng.randrange(4) else None
        ext+=[[new,v] for i,B in enumerate(rays) for v in B if v not in ext[li] and chosen!=i]
        ext[li].append(new)
        if chosen is None:rays.append([new])
        else:rays[chosen].append(new);inside+=1
        n+=1
        C[0]=[x+1 for x in C[0]]+[1]
    return n-n0,len(C)>1,mon,inside

if __name__=='__main__':
    rng=Random(12349870);cases=[example(rng) for _ in range(360)]
    print('Geometrías',len(cases),'prolongaciones',sum(v[0] for v in cases),
          'con cadenas adicionales',sum(v[1] for v in cases),
          'monomios',sum(v[2] for v in cases),'rayos previos',sum(v[3] for v in cases))
