"""Órdenes locales, repartos exactos y cortes de puertos. Python 3.10 o posterior."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from functools import cache

C=range(4)
adjacent=[(i,(i+1)%4) for i in C]


def compatible(L):
    for i,j,k in combinations(range(len(L)),3):
        for x,y,z in product(L[i],L[j],L[k]):
            if len({x,y,z})==3 and (y-x)%4>(z-x)%4:
                return False
    return True


def local():
    for L in permutations([(0,2),(1,),(3,)]):
        assert not compatible(L)
    for L in permutations([(0,1),(0,1),(2,)]):
        assert not compatible(L)
    stat=Counter()
    for k in range(1,5):
        for internal in combinations(adjacent,k):
            for nout in range(5):
                for exits in combinations(C,nout):
                    if set(exits).union(*internal)!=set(C):continue
                    data=internal+tuple((i,) for i in exits)
                    for tail in permutations(data[1:]):
                        L=(data[0],)+tail
                        if not compatible(L):continue
                        stat["órdenes positivos"]+=1
                        for i,j in adjacent:
                            if i in exits and j in exits:
                                s=L.index((i,))
                                Q=L[s+1:]+L[:s]
                                assert all(a==(i,j) for a in Q[:Q.index((j,))])
                                assert (i,j) not in Q[Q.index((j,))+1:]
                                stat["sectores"]+=1
    for M in range(2,10):
        for d in product(range(M),repeat=4):
            b=[M-d[i]-d[i-1] for i in C]
            if min(b)<0 or not any(d):continue
            stat["balances"]+=1
            assert b[0]+b[2]==b[1]+b[3]
            if not any(b):
                assert min(d)>0 and d[:2]==d[2:]
                stat["interiores"]+=1
                continue
            assert any(b[i] and b[i-1] for i in C)
            if sum(bool(x) for x in b)==2:
                i=next(i for i in C if b[i] and b[(i+1)%4])
                if d[i]==0:
                    assert tuple(d[(i+j)%4] for j in C)==(0,M-b[i],b[i],M-b[i])
                    assert 0<b[i]<M
                    stat["esquinas"]+=1
    print("Control local",sorted(stat.items()),flush=True)


@cache
def embeddings(v,E):
    # Semiaristas 2e y 2e+1. La permutación de caras cruza y avanza en la rotación.
    heads=sum(E,())
    D=[[] for _ in range(v)]
    for h,i in enumerate(heads):D[i].append(h)
    if not all(D):return ()
    U={0}
    while True:
        Q=U|{b for a,b in E if a in U}|{a for a,b in E if b in U}
        if Q==U:break
        U=Q
    if len(U)<v:return ()
    words=set()
    for R in product(*[[(row[0],)+p for p in permutations(row[1:])] for row in D]):
        succ={x:y for row in R for x,y in zip(row,row[1:]+row[:1])}
        left=set(succ)
        faces=[]
        while left:
            A=[]
            j=min(left)
            while j in left:
                A.append(heads[j])
                left.remove(j)
                j=succ[j^1]
            faces.append(tuple(A))
        if len(faces)!=len(E)+2-v:continue
        for A in faces:
            words.add(min(P[j:]+P[:j] for P in (A,A[::-1]) for j in range(len(P))))
    return tuple(sorted(words))


def weights(n,M,E):
    limits=[min(M[i],M[j])-1 for i,j in E]
    def rec(S,Q,row):
        i=len(row)
        k=len(E)-i
        if k==0:
            if not S and not Q:yield tuple(row)
            return
        if S<k or S>sum(limits[i:]) or Q*k<S*S or Q>sum(x*x for x in limits[i:]):return
        for d in range(1,min(S-k+1,limits[i])+1):
            if i and E[i]==E[i-1] and d<row[-1]:continue
            yield from rec(S-d,Q-d*d,row+[d])
    yield from rec(sum(M)-n,sum(x*x for x in M)-n*n,[])


@cache
def connected(U,E):
    if not U:return False
    i=U & -U
    while True:
        old=i
        for a,b in E:
            j=(1<<a)|(1<<b)
            if i&j:i|=j&U
        if i==old:return i==U


def ranks(M,E,d):
    R=[]
    for T in range(1<<len(M)):
        U={i for i in range(len(M)) if T>>i&1}
        R.append(sum(M[i] for i in U)-sum(f for f,(i,j) in zip(d,E) if i in U and j in U))
    W=R.copy()
    for i in range(len(M)):
        for T in range(len(R)):
            R[T]=min(R[T],R[T|1<<i])
    return R,W


def possible(M,E,d,n):
    offers=set()
    for choice in product(*(range(f+1) for f in d)):
        demand=list(M)
        for (i,j),f,c in zip(E,d,choice):
            demand[i]-=c
            demand[j]-=f-c
        if min(demand)<0:continue
        assert sum(demand)==n
        offers.add(sum(1<<i for i,b in enumerate(demand) if b))
    return [any(U&A==U for U in offers) for A in range(1<<len(M))]


def process(word,R,W,n,E,stat):
    p=len(word)
    V=len(R)-1
    bad=[Y for Y,z in enumerate(W) if z<n and connected(Y,E) and connected(V^Y,E)]
    stops=[]
    for Y in bad:
        bits=[(Y>>i)&1 for i in word]
        assert sum(x!=y for x,y in zip(bits,bits[1:]+bits[:1]))<=2
    good=set()
    for i in range(p):
        U=0
        out=[]
        for j in range(i,i+p):
            x=word[j%p]
            U1=U|(1<<x)
            out.append((x,R[U1]-R[U]))
            U=U1
            assert (R[U]<n)==any(Y&U==U for Y in bad)
            if R[U]<n:continue
            assert j>i
            good.add((i,j))
            for Y in range(V+1):
                assert sum(t for a,t in out if Y>>a&1)<=W[Y]
        stops.append(min((j for s,j in good if s==i),default=None))
    if None in stops:assert set(stops)=={None}
    for k in (3,4):
        count=0
        for T in combinations(range(p),k):
            stat["cortes "+str(k)]+=1
            if all((s,t) in good for s,t in zip(T,T[1:]+(T[0]+p,))):count+=1
        greedy=False
        if stops[0] is not None:
            assert stops==sorted(stops)
            for i in range(p):
                j=i
                for _ in range(k):
                    j=(j//p)*p+stops[j%p]
                greedy|=j<=i+p
        assert greedy==bool(count)
        if count:
            assert k==3
            stat["ternas saturadas"]+=count
    stat["paseos"]+=1


def test(v,multi,top):
    stat=Counter()
    pool=list(combinations(range(v),2))
    for L in range(v-1,len(pool)+1+int(multi)):
        it=combinations_with_replacement(pool,L) if multi else combinations(pool,L)
        for E in it:
            if multi and len(set(E))==L:continue
            words=embeddings(v,E)
            if not words:continue
            for n in range(3,top+1):
                for M in combinations_with_replacement(range(2,n),v):
                    for d in weights(n,M,E):
                        R,W=ranks(M,E,d)
                        if R[0]<0:continue
                        stat["datos"]+=1
                        check=[p==n for p in R]
                        assert possible(M,E,d,n)==check
                        stat["repartos"]+=1
                        for word in words:process(word,R,W,n,E,stat)
    print(v,"paralelas" if multi else "simples",top,sorted(stat.items()),flush=True)


if __name__=="__main__":
    local()
    test(3,False,12)
    test(3,True,10)
    test(4,False,8)
    test(5,False,5)
