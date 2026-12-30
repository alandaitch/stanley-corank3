"""Control geométrico independiente de ODP, adaptado de mi revisión de SEG con apilados completos. Python 3.10+."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

rng=Random(30719)
C=Counter()

def run(bs,L,lim,mode):
    n=len(bs); K=sum(bs)
    assert mode==1 or max(bs)==bs[0]
    b=min([w for w in bs if w>lim] or [lim+1])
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
        return rng.choice([lim,b])
    def sector(groups,d,x0,heights):
        m=sum(map(len,groups))
        order=[i for g in groups for i in g]
        ws=[bs[i] for i in order]
        y=H[x0]
        x=x0; i=0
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
        assert all(H[i]>=H[i+1] for i in range(x0,x0+sum(ws)-1))
        if heights is None: return
        ref=y+d; it=iter(heights)
        for r in range(1,m):
            for j in reversed(range(r)):
                c=next(it)
                ref+=c
                for w in ws:
                    prod(w,c)
                positions=ws[:j]+[ws[j]+ws[r]]+ws[j+1:r]+ws[r+1:]
                x=x0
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
                assert all(H[i]>=H[i+1] for i in range(x0,x0+sum(ws)-1))
                C['intercambios']+=1
        assert set(H[x0:x0+sum(ws)])=={ref}
        for c in it:
            x=x0
            for w in ws:
                put(x,w,H[x]+c)
                x+=w
                prod(w,c)
            C['pasos ordinarios']+=1
        C['sectores']+=1
    def change(i,d,j):
        x=0
        for k,w in enumerate(bs[:L-1]):
            put(x,w,H[x]+d+(bs[j] if k==i else 0))
            prod(w,d+(bs[j] if k==i else 0))
            x+=w
    if mode==2:
        ordinary(bs,lim)
        groups=[[i] for i in range(L-1,n)]
        for j in range(1,L):
            for i in reversed(range(j)):
                x=sum(bs[:L-1])
                if rng.randrange(3)==0:
                    change(i,0,j)
                    C["pasos sin base"]+=1
                    continue
                d=rng.choice([1,2,43])
                p0=height()
                for k,w in enumerate(bs[:L-1]):
                    z=sum(bs[:k]);put(z,w,H[z]+p0);prod(w,p0)
                other=list(range(L,n));rng.shuffle(other)
                groups=[[L-1]]
                k=0
                while k<len(other):
                    s=rng.randint(1,3);groups.append(other[k:k+s]);k+=s
                widths=[bs[k] for g in groups for k in g]
                z=x
                for w in widths:
                    put(z,w,H[z]+p0)
                    z+=w;prod(w,p0)
                change(i,d,j)
                heights=[height() for _ in range(comb(len(widths),2))]
                sector(groups,d,x,heights)
                for a in heights:change(-1,a,j)
                p1=height()
                change(-1,p1,j)
                z=x
                for w in widths:
                    put(z,w,H[z]+p1)
                    z+=w;prod(w,p1)
                C["pasos con base"]+=1
        ws=bs[:L-1]+[bs[i] for g in groups for i in g]
        for j in reversed(range(L,n)):
            x=0
            for w in ws[:j]:
                put(x,w,H[x]+ws[j])
                prod(w,ws[j]); x+=w
    else:
        if mode==0: ordinary(bs,rng.randint(1,5))
        for j in range(1+mode,n):
            pairs=[[i] for i in reversed(range(mode*2,j))]
            if mode:
                if bs[j]>bs[1]: pairs.append([0,1])
                else:pairs.extend([[0],[1]])
            for block in pairs:
                d=0 if len(block)==2 or (mode and (bs[block[0]]>bs[1] or bs[j]>bs[1])) else rng.choice([0,1,3,7])
                x=0
                for k,w in enumerate(bs):
                    u=d+(bs[j] if k in block else 0)
                    put(x,w,H[x]+u)
                    x+=w
                    if k!=block[0] and not (d and k==j):prod(w,d)
                prod(bs[block[0]]+bs[j],d)
                for i in block:prod(bs[i],bs[j])
                rows=[H[sum(bs[:k])] for k in range(n)]
                assert all(0<=rows[k]-rows[k+1]<=bs[k+1] for k in range(n-1))
                C['pasos en ODP1']+=1
                if len(block)==2:C['simultáneos']+=1
        ws=bs
    # Distancias a marcas calculadas desde todas las celdas.
    exact=Counter()
    high=10**9
    ages=[high]*(1+max(H))
    for i in reversed(range(K)):
        for j in reversed(range(H[i])):
            if (i,j) in S:ages[j]=0
            else:ages[j]=1+min(ages[j],ages[j+1])
            if (i,j) in targets: assert ages[j]==targets[i,j]
            exact[ages[j]]+=1
    assert exact==q
    C['tableros']+=1
    C['celdas']+=sum(H)

for n in range(3,10):
    for t in range(20):
        bs=sorted([rng.randint(1,20) for i in range(n)],reverse=True)
        run(bs,n,1,0)
        u=rng.randint(1,12)
        run([rng.randint(1,u),u]+bs[2:],n,1,1)
    for L in range(2,n+1):
        for c in (1,3,6):
            b1=sorted((rng.randint(c+1,c+10) for i in range(L)),reverse=True)
            b2=sorted((rng.randint(1,c) for i in range(n-L)),reverse=True)
            run(b1+b2,L,c,2)
for k,v in C.items():print(k,v)
print("Sin discrepancias.")
