"""Fija el orden de puntos y busca cortes sobre subconjuntos de parejas verdaderas."""
from itertools import permutations
from random import Random
from collections import Counter

def ordering(w,left,right,first):
    n=len(w);arcs=[]
    for a,b in ((left,right),(right,left)):
        v=[];i=(a+1)%n
        while i!=b:v.append(i);i=(i+1)%n
        arcs.append(v)
    A,D=arcs if first in arcs[0] else arcs[::-1]
    l=r=A.index(first);order=[first]
    while len(order)<len(A):
        if l and r+1<len(A):pair=[A[l-1],A[r+1]];pair.sort(key=w.__getitem__);l-=1;r+=1
        elif l:pair=[A[l-1],A[l-2]];l-=2
        else:pair=A[r+1:r+3];r+=2
        order+=pair
    j=len(D)//2;order.append(D[j])
    for i in range(1,j+1):order+=sorted((D[j-i],D[j+i]),key=w.__getitem__,reverse=True)
    return order,{(A[0]-1)%2:(A[0]-1)%n, A[-1]%2:(A[-1]+1)%n}

def verify(w,m,k,first):
    n=len(w);order,margin=ordering(w,m,k,first);assert set(order)==set(range(n))-{m,k}
    def dom(u,v):return all(b<=c for b,c in zip(sorted(w[t] for t in u),sorted(w[t] for t in v)))
    states=0
    for c in (0,1):
        pairs=[(i,(i+1)%n) for i in range(c,n,2)]
        reachable={0}
        for h in range(1,n//2):
            nxt=set()
            for used in reachable:
                for i in range(len(pairs)):
                    if used>>i&1:continue
                    new=used|1<<i;cut=[v for j,pair in enumerate(pairs) if new>>j&1 for v in pair]
                    if dom(order[:2*h],cut) and dom(cut,order[:2*h-1]+[margin[c]]):nxt.add(new)
            assert nxt
            reachable=nxt;states+=len(nxt)
    return states

def main():
    rng=Random(175);st=Counter()
    for n in (4,6,8,10,12,14,16):
        for k in range(2,n,2):
            pos=[i for i in range(n) if i not in (0,k)]
            perms=permutations(range(n-2)) if n<=8 else (rng.sample(range(n-2),n-2) for _ in range(9))
            for v in perms:
                w=[n-1 if i==0 else n-2 if i==k else v[pos.index(i)] for i in range(n)]
                for f in pos:st.update(casos=1,estados=verify(w,0,k,f))
    print(dict(st))
if __name__=='__main__':main()
