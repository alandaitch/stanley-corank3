"""Valida las tres proyecciones de cada caja para la construcción con una pared holgada."""
from itertools import accumulate
from random import Random
from math import gcd
from collections import Counter


def parts(rng,n):
    v=list(range(n));rng.shuffle(v);return [tuple(v[i:i+2]) for i in range(0,n,2)]


def cycle(weights,A,B,C,rng):
    n=len(weights);M,N,f=n-1,n-2,n-3
    wm,wn=weights[M],weights[N];d=gcd(*weights[:-1])
    assert all(M in g or sum(weights[a] for a in g)<=wm+d for g in C)
    assert not any(M in g and N in g for g in A)
    def arrange(g):
        return [sum(weights[a] for a in part) for part in g]
    def cut(g):
        return set(accumulate(arrange(g)))-{sum(weights)}
    # Pared holgada. Se permite barajar su prefijo entero.
    rng.shuffle(C);C.sort(key=lambda g:M in g);cs=cut(C)
    am=next(g for g in A if M in g);an=next(g for g in A if N in g)
    A=[am]+[g for g in A if g not in (am,an)]+[an];ac=cut(A)
    live=[];before=True
    for g in A:
        if f in g:before=False
        live.extend(v for v in sorted(g,reverse=before) if v!=f)
    bm=next(g for g in B if M in g);bn=next(g for g in B if N in g)
    outer=[g for g in B if g not in (bm,bn)]
    outer.sort(key=lambda g:f not in g);ordered=[v for g in outer for v in sorted(g,reverse=True)]
    if bm==bn:low=ordered;B=outer+[bm];mode=0
    else:
        x=next(a for a in bm if a!=M);y=next(a for a in bn if a!=N)
        if f==x:low=[f,y]+ordered;B=[bn]+outer+[bm];mode=1
        elif f==y:low=[f]+ordered+[x];B=[bn]+outer+[bm];mode=2
        else:low=ordered+sorted((x,y),reverse=True);B=outer+[bn,bm];mode=3
    bc=cut(B);z=0;tests=0
    for point in low:
        z+=weights[point]
        if point in live:live.remove(point)
        total=sum(weights[a] for a in live);x=0
        for a in live[:-1]:
            x+=weights[a];y=total-x
            if x*y*z==0:continue
            assert any(x<=v<=sum(weights)-y for v in ac)
            assert any(z<=v<=sum(weights)-x for v in bc)
            assert any(z<=v<=sum(weights)-y for v in cs)
            tests+=1
    return mode,tests


if __name__=='__main__':
    rng=Random(44617);stats=Counter()
    for n in range(4,36,2):
        for sample in range(65):
            # N forma parte de la malla. M puede estar fuera, e igualamos el umbral en casos.
            d=rng.choice((1,2,3,5));ws=sorted(rng.randrange(1,22)*d for _ in range(n-1))
            if sample%3==0:ws[0]=0
            maxw=ws[-1]+ws[-2]-gcd(*ws)+rng.randrange(4)
            weights=ws+[max(ws[-1],maxw)]
            sets=[parts(rng,n) for j in range(3)]
            A,B,C=sets
            if any(n-1 in g and n-2 in g for g in A):continue
            mode,k=cycle(weights,A,B,C,rng)
            stats['sistemas']+=1;stats['cajas']+=k;stats['modo_'+str(mode)]+=1
    print(dict(stats))
