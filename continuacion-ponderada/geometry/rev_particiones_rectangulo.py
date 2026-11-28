"""Intercambios en particiones de tamaño prescrito y placas por recorridos de estados."""
from collections import Counter
from itertools import product
from random import Random


def make_partition(n,g,rng):
    sizes=[];pending=n
    while pending:
        w=rng.randint(1,min(g,pending))
        sizes.append(w);pending-=w
    z=list(range(n));rng.shuffle(z)
    out=[]
    for w in sizes:
        out.append(z[:w]);del z[:w]
    return out


def geometry(r,g,rng):
    D=(r-1)*(g-1)
    n=g+(2*g-1)*D+rng.randint(1,8)
    forbid=[set() for _ in range(n)]
    corrected=0
    for _ in range(r):
        part=make_partition(n,g,rng)
        idx={u:i for i,L in enumerate(part) for u in L}
        while True:
            edge=next(((i,u) for i,L in enumerate(part) for u in L if forbid[u].intersection(L)),None)
            if edge is None:break
            at,u=edge;A=part[at]
            good=next(v for v in idx if v not in A and not set(part[idx[v]])&forbid[u]
                      and not any(y in forbid[v] for y in A if y!=u))
            other=idx[good]
            part[at][part[at].index(u)]=good
            part[other][part[other].index(good)]=u
            idx[u]=other;idx[good]=at
            corrected+=1
        for L in part:
            for u in L:
                assert not forbid[u].intersection(L)
                forbid[u].update(y for y in L if y!=u)
    return corrected


def direct(w,h,k):
    area=w*h;valid=set()
    for subset in range(1<<(area-1),1<<area):
        marks=[divmod(i,w) for i in range(area) if subset&(1<<i)]
        dist=[min(a+b-y-x for a,b in marks if a>=y and b>=x)
              for y in range(h) for x in range(w)]
        if max(dist)<k:valid.add(tuple(dist.count(j) for j in range(k)))
    return valid


def auto(w,h,k):
    inf=k+3
    states={((inf,)*w,(0,)*k)}
    for i in range(h):
        horizon=set()
        for row,cost in states:
            for mask in product((0,1),repeat=w):
                below=[inf]*(w+1)
                for x in reversed(range(w)):
                    below[x]=0 if mask[x] else 1+min(row[x],below[x+1])
                below=tuple(below[:w])
                if max(below)<k:
                    horizon.add((below,tuple(t+below.count(j) for j,t in enumerate(cost))))
        states=horizon
    return {a for s,a in states}


def main():
    rng=Random(219243);fix=0;cases=0
    for r in range(2,7):
        for g in range(2,6):
            for _ in range(3):
                fix+=geometry(r,g,rng);cases+=1
    hist=0
    for w,h in ((1,4),(2,3),(3,4),(4,3)):
        for k in (1,2,3,4):
            A=auto(w,h,k);B=direct(w,h,k)
            assert A==B;hist+=len(A)
    print(cases,'sistemas de particiones,',fix,'intercambios; 16 placas y',hist,'histogramas.')
if __name__=='__main__':main()
