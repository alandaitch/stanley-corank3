"""Python 3.10+. Control local, independiente de los cálculos de la nota."""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
import platform

estadistica = Counter()
def sombra(X):
    return X | {(i-1,j) for i,j in X if i} | {(i,j-1) for i,j in X if j}

def patron():
    H={(i,j) for i in range(8) for j in range(8) if (8-i-7*j)%16 in (3,4,5,9,12,15)}
    M=H|{(i+1,j) for i,j in H}|{(i,j+1) for i,j in H}
    B={(i,j) for i in range(10) for j in range(10)}
    S=B-M
    U=sombra(S)
    assert B-U==H and len(U-S)==23 and len(H)==24 and sombra(U)==B
    tabla="\n".join("".join("0" if (i,j) in S else "1" if (i,j) in U else "2"
                           for i in range(10)) for j in range(9,-1,-1))
    assert tabla in Path(__file__).with_name("TRES_PESOS_DOS_CAIDAS.md").read_text()
    T={0,1,6,7,10}
    f=lambda V:{(i+j)%16 for i in V for j in (0,1,7)}
    assert len(f(T))==10 and len(f(f(T)))==16
    return S

def insertar(S,X,dx,dy):
    S.update((i+dx,j+dy) for i,j in X)

def vector(pesos,lineas):
    n=sum(pesos)
    h=[0]*(n-2)
    cnt=Counter(sum(pesos[p] for p in L) for L in lineas)
    deg=Counter(p for L in lineas for p in L)
    corr=Counter()
    for p,w in enumerate(pesos):
        corr[w]+=deg[p]-1
    for j in range(3,n+1):
        m=comb(n,j)-sum(c*comb(w,j) for w,c in cnt.items())
        m+=sum(f*comb(a,j) for a,f in corr.items())
        assert m>=0
        for z in range(j-2):
            h[n-j+z]+=m*(-1)**z*comb(j-3,z)
    return h

def comprobar_divisores(S,h):
    # En grado d, la fila i usa un bit por exponente de Y. Z completa d.
    r=len(h)-1
    B=[0]*(r+1)
    for i,j in S:
        assert 0<=i<=r and 0<=j<=r-i
        B[i]|=1<<j
    for d in range(r,-1,-1):
        assert sum(x.bit_count() for x in B)==h[d]
        B=[B[i+1] | (B[i]>>1) | (B[i]&((1<<(d-i))-1)) for i in range(d)]
    estadistica["coeficientes comprobados"]+=len(h)
    estadistica["máximos comprobados"]+=len(S)

