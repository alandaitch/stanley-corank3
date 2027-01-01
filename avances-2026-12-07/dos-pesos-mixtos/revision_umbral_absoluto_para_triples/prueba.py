"""Control independiente de la concentración de clases de pesos 1, 2 y 3."""
from itertools import combinations,product
from math import comb
from fractions import Fraction as Q
from functools import lru_cache

@lru_cache(None)
def cola(r,a,b):
    # Contribución al h invertido cuando el complemento toca
    # exactamente a clases de las que a son dobles y b son triples.
    # Para cada clase que se toca se quita al menos un elemento.
    g=[1]
    for d in [2]*a+[3]*b:
        s=[0]*(len(g)+d-1)
        for i,c in enumerate(g):
            for j in range(d):s[i+j]+=c*comb(d,j)
        g=s
    return g

def final(pesos,generadores):
    # Un borrado deja rango tres si su complemento genera.
    # Contamos por clases enteras borradas y por borrados parciales.
    r=sum(pesos)-3
    f=[0]*(r+1)
    for T in generadores:
        w=[pesos[i] for i in T]
        k=r+3-sum(w)
        for j,b in enumerate(cola(r,w.count(2),w.count(3))):
            f[k+j]+=b
    assert f[0]==1
    return [sum((-1)**(j-i)*comb(r-i,j-i)*c for i,c in enumerate(f[:j+1]))
            for j in range(r-4,r+1)]

def lineas(V):
    L=set()
    for (x,y),(a,b) in combinations(V,2):
        L.add(frozenset(i for i,(s,t) in enumerate(V) if (s-x)*(b-y)==(t-y)*(a-x)))
    return sorted(L,key=sorted)

def control(V):
    L=lineas(V)
    E=range(len(V))
    gen=[set(S) for j in range(3,len(V)+1) for S in combinations(E,j) if not any(set(S)<=l for l in L)]
    ncasos=conk=dos=0
    for g in product((1,2,3),repeat=len(V)):
        u,t=g.count(1),g.count(3)
        if t<2:continue
        ncasos+=1
        W=sum(g)-5
        w=[sum(g[i] for i in l) for l in L]
        c=[max(a-5,0) for a in w]
        K=W-max(c);d=W-sum(c)
        m3=[sum(g[i]==3 for i in l) for l in L]
        i1=[sum(g[i]==1 for i in l) for l in L]
        F=sum(i1)-u
        s=sum(a==4 and b==1 for a,b in zip(w,m3))
        L0=w.count(3)+sum(a==5 and b==0 for a,b in zip(w,m3))
        X=F-s-L0
        U,H,D,J,T=final(g,gen)
        k=H-D
        assert d==H-U and k==sum(a>=5 for a in w)-1-d and F==3*T-J
        if d<0 or k<=0:continue
        conk+=1
        tau=1-t+sum(max(0,a-1) for a in m3)
        P=1+d+sum(a>0 for a in c)+tau
        assert 0<=tau<=K and 1<=P<=3*K+2
        m=max(m3)
        assert t*(t-1)<=m*(m-1)+m*K
        e=t-m
        assert (m-1)*e<=K
        for a,A in enumerate(L):
            if m3[a]!=m:continue
            z=sum(g[i]==2 for i in set(E)-A)
            v=u-i1[a]
            assert 3*e+2*z+v>=K
            assert (m-1)*z<=k+1+d+K
            assert s>=(m-1)*v-2*(k+1+d)-K
            assert F>=v*(len(A)-1)
            if u<2:continue
            Z=sum(max(b-1,0) for b in i1)
            n=max(i1)
            assert u*(u-1)<=n*Z and n-1+n*(u-n)<=Z<=u+X
            for p,R in enumerate(L):
                if i1[p]!=n or p==a:continue
                dos+=1
                assert d+sum(j for q,j in enumerate(c) if q not in (a,p))<=3*e+2*z+(u-n)+5
                if e>0:assert sum(j>0 and q not in (a,p) for q,j in enumerate(c))>=m-1
                else:assert tau==0
                if z>0:assert k>=m-1-d
                if u>n:assert X>=n-2
                assert not (c[a]>0 and c[p]>0 and e==z==u-n==0)
    return ncasos,conk,dos

def terminales():
    casos=0
    for c in range(4):
        V=([(0,0)] if c else [])+[(x,0) for x in range(1,4)]+[(0,y) for y in range(1,7)]
        R=lineas(V)
        gen=[set(S) for j in range(3,len(V)+1) for S in combinations(range(len(V)),j)
             if not any(set(S)<=l for l in R)]
        for tri in product((2,3),repeat=3):
            if tri.count(3)+(c==3)<2:continue
            g=((c,) if c else ())+tri+(1,)*6
            U,H,D,J,T=final(g,gen)
            w=[sum(g[i] for i in r) for r in R]
            assert sum(j>=5 for j in w)==2
            assert H-U==5-c and H-D==c-4<0
            casos+=1
    print('Casos finales con dos rectas y k negativo',casos)

def margenes():
    # x=1/K. Cada término de error usado aquí crece con x.
    x=Q(1,10**55)
    assert Q(1,30000)-x>=Q(1,31000)
    a=Q(1,31000*62002)-x
    assert 1/a<3*10**9
    assert 3*10**9*x<Q(1,62000)
    assert Q(1,62000)-x>Q(1,100000)
    assert (10**12+2+x)*100000<=10**18
    assert (3*100000+2*10**18)*x<=Q(1,2)
    assert Q(1,200000)-(2*(10**12+1+x)+1)*x>=Q(1,10**6)
    assert 4*10**20*x<=Q(1,10**6)
    # 20(3|A|+2v)/(v|A|)+1/|A|.
    assert (120+41*100000)*x<=1
    assert 1+8*10**20<=10**21
    assert 2*10**42*x<Q(1,4)
    assert 3*100000+2*10**18+2*10**21+5<=3*10**21
    assert (1+3*10**21)*x<Q(1,100000)
    assert (10**12*4*10**21+1+3*10**21)*x<Q(1,100000)
    assert (10**20*4*10**21+2)*x<Q(1,4)
    print('Márgenes verificados con 1/K a lo sumo 10^(-55).')

V1=[(x,0) for x in range(4)]+[(x,1) for x in range(4)]
V2=[(x,0) for x in range(4)]+[(0,y) for y in (1,2,3)]+[(1,1)]
V3=[(x,x*x) for x in range(7)]
print('Asignaciones, casos activos, pares de rectas')
for V in (V1,V2,V3):
    print(len(V),len(lineas(V)),control(V))
terminales()
margenes()
