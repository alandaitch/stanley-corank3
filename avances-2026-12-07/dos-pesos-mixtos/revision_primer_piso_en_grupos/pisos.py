"""Paredes por celdas frente a asignación de rayos, sin torres."""
from functools import lru_cache
from collections import defaultdict
from itertools import accumulate,product

def partition(n,k):
    if not n:yield ()
    for i in range(min(n,k),0,-1):
        for u in partition(n-i,i):
            yield (i,)+u

def ideals(n,last):
    if n==1:
        yield ()
        return
    for h in range(min(last,n-1)+1):
        for q in ideals(n-1,h):
            yield (h,)+q

def hvector(profile,n):
    return tuple(sum(max(0,min(h,d+1-x))-max(0,min(h,d-x)) for x,h in enumerate(profile)) for d in range(n-1))

def silhouette(pi,n):
    return tuple(n-x for x,w in zip(accumulate(pi),pi) for _ in range(w))

@lru_cache(None)
def suit(v,caps):
    if not v:return True
    return any(c>=v[0] and suit(v[1:],tuple(sorted(caps[:i]+(c-v[0],)+caps[i+1:])))
               for i,c in enumerate(caps))

def interval(rays,u,v,parts):
    R=list(rays)
    C=[x+1 for x in parts]
    for i,w in [(0,u),(-1,v)]:
        if w:
            R.remove(w)
            C[i]-=w
    return min(C)>=0 and suit(tuple(R),tuple(sorted(C)))

def test(n):
    rays=list(partition(n,n-1))
    hist={hvector(silhouette(r,n),n):r for r in rays}
    assert len(hist)==len(rays)
    profiles=defaultdict(set)
    extras=defaultdict(set)
    for a in ideals(n,n):
        R=hist.get(hvector(a,n))
        if R==None:continue
        u=n-a[0]
        v=n-sum(x>0 for x in a)
        bad=[(i,h) for i,h in enumerate(a) if h>(a[i+1] if i+1<len(a) else 0) and i+h-1<n-2]
        if any(x+h-1!=n-3 for x,h in bad):continue
        need=sum(1<<x for x,h in bad)
        possible=sum(1<<x for x in range(n-2) if a[x]>=n-2-x)
        if need&~possible:continue
        profiles[R].add((u,v,need,possible))
        if not need:extras[R].add(possible)
    tests=matches=unit1=unit2=0
    for mask in range(1,1<<(n-2)):
        cuts=[0]+[x+1 for x in range(n-2) if (mask>>x)&1]+[n-1]
        parts=tuple(b-a for a,b in zip(cuts,cuts[1:]))
        for R in rays:
            compatible={(x,y) for x,y,need,may in profiles[R] if need&mask==need and mask&may==mask}
            if n==7 and parts==(2,2,1,1) and R==(3,3,1):
                assert compatible and not any(mask&z==mask for z in extras[R])
            possibilities={(u,v) for u,v in product(set(R+(0,)),repeat=2) if u!=v or not u or R.count(u)>1}
            for u,v in possibilities:
                actual=any((not u or u==x) and (not v or v==y) for x,y in compatible)
                assert interval(R,u,v,parts)==actual
                tests+=1
                matches+=actual
                unit1+=int(u==1 or v==1)
                unit2+=int(u==1==v)
    print(n,tests,matches,unit1,unit2,flush=True)

for n in range(3,11):test(n)
