"""Comprueba las cotas de R1 mediante incidencias en planos afines finitos."""
from itertools import combinations
from collections import Counter,defaultdict
from math import comb
from random import Random

def incidence(points,p):
    out=defaultdict(set)
    for i,j in combinations(range(len(points)),2):
        (x,y),(u,v)=points[i],points[j]
        if x==u:key=(None,x)
        else:
            slope=(y-v)*pow(x-u,-1,p)%p
            key=(slope,(y-x*slope)%p)
        out[key].update((i,j))
    return list(out.values())

def cost(z):return z*(z-1)//2

def trial(lines,D,stat):
    classes=set.union(*lines);V=len(classes)-3
    massive=lambda L:len(L)+len(D&L)
    pure=[L for L in lines if L.isdisjoint(D)];e=len(pure)
    if not pure:return
    H=max(map(len,pure));I=sum(map(len,pure));col=any(D<=L for L in lines)
    K=max(map(massive,lines));n=V+6
    for A in lines:
        if massive(A)!=K:continue
        sec=[L for L in lines if L!=A];J=max(map(massive,sec))-2
        a=len(D&A);G=len(A-D)
        k=n-K
        target=sum(massive(L)-2 for L in sec)
        loI=H+2*(e-1); hiI=H+(e-1)*min(H,J+2)
        assert loI<=I<=hiI and I*(I-V)<=V*e*(e-1)
        h=sum(t*(t-1) for t in (sum(x in L for L in pure) for x in classes-D))
        assert h<=e*(e-1)
        shared=[(len(L-D),len(L&D)) for L in sec if len(L&D)>=2]
        s=1-int(a==3) if col else 3-comb(a,2);t=3 if col else 2
        assert len(shared)==s and all(q==t and g<=J+2-2*t for g,q in shared)
        base=3*V-a*G-G*int(a==0)-2*(e-int(a==0))
        assert target==base+I+sum((t-1)*(2-g) for g,q in shared)
        assert base+loI+s*(t-1)*(2-(J+2-2*t))<=target<=base+hiI+s*(t-1)*2
        hist=Counter(map(massive,sec))
        funds=sum((cost(m)-1)*q for m,q in hist.items())
        assert funds==K*k+cost(k)-e+1-col
        for m in range(3,J+3):
            P=sum((cost(z)-1)*q for z,q in hist.items() if z<=m)
            rem=sum((z-2)*q for z,q in hist.items() if z<=m)
            assert (2*P+m)//(m+1)<=rem<=P//2
        stat['principal con '+str(a)+' dobles']+=1
        stat['dobles colineales']+=int(col)
        stat['casos J6']+=J==6
        stat['ubicaciones']+=1

def main():
    rng=Random(550814);stat=Counter()
    for p in [5,7,11,13]:
        grid=[(x,y) for x in range(p) for y in range(p)]
        for rep in range(28):
            if rep%2:pool=rng.sample(grid,rng.randrange(11,min(len(grid),37)))
            else:
                frame=set(grid[:p])|set(grid[::p])
                pool=sorted(frame|set(rng.sample(grid,rng.randint(3,p))))
            flats=incidence(pool,p);assert sum(cost(len(l)) for l in flats)==cost(len(pool))
            for _ in range(13):
                if _%2==0 and max(map(len,flats))>=3:
                    l=rng.choice([f for f in flats if len(f)>=3]);D=set(rng.sample(sorted(l),3))
                else:D=set(rng.sample(range(len(pool)),3))
                trial(flats,D,stat)
            stat['espacios genuinos']+=1
    print(dict(stat))
if __name__=='__main__':main()
