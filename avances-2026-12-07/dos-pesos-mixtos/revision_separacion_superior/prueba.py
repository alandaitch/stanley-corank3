"""Pilas con separación superior. Python 3.10 o posterior."""
from collections import Counter
from itertools import accumulate, combinations, combinations_with_replacement, product
from random import Random


def mass(w,r):
    return sum(w[i] for i in r)


def covers(w,A,B,g):
    old=list(accumulate([mass(w,r) for r in A],initial=0))
    new=list(accumulate([mass(w,r) for r in B],initial=0))
    assert old[-1]+g==new[-1]
    return all(any(x<=y<=x+g for y in new) for x in old)


def bridge(w,j,A,B,stats):
    g=w[j]
    h=w[j-1]
    def size(r):return mass(w,r)
    def flat(V):return [i for r in V for i in r]
    P=next(r for r in B if j in r)
    D=tuple(i for i in P if i!=j)
    assert not D or D in A
    forced=[r for r in A if size(r)>h+1]
    rev=False
    if forced and size(A[-1])!=max(map(size,A)):
        assert size(A[0])==max(map(size,A))
        A=A[::-1]
        rev=True
    K=sorted((r for r in B if r!=P and size(r)>g+1),key=size,reverse=True)
    stats['pasos']+=1
    stats['desde pesada']+=bool(forced)
    stats['doble extremo']+=bool(K and size(P)>g+1)
    G=[r for r in B if r!=P and r not in K]
    if not K:
        T=G+[P]
        if size(P)<=g+1:T=sorted(B,key=size)
        if not forced:A=[r for r in A if r!=D]+([D] if D else [])
        assert covers(w,A,T,g)
        return (A[::-1],T[::-1]) if rev else (A,T)
    stats['preparaciones']+=1
    O={i:r for r in A for i in r}
    indiv=[r for r in K if all(len(O[i])==1 for i in r)]
    mixed=[r for r in K if r not in indiv]
    stats['mixtas']+=len(mixed)
    stats['mixtas largas']+=sum(len(r)>=3 for r in mixed)
    stats['pesada anterior y mixta']+=bool(mixed and forced)
    def opened(V):
        return [(i,) for r in V for i in sorted(r,key=w.__getitem__,reverse=True)]
    first=(indiv[:1] if K[0] in indiv else []) if mixed else indiv
    last=indiv[len(first):]
    head=opened(first)
    tail=opened(last)
    x=[max(r,key=w.__getitem__) for r in mixed]
    y=[size(r)-w[u] for r,u in zip(mixed,x)]
    assert all(O[u]==(u,) for u in x)
    using={O[i] for i in flat(mixed) if i not in x}
    Q=sorted(using,key=lambda r:(size(r),r))
    placed=desired=0
    assert all(r not in forced for r in Q)
    for u,b in zip(x,y):
        while Q and placed+size(Q[-1])<=desired:
            r=Q.pop()
            placed+=size(r)
            head.append(r)
        assert 0<=desired-placed<=g-b
        stats['atraso positivo']+=desired>placed
        stats['ajuste exacto']+=desired>placed and desired-placed==g-b
        head.append((u,))
        desired+=b
    assert not any(r in forced for r in head+tail)
    end=([D] if D and not forced else [])
    if forced:
        assert set(forced)==set(A[-len(forced):])
        assert sum(map(size,forced))<=sum(map(size,G))+size(D)
    reserve=A[-len(forced):] if forced else end
    rest=[r for r in A if r not in head+tail+reserve]
    # En los casos con extremo fijo verificamos que las desplegables
    # no entren en una franja ocupada por reservas.
    if forced:
        assert not mixed and not last
    A1=head+rest+tail+reserve
    B1=first+mixed+G+last+[P]
    assert sorted(A)==sorted(A1)
    assert sorted(B)==sorted(B1)
    assert covers(w,A1,B1,g)
    assert max(size(B1[0]),size(B1[-1]))==max(map(size,B1))
    if forced:
        assert A1[-len(forced):]==A[-len(forced):]
    return (A1[::-1],B1[::-1]) if rev else (A1,B1)


