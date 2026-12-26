"""Control aritmético de Rectas acotadas por color. Python 3.12."""
from collections import Counter
from itertools import product
from math import comb

def div_up(p,q):
    return (p+q-1)//q

def hist(K,L):
    return [sum(q for h,q in L.items() if h>=v) for v in range(1,K)]

def mass(L):
    return sum(n*comb(h+1,2) for h,n in L.items())

def level(A,r):
    return sum(r>=i for i in A)

def falls(n,c):
    assert all(x>0 or y==0 for x,y in zip(c,c[1:])) and 0<=sum(c)<n
    return [n-sum(c[i:]) for i in range(len(c)) if c[i]]

def small(n,K,m,L1):
    cap=m+8*K*K
    c=hist(K,L1)
    rest=[v-1 if v>cap else 0 for v in c]
    budget=n-1-sum(c)+sum(rest)
    assert budget>=0
    # Bajar todos los niveles que empatan el máximo de una sola vez.
    while budget and max(rest)>cap:
        width=rest.count(rest[0])
        below=max([cap]+rest[width:])
        spent=min(budget,(rest[0]-below)*width)
        d,r=divmod(spent,width)
        rest[:width]=[rest[0]-d]*(width-r)+[rest[0]-d-1]*r
        budget-=spent
    taken=[x-y for x,y in zip(c,rest)]
    A=falls(n,taken)
    assert all(v>=cap or v==0 for v in rest)
    assert sum(rest)+rest[0]<=(m-1)*(n-1-4*K)
    return A,+Counter({i+1:y-z for i,(y,z) in enumerate(zip(rest,rest[1:]+[0]))})

def verify(n,K,m,L0,L1,out):
    assert mass(L0)+mass(L1)==comb(n,2)
    assert sum((h+1)*l for h,l in L1.items())<=n*m
    assert all(1<=h<K and x>0 for L in (L0,L1) for h,x in L.items())
    out['perfiles']+=1
    P0=1024*K**4
    levels=[[],[]]
    def separate(e,L):
        rare={}
        for h,z in L.items():
            if z>P0:levels[e].append({h:z})
            else:rare[h]=z
        return falls(n,hist(K,rare))
    C=separate(0,L0)
    short=m<=n//(16*K*K)
    if short:
        A,X=small(n,K,m,L1)
        if X:levels[1].append(X)
        out['pocos']+=1
        out['A_llena']+=int(A and A[0]==1 or 0)
    else:
        H=max([h for h,z in L1.items() if z>=n]+[0])
        if H:levels[1].append({h:z for h,z in L1.items() if h<=H})
        A=separate(1,{h:z for h,z in L1.items() if h>H})
    # Guardar el hueco como una lista de intervalos enteros.
    segments=[]
    pts=sorted(set([0,n]+A+C))
    for r,t in zip(pts,pts[1:]):
        lo=r-level(A,r)-level(C,r)
        assert lo>=0
        segments.append((lo,lo+t-r))
    S=sum(comb(b,2)-comb(a,2) for a,b in segments)
    assert S==sum(mass(g) for gs in levels for g in gs)
    req=[[div_up((n-1)*sum((h+1)*l for h,l in g.items()),2*S) for g in gs] for gs in levels]
    if short:
        if req[1]:
            assert req[1][0]<=m-1
            req[1][0]=m-1
    else:
        excess=max(0,sum(req[1])+int(bool(A))-m)
        if excess:
            assert H>0
            req[1][0]-=excess
            assert req[1][0]>m//2
            out['rebajas']+=1
            out['maxima']=max(out['maxima'],excess)
    assert sum(req[1])+int(bool(A))<=m
    caps=[]
    hsum=sum(max(g) for gs in levels for g in gs)
    for g,b in zip(levels[0]+levels[1],req[0]+req[1]):
        assert b>0
        c=hist(K,g)
        assert sum(c)<=n*b
        assert max(g)==1 or min(c[:max(g)-1])>=min(n-1,b+hsum+2*K)
        caps.append([(b*j,sum(min(j,v)*a for v,a in enumerate(c,1))) for j in range(max(g)+1)])
    for cut in product(*caps):
        t=sum(x for x,_ in cut)
        missing=S-sum(x for _,x in cut)
        lost=sum(comb(max(0,b-t),2)-comb(max(0,a-t),2) for a,b in segments)
        assert lost<=missing
        out['cortes']+=1

def run(K):
    n=16384*K**7
    P0=1024*K**4
    out=Counter()
    def trial(marked,plain,m=0):
        P=+Counter(marked)
        Q=+Counter(plain)
        Q[1]+=comb(n,2)-mass(P)-mass(Q)
        eff=div_up(sum((h+1)*z for h,z in P.items()),n)
        verify(n,K,max(2,eff,m),+Q,P,out)
    trial({}, {})
    trial({1:comb(n,2)}, {})
    for h in range(1,K):
        for m in [2,3,n//(16*K**2)]:
            for c in (0,1,m+8*K**2):
                L={h:(m*n-K*c)//(h+1)}
                if h<K-1:L[K-1]=c
                trial(L,{K-1:P0},m)
        for mode in range(6):
            L={h:n*(n-1)//(3*h*(h+1))}
            if h>1:L[h-1]=n
            if h+1<K:L[h+1]=[0,1,P0,P0+1,n//2,n-1][mode]
            if h+2<K:L[h+2]=n//3
            if h+3<K:L[h+3]=P0+1
            trial(L,{K-1:P0, max(1,K-2):P0+mode})
        L={h:n*(n-1)//(h*(h+1))}
        trial(L,{})
    print(K,sorted(out.items()),flush=True)

if __name__=='__main__':
    assert __debug__
    for K in range(2,10):run(K)
