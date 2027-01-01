"""Selección de columnas de CPTRE1, períodos de resto dos y colas."""
from itertools import combinations,combinations_with_replacement
from collections import Counter

def cut(lst, fixed):
    r=sum(lst)%3
    if not r:
        return 0
    one=[j for j,b in enumerate(lst) if b%3==r and j not in fixed]
    two=[j for j,b in enumerate(lst) if b%3==3-r and j not in fixed]
    cost = [lst[j] for j in one]
    if len(two)>=2:
        cost.append(lst[two[0]]+lst[two[1]])
    assert cost
    return min(cost)

counts=Counter()
for e in (6,7,8):
    for v in combinations_with_replacement(range(1,15),e):
        a,b=v[0],v[-1]
        if b<6 or a==b or v[-2]<=3 or sum(t%3!=0 for t in v)<3:
            continue
        K=sum(v)
        if a<3:
            assert cut(v,{0})%3==K%3
            W=K-cut(v,{e-1})
            assert W%3==0 and W>=b+4*a
            X=max(t for t in range(a,W+1,a) if t%3==0 and (W==K or t<W))
            assert X>=b+a and (a!=2 or X>=8)
            counts[f"RPC{a}"]+=1
        else:
            i=next((j for j,w in enumerate(v) if w%3==0),0)
            l=v[i]
            T=K-cut(v,{i,e-1})
            assert T%3==0 and T//3>=max(5,1+b//3)
            if l%3:
                assert T//3>l and l<b
            counts[f"PTNA{l%3}"]+=1
print(sorted(counts.items()))
n=0
for l in range(5,192,3):
    M=l+2
    H=3*l-3
    right=[10**6]*H
    pattern=list(range(3,l))+2*list(range(l))
    q=Counter()
    for m in range(M):
        mark=(0,l-2,2*l-1) if not m else tuple(((l-3)*m+t)%H for t in (0,l))
        assert all(min((x-y)%H,(y-x)%H)>=3 for x,y in combinations(mark,2))
        right=[min(w+3,*((i-y)%H for y in mark)) for i,w in enumerate(right)]
        assert max(right)<=l
        if m:
            assert all(w==pattern[(i-(m-1)*(l-3))%H] for i,w in enumerate(right))
        q.update(right)
    assert all(q[i]==1+2*(i<l-2)+(M-1)*(3*(i<l)-(i<3)) for i in range(l+1))
    n+=1
print("Períodos de resto dos",n)

n=0
for b in range(6,42):
    B=b+1
    for w in [b,b+4,2*b,3*b+1]:
        for d in [0,1,2,3,5,b,121]:
            t=w+d-2
            if t<=B:
                continue
            W=w if d>=3 else max(3,t-B)
            if d<3 and W==5:W=6
            assert W<=t-1
            width=W
            ends=[]
            while width>5:
                width-=4 if width==8 else 3
                ends.append(W-width-1)
            ends.append(W-1)
            for j in range(B+1,t+1):
                hits=sum(0<=t-j-i<=t-next(z for z in ends if z>=i) for i in range(W))
                assert hits==min(w,t-j+1)
            n+=1
print("Bandas diagonales",n)
