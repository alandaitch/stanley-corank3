"""Control independiente de la pieza de ocho y de las estimaciones. Python 3.10+."""
from collections import Counter
from itertools import combinations,product,accumulate
from math import comb
from platform import python_version

def pieza():
    # Reconstruya las edades sin usar la tabla.
    R=set(product(range(8),range(24)))
    H={(x,y) for x,y in R if x<=5 and y<=21 and (8-x-7*y)%16 in [3,4,5,9,12,15]}
    U=H|{(x+1,y) for x,y in H}|{(x,y+1) for x,y in H}
    A={p:0 for p in R-U}
    for x,y in sorted(U,key=sum,reverse=True):
        A[x,y]=1+min(A.get((x+1,y),3),A.get((x,y+1),3))
        if A[x,y]==2:
            assert (x+1,y) in R and (x,y+1) in R
    assert Counter(A.values())=={0:93,1:49,2:50}
    return U,[''.join(str(A[x,y]) for x in range(8)) for y in range(23,-1,-1)]

def datos(u,v,bX,tX,bA,tA):
    # Una recta A y todas las otras parejas ordinarias.
    B=Counter({1:u-v,2:bA,3:tA})
    E=[1]*v+[2]*bX+[3]*tX
    s=len(E)
    k=sum(E)
    w=sum(i*t for i,t in B.items())
    n=w+k
    W=n-4
    m=sum(B.values())+s
    extras=Counter(x+y for x,y in combinations(E,2))
    for x in E:
        for y,t in B.items():
            extras[x+y]+=t
    recortes=sum(c*max(0,X-4) for X,c in extras.items())
    if recortes>k:
        return
    F=Counter({i:t*s for i,t in B.items()})
    for x in E:
        F[x]+=m-2
    T=1-m+(m-s-1)+sum(extras.values())
    D=sum(c*max(0,X-3) for X,c in extras.items())-k
    J=2*T-F[1]
    tau=1-tX-tA+max(0,tA-1)+tA*tX+comb(tX,2)
    assert D>=0 and tau<=v+4 and D>=66*tau
    assert J-2*D>=-F[3]
    if tX:
        assert bA+tA<=k
        assert T-J>=v*(u-8)-196
    return W,k,extras,F,T,D,J,tau


def tablero(U,u,v,tX,tA):
    W,k,C,F,T,D,J,tau=datos(u,v,0,tX,0,tA)
    p=max(D-J,0)
    assert p>0 and D>=50*p
    assert T-J>=(24*k-148)*p+5*k+k*k
    # Ponga los demás intervalos por la izquierda, en orden de masa.
    alturas=[W-i for i in range(k)]
    i=0
    for a,c in sorted(C.items()):
        for _ in range(c):
            b=max(0,a-4)
            alturas[i:i+b]=[W-i-b]*b
            i+=b
    assert i<=k
    B={(x,y) for x,H in enumerate(alturas) for y in range(H)}
    S=set(B)
    for t in range(p):
        S-={(x,y+t*24) for x,y in U}
    h=24*p
    for t in range(D-50*p):
        x=k-1-(t%k)
        y=h+3*(t//k)
        S.remove((x,y))
        S.remove((x,y+1))
    assert h+3*((D-50*p+k-1)//k)<=W-k and J-D+p==0
    # Calcule cada coeficiente por intervalos en la tercera coordenada.
    n=W+4
    r=n-3
    cambios=[0]*(r+2)
    minima={}
    for x,y in sorted(B,key=sum,reverse=True):
        z=x+y if (x,y) in S else min(minima.get((x+1,y),n),minima.get((x,y+1),n))
        assert z<=x+y+2
        minima[x,y]=z
        cambios[x+y]+=1
        cambios[x+y+r-z+1]-=1
    h=list(accumulate(cambios))[:-1]
    assert h[-1]==len(S)==T and h[-2]==T+J and h[-3]==T+J+D
    # Recomponga el numerador hasta el último grado.
    P=Counter({0:1,k:-1})
    for a,c in C.items():
        P[n-a]-=c
    for a,c in F.items():
        P[n-a]+=c
    for j in range(r+1):
        assert sum((-1)**i*comb(3,i)*h[j-i] for i in range(min(j,3)+1))==P[j]
    return len(h),len(S),p


def grande():
    total=0
    for s in (6,7):
        for v in range(s+1):
            for tX in range(s-v+1):
                bX=s-v-tX
                k=v+2*bX+3*tX
                for bA,tA in product(range(22),repeat=2):
                    if tA+tX==0:
                        continue
                    d=datos(5000,v,bX,tX,bA,tA)
                    if d is None:
                        continue
                    W,k,_,F,T,D,J,tau=d
                    total+=1
                    if tX and v:
                        assert T-J>=(24*k-148)*max(0,D-J)+5*k+k*k
                    elif tX and bX and tX+tA>1:
                        assert J>=D
                        assert 2*(T-J)+min(D,J-D)>=2*(k*k+7*k)
                    else:
                        assert not tX or (bX and tX==1)
                        if J>=2*D:
                            assert F[1]>=W+k and F[1]+3*(J-2*D)>=2*(W+k)
                        else:
                            assert 3*((2*D-J+k-1)//k)<=W-k and T-D>=W+4*k
    return total


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones')
    print('Python',python_version())
    U,tabla=pieza()
    print('Edades por la regla modular')
    print(*tabla,sep='\n')
    print('Casos admisibles con 5000 unitarios',grande())
    ensayos=[]
    for s in [6,7]:
        for u in [500,750,5000]:
            for tA in [2,3,4]:
                ensayos.append(tablero(U,u,s-1,1,tA))
    print('Tableros',len(ensayos),'coeficientes',sum(a for a,b,c in ensayos),
          'maximales',sum(b for a,b,c in ensayos),'piezas',sum(c for a,b,c in ensayos))
