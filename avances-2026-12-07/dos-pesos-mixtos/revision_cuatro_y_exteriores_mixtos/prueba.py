"""Control de Cuatro y exteriores mixtos. Python 3."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

def simulate(rng):
    n=rng.randint(7,24)
    u=rng.randint(1,n-1)
    K=2*n-u
    center=[4]+[rng.randint(1,3) for _ in range(3*K)]
    w=center+[1]*u+[2]*(n-u)
    c=len(center)
    E=list(range(c,c+n))
    pairs=list(combinations(E,2))
    rng.shuffle(pairs)
    groups=[]
    taken=set()
    used=set()
    for x,y in pairs[:3]:
        i=rng.randrange(c)
        if (i,x) in taken or (i,y) in taken: continue
        groups.append((i,x,y))
        taken.update([(i,x),(i,y)])
        used.add((x,y))
    lines=[tuple(range(c))]+groups+[(i,x) for i in range(c) for x in E if (i,x) not in taken]
    lines+=[p for p in pairs if p not in used]
    mass=[sum(w[i] for i in L) for L in lines]
    assert mass[0]>max(mass[1:])
    n=sum(w)
    W=n-5
    assert W+5-mass[0]==K
    d=K-sum(max(0,m-5) for m in mass[1:])
    if d<0: return False
    N=[0]*5
    for i,x in enumerate(center):
        if not any(j==i for j,k in taken): N[x]+=1
    counts=Counter(i for L in lines for i in L)
    f=[sum(counts[i]-1 for i,x in enumerate(w) if x==v) for v in range(5)]
    # Coeficientes del numerador y tres sumas sucesivas.
    h=[1]+[0]*(n-1)
    for m in mass: h[n-m]-=1
    for i,x in enumerate(w): h[n-x]+=counts[i]-1
    for _ in range(3):
        for i in range(1,n): h[i]+=h[i-1]
    assert h[-2:]==[0,0]
    H,h2,h1,T=h[-6:-2]
    J=h1-T
    F=2*T-J
    k=H-h2
    C=h2-h1
    M=C-2*k
    eta=J-C
    assert H-h[-7]==d and F==f[1]
    assert H<=2*W*K and 4*F>=N[1]*K and sum(N)>=len(center)-comb(K,2)
    types=[tuple(sorted(w[i] for i in line)) for line in lines]
    s=types.count((1,3))
    R=types.count((1,4))
    V=mass.count(4)-s
    L=mass.count(3)+sum(sum(l)==5 and max(l)<3 for l in types)
    D=sum(sum(l)>=6 and max(l)<3 for l in types)
    X=F-s-R-L
    assert len([v for v in center if v>=3])<=k+d
    assert V>=N[2] and L>=N[2] and s<=K*(k+d) and R<=K*K and f[4]<=R+K
    assert M==s+V+d-f[4] and eta==L+V+D and X>=-1
    assert M>=N[2]-K*K-K and eta-M>=N[2]-K*(k+d)-d
    assert F-eta+M==X+2*s+R+d-D-f[4]>=-1-2*K
    return True

rng=Random(35)
print("Geometrías comprobadas",sum(simulate(rng) for _ in range(1000)))
# Las bandas se reconstruyen a partir de los conjuntos de marcas.
slot="210210 101101 211012 210110 101101 211012 210110 101101 211012 210110 101101 212212".split()
def counts(a):
    vals={}
    for r,row in enumerate(a):
        for x in reversed(range(len(row))):
            vals[x,r]=0 if row[x]=="0" else 1+min(vals.get((x+1,r),9),vals.get((x,r-1),9))
            assert vals[x,r]==int(row[x])
    t,j,c,k=[list(vals.values()).count(v) for v in range(4)]
    return c,j-c,2*t-j,k
samples=0
for K in range(6,118):
    primary=["0"*(K-2)+row for row in ["10","21","32"]]
    extra=["0"*K,"1"*K]+[str(i%2)*(K-6)+row for i,row in enumerate(slot)]
    assert counts(primary)==(2,0,2*(3*K-6),1)
    assert counts(extra)==(15,7*K-13,7*K-36,0)
    assert counts(primary+extra+extra)==(32,14*K-26,2*(3*K-6)+2*(7*K-36),1)
    for _ in range(1000):
        M,eta,F,F0,q=[rng.randint(0,10000000) for _ in range(5)]
        Q=M-15*q
        n2=eta-M-(7*K-28)*q
        twice=F-F0-eta+M+8*q
        assert eta==n2+Q+(7*K-13)*q and F==F0+twice+n2+(7*K-36)*q
        samples+=1
print("Anchos",112,"repartos",samples)

def polynomial(f):
    v=[f(K) for K in range(6,13)]
    while len(v)>1:
        assert v[0]>=0
        v=[y-x for x,y in zip(v,v[1:])]
    assert v==[0]
W=lambda K:10**25*K**4
k=lambda K:10**12*K
q=lambda K:10**13*K**2
margins=[
 lambda K:5*(W(K)-K+5)-20*comb(K,2)-4*W(K),
 lambda K:10*(W(K)-5)-W(K),
 lambda K:3*W(K)-25*(k(K)+K)-1,
 lambda K:36*W(K)-25*W(K)-300*(k(K)+K),
 lambda K:7*10**12*K*K-K*(K+1)-2*(3*K-6)*k(K),
 lambda K:W(K)-12*(K*K+K+15*q(K)),
 lambda K:W(K)-12*(K*(k(K)+K)+2*K+7*K*q(K)),
 lambda K:8*q(K)-1-2*K-7*10**12*K*K-16*K*K,
]
for f in margins: polynomial(f)
print("Márgenes",len(margins))
