"""Control de PAI1–2 por construcción y edades, con los sectores de mi revisión de NGR1. Python 3.10+."""
from collections import Counter
from itertools import combinations,accumulate
from math import comb
from random import Random
rng=Random(30249)
C=Counter()

def run(bs,h,r,u):
    n=len(bs);K=sum(bs)
    B=h-1
    small=list(range(h,n))
    big=list(range(r-1))+[B]+list(range(r-1,B))
    rounds=[(big[:r],False,False)]
    for k in range(r-1,B):
        rounds.append(([k,B],True,False))
        rounds.extend(([j,k],False,j==0) for j in reversed(range(k)))
    R=[[] for _ in rounds];R[0]=big[1:r]
    if r==h:R[0].append(0)
    else:R[rng.randrange(len(R))].append(0)
    for t,(g,_,end) in enumerate(rounds):
        if end:R[t].append(g[1])
    S=set();H=[0]*K
    targets={}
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

    def sector(groups,d,x0,heights,M,G,R):
        m=sum(map(len,groups))
        order=[i for g in groups for i in g]
        ws=[bs[i] for i in order]
        y=H[x0]
        x=x0; i=0
        for g in groups:
            for k,j in enumerate(g):
                h=sum(bs[r] for r in g[k+1:])

                Y=y+d+h+(sum(bs[a] for a in G) if g==M else 0)
                put(x,bs[j],Y)
                for j2 in range(i+len(g)-k,m):
                    Y+=ws[j2]
                    put(x,bs[j],Y)
                    C['tapas']+=1
                for a in ([] if g==M else G)+[a for a in R if a not in G]:
                    Y+=bs[a]
                    put(x,bs[j],Y)
                x+=bs[j];i+=1
        assert all(H[i]>=H[i+1] for i in range(x0,x0+sum(ws)-1))
        if heights is None: return
        ref=y+d+sum(bs[a] for a in R); it=iter(heights)
        for r in range(1,m):
            for j in reversed(range(r)):
                c=next(it)
                ref+=c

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

            C['pasos ordinarios']+=1
        C['sectores']+=1


    D=0
    def charge(m):
        nonlocal D
        D+=m*u
        for w in bs:prod(w,u,m)
    def ordinary(order,m):
        for t in range(m):
            x=0
            for i in order:
                put(x,bs[i],H[x]+u);x+=bs[i]
    def rotate(fixed,src):
        start=sum(bs[j] for j in fixed)
        i=src[0]
        m=(bs[i]+u-1)//u
        y=H[start];top=y+m*u
        assert set(H[start:])=={y}
        tails=[0]+list(accumulate(bs[j] for j in src[1:]))
        ordinary(fixed,m);charge(m)
        for t in range(m):
            for k in tails:
                if k+t*u:S.add((start+k+t*u-1,top-t*u-1))
        S.add((K-1,top-1))
        H[start:]=[top]*(K-start)
        C['rotaciones']+=1
        return src[1:]+src[:1]
    pending=set(combinations(range(n),2))
    ordinary(small+big,1);charge(1)
    for t,(grp,swap,end) in enumerate(rounds):
        if swap:
            k=big.index(B)
            m=(bs[B]+u-1)//u+1
            ordinary(small+big,m);charge(m)
            big=big[:k]+rotate(small+big[:k],big[k:])
            for _ in range(B-k-1):
                big=big[:k+1]+rotate(small+big[:k+1],big[k+1:])
            assert big[k+1]==B
            ordinary(small+big,m);charge(m)
        groups=[grp]+[[i] for i in big if i not in grp]
        d=rng.choice([0,1,2,23,37])
        options=[g for g in groups if set(g)<=set(R[t]) and (d or g==grp)]
        G=rng.choice(options) if options and small else []
        rng.shuffle(small)
        P=[];M=[]
        for i in small:
            if G and all(tuple(sorted((i,j))) in pending for j in M+G) and (not M or rng.randrange(2)):
                M.append(i)
            elif d and P and all(tuple(sorted((i,j))) in pending for j in P[-1]) and rng.randrange(3):
                P[-1].append(i)
            else:P.append([i])
        if M:P.append(M)
        assert bool(M)==bool(G)
        if M:C['mixtos']+=1
        if len(G)==1:C['mixtos de un grande']+=1
        full=[g for g in groups if g!=G]+[p for p in P if p!=M]+([M+G] if G else [])
        for g in full:
            prod(sum(bs[i] for i in g),d)
            for j,i in enumerate(g):prod(bs[i],sum(bs[a] for a in g[:j]))
            for pair in combinations(sorted(g),2):pending.remove(pair)
        small=[i for p in P for i in p]
        ordinary(small+big,1);charge(1)
        D+=d
        m=comb(len(small),2)+1
        if small:sector(P,d,0,[u]*m,M,G,R[t])
        x=sum(bs[i] for i in small)
        for i in big:
            delta=sum(bs[a] for a in grp[grp.index(i)+1:]) if i in grp else 0
            put(x,bs[i],H[x]+d+delta)
            for _ in range(m):put(x,bs[i],H[x]+u)
            x+=bs[i]
        charge(m)
    for i,j in sorted(pending):prod(bs[i],bs[j])
    for j in reversed(range(len(small))):
        x=0
        for i in small[:j]:
            put(x,bs[i],H[x]+bs[small[j]])
            x+=bs[i]
    x=0
    for i in small+big:
        x+=bs[i];assert H[x-1]==D+K-x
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



for h in range(2,8):
    for r in range(2,h+1):
        for u in (1,3,5):
            for ns in (0,2,4):
                b=[rng.randint(u+1,3*u+2) for _ in range(h)]
                b[1:-1]=sorted(b[1:-1],reverse=True)
                run(b+[rng.randint(1,u) for _ in range(ns)],h,r,u)
for k,v in C.items():print(k,v)
print('Sin discrepancias.')
