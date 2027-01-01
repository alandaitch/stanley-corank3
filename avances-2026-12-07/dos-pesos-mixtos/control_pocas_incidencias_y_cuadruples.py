"""Control auxiliar de Pocas incidencias y cuádruples, Python 3 con aserciones."""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random

def model(m,large):
    large=list(map(frozenset,large))
    assert all(len(a&b)<2 for a,b in combinations(large,2))
    p=[frozenset(x) for x in combinations(range(m),2)]
    lines=large+[u for u in p if not any(u<=v for v in large)]
    return lines

def spanning(m,lines):
    for mask in range(1<<m):
        D={p for p in range(m) if mask>>p&1}
        if all(not D<=v for v in lines):yield D

def hilbert(a,spans):
    # Invertir el binomio por subconjunto, sin identidades de incidencia.
    n=sum(a)
    R=[0]*(n+1)
    for D in spans:
        freq=Counter({n-sum(a[x] for x in D):1})
        for x in D:
            v=a[x]
            for k,c in list(freq.items()):freq[k+v]-=c
        for k,c in freq.items(): R[k]+=c
    for _ in range(3):
        for i in range(1,n+1):R[i]+=R[i-1]
    assert not any(R[-3:])
    return R[:-3]

def quantities(a,ls):
    W=sum(a)-5
    w=[sum(a[x] for x in L) for L in ls]
    c=[max(wi-5,0) for wi in w]
    K=W-max(c)
    d=W-sum(c)
    f=[sum(x in l for l in ls)-1 for x in range(len(a))]
    F,F3,F4=(sum(v for v,b in zip(f,a) if b==u) for u in [1,3,4])
    heavy={x for x,v in enumerate(a) if v>2}
    h=[sum(a[x]==3 for x in L) for L in ls]
    n=[len(heavy&L) for L in ls]
    s=sum(hi>0 and wi==4 for hi,wi in zip(h,w))
    L0=sum(wi in (3,5) and not ni for wi,ni in zip(w,n))
    D=sum(wi>=6 and not ni for wi,ni in zip(w,n))
    tau=1-len(heavy)+sum(max(0,ni-1) for ni in n)
    k=sum(wi>=5 for wi in w)-1-d
    assert 2*F3==a.count(3)*W+s-sum(hi*ci for hi,ci in zip(h,c))
    return W,K,d,F,F3,F4,s,L0,D,tau,k,w,c

def verify(a,ls,spans):
    W,K,d,F,F3,F4,s,L,D,tau,k,w,c=quantities(a,ls)
    ans=hilbert(a,spans)
    H,h2,h1,T=ans[-4:]
    C=h2-h1
    J=h1-T
    assert H-([0]+ans)[-5]==d
    assert H==comb(W+1,2)-sum(comb(n+1,2) for n in c)
    assert k==H-h2 and C==2*k+w.count(4)+d-F4
    assert J==2*C+w.count(3)-F3-k and F==2*T-J
    assert J-C==L+w.count(4)-s+D-tau
    assert s+L<=F+1
    if d<0 or k<=0 or K<1:return 0
    assert 0<=tau<=K and F4<=k+2*K
    seen=0
    for G in range(1+c.count(1)):
        e=int(d+G==1)
        q=(d+G-e)%2
        p=(d+G-e-3*q)//2
        A=H+G+p+3*q
        kp=k+p+2*q
        psi=2*J-A+2*kp
        assert 2*(psi+G)==L+D-tau-s+F4-F+G-q-e
        assert 2*abs(psi+G)<=2*F+k+4*K+4
        seen+=1
    return seen

tested=subcases=0
for large in [[],[[0,1,2]],[[0,1,2,3]],[[0,1,2],[2,3,4]]]:
    l=model(5,large)
    spans=list(spanning(5,l))
    for weights in product(range(1,5),repeat=5):
        if sum(weights)<6:continue
        subcases+=verify(weights,l,spans)
        tested+=1
print("Geometrías ponderadas",tested,"omisiones con delta no negativa y k positivo",subcases)

def ordinary(k,d,g):
    G=min(g,(2*k+d-1)//3)
    if g-G==1 and G>=1:G-=1
    j=g-G
    e=int(d+G==1)
    q=(d+G-e)%2
    assert 2*k+d-3*G+q-e>=0 and 3*j<=g+d+8
    return j

nb=0
for n in range(4,27):
    for l in range(3):
        inside=list(range(3,3+l))
        outsiders=list(range(3+l,3+l+n))
        # 0,1 son cuádruples. 2 es el único peso impar.
        for tag in ("triple","unitario dentro","unitario fuera"):
            a=[4,4,3 if tag=="triple" else 1]+[2]*(n+l)
            exterior=tag=="unitario fuera"
            head=[0,1]+inside+([] if exterior else [2])
            for merge in range(3 if exterior else 1):
                ext=outsiders[:]
                common=[head]
                if merge:common.append([merge-1,2,ext.pop()])
                bound=0 if tag=="triple" else len(ext)//2
                for i in range(bound+1):
                    long=common+[[2,ext[2*j],ext[2*j+1]] for j in range(i)]
                    ls=model(len(a),long)
                    W,K,d,F,F3,F4,s,L,D,tau,k,w,c=quantities(a,ls)
                    assert d>=0 and k>0
                    g=c.count(1)
                    m=n+int(exterior)
                    if tag=="triple":
                        assert d==0 and g==2*n and k>=3*n and not any(x>=2 and x%2 for x in c)
                    else:
                        assert 2*F>=m and k>=3*m-F-2
                        assert 3*ordinary(k,d,g)<=2*F+12
                    nb+=1
print("Configuraciones con dos cuádruples",nb)

rng=Random(20261229)
samples=0
for _ in range(100000):
    K=rng.randint(100000,1000000000)
    W=rng.randint(K,10*K)
    d=rng.randint(0,K)
    g=rng.randint(0,K+1-d)
    k=rng.randint(max(1,g-d-1),3*K)
    j=ordinary(k,d,g)
    assert 109*W+2030<=W*K//200
    if 3*(g+d)<=K:assert j+31<=(K+3)//4
    samples+=1
print("Perfiles aritméticos",samples)
