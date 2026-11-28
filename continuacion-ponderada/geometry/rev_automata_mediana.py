"""Compara la codificación por medianas y las sombras directas de monomios."""
from collections import Counter,defaultdict
from itertools import permutations
from random import Random


def axis(v):return tuple(sorted(range(3),key=lambda u:(v[u],u)))

def sites(d,mu):
    return {(x,y,d-x-y) for x in range(d+1) for y in range(d+1-x)
            if any(e<b for e,b in zip((x,y,d-x-y),mu))}

def check(D,mu,C,r,stats):
    k=sum(mu);M=[v for v in sites(D,mu) if r.randrange(5)==0]
    by=defaultdict(set);index=defaultdict(set)
    for a in M:
        ax=axis(a);lo,med,hi=ax;by[a[med]].add(a);index[a[med],ax].add(a[lo]);assert a[lo]<k
    shadows=defaultdict(set)
    for v in M:
        for j in range(C+1):
            for x in range(1+min(j,v[0])):
                for y in range(1+min(j-x,v[1])):
                    z=j-x-y
                    if z<=v[2]:shadows[j].add((v[0]-x,v[1]-y,v[2]-z))
    for j in range(C+1):
        d=D-j
        for v in sites(d,mu):
            ax=axis(v);m,t,H=(v[i] for i in ax)
            assert m<k and 0<=t<=D//2
            middle=k+C<=t and 2*t<=D-k-2*C
            if middle:
                got=any(m<=p<=m+j-h for h in range(j+1) for p in index[t+h,ax]);stats['casillas_interiores']+=1
            else:
                got=any(all(a[i]>=v[i] for i in range(3)) for h in range(j+1) for a in by[t+h]);stats['casillas_frontera']+=1
            assert got==(v in shadows[j])
        assert all(tuple(sorted(v))[0]<k for v in shadows[j])
    stats['plantillas']+=1;stats['maximales']+=len(M)

def main():
    r=Random(129);s=Counter()
    for _ in range(65):
        k=r.randint(1,8);a=r.randrange(k+1);b=r.randrange(k+1-a);mu=[a,b,k-a-b];r.shuffle(mu)
        C=r.randint(1,8);D=r.randint(max(k,C),100)
        check(D,mu,C,r,s)
    print(dict(s))
if __name__=='__main__':main()
