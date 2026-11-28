"""Reconstruye y pega dos pilas cuyos centros se eliminan fuera de una misma recta."""
from itertools import combinations,permutations,accumulate,product
from random import Random
from collections import Counter
from math import comb
from rev_dos_bloques import lines,test_ideal
rng=Random(872719)
def pile(V,flat,w,EXT):
    def solve(live,lower):
        if not live&EXT:return []
        for x in sorted(live&EXT):
            new=live-{x}
            parts=[f&new for f in flat if x in f and f&new]
            for p in permutations(parts):
                pc=list(accumulate(sum(w[i] for i in u) for u in p))[:-1]
                if lower and any(not any(z<=c<=z+w[x] for c in lower) for z in pc):continue
                rem=solve(new,pc)
                if rem is not None:return [(x,p)]+rem
    return solve(V,None)
def test():
    a,b=rng.randrange(2,6),rng.randrange(2,6)
    h,k=rng.randrange(1,4),rng.randrange(1,4)
    LA,LB=set(range(a)),set(range(a,a+b));n=a+b+h+k
    X=set(range(a+b,a+b+h));Y=set(range(a+b+h,n))
    core=[LA|LB]
    for G,H in [(LA,X),(LB,Y)]:
        for i,j in combinations(H,2):
            q=rng.choice(sorted(G));new={i,j,q}
            if all(len(l&new)<=1 for l in core):core.append(new)
    flat=lines(n,core)
    w=[rng.randrange(1,5) for i in range(n)]
    PA=pile(LA|X,flat,w,X);PB=pile(LB|Y,flat,w,Y)
    if not PA or not PB:return 0
    q,grp=PB[0];order=[q]+[i for g in grp for i in sorted(g)]
    SS=tuple(frozenset([v]) for v in order)
    left=PA[-1][1]
    result=[(p,g+SS) for p,g in PA]+[(p,left+g) for p,g in PB]
    live=set(range(n));z=0;I=set()
    lower=None
    for x,groups in result:
        live.remove(x)
        real={l&live for l in flat if x in l and l&live}
        assert set(groups)==real
        W=sum(w[i] for i in live)
        cut=list(accumulate(sum(w[i] for i in g) for g in groups))[:-1]
        if lower is not None:assert all(any(c<=d<=c+w[x] for d in lower) for c in cut)
        for c in cut:I.update(product(range(W-c),range(c),range(z,z+w[x])))
        z+=w[x];lower=cut
    W=sum(w);cf=Counter({0:1})
    for F in flat:cf[W-sum(w[j] for j in F)]-=1
    for i,v in enumerate(w):cf[W-v]+=sum(i in F for F in flat)-1
    prof=tuple(sum(z*comb(j-i+2,2) for i,z in cf.items() if i<=j) for j in range(W-2))
    test_ideal(I,prof)
    return len(I)
ans=[test() for _ in range(80)]
print('Pil as'.replace(' ',''),len([a for a in ans if a]),'monomios',sum(ans))
