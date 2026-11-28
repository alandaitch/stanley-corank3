"""Ensaya las particiones consecutivas asociadas a pares NBC del espacio simple."""
from itertools import combinations,permutations,accumulate
from math import comb

def gamma(order,lines,w):
    m=len(order)
    broken=set()
    pos={p:i for i,p in enumerate(order)}
    for L in lines:
        idx=sorted(pos[p] for p in L)
        broken.update(combinations(idx[1:],2))
    P=[0]+list(accumulate(w[p] for p in order))
    n=P[-1]
    upper=[]
    for i,j in combinations(range(1,m),2):
        if (i,j) not in broken:
            upper.append((P[i]-1,P[j]-P[i]-1,n-P[j]-1))
    gg=set()
    for a,b,c in upper:
        gg.update((i,j,k) for i in range(a+1) for j in range(b+1) for k in range(c+1))
    h=[0]*(n-2)
    for u in gg:h[sum(u)]+=1
    return h

def href(lines,w):
    m=len(w); n=sum(w)
    L=list(lines)
    for pair in combinations(range(m),2):
        if not any(set(pair)<=B for B in L): L.append(set(pair))
    H=[]
    d=[sum(p in B for B in L) for p in range(m)]
    triangle=lambda v: comb(v+2,2) if v>=0 else 0
    for i in range(n-2):
        val=triangle(i)-sum(triangle(i-n+sum(w[p] for p in B)) for B in L)
        val+=sum((d[p]-1)*triangle(i-n+w[p]) for p in range(m))
        H.append(val)
    return H

if __name__=='__main__':
    for name,m,lines in [('triples-disueltos',7,[{0,1,2},{3,4,5}]),
                          ('cuadrilatero',6,[{0,1,2},{0,3,4},{1,3,5},{2,4,5}]),
                          ('Fano',7,[{i,(i+1)%7,(i+3)%7} for i in range(7)])]:
        for w in [[1]*m,list(range(1,m+1))]:
            h=href(lines,w)
            fits=sum(gamma(o,lines,w)==h for o in permutations(range(m)))
            print(name,w,fits,flush=True)
