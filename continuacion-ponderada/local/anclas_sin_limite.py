from itertools import combinations,accumulate
from random import Random
from math import comb
from collections import Counter
rng=Random(928194)
def proof_check(m):
    rows=[set() for i in range(m)]
    for j in range(1,m):
        for i in reversed(range(j)):
            rows[i].add(j)
            for t in range(m-1):
                x=y=0
                for k in range(m):
                    x+=k in rows[t];y+=k in rows[t+1]
                    assert 0<=x-y<=int(k>=t+1)
def space(m):
    edges=[(i,j) for j in range(1,m) for i in reversed(range(j))]
    actual={e:rng.randrange(1,6) for e in edges if rng.randrange(3)}
    generic=[rng.randrange(1,6) for _ in range(2)]
    outer=sorted([rng.randrange(1,9) for i in range(m)],reverse=True)
    mass=generic+[actual[e] for e in edges if e in actual]+outer
    l=len(mass)-m;n=len(mass);W=sum(mass)
    lines=[set(range(l))]
    ranks={e:len(generic)+s for s,e in enumerate(e for e in edges if e in actual)}
    for (i,j),t in ranks.items():lines.append({l+i,l+j,t})
    seen={q for L in lines for q in combinations(sorted(L),2)}
    lines.extend(set(q) for q in combinations(range(n),2) if q not in seen)
    coeff=Counter({0:1})
    for L in lines:coeff[W-sum(mass[i] for i in L)]-=1
    for i,a in enumerate(mass):coeff[W-a]+=sum(i in L for L in lines)-1
    target=[sum(v*comb(k-s+2,2) for s,v in coeff.items() if s<=k) for k in range(W-2)]
    hist=[0]*len(target);above=0
    for i,w in enumerate(outer):
        blocks=generic+[actual.get((j,k),0)+(outer[k] if i==j else 0) for j,k in edges]
        blocks=[a for a in blocks if a];V=sum(blocks)
        cuts=list(accumulate(blocks))[:-1]
        last=0
        for b in cuts:
            for y in range(last,b):
                for x in range(V-b):
                    for z in range(w):hist[above+x+y+z]+=1
            last=b
        above+=w
    assert hist==target
    return sum(hist)
for m in range(2,32):proof_check(m)
total=sum(space(m) for m in range(3,12) for _ in range(5))
print('Condición por prefijos m=2,...,31. Espacios ponderados genuinos',45,'monomios',total)
