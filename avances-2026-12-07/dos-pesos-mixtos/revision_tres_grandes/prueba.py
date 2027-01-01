"""Control geométrico independiente de TGR1 y TGR2, usando los sectores de mi revisión de NGR1. Python 3.10+."""
from collections import Counter
from itertools import permutations,combinations,accumulate
from math import comb
from random import Random
rng=Random(311414)
C=Counter()

def run(bs,u,lists):
    n=len(bs);K=sum(bs)
    X,Y,Z=bs[:3]
    spec=[];first=[];bound=[]
    free=set(range(3,n))
    for t,(d,groups) in enumerate(lists):
        G=next(g for g in groups if 0 in g)
        free.difference_update(G)
        spec.append(d+sum(bs[j] for j in G if j))
        gp=[[i for i in g if i] for g in groups]
        masses=[sum(bs[i] for i in next(g for g in gp if a in g)) for a in (1,2)]
        first.append(1+masses.index(max(masses)))
        bound.append(d+max(masses))
    found=False
    for _ in range(6):
        E=[[] for _ in range(4)]
        for i in sorted(free):E[rng.randrange(4)].append(i)
        options=list(permutations(spec))
        rng.shuffle(options)
        for L in options:
            z=[];o=0
            for i,(d,groups) in enumerate(lists):
                z.append((o+sum(bs[j] for j in E[i]))%u)
                o=z[-1]+L[i]-d
            if all(L[i]+z[i]<=bound[i] or L[i]<=max(Y,Z)+1 for i in range(3)):
                found=True;break
        if found:break
    if not found:
        assert Y-Z<sum(bs[3:])+u-1
        return
    C['permutaciones']+=tuple(spec)!=L
    C['desfases']+=sum(bool(v) for v in z)
    C['casos por primera condición']+=Y-Z>=sum(bs[3:])+u-1
    lim=u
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

    def sector(groups,d,x0,heights):
        m=sum(map(len,groups))
        order=[i for g in groups for i in g]
        ws=[bs[i] for i in order]
        y=H[x0]
        x=x0; i=0
        for g in groups:
            for k,j in enumerate(g):
                h=sum(bs[r] for r in g[k+1:])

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


    pending=set(combinations(range(n),2))
    D=0
    for d,groups in lists:
        D+=d
        for G in groups:
            prod(sum(bs[i] for i in G),d)
            for i,k in enumerate(G):prod(bs[k],sum(bs[a] for a in G[:i]))
            for pair in combinations(sorted(G),2):pending.remove(pair)
    for i,j in sorted(pending):prod(bs[i],bs[j])
    def layer(m):
        nonlocal D
        D+=m*u
        for w in bs:prod(w,u,m)
    def ordinary(src,m):
        for _ in range(m):
            x=X
            for i in src:
                put(x,bs[i],H[x]+u)
                x+=bs[i]
        layer(m)
    def rotate(src,idx):
        i=src[idx]
        start=X+sum(bs[j] for j in src[:idx])
        m=(bs[i]+u-1)//u
        y=H[X];top=y+m*u
        assert set(H[X:])=={y}
        tails=[0]+list(accumulate(bs[j] for j in src[idx+1:]))
        for t in range(m):
            x=X
            for j in src[:idx]:
                S.add((x+bs[j]-1,top-t*u-1))
                x+=bs[j]
            for k in tails:
                if k+t*u:S.add((start+k+t*u-1,top-t*u-1))
        S.add((K-1,top-1))
        H[X:]=[top]*(K-X)
        C['rotaciones']+=1
        C['rotaciones del primero']+=idx==0
        layer(m)
        return src[:idx]+src[idx+1:]+[i]
    def reorder(src,dst):
        if src is None:return
        if src[0]!=dst[0]:
            reorder(src,[src[0],dst[0]]+[a for a in src[1:] if a!=dst[0]])
            src=[src[0],dst[0]]+[a for a in src[1:] if a!=dst[0]]
            src=rotate(src,0)
        for i in dst[1:]:
            if src[-1]!=i:src=rotate(src,src.index(i))
        assert src==dst
    prev=None
    for t,(d,gs) in enumerate(lists):
        groups=[[j for j in g if j] for g in gs if g!=[0]]
        rng.shuffle(groups)
        a=first[t]
        if L[t]+z[t]>bound[t]:
            C['segunda desigualdad']+=1
            assert L[t]<=max(Y,Z)+1
            a=1+(Z>Y)
        A=next(g for g in groups if a in g)
        groups.remove(A)
        A=[a]+[j for j in A if j!=a]
        sections=[[A]]
        if t<2:
            B=next(g for g in groups if 3-a in g)
            groups.remove(B)
            sections.append([[3-a]+[j for j in B if j!=3-a]])
        for G in groups:rng.choice(sections).append(G)
        order=[i for block in sections for g in block for i in g]
        reorder(prev,order)
        prev=order
        ordinary(order,(4*K+4*u+4)//u+1)
        base=H[X]
        for i in E[t]:put(0,X,H[0]+bs[i])
        assert base+z[t]>=H[0] and (base+z[t]-H[0])%u==0
        while H[0]<base+z[t]:put(0,X,H[0]+u)
        put(0,X,H[0]+L[t])
        x=X
        if t<2:
            count=max(comb(sum(map(len,block)),2) for block in sections)+1
            layer(count)
        for block in sections:
            sector(block,d,x,([u]*count if t<2 else None))
            x+=sum(bs[i] for G in block for i in G)
        ordinary(order,(d*0+2*K+u)//u+1)
    ordinary(prev,(4*K+4*u+4)//u+1)
    for i in E[3]:put(0,X,H[0]+bs[i])
    assert (D+K-X-H[0])%u==0
    while H[0]<D+K-X:put(0,X,H[0]+u)
    x=0
    for i in [0]+prev:
        x+=bs[i]
        assert H[x-1]==D+K-x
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



for u in (1,2,4,5,7):
    for n in range(3,9):
        for _ in range(5):
            bs=[rng.randint(u+1,4*u+2) for i in range(3)]+[rng.randint(1,u) for i in range(n-3)]
            if rng.randrange(2):bs[1],bs[2]=max(bs[1:3]),min(bs[1:3])
            lists=[];seen=set()
            for i,j in ((0,1),(0,2),(1,2)):
                d=rng.choice([0,1,2,17,41])
                G=[[i,j],[3-i-j]]
                for k in range(3,n):
                    candidates=[g for g in (G if d else G[:1]) if all((a,k) not in seen for a in g)]
                    if candidates and rng.randrange(4):rng.choice(candidates).append(k)
                    else:G.append([k])
                for g in G:seen.update(combinations(sorted(g),2))
                lists.append((d,G))
            run(bs,u,lists)
for k,v in C.items():print(k,v)
print('Sin discrepancias.')