def needed(W,kind):
    if len(W)<=1:return 1
    if kind==0:return 3*max(W)
    return 2*sum(W)-kind


def partitions(n,maxsize):
    def rec(U):
        if not U:
            yield ()
            return
        for k in range(min(len(U),maxsize)):
            for part in combinations(U[1:],k):
                V=[u for u in U[1:] if u not in part]
                for tail in rec(V):
                    yield ((U[0],)+part,)+tail
    yield from rec(list(range(n)))


def valid(w,r,kind):
    a=[w[i] for i in r]
    return all(v>=needed(a[:j],kind) and (kind or j<2 or j+1==len(a) or v>=3*sum(a[:j])) for j,v in enumerate(a))


def sample(n,b,kind):
    stat=Counter()
    rows=list(partitions(n,n))
    for W in combinations_with_replacement(range(1,b+1),n+1):
        g=W[-1]
        Aset=[sorted(A,key=lambda r:mass(W,r)) for A in rows
              if all(valid(W,r+(n,),kind) for r in A)]
        Bset=[B for B in rows if all(valid(W,r,kind) and (kind or len(r)<3 or W[r[-1]]>=3*sum(W[i] for i in r[:-1])) for r in B)]
        long=[B for B in Bset if any(mass(W,r)>g+1 for r in B)]
        for A in Aset:
            if not long:continue
            for B in long:
                for D in [()]+[r for r in A if r in B and (kind or len(r)==1 or g>=3*sum(W[i] for i in r))
                                  and valid(W,r+(n,),kind)]:
                    R=[r for r in B if r!=D]
                    if any(len(set(r)&set(t))>1 for r in R for t in A):continue
                    bridge(W,n,A,R+[D+(n,)],stat)
    print('local',n,b,kind,sorted(stat.items()),flush=True)



def system(n,kind,R):
    # Geometrías de rectas de varios tamaños. Cada pareja aparece una vez.
    used=set()
    L=[]
    for _ in range(2*n):
        line=tuple(sorted(R.sample(range(n),R.choice([3]*5+[4,5]))))
        pairs=set(combinations(line,2))
        if not (pairs&used):
            L.append(line)
            used.update(pairs)
    w=[]
    F=[]
    for i in range(n):
        lower=w[-1] if w else R.randint(1,10)
        row=[]
        singles=set(range(i))
        for line in L:
            if i not in line:continue
            r=tuple(v for v in line if v<i)
            if len(r)<2:continue
            row.append(r)
            singles.difference_update(r)
            W=[w[v] for v in r]
            if kind==0 and i<line[-1]:lower=max(lower,3*sum(W))
            lower=max(lower,needed(W,kind))
        row.extend((v,) for v in sorted(singles))
        R.shuffle(row)
        F.append(row)
        w.append(lower+R.choice((0,0,0,1,2)))
    for line in L:assert valid(w,line,kind)
    return F,w


def stacks(kind):
    R=Random(320+kind)
    stat=Counter()
    for _ in range(1024):
        F,w=system(R.randint(6,16),kind,R)
        orig=[sorted(a) for a in F]
        for j in range(1,len(w)-1):
            F[j],F[j+1]=bridge(w,j,F[j],F[j+1],stat)
        assert [sorted(a) for a in F]==orig
        for i in range(1,len(w)-1):
            assert covers(w,F[i],F[i+1],w[i])
        final=F[-1]
        assert max(mass(w,final[0]),mass(w,final[-1]))==max(mass(w,r) for r in final)
    print('pilas',kind,sorted(stat.items()),flush=True)


def rows(w,L,kind):
    F=[]
    covered=set()
    for r in L:
        assert valid(w,r,kind)
        T=set(combinations(r,2))
        assert not T & covered
        covered.update(T)
    for i in range(len(w)):
        row=[]
        left=set(range(i))
        for r in L:
            if i not in r:continue
            p=tuple(x for x in r if x<i)
            if len(p)>1:
                left.difference_update(p)
                row.append(p)
        F.append(row+[(v,) for v in sorted(left)])
    return F


