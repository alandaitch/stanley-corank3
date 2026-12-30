"""Control original de NGR1, con el tramo de mi revisión de ODP2. Python 3.10+."""
from collections import Counter
from itertools import combinations, accumulate
from math import comb,gcd
from random import Random
rng=Random(30847)
C=Counter()

def run(bs,L,choices,lists):
    n=len(bs); K=sum(bs)
    u,v=choices
    if u==v:
        def bez(a):
            assert a%u==0
            return a//u,0
    else:
        def bez(a):
            i=next(i for i in range(-v,v+1) if (a-u*i)%v==0) if a else 0
            return i,(a-u*i)//v
    accts=[]
    for d,groups in lists:
        vals=[0]*n
        for G in groups:
            big=sorted(i for i in G if i<L)
            for i in big[:-1]:vals[i]=sum(bs[j] for j in G if j>i)
        accts.append(list(map(bez,vals)))
    P=comb(n,2)
    B=max(abs(x) for row in accts for pair in row for x in pair)
    n0=B+P+2; r=P*B+1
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

    def band(order,c):
        x=0
        assert len(set(H))==1
        for i in order:
            put(x,bs[i],H[x]+c); x+=bs[i]
            prod(bs[i],c)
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

    def reorder(src,dst):
        if src is None or src==dst:return
        assert src[0]==dst[0]==0
        for i in dst[1:]:
            if src[-1]==i:continue
            j=src.index(i)
            start=sum(bs[a] for a in src[:j])
            m=(bs[i]+u-1)//u; y=H[0];top=y+m*u
            assert set(H)=={y}
            tails=[0]+list(accumulate(bs[a] for a in src[j+1:]))
            for t in range(m):
                x=0
                for a in src[:j]:
                    S.add((x+bs[a]-1,top-t*u-1));x+=bs[a]
                for k in tails:
                    if k+t*u:S.add((start+k+t*u-1,top-t*u-1))
                for w in bs:prod(w,u)
            S.add((K-1,top-1));H[:]=[top]*K
            C['rotaciones']+=1
            src=src[:j]+src[j+1:]+[i]
        assert src==dst
    pending=set(combinations(range(n),2))
    D=0
    old=None
    for row,(d,groups) in zip(accts,lists):
        D+=d
        sectors=[];smallgroups=[]
        for G in groups:
            prod(sum(bs[a] for a in G),d)
            for j,i in enumerate(G):prod(bs[i],sum(bs[a] for a in G[:j]))
            big=sorted(i for i in G if i<L)
            small=[i for i in G if i>=L]
            if big:
                sectors.append((big[:-1],[[big[-1]]+small]))
                for i in big[:-1]:
                    for j in G:
                        if j>i:pending.remove((i,j))
            else:smallgroups.append(small)
        rng.shuffle(sectors)
        sectors.sort(key=lambda g:0 if 0 in g[0]+g[1][0] else 1)
        for G in smallgroups:rng.choice(sectors)[1].append(G)
        order=[i for A,Z in sectors for G in [A]+Z for i in G]
        reorder(old,order)
        old=order
        assert order[0]==0
        band(order,u)
        for w in bs:
            for c in choices:prod(w,c,n0)
        x=0
        for A,Z in sectors:
            for i in A:
                a=sum(c*m for c,m in zip(choices,row[i]))
                put(x,bs[i],H[x]+d+a)
                i0,i1=row[i]
                hlist=[u]*(n0-i0-1)+[v]*(n0-i1)
                rng.shuffle(hlist)
                for c in hlist+[u]:put(x,bs[i],H[x]+c)
                x+=bs[i];C['activos']+=1
                if i0<0 or i1<0:C['activos con deuda']+=1
            sector(Z,d,x,[u]*(n0-1)+[v]*n0+[u])
            x+=sum(bs[i] for G in Z for i in G)
        assert len(set(H))==1
        C['listas']+=1
    reorder(old,list(range(n)))
    x=0
    for w in bs:
        for c in choices:prod(w,c,r)
    base=H[0]
    for i,w in enumerate(bs):
        i0=r+sum(row[i][0] for row in accts)
        i1=r+sum(row[i][1] for row in accts)
        assert min(i0,i1)>0
        for c in [u]*i0+[v]*i1:put(x,w,H[x]+c)
        for j in reversed(range(i+1,n)):
            if (i,j) in pending:put(x,w,H[x]+bs[j])
        assert H[x]==base+(u+v)*r+sum(bs[i+1:])
        x+=w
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


for n in range(2,8):
    for L in range(1,n+1):
        for u,v in [(2,3),(2,4),(1,1)]:
            m=gcd(u,v)
            bs=[v+rng.randrange(3)*m for _ in range(L)]+[m*rng.randint(1,u//m) for _ in range(n-L)]
            if L>1:bs[0]+=rng.randrange(3)
            rem=set(combinations(range(n),2))
            lists=[]
            for k in range(4):
                free=list(range(n));rng.shuffle(free)
                d=rng.choice([0,1,17,2])
                groups=[]
                while free:
                    G=[free.pop()]
                    for j in free.copy():
                        if all(tuple(sorted((i,j))) in rem for i in G) and (not groups or d) and rng.randrange(4):
                            G.append(j);free.remove(j)
                    for pair in combinations(sorted(G),2):rem.remove(pair)
                    groups.append(G)
                if max(map(len,groups))>1:lists.append((d,groups))
            for a,b in sorted(rem):
                lists.append((0,[[a,b]]+[[i] for i in range(n) if i not in (a,b)]))
            run(bs,L,[u,v],lists)
for k,v in C.items():print(k,v)
print("Sin discrepancias.")
