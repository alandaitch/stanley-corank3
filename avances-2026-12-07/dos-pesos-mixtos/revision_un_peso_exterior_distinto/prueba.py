"""Comprobación independiente de UPED1, basado en el control propio de IAL1. Columnas asíncronas, filas desde uno."""
from collections import Counter
from itertools import combinations
from random import Random
rng=Random(27)
counts=Counter()
def check(e,a,b,c,items):
    X=[a+b*i for i in range(e)]
    Y=[0]*e
    D=0
    marks=set()
    num=Counter()
    def height(i,t):
        Y[i]+=t
        if t:
            marks.add((X[i],Y[i]))
    def tile(t,b):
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
            tile(d,a if i==0 else b)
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
        x=X[i]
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

    for d,groups in items:
        h=groups[0]-1
        assert sum(groups)==e
        for k,size in enumerate(groups):
            weights=([a] if not k else [])+[b]*(size-(k==0))+([d] if d else [])
            num[0]+=len(weights)-1
            num[sum(weights)]+=1
            for w in weights:num[w]-=1
        if h==e-1:
            assert len(set(Y))==1
            counts["h=m"]+=1
        else:
            if h:counts["0<h<m"]+=1
            for i in range(1,h+1):
                adjust(i,(Y[0]+b*(i+1))%c)
        assert all((Y[0]-y)%c==0 for y in Y[:h+1])
        entries=list(reversed(range(h+1)))+sorted(v for t in groups[1:] for v in range(t))
        T=ceiling(0,max(Y)+3*b+e*c)
        D+=d
        for i,v in enumerate(entries):
            T-=(T-Y[i])%c
            free(i,T)
            height(i,d+b*v)

    for i in range(1,e-1):
        adjust(i,(D+e*b)%c)
    assert labels()==[(D+e*b)%c]*e
    M=(max(Y)+3*b-D)//c+2
    for i in range(e):
        free(i,D+M*c+(e-1-i)*b)
    for _ in range(M):
        for i in range(e):tile(c,a if i==0 else b)
    counts["tableros"]+=1
    actual=Counter()
    state=[10**9]*(X[-1]+2)
    for y in range(max(Y),0,-1):
        for i in range(e-1,-1,-1):
            if Y[i]<y:continue
            for x in range(X[i],X[i]-(a if i==0 else b),-1):
                state[x]=0 if (x,y) in marks else 1+min(state[x],state[x+1])
                actual[state[x]]+=1
    for j,n in actual.items():
        num[j]-=n
        num[j+1]+=2*n
        num[j+2]-=n
    assert all(v==0 for v in num.values())
    counts["celdas"]+=sum(actual.values())

for c in range(2,6):
    for b in [c,c+1,c+2]:
        for e in [2,3,4,5,6]:
            for a in [1,4*b+3]:
                if e==2 or rng.randrange(5)==0:
                    L=[(97,[e])]
                else:
                    n=rng.randint(2,e-1)
                    L=[(rng.choice([0,3,701]),[n]+[1]*(e-n))]
                    for i in range(n,e):
                        for j in range(i):
                            sizes=[1]*(e-1)
                            sizes[int(j!=0)]=2
                            L.append((rng.choice([0,1,7]),sizes))
                    rng.shuffle(L)
                check(e,a,b,c,L)
print(sorted(counts.items()))
