"""Control geométrico independiente de TEG1 con apilados completos. Python 3.10+."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

rng=Random(30719)
C=Counter()

def run(bs,lists,tall):
    n=len(bs); K=sum(bs)
    assert max(bs)==bs[0]
    b=max(bs[1:])
    H=[0]*K
    targets={}
    S=set()
    q=Counter()
    def put(x,dx,Y):
        assert all(h<=Y for h in H[x:x+dx])
        if H[x+dx-1]==Y:
            assert all(h==Y for h in H[x:x+dx])
            return
        S.add((x+dx-1,Y-1))
        val=x+dx+Y-2
        for i in range(x,x+dx):
            for j in range(H[i],Y):
                targets[i,j]=val-i-j
            H[i]=Y
    def prod(w,h,sign=1):
        for i in range(w):
            for j in range(h):
                q[i+j]+=sign
    def ordinary(ws,c):
        x=0
        assert len(set(H))==1
        for w in ws:
            put(x,w,H[x]+c)
            prod(w,c)
            x+=w
    def height():
        return b+rng.randrange(3) if tall else b
    ordinary(bs,1)
    for d,groups in lists:
        assert sorted(i for g in groups for i in g)==list(range(n))
        assert all(len(g)>1 or g==[0] or not any(len(f)>1 for f in groups[i+1:]) for i,g in enumerate(groups))
        assert groups[0][0]==0
        u=sum(len(g) for g in groups if len(g)>=2)
        p=sum(comb(len(g),2) for g in groups)
        m=u+int(groups[0]==[0])
        assert comb(m,2)<=n*p
        order=[i for g in groups for i in g]
        ws=[bs[i] for i in order]
        ordinary(ws,height())
        y=H[0]
        x=i=0
        for g in groups:
            prod(sum(bs[j] for j in g),d)
            for a,f in combinations(g,2):
                prod(bs[a],bs[f],-1)
            for k,j in enumerate(g):
                h=sum(bs[r] for r in g[k+1:])
                prod(bs[j],h)
                Y=y+d+h
                put(x,bs[j],Y)
                for j2 in range(i+len(g)-k,m):
                    Y+=ws[j2]
                    put(x,bs[j],Y)
                    C['tapas']+=1
                x+=bs[j];i+=1
        assert all(H[i]>=H[i+1] for i in range(K-1))
        ref=y+d
        for r in range(1,m):
            for j in reversed(range(r)):
                c=height()
                ref+=c
                for w in ws:
                    prod(w,c)
                positions=ws[:j]+[ws[j]+ws[r]]+ws[j+1:r]+ws[r+1:]
                x=0
                for l,w in enumerate(positions):
                    new=H[x+w-1]+c
                    old=H[x:x+w]
                    if l==j:
                        assert old[:ws[j]]==[new-c+ws[r]]*ws[j]
                        assert old[ws[j]:]==[new-c]*ws[r]
                    else:
                        assert min(old)==max(old)
                    put(x,w,new)
                    x+=w
                assert all(H[i]>=H[i+1] for i in range(K-1))
                C['intercambios']+=1
        assert set(H)=={ref}
        ordinary(ws,height())
        C['listas']+=1
    # Escalera superior de todas las parejas.
    y=H[0]
    for r in reversed(range(1,n)):
        x=0
        for w in ws[:r]:
            put(x,w,H[x]+ws[r])
            prod(w,ws[r])
            x+=w
    assert len(targets)==sum(H)
    # Distancias a marcas calculadas desde todas las celdas.
    exact=Counter()
    high=10**9
    ages=[high]*(1+max(H))
    for i in reversed(range(K)):
        for j in reversed(range(H[i])):
            if (i,j) in S:ages[j]=0
            else:ages[j]=1+min(ages[j],ages[j+1])
            assert ages[j]==targets[i,j]
            exact[ages[j]]+=1
    assert exact==q
    C['tableros']+=1
    C['celdas']+=sum(H)

for n in range(2,10):
    for t in range(18):
        b=1+t%5
        bs=[b if t%3==0 else b+2+7*(t%4),b]+[rng.randint(1,b) for _ in range(n-2)]
        lists=[]
        for f in range(1+t%3):
            L=list(range(1,n))
            rng.shuffle(L)
            if n>=4 and f==1:
                # Recta libre, sin el punto de mayor peso.
                groups=[[0],L[:3]]+[[x] for x in L[3:]]
                d=0
            elif f==2:
                groups=[[0]+L]
                d=0 if n>=3 else 1
            else:
                groups=[[0,L[0]]]
                k=1
                while k<len(L):
                    step=rng.choice([2,3])
                    groups.append(L[k:k+step]);k+=step
                d=1+t%9
            lists.append((d,groups))
        run(bs,lists,t%2)
for x,y in C.items(): print(x,y)
print('Sin discrepancias.')
