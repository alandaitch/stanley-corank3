"""Prueba directa de recorte, flujo y elección de márgenes."""
from collections import Counter, defaultdict, deque
from itertools import accumulate, combinations_with_replacement, product
from math import factorial
from prueba import run, dominated


def top(x):
    return [0]+list(accumulate(sorted(x,reverse=True)))


def excess(x,y):
    return max(a-b for a,b in zip(top(x),top(y)))


def clip(x,d):
    # Se supone que x,d ya llevan el factor k!
    def cap(a):
        for j,t in enumerate(top(a)[1:],1):
            c=(t-d)//j
            if sum(max(0,v-c) for v in a)==d:return c
        raise AssertionError
    lo=-cap([-v for v in x])
    hi=cap(x)
    assert lo<=hi
    return [min(hi,max(lo,v)) for v in x]


def widths(x,z):
    H=list(accumulate((v-w for v,w in zip(z,x)),initial=0))
    assert H[-1]==0
    return -min(H),max(H)


def check(x,y,z,scale,c,g):
    x=[v*scale for v in x]
    y=[v*scale for v in y]
    l,u=widths(x,z)
    t=min(max(y)-min(y),c*scale-l)
    p=run(z,y,t+min(y))
    l1,u1=widths(x,p)
    assert l1<=c*scale and u1<=(g-c)*scale


def interval(x,y,K,c,g):
    D={(0,0,0):0,(1,1,1):x[0]}
    for v in x[1:]:
        B={}
        for (s,i,j),val in D.items():
            for bit in (0,1):
                key=(s+bit,i,bit)
                z=val+bit*(v-(1-j)*K)
                if key not in B or z>B[key]:
                    B[key]=z
        D=B
    lo=max(0,K-g+c)
    hi=min(c,K)
    T=top(y)
    for (s,i,j),v in D.items():
        d=v-T[s]
        if i>j:lo=max(lo,d)
        if i<j:hi=min(hi,-d)
        if i==j and d>0:return []
    return list(range(lo,hi+1))


def network(x,y,l,u):
    # Edmonds-Karp con arcos antiparalelos.
    C=defaultdict(dict)
    def edge(a,b,d):
        if d:
            C[a][b]=d
            C[b].setdefault(a,0)
    n=len(x)
    y=sorted(y,reverse=True)+[0]
    root,end=2*n,2*n+1
    for i,v in enumerate(x):
        edge(root,i,v)
        if i:
            edge(i,i-1,u)
            edge(i-1,i,l)
        for j in range(n):
            edge(i,n+j,y[j]-y[j+1])
    for j in range(n):
        edge(n+j,end,(j+1)*(y[j]-y[j+1]))
    while True:
        pred={root:None}
        Q=deque([root])
        while Q and end not in pred:
            i=Q.popleft()
            for j,m in C[i].items():
                if m and j not in pred:
                    pred[j]=i
                    Q.append(j)
        if end not in pred:break
        path=[]
        p=end
        while p!=root:
            path.append((pred[p],p))
            p=pred[p]
        d=min(C[i][j] for i,j in path)
        for i,j in path:
            C[i][j]-=d
            C[j][i]+=d
    if any(C[root].values()):return None
    z=[sum(C[n+j].get(i,0) for j in range(n)) for i in range(n)]
    assert dominated(z,y[:-1])
    a,b=widths(x,z)
    assert a<=l and b<=u
    return z


def tests(n,b):
    scale=factorial(n)
    X=defaultdict(list)
    stats=Counter()
    first=None
    for v in product(range(b+1),repeat=n):
        X[sum(v)].append(v)
    for y in combinations_with_replacement(range(b+1),n):
        R=max(y)-min(y)
        M=sum(y)
        Z=[v for v in X[M] if dominated(v,y)]
        for x in X[M]:
            stats["pares"]+=1
            d=excess(x,y)
            x1=[v*scale for v in x]
            z=clip(x1,d*scale)
            assert dominated(z,[v*scale for v in y])
            l,u=widths(x1,z)
            assert l+u<=d*scale
            sane=sorted(set(widths(x,w) for w in Z))
            for g in sorted({max(0,R-1),R,R+1,max(2*d,R+d-1)}):
                K=min(g,g+1-R)
                for c in range(g+1):
                    stats["pedidos"]+=1
                    ok=l<=c*scale and u<=(g-c)*scale and l+u<=K*scale
                    if d<=min(c,g-c) and R+d<=g+1:
                        assert ok
                        stats["delta"]+=1
                    L=interval(x,y,K,c,g)
                    brute=[m for m in range(K+1) if m<=c and K-m<=g-c
                           and any(a<=m and b<=K-m for a,b in sane)]
                    assert L==brute
                    if ok:
                        stats["recorte"]+=1
                        assert L
                        check(x,y,z,scale,c,g)
                    if not L:
                        if (g+c)%3==0:
                            m=max(0,K-g+c)
                            assert network(x,y,m,K-m) is None
                        continue
                    stats["DP"]+=1
                    m=L[0]
                    new=network(x,y,m,K-m)
                    assert new is not None
                    check(x,y,new,1,c,g)
                    if not ok and first is None and d>=1 and R>0:
                        first=(x,y,c,g,m,K-m,new)
    print(n,b,sorted(stats.items()),"ejemplo",first,flush=True)


if __name__=="__main__":
    for n,b in ((2,4),(3,3),(4,3),(5,2)):
        tests(n,b)
