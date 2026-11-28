"""Cobertura simbólica de tres matchings sobre seis pesos, admitiendo extensiones lineales abstractas."""
from itertools import combinations,combinations_with_replacement,permutations,product
from functools import lru_cache
from pathlib import Path
import sys
pairs=list(combinations(range(6),2));masks=[(1<<x)|(1<<y) for x,y in pairs]
whole=63
def extensions():
    req=[sum(1<<j for j,(x,y) in enumerate(pairs) if (x,y)!=(a,b) and x<=a and y<=b) for a,b in pairs]
    ranks=[]
    def go(taken,seq):
        if len(seq)==15:
            ranks.append({masks[v]:j for j,v in enumerate(seq)});return
        for j in range(15):
            if not taken>>j&1 and req[j]&~taken==0:go(taken|1<<j,seq+[j])
    go(0,[]);return ranks
R=extensions();FULL=(1<<len(R))-1
@lru_cache(None)
def leq(a,b):
    if a.bit_count()==4:return leq(whole^b,whole^a)
    return sum(1<<j for j,v in enumerate(R) if v[a]<=v[b])
@lru_cache(None)
def matching(first):
    if not first:return ((),)
    x=first[0];return tuple((masks[pairs.index((x,y))],*t) for y in first[1:]
        for t in matching(tuple(z for z in first if z not in (x,y))))
ALL=matching(tuple(range(6)))
@lru_cache(None)
def nodes(A):
    variants=[]
    for p in permutations(A):
        for re in product(range(2),repeat=3):
            o=[]
            for g,r in zip(p,re):
                a,b=pairs[masks.index(g)];o.extend((b,a) if r else (a,b))
            x0,xlast=1<<o[0],1<<o[-1];s=0;L=[];U=[]
            for j in range(2):
                e=1<<o[2*j+1];after=1<<o[2*j+2];s|=p[j]
                U.append((s,(s^e)|xlast));L.append(((s^x0)|after,s))
            variants.append((tuple(U),tuple(L)))
    return variants
@lru_cache(None)
def wall(g,tests):
    good=0
    for p in permutations(g):
        qs=(p[0],p[0]|p[1])
        acc=FULL
        for (lo,hi),v in zip(tests,qs):acc &=leq(lo,v)&leq(v,hi)
        good|=acc
    return good
@lru_cache(None)
def orientation(a,b,c):
    good=0
    for high,low in nodes(a):
        good|=wall(b,high)&wall(c,low)
        if good==FULL:break
    return good
def main():
    h=0;bad=[];part=0
    for three in combinations_with_replacement(ALL,3):
        cov=0
        for a,b,c in permutations(three):
            cov|=orientation(a,b,c)
            if cov==FULL:break
        h+=1;part+=cov.bit_count()
        if cov!=FULL:bad.append((three,[j for j in range(len(R)) if not cov>>j&1]))
    print('órdenes',len(R),'ternas',h,'cubiertos',part,'pares que faltan',h*len(R)-part)
    for p,js in bad[:10]:print(p,js[:10])
    D=Path(__file__).parent
    with (D/'seis_pares_faltan.txt').open('w') as out:
        for g,js in bad:
            for j in js:print(*[ALL.index(i) for i in g],j,file=out)
if __name__=='__main__':main()
