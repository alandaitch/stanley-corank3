"""Cuenta rectas afines mediante direcciones primitivas y comprueba perfiles ponderados."""
from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from fractions import Fraction
from math import gcd,comb
from random import Random

def marks(k):
    values=[0,1]
    while len(values)<k:
        y=values[-1]+1
        while True:
            vs=values+[y]
            rs=[Fraction(c-a,b-a) for a,b,c in permutations(vs,3)]
            if len(rs)==len(set(rs)):break
            y+=1
        values.append(y)
    return values

def grid(k,d):
    pts=list(product(marks(k),repeat=d))
    lines=Counter()
    for p,q in combinations(pts,2):
        v=tuple(x-y for x,y in zip(q,p));s=next(i for i,e in enumerate(v) if e)
        norm=gcd(*v)*(1 if v[s]>0 else -1)
        v=tuple(x//norm for x in v)
        anchor=tuple(v[s]*p[i]-v[i]*p[s] for i in range(d))
        lines[v,anchor]+=1
    long=[m for m in lines.values() if m>1]
    assert set(long)=={comb(k,2)} and len(long)==(k+1)**d-k**d
    return len(pts),len(long)

def complete(n,blocks):
    occ={tuple(sorted(p)) for b in blocks for p in combinations(b,2)}
    return list(blocks)+[p for p in combinations(range(n),2) if p not in occ]
def profile(w,blocks):
    d=Counter(p for b in blocks for p in b)
    m=Counter(sum(w[p] for p in b) for b in blocks)
    for x,a in enumerate(w):m[a]-=d[x]-1
    return m
def cases():
    st=Counter();rng=Random(1433)
    for n in range(4,17):
        pairs=set();blocks=[]
        for _ in range(2*n):
            b=rng.sample(range(n),rng.choice((2,3,4)))
            ps=set(combinations(sorted(b),2))
            if not ps&pairs:pairs.update(ps);blocks.append(b)
        for _ in range(5):
            w=rng.choices(range(1,9),k=n); c=Counter(w);old=profile(w,complete(n,blocks))
            for z in [1,3,9,31]:
                new=profile(w+[1]*z,complete(n+z,blocks))
                for k in range(3,max(new)+2):
                    assert new[k]==old[k]+z*(c[k-1]-c[k])
                st['extensiones']+=1
    for k in range(3,7):
        for d in range(1,5 if k<=4 else 4):
            pts,ls=grid(k,d);st['cuadriculas']+=1
            st['puntos']+=pts;st['rectas_largas']+=ls
    print(dict(st))
if __name__=='__main__':cases()
