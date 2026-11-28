"""Reconstrucción del mosaico por matrices y verificación de las rectas infladas."""
from collections import Counter
from itertools import product,accumulate,combinations
from math import comb
from random import Random
def matrix(a,g):
    ans=[[0]*(a+1) for _ in range(a+1)]
    pending=[(a,g,1)]
    while pending:
        last,weight,mult=pending.pop()
        if not last:continue
        q,r=divmod(weight,last);assert q>=1
        if q>1:
            pending.append((last,last,(q-1)*mult));pending.append((last,last+r,mult));continue
        start=max(r,1)
        for j in range(start,last+1):
            ans[j][j]+=mult
            if j!=weight:ans[j][weight-j]+=mult
        if start>1:pending.append((start-1,weight,mult))
    assert all(sum(j*t for j,t in enumerate(row))==g for row in ans[1:])
    assert all(ans[i][j]==ans[j][i] for i,j in product(range(a+1),repeat=2))
    return ans
def geometry(n,L,g):
    seen=set();weight=Counter()
    for line in L:
        for slope,shift in product(range(g),repeat=2):
            pts=tuple((p,slope if j==g else (shift+j*slope)%g) for j,p in enumerate(line))
            pairs=set(combinations(pts,2));assert seen.isdisjoint(pairs);seen|=pairs;weight[len(line)]+=1
    assert len(seen)==comb(n,2)*g*g
    return weight
def wall(n,lines,g):
    a=n-1;A=matrix(a,g);D=[Counter() for _ in range(n)]
    for line in lines:
        for j,p in enumerate(line):
            if j:D[p][j]+=1
    H=Counter();positions=set();marked=set();full=geometry(n,lines,g)
    for t in range(1,n):
        seq=[j for u in range(1,n) for j,c in D[u].items() for _ in range(A[t][u]*c)]
        assert sum(seq)==g
        X=(a-t)*g;edges={X+z-1 for z in accumulate(seq)}
        for x,y in product(range(X,X+g),range(t*g)):
            positions.add((x,y))
            if x in edges:marked.add((x,y))
    rem=positions-marked;level=0
    while marked:
        H[level]=len(marked);level+=1
        marked=rem&({(x-1,y) for x,y in marked}|{(x,y-1) for x,y in marked});rem-=marked
    assert not rem
    assert all(H[j]==sum(max(0,l-1-j)*e for l,e in full.items()) for j in range(n))
    return len(positions),sum(full.values())
def main():
    r=Random(74326);stats=Counter()
    for a in range(1,48):
        for g in {a,2*a-1,2*a,2*a+1,r.randint(a,100*a)}:
            matrix(a,g);stats['matrices']+=1
    for _ in range(42):
        n=r.randint(4,11);g=r.choice([q for q in (5,7,11,13,17) if q>=n-1 and q>=min(n,7)])
        L=[];used=set()
        for i in range(20):
            line=tuple(sorted(r.sample(range(n),r.randint(3,min(n,7)))))
            pairs=set(combinations(line,2))
            if pairs.isdisjoint(used):used|=pairs;L.append(line)
        L.extend(e for e in combinations(range(n),2) if e not in used)
        m,blocks=wall(n,L,g);stats.update(inflaciones=1,sitios=m,rectas_exteriores=blocks)
    for s,g in ((4,5),(5,5),(5,11),(7,7),(8,7)):
        m,blocks=wall(s,[tuple(range(s))],g);stats.update(TD=1,sitios=m,rectas_exteriores=blocks)
    print(dict(stats))
if __name__=='__main__':main()
