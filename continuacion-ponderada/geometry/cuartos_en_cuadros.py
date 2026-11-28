"""Control de las marcas interiores de cuadrados disjuntos para cuádruples y triples."""
from collections import Counter
from itertools import accumulate,combinations
from math import comb
from random import Random

def fill(E,tri,counts):
    e2,e3,e4=counts
    used=set();marked=set()
    for m,a,b in tri:
        t={(a+x,b+y) for x in range(m+1) for y in range(m-x+1)}
        assert t<=E and not used&t
        used.update(t);marked.update((a+x,b+m-x) for x in range(m+1))
    rest=E-used
    for dx in (0,1):
        for dy in (0,1):
            blocks=[(x,y) for x,y in sorted(rest) if x%2==dx and y%2==dy and
                    {(x+1,y),(x,y+1),(x+1,y+1)}<=rest]
            if len(blocks)<e4 or 2*len(blocks)<2*e4+e3:continue
            holes=set()
            for x,y in blocks[:e4]:holes.update(((x,y),(x+1,y),(x,y+1)))
            extra=[w for x,y in blocks[e4:] for w in ((x+1,y),(x,y+1))]
            holes.update(extra[:e3]);marked.update(rest-holes);d={}
            for x,y in sorted(E,key=sum,reverse=True):
                d[x,y]=0 if (x,y) in marked else 1+min(d[v] for v in ((x+1,y),(x,y+1)) if v in d)
            want=Counter({0:e2+2*e3+3*e4,1:e3+2*e4,2:e4})
            for m,a,b in tri:
                for j in range(m+1):want[j]+=m+1-j
            assert want==Counter(d.values())
            return len(blocks)
    return 0

def main():
    rng=Random(510971);stats=Counter()
    for test in range(105):
        n=rng.randint(6,17)
        rays=[rng.randint(1,7) for i in range(n)];W=sum(rays)
        pts=[];lower=0
        for v in rays:pts.append(list(range(lower,lower+v)));lower+=v
        paired=set(p for ray in pts for p in combinations(ray,2));long=[]
        for u in range(260):
            z=rng.choice([3,4] if len(long)>=3 or u>=10 else [5,6,min(n,7)])
            if z>n:continue
            L=sorted(rng.choice(g) for g in rng.sample(pts,z));ps=set(combinations(L,2))
            if paired&ps:continue
            paired.update(ps);long.append(z)
        counts0=comb(W,2)-len(paired);freq=Counter(long)
        cuts=list(accumulate(rays))[:-1]
        E={(x,y) for x in range(cuts[-1]) for y in range(W-cuts[0]) if any(x<c<=W-y-1 for c in cuts)}
        assert len(E)==counts0+sum(comb(v,2) for v in long)
        tri=[];a=0
        for v in long:
            if v>=5:tri.append((v-2,a,0));a+=v-1
        if a>W-max(rays):continue
        used=fill(E,tri,(counts0,freq[3],freq[4]))
        stats['geometrías']+=1
        if used:
            stats['certificados']+=1;stats['casillas']+=len(E);stats['cuádruples']+=freq[4]
    print(dict(stats))
if __name__=='__main__':main()
