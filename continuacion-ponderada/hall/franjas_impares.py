"""Filas de cortes para anchos con parte impar hasta siete y para perfiles divisibles."""
from collections import Counter
from itertools import combinations
from random import Random
from rev_franjas_binarias import trial
import rev_franjas_binarias


def rows(width,counts,prescribed=True):
    b=Counter(counts);mass=sum(j*v for j,v in b.items());assert mass%width==0
    assert all(v>=0 and (v==0 or j<=width) for j,v in b.items())
    if width==1:return [(1,)]*mass
    m=width//2;odd=width%2
    top=[(width,)]*b[width];b[width]=0
    for i in range(1,m+odd):
        n=b[width-i];assert b[i]>=n
        top.extend([(i,width)]*n);b[i]-=n;b[width-i]=0
    rem=mass//width-len(top)
    if not rem:return top
    if not odd:
        sub=rows(m,b);assert len(sub)==2*rem
        left,right=sub[:rem],sub[rem:]
    else:
        C=Counter()
        if width==3:
            C[1]=rem
        elif width==5:
            C[2]=min(rem,b[2]);C[1]=2*(rem-C[2])
        elif width==7:
            C[3]=min(rem,b[3]);h=rem-C[3];C[2]=min(h,b[2]);C[1]=3*h-2*C[2]
        else:
            assert all(n%width==0 for n in b.values())
            C=Counter({j:n//width*m for j,n in b.items()})
        assert all(0<=C[j]<=b[j] for j in C)
        left=rows(m,C);right=rows(width-m,b-C)
        assert len(left)==len(right)==rem
    top.extend(tuple(a)+tuple(c+m for c in d) for a,d in zip(left,right))
    return top


def exhaustive(w):
    checked=0
    def rec(j,last,b):
        nonlocal checked
        if j==w:
            if sum(k*v for k,v in b.items())%w:return
            seq=rows(w,b)
            for upper,lower in zip(seq,seq[1:]):
                assert all(c in lower or c+1 in lower for c in upper)
            got=Counter(v-u for ends in seq for u,v in zip((0,)+ends,ends))
            assert got==b;checked+=1;return
        for v in range(last+1):
            b[j]=v;rec(j+1,v,b)
    rec(1,20,Counter())
    return checked


if __name__=='__main__':
    for k in [3,5,7]:print('Perfiles exhaustivos, ancho',k,exhaustive(k))
    # Espacios lineales genuinos con cortes hasta la anchura máxima.
    rev_franjas_binarias.rect=rows
    rng=Random(631991);stats=Counter()
    for w in (3,5,6,7,10,12,14):
        for _ in range(9):trial(rng,w,stats)
    print(dict(stats))
