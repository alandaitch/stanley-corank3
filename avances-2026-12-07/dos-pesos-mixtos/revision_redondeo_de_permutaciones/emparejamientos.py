"""Puente entre dos perfiles y propagación por cadenas."""
from collections import Counter
from itertools import accumulate, product
from prueba import dominated, run


def matchings(vertices):
    if not vertices:
        yield ()
        return
    i=vertices[0]
    for part in matchings(vertices[1:]):
        yield ((i,),)+part
    for k,j in enumerate(vertices[1:],1):
        for part in matchings(vertices[1:k]+vertices[k+1:]):
            yield ((i,j),)+part


def trace(A,B,w):
    def other(P):
        m={}
        for I in P:
            if len(I)==2:
                i,j=I
                m[i]=j
                m[j]=i
        return m
    M,N=other(A),other(B)
    free=set(range(len(w)))
    X=[]
    Y=[]
    def emit(row,m,path):
        while path:
            i,*path=path
            if i in m:
                assert m[i]==path[0]
                row.append(w[i]+w[path[0]])
                path=path[1:]
            else:
                row.append(w[i])
    while free:
        start=next((u for u in sorted(free) if u not in M or u not in N),None)
        if start is not None:
            path=[]
            while start in free:
                path.append(start)
                free.remove(start)
                start=next((m[start] for m in (M,N) if m.get(start) in free),None)
            emit(X,M,path)
            emit(Y,N,path)
        else:
            i=min(free,key=lambda t:(w[t],t))
            path=[]
            while i in free:
                free.remove(i)
                path.append(i)
                j=M[i]
                free.remove(j)
                path.append(j)
                i=N[j]
            emit(X,M,path)
            emit(Y,N,path[1:]+path[:1])
    return X,Y


def legal(x,y,g):
    Y=list(accumulate(y,initial=0))
    j=0
    for a in accumulate(x,initial=0):
        while Y[j]<a:
            j+=1
        if Y[j]>a+g:return False
    return True


def profile(A,w):
    return [sum(w[i] for i in part) for part in A]


def pairs():
    stat=Counter()
    for n in range(3,7):
        M=list(matchings(tuple(range(n))))
        for A,B in product(M,repeat=2):
            perfect=2*len(A)==2*len(B)==n
            for w in ([1]*n,list(range(1,n+1)),[1+i*i%7 for i in range(n)]):
                x,y=trace(A,B,w)
                assert sorted(x)==sorted(profile(A,w))
                assert sorted(y)==sorted(profile(B,w))
                g=max(w)-min(w) if perfect else max(w)
                assert legal(x,y,g)
                stat["pares"]+=1
                stat["perfectos"]+=perfect
    print(sorted(stat.items()))


def signed(w,P,g):
    rows=list(P[::2][::-1])+list(P[1::2])
    mid=len(P[::2])-1
    v=[profile(A,w) for A in rows]
    initial=trace(rows[mid],rows[mid+1],w)
    def check(a,b,sign):
        return legal(a,b,g) if sign else legal(a[::-1],b[::-1],g)
    for signs in product((0,1),repeat=len(P)-1):
        a=[None]*len(P)
        for j in (0,1):
            a[mid+j]=initial[j] if signs[mid] else initial[j][::-1]
        for j in range(mid-1,-1,-1):
            t=signs[j]
            a[j]=run(a[j+1],v[j],max(v[j]) if t else min(v[j]),not t)
        for j in range(mid+2,len(P)):
            t=signs[j-1]
            a[j]=run(a[j-1],v[j],min(v[j]) if t else max(v[j]),t)
        assert all(check(a[j],a[j+1],s) for j,s in enumerate(signs))


def chain(m):
    w=[1+4*j+i for j in range(m) for i in range(4) for _ in range(m)]
    all_edges=set()
    P=[]
    for shift in range(m):
        A=[]
        for j in range(m):
            T=((0,1),(2,3)) if j<shift else ((0,3),(1,2))
            for a,b in T:
                for i in range(m):
                    edge=((4*j+a)*m+i,(4*j+b)*m+(i+shift)%m)
                    assert edge not in all_edges
                    all_edges.add(edge)
                    A.append(edge)
        assert sorted(i for e in A for i in e)==list(range(len(w)))
        P.append(A)
    V=[profile(A,w) for A in P]
    for a,b in zip(V,V[1:]):
        assert dominated(a,b) and not dominated(b,a)
    g=2*(max(w)-min(w))-1
    if m<=7:signed(w,P,g)
    # Dos subcadenas de índices pares e impares.
    left,right=trace(P[0],P[1],w)
    assert legal(left,right,max(w)-min(w))
    def grow(x,s):
        rows=[x]
        for y in V[s+2::2]:
            if s:
                v=run(rows[-1],y,min(y))
                assert legal(rows[-1],v,g)
            else:
                v=run(rows[-1],y,max(y),False)
                assert legal(v,rows[-1],g)
            rows.append(v)
        return rows
    rows=grow(left,0)[::-1]+grow(right,1)
    for line in (True,False):
        last=None
        for j,v in enumerate(rows):
            row=list(v)+([j*g] if line and j else [g]*j)
            if last:
                assert sum(row)==sum(last)+g and legal(last,row,g)
            last=row
    return len(all_edges)


if __name__=="__main__":
    pairs()
    print("Familias, aristas",[(m,chain(m)) for m in range(2,10)])
    print("Patrones de signos",sum(2**(m-1) for m in range(2,8)))
