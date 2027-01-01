"""Controles de las columnas y las duraciones. Python 3.10+."""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import combinations,combinations_with_replacement,product
from platform import python_version


def rango(M):
    piv={}
    for w in M:
        v=list(map(Fraction,w))
        for i in range(len(v)):
            if v[i]==0:
                continue
            if i not in piv:
                piv[i]=[a/v[i] for a in v]
                break
            v=[a-v[i]*b for a,b in zip(v,piv[i])]
    return len(piv)


def prueba_columnas():
    # Use una recta de cinco puntos, dos exteriores y solo rectas de dos puntos fuera.
    l=tuple(range(5))
    L=[l]+[(i,j) for i in l for j in (5,6)]+[(5,6)]
    F=Counter(x for R in L for x in R)
    F.subtract(range(7))
    F[-1]=1
    h=1-7+sum(len(R)-1 for R in L)
    assert h==9
    for caso in range(7):
        dest={R:R[0] for R in L}
        dest[l]=-1
        if caso in [0,1]:
            dest[0,5]=1
            dest[1,6]=0
            if caso==1:
                dest[0,6]=1
                dest[1,5]=0
        elif caso in [2,3]:
            dest[0,5]=5
            if caso==3:
                dest[5,6]=0
        elif caso==4:
            dest[l]=0
            dest[0,5]=-1
        else:
            dest[l]=5
            if caso==5:
                dest[5,6]=-1
        faltan=F.copy()
        faltan.subtract(dest.values())
        assert min(faltan.values())>=0 and sum(faltan.values())==h
        A=list(dest.items())+[((),i) for i in faltan.elements()]
        D=[[int(i in R)-int(i==k or k==-1) for i in range(7)] for R,k in A]
        assert rango(D)==3
        # Para cada duración deje elegir un coeficiente cero o uno.
        # Ensaye todos los vectores exteriores en [-3,3]^2 y otro parámetro.
        posibles=[]
        for x,y,t in product(range(-3,4),repeat=3):
            Q=x+y
            a=[t,0,0,0,0,x,y]
            if caso==4:
                a[0],a[1]=0,t
            def val(R,k):
                return (sum(a[i] for i in R) if R else 1)-(a[k] if k>=0 else sum(a)-1)
            if any(val(R,k)<0 for R,k in A):
                continue
            posibles.append((x,y,t))
            if caso<=3:
                assert min(x,y)>=0 and Q in [0,1] and abs(t)<=1
                if caso<=1:
                    assert (caso+1)*abs(t)<=Q
                elif Q==0:
                    assert t>=0
            else:
                if min(x,y)<0:
                    assert Q>=4 and caso!=6
                elif caso==4:
                    assert y<=1
                elif caso==6:
                    assert Q<=2
        assert posibles
        print('Caso formal',caso,'columnas admisibles',len(posibles),'rango del conjunto',rango(posibles))


def idperfil(P):
    n=sum(P[0])
    C=Counter()
    for j in range(1,len(P)+1):
        for I in combinations(P,j):
            X=tuple(map(min,zip(*I)))
            for k in (1,2,3):
                for J in combinations(X,k):
                    C[n-sum(J)]+=(-1)**(j+k)
    C.pop(0)
    return tuple(sorted((m,b) for m,b in C.items() if b))


def duraciones(P):
    alturas=sorted({0}|{p[2] for p in P},reverse=True)
    vida=[0]*len(P)
    for z,t in zip(alturas,alturas[1:]):
        for i,(x,y,u) in enumerate(P):
            if u>=z and not any(j!=i and a>=x and b>=y and c>=z for j,(a,b,c) in enumerate(P)):
                vida[i]+=z-t
    assert min(vida)>0
    return vida


def prueba_sitios():
    num=0
    ajustes=0
    for n in range(6,10):
        # Recta de cinco puntos y un único exterior.
        ref=defaultdict(list)
        for a in combinations_with_replacement(range(1,n),5):
            x=n-sum(a)
            if x<=0:
                continue
            masas=[sum(a)]+[t+x for t in a]
            C=Counter(masas)
            C.subtract(a)
            C[x]-=4
            key=tuple(sorted((m,b) for m,b in C.items() if b))
            ref[key].append(sorted(masas,reverse=True)[1])
        pts=[(x,y,n-x-y) for x in range(1,n) for y in range(1,n-x)]
        for P in combinations(pts,4):
            num+=1
            for w2 in ref.get(idperfil(P),()):
                for i in range(3):
                    S=tuple(t[i:]+t[:i] for t in P)
                    assert max(duraciones(S))<w2
                    ajustes+=1
    assert ajustes
    print('Conjuntos de cuatro sitios',num,'ejes controlados en coincidencias',ajustes)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones')
    print('Python',python_version())
    prueba_columnas()
    prueba_sitios()
