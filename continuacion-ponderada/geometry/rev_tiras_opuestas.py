"""Verifica las pérdidas extremas contra todo intervalo interno retenible."""
from itertools import combinations,accumulate
from random import Random

def check(h,l,x,y,A,B):
    a,b=divmod(h,3);q,s=divmod(l,3)
    if y+3*((max(0,x-s*a)+2)//3)>h*q:return None
    small=min(x,a*s);big=x-small
    widths=[min(s,max(0,small-i*s))+min(3*q,max(0,big-i*3*q)) for i in range(a)]
    assert sum(widths)==x
    allmix={(i,j) for i in range(h) for j in range(h-1,h+l-1) if i<j}
    deleted={};sponsors=set()
    for t,d in enumerate(widths):
        if d:sponsors.add((3*t,h-2))
        for j in range(d):
            for m,z in enumerate((2*A,A)):deleted[3*t+m,h-1+j]=z
    count=y
    for v in reversed(range(q)):
        first=s+3*v
        forbidden=3*sum(d>first for d in widths)
        use=min(count,h-forbidden);count-=use
        if use:sponsors.add((h,h+first+1))
        for i in range(h-use,h):
            for j in (1,2):
                key=(i,h-1+first+j);assert key not in deleted;deleted[key]=j*B
    assert count==0
    # Los intervalos degenerados tienen longitud cero. Usamos todas las
    # opciones internas, salvo patrocinadores. También probamos ninguna.
    allid={(i,j) for i in range(h+l-2) for j in range(i+1,h+l-1)}
    sites=(allmix & allid)-deleted.keys();inner=allid-allmix-sponsors
    P=list(accumulate([A]*h+[B]*l))
    for kept in (sites,sites|inner):
        for (i,j),z in deleted.items():
            if i>=j:continue
            want=max([0]+[P[v]-P[u] for u,v in kept if i<=u<v<=j])
            assert P[j]-P[i]-want==z,(h,l,x,y,A,B,i,j,z,P[j]-P[i]-want)
    return True

def main():
    rng=Random(614);cases=0;both=0
    for _ in range(650):
        h,l=rng.randrange(4,17),rng.randrange(4,17);A=rng.randrange(1,10);B=rng.randrange(1,10)
        seen=set();X=Y=0
        for t in range(5*(h+l)):
            n=rng.choice((1,3));row=rng.sample(range(h),n)+rng.sample(range(h,h+l),4-n);pairs=set(combinations(sorted(row),2))
            if pairs & seen:continue
            seen|=pairs;X+=n==3;Y+=n==1
        ans=check(h,l,X,Y,A,B)
        if ans:cases+=1;both+=X>0 and Y>0
    print('geometrías',cases,'con ambas orientaciones',both)
if __name__=='__main__':main()
