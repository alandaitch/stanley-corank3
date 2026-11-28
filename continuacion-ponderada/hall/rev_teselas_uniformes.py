"""Contrasta las distancias con diseños transversales reales sobre espacios vectoriales."""
from itertools import product,accumulate,combinations
from collections import Counter
from random import Random

def marks(s,tiles,short,long,r):
    diff=long-short;assert diff%s==0
    twice=abs(diff)//s;order=sorted(tiles);r.shuffle(order);kind={}
    if diff>=0:
        for k in range(twice//2):kind[order.pop()]=('R',0)
        if twice%2:assert s%2;kind[order.pop()]=('half',(s-1)//2)
    else:
        for k in range(s-1):
            for _ in range(twice//2):kind[order.pop()]=('bottom',k)
        if twice%2:
            assert s%2
            for k in range((s-1)//2):kind[order.pop()]=('bottom',k)
    M=set();full=set()
    for a,b in tiles:
        what,par=kind.get((a,b),('D',0))
        for i,j in product(range(s),repeat=2):
            xy=a*s+i,b*s+j;full.add(xy)
            if i==s-1 or (j==s-1 and (what in ('D','bottom') or (what=='half' and i>=par))) or (what=='bottom' and i==par and not j):M.add(xy)
    dist={}
    for x,y in sorted(full,key=sum,reverse=True):dist[x,y]=0 if (x,y) in M else 1+min(dist[z] for z in ((x+1,y),(x,y+1)) if z in full)
    hist=Counter(dist.values());assert all(hist[i]==short*max(0,s-1-i)+long*max(0,s-i) for i in range(s)) and max(hist)<s
    return len(full)
def test(s,d,rsize,rng):
    V=list(product(range(s),repeat=d));q=len(V);slopes=set(rng.sample(V,rsize));rindex={x:i for i,x in enumerate(sorted(slopes))};sizes=[q]*s+([rsize] if rsize else []);long=short=0;seen=set()
    for m in V:
        for a in V:
            blocks=[(k,tuple((x+k*y)%s for x,y in zip(a,m))) for k in range(s)]
            if m in slopes:blocks.append((s,rindex[m]));long+=1
            else:short+=1
            for x,y in combinations(blocks,2):assert (x,y) not in seen;seen.add((x,y))
    assert len(seen)==sum(a*b for a,b in combinations(sizes,2));sizes=[x//s for x in sizes];W=sum(sizes);board={(x,y) for p in list(accumulate(sizes))[:-1] for x in range(p) for y in range(W-p)}
    return marks(s,board,short,long,rng),int(((abs(long-short)//s)%2)!=0),int(short>long),int(short<long)
def main():
    rng=Random(6777);a=Counter()
    for s in (2,3,5,7):
        for d in (1,2):
            q=s**d
            for r in range(0,q+1,s):
                cells,half,minus,plus=test(s,d,r,rng);a.update(espacios=1,sitios=cells,semienteros=half,signo_cortas=minus,signo_largas=plus)
    print(dict(a))
if __name__=='__main__':main()
