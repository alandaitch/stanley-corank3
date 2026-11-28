"""Realiza la recursión por filas de arriba abajo y verifica distancias bidimensionales."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random


def rect(width,b):
    mass=sum(i*v for i,v in b.items());assert mass%width==0
    if width==1:return [(1,)]*mass
    a=width//2;counts=b.copy();ans=[]
    ans.extend([(width,)]*b[width]);counts[width]=0
    for cut in range(1,a):
        n=b[width-cut]
        ans.extend([(cut,width)]*n)
        counts[width-cut]-=n;counts[cut]-=n
    assert min(counts.values(),default=0)>=0
    bottom=rect(a,counts);assert len(bottom)%2==0
    half=len(bottom)//2
    ans.extend(tuple(bottom[i])+tuple(x+a for x in bottom[half+i]) for i in range(half))
    assert len(ans)==mass//width
    return ans


def trial(r,s,stats):
    # Los rayos son disjuntos; cada pareja fuera de ellos pertenece a una única exterior.
    n=r.randint(4,min(13,2*s+4));sizes=[s*r.randint(1,2) for _ in range(n)]
    rays=[];W=0
    for g in sizes:rays.append(list(range(W,W+g)));W+=g
    used=set();long=[]
    for _ in range(3*W):
        L=tuple(sorted(r.choice(R) for R in r.sample(rays,r.randint(3,min(n,s+1)))))
        pairs=set(combinations(L,2))
        if not used&pairs:long.append(L);used|=pairs
    area=sum(a*b for a,b in combinations(sizes,2))
    count=Counter(map(len,long));count[2]=area-len(used)
    b=Counter({i:sum(v for length,v in count.items() if length>i) for i in range(1,s+1)})
    rows=rect(s,b)
    E=set();U=set();total=W;cut=0;idx=0
    for g in sizes:
        total-=g
        for offset in range(cut,cut+g,s):
            for y in reversed(range(total)):
                w=rows[idx];idx+=1
                for v in range(s):E.add((offset+v,y))
                for end in w:U.add((offset+end-1,y))
        cut+=g
    assert idx==len(rows)
    dist={}
    for p in sorted(E,key=sum,reverse=True):
        if p in U:dist[p]=0
        else:
            x,y=p;dist[p]=1+min(dist[v] for v in ((x+1,y),(x,y+1)) if v in E)
    assert Counter(dist.values())==Counter({j:sum(n for i,n in b.items() if i>j) for j in range(s)})
    stats['espacios']+=1;stats['casillas']+=area;stats['rectas_no_ordinarias']+=len(long)


if __name__=='__main__':
    rng=Random(8217834);st=Counter()
    for s in (2,4,8,16):
        for _ in range(14):trial(rng,s,st)
    print(dict(st))