def ejemplo(u,b,t,modo,v=0,ternas=0):
    pesos=[1]*u+[2]*b+[3]*t
    largas=[]
    if modo=="frontera":
        largas=[tuple(range(u-v))]
    else:
        largas=[tuple(range(3*i,3*i+3)) for i in range(ternas)]
    pares=set(combinations(range(len(pesos)),2))
    for L in largas:
        assert set(combinations(L,2))<=pares
        pares-=set(combinations(L,2))
    lineas=largas+sorted(pares)
    n=sum(pesos);W=n-4
    h=vector(pesos,lineas)
    T=h[-1];J=h[-2]-T;D=h[-3]-h[-2]
    assert D>0 and h[-3]>=h[-4]
    masas=sorted(sum(pesos[p] for p in L) for L in lineas)
    c=[z-4 for z in masas if z>4]
    assert sum(c)<=W
    K=W-c[-1];k=K
    bloques=c[:-1]+[0]*(W-sum(c))+[c[-1]]
    alturas=[]
    for x in bloques:
        if x:
            alturas.extend([W-len(alturas)-x]*x)
        else:
            alturas.append(W-len(alturas))
    B={(i,j) for i,a in enumerate(alturas) for j in range(a)}
    assert sombra(B)==B and len(B)==h[-3]
    S=set()
    P=patron()
    if modo=="interior":
        L=(4*D+K-1)//K
        sig=D-J;p=max(0,sig+L);x=max(0,-sig-L);y=D-24*p-x
        assert K>=20 and y>=0 and T-D>=29*p+4*L+23*W and J<2*D
        if p:estadistica["interior con pieza 10"]+=1
        if x:estadistica["interior con pieza 2"]+=1
        j=0
        while y:
            c=sum(a>3*j+2 for a in alturas)
            l=min(y,c-1)
            assert l>0
            S.update((i,3*j+2) for i in range(l+1))
            S.add((l,3*j+1))
            S.update((i,z) for i,a in enumerate(alturas) for z in range(3*j,min(3*j+3,a)) if i>l)
            y-=l
            j+=1
        assert j<=L
        U={(i,z)for i,z in B if z>=3*j}
        s=10 if p else 2
        dem=p+x
        C=sorted(((i-s+1,z-s+1) for i,z in U if (i+1)%s==0 and (z-3*j+1)%s==0),
                 key=lambda ij:(sum(ij),ij))
        assert len(C)>=dem
        for i,z in C[:dem]:
            for ii in range(i,i+s):
                for zz in range(z,z+s):
                    U.remove((ii,zz))
            insertar(S,P if p else {(1,1)},i,z)
        faltan=L-j
        for i,z in sorted(U):
            if not faltan:break
            if (i,z) in U and (i,z+1) in U:
                U.remove((i,z));faltan-=1
                S.add((i,z+1));U.remove((i,z+1))
        assert faltan==0
        S.update(U)
    else:
        p=max(0,D-J);q=D-24*p;l=J-D+p
        assert q>=0 and k>=10 and T-J>=130*p+15*k+k*k
        estadistica["frontera con pieza 10" if p else "frontera sin pieza 10"]+=1
        S.update(B)
        y=0
        while p:
            d=min(k//10,p)
            for j in range(d):
                S.difference_update((10*j+a,y+z)for a in range(10) for z in range(10))
                insertar(S,P,10*j,y)
            p-=d;y+=10
        while q:
            d=min(k,q)
            for j in range(k-d,k):
                S.remove((j,y));S.remove((j,y+1))
            q-=d;y+=3
        while l:
            d=min(k,l)
            for j in range(d):S.remove((j,y))
            l-=d;y+=2
        assert y<=W-k
    assert len(S)==T and len(sombra(S))==h[-2] and sombra(sombra(S))==B
    comprobar_divisores(S,h)
    estadistica["ejemplos completos"]+=1
    print(modo,u,b,t,v,ternas,"D J",D,J)

def parametros_grandes(u,t,v):
    # Geometría con una sola recta de u-v unitarios, resto de pares ordinarios.
    a=u-v;s=v+t;n=u+3*t;W=n-4;k=v+3*t
    delta=W-(a-4)-2*comb(t,2)
    assert delta>=0 and s>=8 and u>=10**6 and t>=3
    T=1-u-t+(a-1)+comb(u+t,2)-comb(a,2)
    D=a-3+3*comb(t,2)+u*t-(n-3)
    J=2*T-(a*s+v*(u+t-2))
    tau=comb(t-1,2)
    assert D-J==tau-1 and D>=996*tau and 12*(T-D)>=u*(v+t-31)
    if v+t<10000:
        assert T-J>=130*max(0,D-J)+15*k+k*k and k>=10
    else:
        assert k>=4997 and T-D>=200*W
        L=(4*D+k-1)//k;p=max(0,D-J+L);x=max(0,J-D-L)
        assert D-24*p-x>=0 and T-D>=29*p+4*L+23*W
    estadistica["parámetros grandes sin expandir"]+=1

if __name__=="__main__":
    assert __debug__
    print("Python",platform.python_version())
    for u,b,t,j in [(130,0,3,0),(150,0,3,12),(160,1,4,0),(185,0,4,22)]:
        ejemplo(u,b,t,"interior",ternas=j)
    for u,b,t,v in [(215,0,3,6),(240,0,4,5),(215,1,3,6),(270,0,5,8)]:
        ejemplo(u,b,t,"frontera",v=v)
    for v in (6,20,100,20000,500000):
        for t in (3,4,5):
            parametros_grandes(10**6,t,v)
    for k,v in sorted(estadistica.items()):print(k,v)
