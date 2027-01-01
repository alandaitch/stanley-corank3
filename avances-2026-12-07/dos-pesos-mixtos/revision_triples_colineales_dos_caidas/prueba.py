"""Revisión independiente de la construcción para triples colineales. Python 3.10+."""
from collections import Counter
from itertools import combinations,product
from platform import python_version
from random import Random


def lineas(m,bloques):
    pares=set(combinations(range(m),2))
    L=[]
    for g in bloques:
        if len(g)<2:
            continue
        P=set(combinations(sorted(g),2))
        assert P<=pares
        pares-=P
        L.append(tuple(g))
    return L+sorted(pares)


def datos(a,L):
    n=sum(a)
    m=len(a)
    f=Counter(p for g in L for p in g)
    W=n-4
    h=[0]*(n-2)
    def term(k,c):
        for j in range(k,len(h)):
            h[j]+=c*(j-k+1)*(j-k+2)//2
    term(0,1)
    for p,v in enumerate(a):
        term(n-v,f[p]-1)
    masses=[sum(a[p] for p in g) for g in L]
    for v in masses:
        term(n-v,-1)
    T=h[-1]
    D=h[-3]-h[-2]
    J=h[-2]-h[-1]
    F=[sum(f[i]-1 for i,v in enumerate(a) if v==k) for k in range(4)]
    c=[max(w-4,0) for w in masses]
    triples={p for p,x in enumerate(a) if x==3}
    R=sum(w>=3 and not triples.intersection(g) for g,w in zip(L,masses))
    delta=W-sum(c)
    assert T==1-m+sum(len(g)-1 for g in L)
    assert F[1]==2*T-J
    assert h[-3]-h[-4]==delta
    assert J-2*D==delta+masses.count(3)-F[3]
    assert J-D==R and 0<=D<=J
    assert W*(W+1)-sum(x*(x+1) for x in c)==2*(T+D+J)
    for p in triples:
        assert D==sum(max(w-3,0) for g,w in zip(L,masses) if p not in g)
    if len(triples)>1:
        P=next(g for g in L if triples<=set(g))
        k=n-sum(a[p] for p in P)
        assert D>=(len(triples)-1)*k
    if delta>=0:
        K=W-max(c)
        assert W*K<=2*(T+D+J)<=2*W*K
        U=a.count(1)
        A=max(L,key=lambda g:sum(a[p]==1 for p in g))
        v=U-sum(a[p]==1 for p in A)
        assert 3*F[1]>=v*W
        if len(triples)>=3:
            t=len(triples)
            C=U-sum(a[p]==1 for p in P)
            bP=sum(a[p]==2 for p in P)
            alpha=a.count(2)-bP
            E=sum(max(sum(a[p]==1 for p in g)-1,0) for g in L if triples.intersection(g))
            Q=sum(w for g,w in zip(L,c) if not triples.intersection(g))
            assert E+Q<=U-(t-2)*alpha
            assert (t-2)*alpha<=min(C,v+4)
            assert 6*(T-D)>=U*(v-16)
            assert F[1]>=C*(len(P)-1)
            assert F[3]<=t*(C+alpha)
            assert 2*(T-D)>=C*(bP+U-C-4)
    return h,delta


def revisar_marcas(U,s,z):
    # Enumere las rectas completas y las parejas de la geometría.
    a=[1]*U+[3]*s+([z] if z else [])
    A=list(range(U))
    P=list(range(U,U+s))
    if z:
        A.append(U+s)
        P.append(U+s)
    h,delta=datos(a,lineas(len(a),[A,P]))
    assert delta==4-z
    k=3*s
    B={(x,y) for x in range(k) for y in range(U) if x+y<=U+k+z-5}
    l=k+z-3
    S={(x,y) for x,y in B if (y<U-3 and x%3==2) or y==U-1}
    if z<3:
        S.add((l,U-2))
    if z<2:
        S.add((l+1,U-3))
    assert S<=B
    # Aplique sombras en las tres coordenadas, conservando todos los grados.
    r=sum(a)-3
    Q={(x,y,r-x-y) for x,y in S}
    for j in range(r,-1,-1):
        assert len(Q)==h[j],(U,s,z,j,len(Q),h[j])
        if j==r-2:
            assert {(x,y) for x,y,t in Q}==B
        Q={(x-1,y,t) for x,y,t in Q if x>0}|{(x,y-1,t) for x,y,t in Q if y>0}|{(x,y,t-1) for x,y,t in Q if t>0}
    return len(h),len(S)


def muestra():
    rng=Random(12292026)
    total=validos=0
    for _ in range(1500):
        u=rng.randrange(4,16)
        b=rng.randrange(5)
        t=rng.randrange(1,7)
        a=[1]*u+[2]*b+[3]*t
        P=list(range(u+b,len(a)))
        A=list(range(rng.randrange(2,u+1)))
        for i in range(u,u+b):
            (A if rng.randrange(2) else P).append(i)
        bloques=[A,P]
        for l in range(rng.randrange(6)):
            g=rng.sample(range(len(a)),3)
            if all(len(set(g)&set(H))<=1 for H in bloques):
                bloques.append(g)
        _,delta=datos(a,lineas(len(a),bloques))
        total+=1
        validos+=delta>=0
    return total,validos


def restitucion():
    for k in range(8,40):
        for ancho in range(k+1):
            for h in (2,3):
                U={(x,y) for x in range(k) for y in range(h)}
                for dobles in (range(k//2+1) if h==2 else [0]):
                    M={(x,h-1) for x in range(k) if x>=2*dobles or x%2}
                    A=M|{(x,h) for x in range(ancho)}
                    G=A|{(x-1,y) for x,y in A}|{(x,y-1) for x,y in A}
                    H=G|{(x-1,y) for x,y in G}|{(x,y-1) for x,y in G}
                    assert U<=H
                    assert len(U-G)==(dobles if h==2 else k)
                    assert len((U&G)-M)==k


def cotas():
    u=10**15
    d=604000
    assert 22*(u-21-63)>21*(u+382)
    assert 8*(u-20)-210>7*(u+3*21+382)
    assert u*(120000-16)>=6*80*213*u
    assert (u-120001)*(1000-4)>=160*(u+2000+2*10**6)
    assert u-d-1-2*d*d>9*d*d+21*d
    assert (u-d)-4*d*d>2*(9*d*d+21*d)
    assert 361000*240000<10**11
    assert 12*(u-120000)-240000**2>11*u
    assert 3*(10**11//8+1)<u-360000
    for k in range(8,1200):
        assert 4*k<=9*(k//2)
    for k in range(8,21):
        for D,R in product(range(90),repeat=2):
            x=min(D,R)
            h=2*((x+k//2-1)//(k//2))+3*((D-x+k-1)//k)+2*((R-x+k-1)//k)
            assert 2*k*h<=2*(D+2*(D+R)+7*k)-x


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones')
    print('Python',python_version())
    print('Geometrías y casos con presupuesto',muestra())
    datos_tabla=[revisar_marcas(U,s,z) for U,s,z in product(range(8,14),range(8,12),range(4))]
    print('Tableros',len(datos_tabla),'coeficientes',sum(a for a,b in datos_tabla),'marcas',sum(b for a,b in datos_tabla))
    restitucion()
    print('Restituciones verificadas con anchos de 8 a 39')
    cotas()
    print('Cotas enteras y reservas de filas verificadas')
