"""Construye y verifica los tableros marcados para dos longitudes consecutivas."""
from itertools import accumulate,combinations,product
from collections import Counter
from random import Random
from math import comb

def verify(s,groups,lines,R):
    gs=list(map(len,groups));R.shuffle(gs);W=sum(gs);C=sum(a*b for a,b in combinations(gs,2))//s**2
    short=sum(len(a)==s for a in lines);long=len(lines)-short
    assert all(len(a) in (s,s+1) for a in lines)
    assert 2*C*s==(s-1)*short+(s+1)*long
    sizes=[v//s for v in gs]
    tiles={(x,y) for cut in list(accumulate(sizes))[:-1] for x in range(sum(sizes)-cut) for y in range(cut)}
    assert len(tiles)==C
    labels=list(tiles);R.shuffle(labels);mark={};balance=(long-short)//s
    assert balance*s==long-short
    changed=[]
    if balance>=0:
        changed=['R']*(balance//2)+(['M'] if balance%2 else [])
    else:
        k=(-balance)//2;changed=[u for u in range(s-1) for z in range(k)]
        if (-balance)%2:
            assert s%2;changed+=list(range((s-1)//2))
    assert len(changed)<=C
    counts=Counter()
    for i,(X,Y) in enumerate(labels):
        mode=changed[i] if i<len(changed) else 'D';counts[str(mode) if not isinstance(mode,int) else 'suplementario']+=1
        for x,y in product(range(s),repeat=2):
            ok=x==s-1 or y==s-1 and (mode not in ('R','M') or mode=='M' and x>=s//2)
            if isinstance(mode,int) and (x,y)==(mode,0):ok=True
            mark[s*X+x,s*Y+y]=ok
    D={}
    for x,y in sorted(mark,key=sum,reverse=True):
        D[x,y]=0 if mark[x,y] else 1+min(D[q] for q in ((x+1,y),(x,y+1)) if q in D)
    want=Counter({j:sum(max(0,len(l)-j-1) for l in lines) for j in range(s)})
    assert Counter(D.values())==want
    return len(D),counts

def td(p,h,remain,R):
    # TD(p+1,p^h) por evaluación afín de formas F_p^h, incluyendo el infinito.
    V=list(product(range(p),repeat=h));m=len(V);special=set(R.sample(V,remain));gs=[{(i,k) for k in (special if i==0 else V)} for i in range(p+1)]
    gs=[g for g in gs if g]
    lines=[]
    for a,b in product(V,repeat=2):
        L={(p,a)}
        for x in range(p):
            f=tuple((u+x*v)%p for u,v in zip(b,a))
            if x or f in special:L.add((x,f))
        lines.append(L)
    seen=set()
    for G in gs+lines:
        e={tuple(sorted((u,v))) for u,v in combinations(G,2)};assert seen.isdisjoint(e);seen|=e
    assert len(seen)==comb(sum(map(len,gs)),2)
    return gs,lines

if __name__=='__main__':
    R=Random(593);stats=Counter();used=Counter()
    for p,h in ((2,2),(2,3),(3,1),(3,2),(5,1),(5,2),(7,1),(7,2),(11,1),(13,1)):
        for remain in range(0,p**h+1,p):
            gs,ls=td(p,h,remain,R);num,flags=verify(p,gs,ls,R)
            stats['diseños']+=1;stats['sitios']+=num;used.update(flags)
    print(dict(stats),dict(used))
