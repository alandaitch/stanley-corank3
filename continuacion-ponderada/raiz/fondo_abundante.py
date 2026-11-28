"""Reconstruye pérdidas en columnas y contrasta el polinomio con las incidencias originales."""
from collections import Counter
from itertools import accumulate,combinations
from math import comb
from random import Random

def test(t,l,b,weights,triples):
    k=l-t
    order=[v for e in range(t) for v in (e,e+t)]+list(range(2*t,l+t))
    rank={v:j for j,v in enumerate(order)}
    stats=Counter()
    cells=set()
    def drop(i,j):
        i,j=sorted((i,j))
        assert j>=i+2 and (i,j) not in cells
        cells.add((i,j))
    for tri in triples:
        spec=[v for v in tri if v<t]
        if len(spec)==2:drop(*(rank[v] for v in spec))
        elif spec:stats[spec[0]]+=1
        else:stats[-1]+=1
    for v in range(t):
        for j in range(stats[v]):drop(rank[v],2*t+j+1)
    places=[(2*t+i,2*t+j) for i in range(0,k,2) for j in range(i+2,k)]
    assert stats[-1]<=len(places)
    for i,j in places[:stats[-1]]:drop(i,j)
    n=sum(weights);w=[weights[v] for v in order];P=[0,*accumulate(w)]
    # Altura máxima de cualquier subintervalo retenido, en orden de longitud.
    heights={};num=Counter()
    for gap in range(2,t+l):
        for i in range(t+l-gap):
            j=i+gap;h=P[j]-P[i+1]
            a=h if (i,j) not in cells else max(heights.get((i+1,j),0),heights.get((i,j-1),0))
            assert h-a==(b if (i,j) in cells else 0)
            heights[i,j]=a;sides=(w[i],a,w[j]);shift=P[i]+n-P[j+1]
            for c in range(4):
                for v in combinations(sides,c):num[shift+sum(v)]+=(-1)**c
    lines=list(triples);occupied={e for z in triples for e in combinations(z,2)}
    assert len(occupied)==3*len(triples)
    lines.extend(e for e in combinations(range(t+l),2) if e not in occupied)
    target=Counter({0:1});degrees=Counter()
    for line in lines:
        target[n-sum(weights[x] for x in line)]-=1;degrees.update(line)
    for x,d in degrees.items():target[n-weights[x]]+=d-1
    target[n]=-sum(target.values())
    assert all(target[x]==num[x] for x in target.keys()|num.keys())
    return sum(v*comb(n-i,3) for i,v in num.items() if i<=n-3)

def main():
    rng=Random(79123);stats=Counter()
    for it in range(148):
        t=rng.randint(1,8);l=rng.randint(6*(t+1),7*(t+1));b=rng.randint(3,10)
        w=rng.choices(range(1,2*b+3),k=t)+[b]*l;used=set();triples=[]
        for _ in range(5*(t+l)**2):
            q=tuple(sorted(rng.sample(range(t+l),3)));pairs=set(combinations(q,2))
            if q[-1]<t or pairs&used:continue
            triples.append(q);used.update(pairs)
        volume=test(t,l,b,w,triples)
        stats.update(espacios=1,triples=len(triples),pesos_menores=sum(x<b for x in w[:t]),monomios=volume)
    print(dict(stats))
if __name__=='__main__':main()
