"""Verificación independiente de las franjas de diseños, incluyendo cada salto de franja."""
from collections import Counter
from itertools import combinations

def check(m,s):
    cells={}
    for y in range(m*(s-1)):
        j=s-1-y//m
        w=m*j
        rem=w%(m+1)
        for x in range(w):
            if x<rem:
                d=rem-x-1
            else:
                d=min((w-x-1)%(m+1),m-(y%m)-1)
            cells[x,y]=d
    for (x,y),d in cells.items():
        if d:
            ds=[cells[t] for t in [(x+1,y),(x,y+1)] if t in cells]
            assert min(ds)==d-1
    prof=Counter(cells.values())
    factor=m*s*(s-1)//(m+1)
    assert all(prof[i]==factor*(m-i) for i in range(m)) and len(prof)==m
    return len(cells)

def fields(q):
    inf=q*q
    affine=[set(q*x+(s*x+b)%q for x in range(q)) for s in range(q) for b in range(q)]
    affine += [set(q*b+y for y in range(q)) for b in range(q)]
    proj=[A|{inf+i//q} for i,A in enumerate(affine)]+[set(range(inf,inf+q+1))]
    for lines in (affine,proj):
        n=len(set().union(*lines))
        assert all(sum(x in A and y in A for A in lines)==1 for x,y in combinations(range(n),2))
        m=len(lines[0])-1
        s=sum(0 in A for A in lines)
        assert m*s*(s-1)//(m+1)==sum(0 not in A for A in lines)
        yield check(m,s)

if __name__=='__main__':
    stat=[check(m,s) for m in range(1,21) for s in range(2,43) if s%(m+1) in (0,1) and m*s<=230]
    print('parámetros:',len(stat),'casillas:',sum(stat))
    print('controles AG/PG:',[(q,list(fields(q))) for q in (2,3,5,7,11)])
