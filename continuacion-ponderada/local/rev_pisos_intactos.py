"""Control independiente de filas, prefijos y rectángulos maximales en D prima."""
from bisect import bisect_left
from collections import Counter
from math import comb
from random import Random

def check(n,longs,stats):
    pairs=set()
    sizes=[]
    for line in longs:
        if len(line)<3:continue
        sizes.append(len(line))
        for i,u in enumerate(line):
            for v in line[i+1:]:
                pair=tuple(sorted((u,v)))
                assert pair not in pairs
                pairs.add(pair)
    sizes.extend([2]*(comb(n,2)-len(pairs)))
    H=max(sizes);sizes.remove(H);k=n-H;J=max(sizes)-2
    need=[sum(max(0,l-1-j) for l in sizes) for j in range(1,J+1)]
    free=list(range(1,k))+[k]*H;chains=[];regular=reserve=rr=0
    while any(need):
        p=len(need)
        f=list(reversed(free[-p-1:]))
        offer=[min(k,f[-1]+p-i) for i in range(1,p+1)]
        q=next((i for i in range(p) if offer[i]>need[i]),p)
        take=offer[:q]+need[q:];chains.append(tuple(v for v in take if v))
        if q:
            for top,label in zip(f,[offer[0],*offer[:q]]):
                assert 0<=top-label<=J+2
                regular+=top-label
            del free[-1-q:]
        for j in range(q,p):
            if take[j]:
                for _ in range(1+(j==0)):
                    at=bisect_left(free,take[j]);reserve+=free.pop(at)-take[j];rr+=1
        need=[need[j]-take[j] for j in range(q)]
    assert rr<=J+1 and sum(free)+regular+reserve==len(sizes)
    assert len(free)==n-1-sum(1+len(c) for c in chains)
    denom=H*(H-1);base=(n-1)-(2*H+3)*denom
    assert len(free)*denom>=base
    parts=[(1,None)]*len(free)+[(len(c)+1,i) for i,c in enumerate(chains)]
    for y in range(min(12,k)):
        C=y+1
        for x in range(n-2-y):
            if (x+C)*denom>=base:break
            assert all(par==(1,None) for par in parts[:x+1]) and len(parts)>x+1
            stats['maximales']+=1
        if y+1==k:break
        shrinking=[i for i,(_,s) in enumerate(parts) if s is not None and (y+1) in chains[s]]
        if not shrinking:
            parts.remove((1,None));continue
        new=[]
        for i,(m,s) in enumerate(parts):
            if i not in shrinking:new.append((m,s));continue
            new.append((m-1,s if m>2 else None))
            if i!=shrinking[-1]:new.append((1,None))
        parts=new
    stats['geometrias']+=1;stats['reservas']+=rr;stats['filas_libres']+=len(free)

if __name__=='__main__':
    stats=Counter();rng=Random(33049)
    for n in (65,120,190,320,510,750):
        for H in (3,4,5,6,8):
            ls=[]
            for x in range(0,n-H+1,H):ls.append(tuple(range(x,x+H)))
            for _ in range(45):
                t=rng.randint(3,H);g=tuple(sorted(rng.sample(range(n),t)))
                if all(len(set(g)&set(old))<=1 for old in ls):ls.append(g)
            check(n,ls,stats)
    for d in (6,7,8,9):
        n=2**d-1
        ls=[(a-1,b-1,(a^b)-1) for a in range(1,n+1) for b in range(a+1,n+1) if a^b>b]
        check(n,ls,stats)
    print(dict(stats))
