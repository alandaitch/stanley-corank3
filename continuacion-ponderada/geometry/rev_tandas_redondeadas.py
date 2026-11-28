"""Revisión por suma de subconjuntos de tandas y recursión ortogonal de distancias."""
from collections import Counter
from random import Random


def check(w,h,counts):
    nums=[j for j,c in enumerate(counts) for _ in range(c)]
    nums=[0]*((-len(nums))%h)+nums
    batches=[nums[i:i+h] for i in range(0,len(nums),h)]
    midpoint=w//2
    sums={0:()}
    for i,B in enumerate(batches):
        acc=sum(B)
        assert max(B)-min(B)<=1
        sums.update({key+acc:ids+(i,) for key,ids in sums.items() if key<=(midpoint+1)*h})
    ids=next(ids for key,ids in sums.items() if midpoint*h<=key<=(midpoint+1)*h)
    order=list(ids)+[i for i in range(len(batches)) if i not in ids]
    cuts=[set() for _ in range(h)]
    old=[0]*h
    S=0
    for i in order:
        S+=sum(batches[i])
        v=[(S+j)//h for j in range(h)]
        assert sorted(a-b for a,b in zip(v,old))==batches[i]
        for row,t in enumerate(v):
            if t:cuts[row].add(t-1)
        old=v
    # j=0 es la fila superior en la convención alternativa usada aquí.
    assert midpoint-1 in cuts[0] or midpoint in cuts[0]
    ideal=Counter()
    for j,c in enumerate(counts):
        for v in range(j):ideal[v]+=c
    north=[10**9]*w
    obs=Counter()
    for row in cuts:
        active=[10**9]*(w+1)
        for i in reversed(range(w)):
            active[i]=0 if i in row else 1+min(north[i],active[i+1])
            obs[active[i]]+=1
        north=active[:w]
    assert obs==ideal
    return h*w


def main():
    rng=Random(42844);volume=0;instances=0
    for J in range(2,14):
        for _ in range(30):
            h=rng.randrange(1,13)
            b=[0]+[rng.randrange(h,5*h+1) for i in range(J)]
            mass=sum(i*c for i,c in enumerate(b))
            b[1]+=(-mass)%h;w=sum(i*c for i,c in enumerate(b))//h
            if not w%2:w+=1;b[1]+=h
            volume+=check(w,h,b);instances+=1
    for s in (3,5,7,11,13,17):
        q=s*s;h=(q+1)//2
        coords=[(x,y) for x in range(s) for y in range(s)]
        ng=next(z for z in range(2,s) if pow(z,(s-1)//2,s)==s-1)
        bins=Counter()
        for a,b in coords:
            # Frobenius es conjugación de x+y·sqrt(ng); agrupamos las imágenes.
            sizes=Counter((((1-a)*x-ng*b*y)%s,(-b*x-(1+a)*y)%s) for x,y in coords)
            for c,d in coords:bins[sizes[c,d]+int((a,b)==(0,0))]+=1
        assert not set(bins)-{0,1,2,s} and bins[s]==s*(s+1)
        b=[0]+[sum(n for j,n in bins.items() if j>=v+1) for v in range(1,s)]
        volume+=check(q,h,b);instances+=1
    print(instances,'perfiles, incluidos seis diseños; distancias',volume)
if __name__=='__main__':main()
