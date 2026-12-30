"""DBCO1. Porciones de prueba adaptadas de mi revisión de IAL1."""
from collections import Counter
from itertools import combinations,accumulate
from math import gcd
from random import Random
rng=Random(3919)
counts=Counter()

def check(c,x,y,m,n,items):
    B=[x]*m+[y]*n
    X=list(accumulate(B))
    e=m+n
    Y=[0]*e
    marks=set()
    num=Counter()

    def new(i,t,charge=False):
        if not t:return
        Y[i]+=t
        marks.add((X[i],Y[i]))
        if charge:
            num[0]+=1
            num[t]-=1
            num[B[i]]-=1
            num[t+B[i]]+=1

    def fill(i,h):
        assert Y[i]<=h and (h-Y[i])%c==0
        while Y[i]<h:new(i,c)

    def layer(i,h):return h+(Y[i]-h)%c
    def labels():return [(Y[i]+X[i])%c for i in range(e)]
    def permute(i,vertical):
        j=i+1
        b=B[i]
        assert B[j]==b
        r=labels()
        s=(r[i]-r[j])%c
        if vertical:
            assert j in (m-1,e-1)
            r[i],r[j]=(r[j]-b)%c,(r[i]+b)%c
        else:
            r[i],r[j]=r[j],r[i]
        if r==labels():return
        if j==m-1:
            adjust(m,(X[m]+Y[j])%c)
            r[m:]=labels()[m:]
            assert (Y[m]-Y[j])%c==0
            counts['cruce']+=1
        T=layer(j,max(Y)+3*y)
        fill(j,T)
        fill(i,T+b+s-c)
        if vertical:
            top=b+s
            for p in range(top-c,0,-c):
                marks.add((X[i]+p,T+top-p))
            new(j,top)
            Y[i]=T+top-top%c
            counts['diagonales']+=1
        else:
            v=(s-b)%c
            assert not v or j in (m-1,e-1)
            new(i,T+b+c-Y[i])
            new(j,b+v)
            for p in range(s,b,c):marks.add((X[i]+p,T+b))
            counts['etiquetas']+=1
        assert labels()==r

    def adjust(i,w):
        for _ in range(c):
            if labels()[i]==w:return
            if i+1 in (m-1,e-1):
                permute(i,False)
                permute(i,True)
            else:
                adjust(i+1,(labels()[i]-B[i])%c)
                permute(i,False)
        assert labels()[i]==w

    def reorder(target):
        for i in range(e):
            if i+1 not in (m,e):adjust(i,(target[i]+X[i])%c)
        assert all((Y[i]-target[i])%c==0 for i in range(e))

    D=x+3
    for i in range(e):new(i,D,True)
    items.sort(key=lambda pair: int(not any(a==m for a,b in pair[1])))
    for d,groups in items:
        highs=lambda a,b:[x*t+b*y for t in reversed(range(a))]
        lows=lambda b:[y*t for t in reversed(range(b))]
        i,j=max((p for p in groups if p[0]),key=lambda p:highs(*p)[0])
        J=max(b for a,b in groups)
        first=sorted(t for g in groups for t in highs(*g))
        for val in highs(i,j):first.remove(val)
        second=sorted(t for a,b in groups for t in lows(b))
        for val in lows(J):second.remove(val)
        H=first+highs(i,j)+lows(J)+second
        assert len(H)==e
        r=0 if i==m else D if j==J==n else rng.randrange(c)
        r2=D if J==n else r if j==J else rng.randrange(c)
        if i==m:r=D
        if j==J:r2=r
        target=[r]*m+[r2]*n
        if i<m:target[0]+=sum(Y[:m])-m*r
        if J<n:target[-1]+=sum(Y[m:])-n*r2
        reorder(target)
        D+=d
        T=max(Y)+3*y
        for i in reversed(range(e)):
            T=layer(i,T)
            fill(i,T)
            new(i,d+H[i],True)
        assert sorted(X[i]+Y[i] for i in range(e))==[X[i]+Y[i] for i in range(e)]
        counts['listas']+=1
    F=[D+X[-1]-u for u in X]
    reorder(F)
    M=(max(Y)+3*y-D)//c+2
    for i in range(e):
        fill(i,F[i]+M*c)
        for _ in range(M):
            num[0]+=1
            num[c]-=1
            num[B[i]]-=1
            num[c+B[i]]+=1
    counts['tableros']+=1
    actual=Counter()
    state=[10**6]*(X[-1]+2)
    for t in range(max(Y),0,-1):
        for i in range(e-1,-1,-1):
            if Y[i]<t:continue
            for z in range(X[i],X[i]-B[i],-1):
                state[z]=0 if (z,t) in marks else 1+min(state[z],state[z+1])
                actual[state[z]]+=1
    for j,s in actual.items():
        num[j]-=s
        num[j+1]+=2*s
        num[j+2]-=s
    assert all(v==0 for v in num.values())
    counts["celdas"]+=sum(actual.values())

for c in range(1,5):
    x=c+1;y=next(t for t in range(x+2,x+c+4) if gcd(t,c)==1)
    for m,n in [(2,2),(3,2),(2,3),(3,3)]:
        for mode in range(4):
            items=[]
            pairs=set(combinations(range(m+n),2))
            def use(G):
                allgroups=G+[[i] for i in range(m+n) if all(i not in p for p in G)]
                for g in G:
                    for pair in combinations(g,2):pairs.remove(pair)
                Gpairs=[(sum(i<m for i in g),sum(i>=m for i in g)) for g in allgroups]
                items.append((rng.choice([0,1,x,y,367]),Gpairs))
            if mode==1:use([list(range(m)),list(range(m,m+n))])
            if mode==2:use([list(range(m+1))])
            if mode==3:use([[0]+list(range(m,m+n))])
            while pairs:use([min(pairs)])
            rng.shuffle(items)
            check(c,x,y,m,n,items)
print(dict(counts))
