"""Construye un orden independiente mediante diferencias enteras, sin la fórmula de rachas."""
from itertools import combinations,accumulate
from random import Random
from collections import Counter

def ver(n,blocks,rnd):
    b=len(blocks);ref=n*b
    U=[[sum(i==v for v,z in block) for i in range(n)] for block in blocks]
    total=[n-1-i for i in range(n)];r=[c-sum(u[i] for u in U) for i,c in enumerate(total)]
    arcs=[];old=[0]*n
    for j,u in enumerate(U):
        id=lambda i:n*j+i
        for i in range(n):
            arcs.extend(((ref,id(i),r[i]),(id(i),ref,0)))
            if j:arcs.append((id(i),id(i)-n,0))
        for add in ([0]*n,u):
            cur=[o+a for o,a in zip(old,add)]
            for i in range(n-1):
                dd=cur[i]-cur[i+1]
                arcs.extend(((id(i+1),id(i),1-dd),(id(i),id(i+1),dd)))
        old=[a+b for a,b in zip(old,u)]
    v=[0]*(ref+1)
    for _ in v:
        changed=False
        for x,y,c in arcs:
            if v[y]>v[x]+c:v[y]=v[x]+c;changed=True
        if not changed:break
    assert not changed
    A=[0]*n;sing=[set((i,j) for j in range(i+1,n)) for i in range(n)]
    for block in blocks:
        for e in block:sing[e[0]].remove(e)
    order=[]
    def fill(goal):
        for d in range(max(goal)+1):
            for i in range(n):
                if A[i]<d<=goal[i]:
                    A[i]+=1;order.append((sing[i].pop(),))
    for j,block in enumerate(blocks):
        fill([v[j*n+i]-v[ref]+sum(U[t][i] for t in range(j)) for i in range(n)])
        A=[aa+uu for aa,uu in zip(A,U[j])];order.append(block)
    fill(total)
    assert all(not ss for ss in sing)
    all_edges=set();P=[0]*n
    for block in order:
        for i,j in block:
            assert (i,j) not in all_edges;all_edges.add((i,j));P[i]+=1
        assert all(0<=a-b<=1 for a,b in zip(P,P[1:]))
    return len(order)
if __name__=='__main__':
    rng=Random(21974);count=0;sz=0
    for _ in range(120):
        h=rng.randrange(4,13);used=set();blocks=[]
        for j in range(rng.randrange(1,8)):
            pool=list(range(h));rng.shuffle(pool)
            B=tuple(tuple(sorted(x)) for x in zip(pool[::2],pool[1::2]) if tuple(sorted(x)) not in used)
            if len(B)>=2:blocks.append(B);used.update(B)
        if blocks:
            n=h+len(used);sz+=ver(n,blocks,rng);count+=1
    print('configuraciones',count,'bloques examinados',sz)
