"""Clasificación para K_{a,b}; enumera las máscaras físicas de cada tramo."""
from collections import Counter
from functools import lru_cache

@lru_cache(None)
def shapes(t):
    out=set()
    for mask in range(1<<t):
        cnt=Counter(range(t));d=t+1
        for right in range(t):
            d=0 if mask>>right&1 else 1+min(d,right)
            cnt[d]+=1
        terms=tuple(n for n in range(2,t+2) for _ in range(cnt[n-1]-cnt[n]))
        assert all(cnt[n-1]>=cnt[n] for n in range(2,t+2))
        out.add(terms)
    return out

def solve(a,b):
    target=Counter({a:b})+Counter({b:a});keep=sorted(set(target)-{1})
    cap=tuple(target[t] for t in keep);K=a*b
    pieces=set()
    for s in [1,*keep]:
        for shape in shapes(s):
            if set(shape)<=set(keep):pieces.add((s,tuple(shape.count(t) for t in keep)))
    layers=[set() for _ in range(K+1)];layers[0].add((0,)*len(keep))
    for pos in range(K):
        for vals in layers[pos]:
            for step,vec in pieces:
                if pos+step>K:continue
                new=tuple(x+y for x,y in zip(vals,vec))
                if all(x<=y for x,y in zip(new,cap)):layers[pos+step].add(new)
    return cap in layers[-1]

if __name__=='__main__':
    stats=Counter()
    for b in range(2,17):
        for a in range(1,b+1):
            got=solve(a,b)
            theorem=b<=a+1 or b%a==0 or (b+1)%a==0 or a%2==b%2==0
            assert got==theorem,(a,b,got)
            stats['con_placa' if got else 'sin_placa']+=1
    print(dict(stats),'rectángulos genuinos K_{a,b}, 1≤a≤b≤16 (b≥2)')
