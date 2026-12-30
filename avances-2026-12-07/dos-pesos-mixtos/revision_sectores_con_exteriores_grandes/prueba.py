"""Control geométrico independiente de SEG1, adaptado de la revisión de TEG1 con apilados completos. Python 3.10+."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

rng=Random(30719)
C=Counter()

def run(bs,lists,lim,closing):
    n=len(bs); K=sum(bs)
    assert max(bs)==bs[0]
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
    def rotate(order,end):
        assert len(set(H))==1
        assert order[0]==end[0]==0
        tot=0
        order=order.copy()
        for p in end[1:]:
            i=order.index(p)
            if i==len(order)-1: continue
            Y=bs[p]; blocks=[]
            while sum(blocks)<Y:
                blocks.append(height())
            tot+=len(blocks)
            B=sum(blocks)
            t=H[0]+B-1
            S.add((K-1,t))
            for d in blocks:
                x=0
                for j in order[:i]:
                    x+=bs[j]
                    S.add((x-1,t))
                s=H[0]+B-1-t
                x+=s
                if s: S.add((x-1,t))
                for j in order[i+1:]:
                    x+=bs[j]
                    S.add((x-1,t))
                t-=d
                for w in bs: prod(w,d)
            order.append(order.pop(i))
            H[:]=[a+B for a in H]
            C['rotaciones']+=1
        assert order==end and tot<=sum((x+lim-1)//lim for x in bs[1:])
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
    order=[i for group in lists[0][1] for g in group for i in g]
    ordinary([bs[i] for i in order],1)
    for d,sectors in lists:
        new=[i for group in sectors for g in group for i in g]
        assert sorted(new)==list(range(n))
        if order!=new: rotate(order,new)
        order=new
        ordinary([bs[i] for i in order],height())
        N=max(comb(sum(map(len,group)),2) for group in sectors)
        heights=[height() for _ in range(N)]
        x=0
        for group in sectors:
            sector(group,d,x,heights)
            x+=sum(bs[i] for g in group for i in g)
        assert x==K
        ordinary([bs[i] for i in order],height())
        C['listas previas']+=1
    d,groups=closing
    new=[i for g in groups for i in g]
    rotate(order,new)
    sector(groups,d,0,None)
    for i,j in combinations(range(n),2):
        prod(bs[i],bs[j])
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
    for z in range(n):
        for lim in (1,2,4):
            bs=sorted([rng.randint(lim+1,12) for i in range(z)]+[rng.randint(1,lim) for i in range(z,n)],reverse=True)
            if z:bs[0]+=9
            def blocks(xs):
                groups=[]
                while xs:
                    size=rng.choice([1,2,3])
                    groups.append(xs[:size])
                    xs=xs[size:]
                return groups
            stages=[]
            for d in (0,1,21):
                anchors=list(range(1,max(z,1)))
                rng.shuffle(anchors); anchors.insert(0,0)
                others=list(range(max(z,1),n)); rng.shuffle(others)
                sectors=[[p] for p in anchors]
                for j in others: rng.choice(sectors).append(j)
                groups=[blocks(xs) for xs in sectors]
                if all(len(g)==1 for group in groups for g in group):
                    idx=next(i for i,f in enumerate(sectors) if len(f)>1)
                    groups[idx]=[sectors[idx]]
                stages.append((d,groups))
            xs=list(range(1,n)); rng.shuffle(xs)
            closing=([0,0,3][(z+lim)%3],blocks([0]+xs))
            if z%3==0: closing=(0,[[i] for i in [0]+xs])
            elif closing[0]==0: closing=(0,[[0]+xs])
            run(bs,stages,lim,closing)
for k,v in C.items():print(k,v)
print('Sin discrepancias.')