def critical():
    w=[1,1,1,2,2,4,4,4,12]
    L=[(0,3,7),(1,4,7),(1,3,5,8),(2,4,6,8)]
    F=rows(w,L,2)
    stat=Counter()
    for i in range(1,len(w)-1):
        F[i],F[i+1]=bridge(w,i,F[i],F[i+1],stat)
    for i in range(1,len(w)-1):assert covers(w,F[i],F[i+1],w[i])
    assert not covers(w,[(5,),(2,),(6,),(0,3),(1,4)],F[8],4)
    print("Críticas",[[mass(w,L) for L in row] for row in F[7:]])


def verified_stack(w,L,reorder):
    F=rows(w,L,3)
    n=sum(w)
    strata=[[mass(w,r) for r in row] for row in F]
    if reorder:
        strata[-2]=[3,1,2]*3+[3,3]
        strata[-1]=[6]*4+[3]
    else:
        strata[-2]=[3,3,2,2,2,3,2,2,2,3]
        strata[-1]=[6,6,3,6,3,6]
    previous=[]
    cells=set()
    for i in range(1,len(w)):
        row=strata[i]
        M=sum(w[:i])
        age=[0]*len(row)
        if not reorder and i==len(w)-1:age[0]=3
        assert sorted(row)==sorted([mass(w,r) for r in F[i]]+[u for u in age if u])
        x=q=0
        here=[]
        for t,(a,d) in enumerate(zip(row,age)):
            p=x+a
            assert p>q and p-d>x
            x,q=p-d,p
            if d:assert (x,q-w[i-1]) in previous
            if t+1<len(row):
                here.append((x,q))
                cells.update(product(range(x),range(M-q),range(n-M-w[i],n-M)))
        assert x==q==M
        assert all(any(r<=x and q<=s+w[i-1] for x,q in here) for r,s in previous)
        previous=here
    for x,y,z in cells:
        inc=((x+1,y,z),(x,y+1,z),(x,y,z+1))
        dec=((x-1,y,z),(x,y-1,z),(x,y,z-1))
        assert all(v in cells for v in dec if min(v)>=0)
        assert x+y+z==n-3 or any(v in cells for v in inc)
    P=Counter(map(sum,cells))
    for _ in range(3):
        P.subtract({k+1:v for k,v in P.items()})
    J=set(L)
    J.update((i,j) for i,j in combinations(range(len(w)),2)
             if not any(i in H and j in H for H in L))
    target=Counter({0:1})
    target.subtract(n-mass(w,r) for r in J)
    for i,u in enumerate(w):
        target[n-u]+=sum(i in r for r in J)-1
    target[n]=-sum(target.values())
    assert target==P
    return len(cells)


def obstruction():
    w=[1]*4+[2]*4+[3]*5+[9]
    L=[(i,i+4,i+8,13) for i in range(4)]+[(0,1,12),(2,3,12)]
    A,B=rows(w,L,3)[-2:]
    assert sorted(mass(w,r) for r in A)==[2]*6+[3]*4
    assert sorted(mass(w,r) for r in B)==[3]+[6]*4
    total=0
    for X in combinations(range(10),4):
        u=list(accumulate([3 if i in X else 2 for i in range(10)],initial=0))
        for j in range(5):
            v=set(accumulate([3 if i==j else 6 for i in range(5)],initial=0))
            assert any(not (v&set(range(t,t+4))) for t in u)
            total+=1
    print("Relajación con tres",total,"órdenes, todos imposibles")
    a=verified_stack(w,L,False)
    perm=list(range(8))+[12,8,9,10,11,13]
    L2=[tuple(sorted(perm.index(i) for i in r)) for r in L]
    assert a==verified_stack(w,L2,True)
    print("Reparaciones con herencia y por empate",a,"monomios en cada una")


if __name__=='__main__':
    critical()
    obstruction()
    for kind in (0,1,2):
        sample(5,6,kind)
        stacks(kind)
