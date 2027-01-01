"""Control auxiliar de UMBRAL_ABSOLUTO_PARA_TRIPLES. Python 3."""
from itertools import combinations
from random import Random

def umbrales():
    # En cada comparación se sustituye K=10^55+y y se comprueban
    # directamente los coeficientes constante, lineal y cuadrático.
    k0=10**55
    n=0
    def verificar(a,b,c):
        nonlocal n
        assert a>=0 and 2*a*k0+b>=0 and a*k0*k0+b*k0+c>0
        n+=1
    verificar(0,1000,-30000*31000)
    v=31000*62002
    verificar(0,3*10**9-v,-v*3*10**9)
    verificar(0,1,-62000*3*10**9)
    verificar(0,100000-62000,-62000*100000)
    verificar(0,10**18-10**5*(10**12+2),-10**5)
    verificar(0,1,-2*(3*10**5+2*10**18))
    verificar(4,-10**6*(2*(10**12+1)+1),-2*10**6)
    verificar(1,-4*10**26,0)
    # v(a-1)-20(3a+2v) es creciente en v,a en el rango pertinente.
    verificar(1,-41*100000-120,0)
    verificar(0,1,-8*10**42)
    verificar(0,1,-10**5*3*10**21)
    verificar(0,1,-10**5*(1+3*10**21+4*10**33))
    verificar(0,1,-4*(2+4*10**41))
    print("Márgenes polinómicos verificados",n)

def prueba(w,rectas):
    W=sum(w)-5
    u=w.count(1)
    t=w.count(3)
    L=sorted(rectas,key=lambda p:tuple(sorted(p)))
    n=len(L)
    I=[sum(w[x]==1 for x in l) for l in L]
    H=[sum(w[x]==3 for x in l) for l in L]
    S=[sum(w[x] for x in l) for l in L]
    B=max(0,max(S)-5)
    K=W-B
    c=[max(0,j-5) for j in S]
    delta=W-sum(c)
    if delta<0:
        return 0
    tau=1-t+sum(max(0,h-1) for h in H)
    P=1+delta+sum(j>0 for j in c)+tau
    F=sum(I)-u
    s=sum(x==4 and y==1 for x,y in zip(S,H))
    X=F-s-S.count(3)-sum(x==5 and not y for x,y in zip(S,H))
    k=sum(x>=5 for x in S)-1-delta
    Z=sum(max(i-1,0) for i in I)
    assert 1<=P<=3*K+2 and 0<=tau<=K and Z<=u+X
    m=max(H)
    assert t*(t-1)<=m*(m-1+K)
    q=max(I)
    assert u*(u-1)<=q*Z and q*(u-q)<=Z
    if u:
        assert Z>=q-1+q*(u-q)
    for a in range(n):
        if H[a]!=m or m<2:
            continue
        e=t-m
        z=w.count(2)-dobles_en(w,L[a])
        v=u-I[a]
        assert (m-1)*e<=K and (m-1)*z<=k+1+delta+K
        assert s>=(m-1)*v-2*(k+1+delta)-K
        assert F>=v*(len(L[a])-1)
        for j in range(n):
            if q!=I[j] or a==j or not c[j]:
                continue
            assert W-c[a]-c[j]<=3*e+2*z+u-q+5
            if e:
                assert W-c[a]-c[j]>=m-1
            if z:
                assert k>=m-1-delta
            if e==z==0 and u==q:
                assert k<0 and delta>=2
    return 1

def dobles_en(w,l):
    return sum(w[x]==2 for x in l)

def ejemplo(w,grandes):
    pares=set(combinations(range(len(w)),2))
    for l in grandes:
        p=set(combinations(sorted(l),2))
        assert p<=pares
        pares-=p
    return prueba(w,grandes+[set(p) for p in pares])

def explorar():
    ran=Random(20261229)
    n=0
    for _ in range(7000):
        d=ran.randrange(6,19)
        w=[3]+[ran.choice([1,1,1,2,2,3]) for _ in range(d-1)]
        g=[]
        for _ in range(ran.randrange(8)):
            l=set(ran.sample(range(d),ran.randrange(3,d)))
            if all(len(p&l)<=1 for p in g):
                g.append(l)
        n+=ejemplo(w,g)
    print("Geometrías aleatorias con delta no negativo",n)
    n=0
    for t in range(2,8):
        for b in range(5):
            for u in range(6,16):
                w=[3]*t+[2]*b+[1]*u
                a=set(range(t+b))
                e=set(range(t+b,len(w)))
                for x in [set(),{0},{t+b-1}]:
                    n+=ejemplo(w,[a,e|x])
                n+=ejemplo(w,[a|{t+b},e])
    print("Uniones de dos rectas, con repeticiones",n)

if __name__=='__main__':
    umbrales()
    explorar()
