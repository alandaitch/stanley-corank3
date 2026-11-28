"""Busca orientaciones y reconstruye los tres planos, sin importar la prueba original."""
from collections import Counter
from functools import reduce
from itertools import accumulate,combinations,permutations
from math import gcd
from random import Random

def test(w,edges,stats):
    n=len(w);pts=set(range(n));partners=[{v:y for a,b in m for v,y in [(a,b),(b,a)]} for m in edges]
    v,u,*light=sorted(pts,key=lambda t:-w[t]);M,N=w[v],w[u];d=reduce(gcd,(w[i] for i in light))
    assert sum(w[i] for i in light[:2])<=N+d
    ok=False
    for A,B,C in permutations(range(3)):
        def pair(c,x):return partners[c].get(x)
        def wt(x):return 0 if x is None else w[x]
        if pair(A,u)==v or pair(C,u)==v:continue
        if wt(pair(C,u))>wt(pair(A,u)) or pair(B,u)!=v and wt(pair(B,v))>wt(pair(A,v)):
            continue
        def groups(c):
            unused=pts.copy();g=[]
            while unused:
                i=min(unused);z=pair(c,i);f=[i] if z is None else sorted((i,z))
                g.append(f);unused.difference_update(f)
            return g
        def ends(c,left,right,allow):
            G=groups(c);gu=next(g for g in G if left in g);gv=next(g for g in G if right in g)
            if gu==gv:
                assert allow;return [gu]+[g for g in G if g!=gu]
            return [[left]+[s for s in gu if s!=left]]+[g for g in G if g!=gu and g!=gv]+[[s for s in gv if s!=right]+[right]]
        ga=ends(A,u,v,False);gb=ends(B,u,v,True);gc=ends(C,v,u,False)
        seq=[t for f in ga for t in f];P=list(accumulate(w[t] for t in seq))[:-1];W=sum(w)
        a,b,c=[list(accumulate(sum(w[t] for t in f) for f in gs))[:-1] for gs in (ga,gb,gc)]
        for x,Y in combinations(P,2):
            y,z=Y-x,W-Y
            assert any(x<=k and z<=W-k for k in a)
            assert any(x<=k and y<=W-k for k in b)
            assert any(z<=k and y<=W-k for k in c)
            stats['cajas']+=1
        ok=True;break
    assert ok
    stats['sistemas']+=1
    if d>gcd(d,gcd(M,N)):stats['mcd_fuerte']+=1

def main():
    rng=Random(18473);s=Counter()
    for n in range(3,35):
        for k in range(31):
            scale=rng.randint(1,8)
            small=[rng.randint(1,6)*scale for j in range(n-2)]
            h=max(max(small),sum(sorted(small,reverse=True)[:2])-reduce(gcd,small))
            W=[*small,h+rng.randrange(scale+3),h+rng.randrange(scale+3)];rng.shuffle(W)
            m=[];full=set()
            for c in range(3):
                p=list(range(n));rng.shuffle(p);pairs=[]
                for a,b in zip(p[0::2],p[1::2]):
                    f=frozenset((a,b))
                    if f not in full and rng.randrange(7)!=0:pairs.append((a,b));full.add(f)
                m.append(pairs)
            test(W,m,s)
    print(dict(s))
if __name__=='__main__':main()
