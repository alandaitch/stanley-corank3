"""Control independiente con polinomios de soportes, Python 3."""
from collections import Counter
from itertools import combinations,product
from math import comb

def rectas(n,largas):
    l=[set(g) for g in largas]
    assert all(len(a&b)<2 for a,b in combinations(l,2))
    for i,j in combinations(range(n),2):
        if not any(i in a and j in a for a in l):l.append({i,j})
    return l

def serie(w,l):
    n=sum(w)
    a=[0]*(n+1)
    for tam in range(3,len(w)+1):
        for I in combinations(range(len(w)),tam):
            if any(set(I)<=L for L in l):continue
            p={n-sum(w[i] for i in I):1}
            for i in I:
                q=p.copy()
                for j,v in p.items():q[j+w[i]]=q.get(j+w[i],0)-v
                p=q
            for j,v in p.items():a[j]+=v
    for _ in range(3):
        for j in range(n):a[j+1]+=a[j]
    assert a[n-2:]==[0,0,0]
    return a[:n-2]

def elecciones(k,d,g):
    G=min(g,(2*k+d-1)//3)
    if G and G+1==g:G-=1
    j=g-G
    assert 3*j<=g+d+8
    for v in sorted({G,g}):
        ep=int(v+d==1)
        q=(v+d-ep)%2
        p=(v+d-ep-3*q)//2
        if v==G:assert k+p+2*q>=2*v
        yield v,ep,p,q

def comprobar(w,l):
    W=sum(w)-5
    h=[0]*5+serie(w,l)
    H,T=h[-4],h[-1]
    k,C,J=[h[-i]-h[-i+1] for i in (4,3,2)]
    d=H-h[-5]
    lineas=[tuple(sorted(w[i] for i in L)) for L in l]
    m=Counter(map(sum,lineas))
    g=m[6]
    f=Counter()
    for x in lineas:f.update(x)
    f.subtract(w)
    K=W-max(0,max(m)-5)
    assert d==W-sum(v*max(0,i-5) for i,v in m.items())
    assert H==comb(W+1,2)-sum(v*comb(max(0,i-4),2) for i,v in m.items())
    assert k==sum(v for i,v in m.items() if i>=5)-1-d
    assert C==2*k+m[4]+d-f[4] and J==2*C+m[3]-f[3]-k and f[1]==2*T-J
    if d<0 or k<=0:return 0
    s=lineas.count((1,3))
    L0=m[3]+sum(sum(x)==5 and max(x)<3 for x in lineas)
    D=sum(sum(x)>5 and max(x)<3 for x in lineas)
    u,t=w.count(1),w.count(3)
    def tau(S):
        return 1-sum(i in S for i in w)+sum(max(0,sum(j in S for j in x)-1) for x in lineas)
    t0=tau({3,4})
    assert 0<=t0<=K and 0<=tau({3})<=K and 0<=tau({4})<=K
    assert f[4]<=k+2*K and J-C==L0+m[4]-s+D-t0
    assert s+L0<=f[1]+1
    assert 2*f[3]==t*W+s-sum(x.count(3)*max(0,sum(x)-5) for x in lineas)
    assert k==f[3]-tau({3})+sum(sum(x)>=5 and 3 not in x for x in lineas)-s-d
    assert 4*f[1]>=u*W-sum(x.count(1)*max(0,sum(x)-5) for x in lineas)
    if u>=2:assert 4*f[1]>=K
    n=0
    for G,e,p,q in elecciones(k,d,g):
        n+=1
        A=H+G+p+3*q
        k1=k+p+2*q
        psi=2*J-A+2*k1
        assert A==T+J+C+q+k1+G
        assert 2*(psi+G)==L0+D-t0-s+f[4]-f[1]+G-q-e
        assert 2*abs(psi+G)<=2*f[1]+k+4*K+4
        assert 21*G+6*(k1-2*G)<=12*W+6*k+3
    return n

def largos():
    casos=0
    for n in [50001,50002,50003,50113,10**10,10**25+1]:
        for r,d,e,l in product(range(2),range(2),range(2),range(5)):
            if r+d>1 or e>r:continue
            for m in [0,1,3,(n-1-e)//2]:
                F=n+l-e-m
                k=2*n-r+m-d
                for g in [2*n-5,2*n-2,2*n-1,2*n]:
                    G,_,_,_=next(elecciones(k,d,g))
                    assert 2*F>=n and k>=3*n-F-2 and 3*(g-G)<=2*F+12
                    assert F>=g-G+31
                    casos+=1
        for m in [0,1,3,n//2]:
            F=n-m
            k=2*n+m
            G,_,_,_=next(elecciones(k,0,2*n))
            assert F>=2*n-G+31
            casos+=1
        G,e,p,q=list(elecciones(3*n,0,2*n))[-1]
        assert not (2*n-G or e or q) and 3*n+p>=2*G
        casos+=1
    print('Perfiles de dos cuádruples',casos)

casos=op=0
for largas in [[],[(0,1,2)],[(0,1,2,3)],[(0,1,2),(2,3,4),(4,5,0),(1,3,5)]]:
    l=rectas(6,largas)
    for w in product(range(1,5),repeat=6):
        op+=comprobar(w,l)
        casos+=1
print('Geometrías de seis puntos',casos,'opciones de omisión',op)
largos()
