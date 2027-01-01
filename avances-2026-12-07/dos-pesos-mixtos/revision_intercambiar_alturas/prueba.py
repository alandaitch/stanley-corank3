"""Comprobación independiente de IAL1. Columnas asíncronas, filas desde uno."""
from collections import Counter
from itertools import combinations
from random import Random
rng=Random(27)
counts=Counter()
def check(e,b,c,items):
    Y=[0]*e
    D=0
    marks=set()
    num=Counter()
    def height(i,t):
        Y[i]+=t
        if t:
            marks.add(((i+1)*b,Y[i]))
    def tile(t):
        if t:
            num[0]+=1
            num[t]-=1
            num[b]-=1
            num[b+t]+=1
    def free(i,h):
        assert Y[i]<=h and (h-Y[i])%c==0
        while Y[i]<h:
            height(i,c)
    def ceiling(i,h):
        return h+(Y[i]-h)%c
    def labels():
        return [(y+b*(i+1))%c for i,y in enumerate(Y)]
    for d in [b+3,1]:
        D+=d
        for i in range(e):
            height(i,d)
            tile(d)
    for d,groups in items:
        entries=sorted(r for group in groups for r in range(group))
        if d==0:
            entries=[0]*(e-len(entries))+entries
        assert len(entries)==e
        D+=d
        T=max(Y)+3*b
        for i in reversed(range(e)):
            T=ceiling(i,T)
            free(i,T)
        for i,v in enumerate(entries):
            height(i,d+b*v)
            tile(d+b*v)
    def permute(i,vertical):
        j=i+1
        r=labels()
        s=(r[i]-r[j])%c
        if vertical:
            assert j==e-1
            r[i],r[j]=(r[j]-b)%c,(r[i]+b)%c
        else:
            r[i],r[j]=r[j],r[i]
        if r==labels():
            return
        T=ceiling(j,max(Y)+3*b)
        free(j,T)
        free(i,T+b+s-c)
        x=j*b
        if vertical:
            top=b+s
            for p in range(top-c,0,-c):
                marks.add((x+p,T+top-p))
            height(j,top)
            Y[i]=T+top-top%c
            counts["vertical"]+=1
        else:
            v=(s-b)%c
            assert not v or j==e-1
            height(i,b+c-Y[i]+T)
            height(j,b+v)
            for q in range(s,b,c):
                marks.add((x+q,T+b))
            counts["etiqueta"]+=1
        assert labels()==r

    def adjust(i,w):
        assert i<e-1
        for _ in range(c):
            if labels()[i]==w:
                return
            if i+2==e:
                permute(i,False)
                permute(i,True)
            else:
                adjust(i+1,(labels()[i]-b)%c)
                permute(i,False)
        assert labels()[i]==w

    for i in range(e-1):
        adjust(i,(D+e*b)%c)
    assert labels()==[(D+e*b)%c]*e
    M=(max(Y)+3*b-D)//c+2
    for i in range(e):
        free(i,D+M*c+(e-1-i)*b)
    for _ in range(M*e):
        tile(c)
    counts["tableros"]+=1
    actual=Counter()
    state=[10**6]*(e*b+2)
    for y in range(max(Y),0,-1):
        for i in range(e-1,-1,-1):
            if Y[i]<y:continue
            for x in range((i+1)*b,i*b,-1):
                state[x]=0 if (x,y) in marks else 1+min(state[x],state[x+1])
                actual[state[x]]+=1
    for j,n in actual.items():
        num[j]-=n
        num[j+1]+=2*n
        num[j+2]-=n
    assert all(v==0 for v in num.values())
    counts["celdas"]+=sum(actual.values())

for c in range(2,7):
    for b in range(c+1,2*c+3):
        if b%c==0:continue
        for e in [2,3,4,5]:
            items=[]
            if e>=4:
                items.append((400,[2,2]+[1]*(e-4)))
                t=2
            else:t=0
            for _ in range(e*(e-1)//2-t):
                d=rng.choice([0,1,500,b,c])
                items.append((d,[2]+[1]*(e-2)))
            rng.shuffle(items)
            check(e,b,c,items)
print(sorted(counts.items()))
