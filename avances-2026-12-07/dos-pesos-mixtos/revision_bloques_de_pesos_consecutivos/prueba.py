"""BPCX1 y BPCX2. Adaptación de mi revisión de DBCO1."""
from collections import Counter
from itertools import combinations,accumulate
from math import gcd
from random import Random
rng=Random(3919)
counts=Counter()

def check(c,blocks,items):
    B=[s for s,t in blocks for _ in range(t)]
    limits=list(accumulate(t for s,t in blocks))
    ends={p-1 for p in limits}
    X=list(accumulate(B))
    e=len(B)
    x=min(B);y=max(B)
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
            assert j in ends
            r[i],r[j]=(r[j]-b)%c,(r[i]+b)%c
        else:
            r[i],r[j]=r[j],r[i]
        if r==labels():return
        if j in ends and j+1<e:
            m=j+1
            t=c-(Y[j]-D)%gcd(c,B[m])
            assert t+B[m]>=b+c-gcd(c,b)
            adjust(m,(X[m]+Y[j]+t)%c)
            r[m:]=labels()[m:]
            assert (Y[m]-Y[j]-t)%c==0
            if t!=c:counts['resto']+=1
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
            assert not v or j in ends
            new(i,T+b+c-Y[i])
            new(j,b+v)
            for p in range(s,b,c):marks.add((X[i]+p,T+b))
            counts['etiquetas']+=1
        assert labels()==r

    def adjust(i,w):
        for _ in range(c):
            if labels()[i]==w:return
            if i+1 in ends:
                permute(i,False)
                permute(i,True)
            else:
                adjust(i+1,(labels()[i]-B[i])%c)
                permute(i,False)
        assert labels()[i]==w

    def reorder(target):
        for i in range(e):
            if i+1 not in limits:adjust(i,(target[i]+X[i])%c)
        assert all((Y[i]-target[i])%c==0 for i in range(e))

    D=x+3
    for i in range(e):new(i,D,True)
    m=limits[0]
    n=e-m
    if B[0]<B[-1]:
        items.sort(key=lambda pair: int(not any(a==m for a,b in pair[1])))
    for d,groups in items:
        if B[0]<B[-1]:
            highs=lambda a,b:[x*t+b*y for t in reversed(range(a))]
            lows=lambda b:[y*t for t in reversed(range(b))]
            i,j=max((p for p in groups if p[0]),key=lambda p:highs(*p)[0])
            J=max(b for a,b in groups)
            first=sorted(t for g in groups for t in highs(*g))
            for val in highs(i,j):first.remove(val)
            second=sorted(t for a,b in groups for t in lows(b))
            for val in lows(J):second.remove(val)
            H=first+highs(i,j)+lows(J)+second
            target=[D]*e
            if i<m:target[0]+=sum(Y[:m])-m*D
            if J<n:target[-1]+=sum(Y[m:])-n*D
        else:
            H=[];target=[]
            for u,(p,h) in enumerate(blocks):
                idx=len(H)
                nr=sum(B[i]==B[j]==p for i,j in groups)
                A=[B[j] for i,j in groups if B[i]==p>B[j]]
                H.extend([p,0]*nr+sorted(A+[0]*(h-2*nr-len(A))))
                U=[D]*h
                if idx and H[idx]<H[idx-1]:
                    assert nr==0
                    U[0]=target[-1]
                    counts['frontera']+=1
                rem=(sum(Y[idx:idx+h])-sum(U))%c
                if 2*nr==h:
                    g=gcd(c,p)
                    t=next(t for t in range(0,c,g) if (2*t-rem)%c==0)
                    U[-1]+=t;U[-2]+=t
                    counts['internas']+=1
                else:U[-1]+=rem
                target.extend(U)
        assert len(H)==e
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


for c,x,y in [(4,6,8),(6,9,12),(6,8,10),(6,7,9),(9,12,15),(5,6,10),(2,4,6)]:
    g=gcd(c,x);h=gcd(c,y)
    assert y%g==0 and y-x>=h-g
    for m,n in [(2,2),(3,2),(2,3)]:
        for mode in range(3):
            items=[]
            pairs=set(combinations(range(m+n),2))
            def use(G):
                allgroups=G+[[i] for i in range(m+n) if all(i not in p for p in G)]
                for g in G:
                    for pair in combinations(g,2):pairs.remove(pair)
                Gpairs=[(sum(i<m for i in g),sum(i>=m for i in g)) for g in allgroups]
                items.append((rng.choice([0,1,x,y,67]),Gpairs))
            if mode==1:use([list(range(m)),list(range(m,m+n))])
            if mode==2:use([[0]+list(range(m,m+n))])
            while pairs:use([min(pairs)])
            rng.shuffle(items)
            check(c,[(x,m),(y,n)],items)
print('BPCX1',dict(counts),flush=True)
counts.clear()
for c,g,k in [(5,1,3),(10,2,3),(5,1,4),(6,2,2)]:
    blocks=[(c+(k-i)*g,2) for i in range(k)]
    pairs=set(combinations(range(2*k),2))
    L=[]
    while pairs:
        terms=[]
        free=set(range(2*k))
        for i,j in sorted(pairs):
            if i in free and j in free:
                terms.append((i,j));pairs.remove((i,j))
                free-={i,j}
        L.append((rng.choice([0,1,43]),terms))
    rng.shuffle(L)
    check(c,blocks,L)
print('BPCX2',dict(counts))
