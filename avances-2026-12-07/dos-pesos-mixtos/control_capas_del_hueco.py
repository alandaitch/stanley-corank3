"""Control de capas con y sin columnas binarias de cargas fijas."""
from collections import Counter
from itertools import accumulate, product
from random import Random


def prefijo(A):
    return A[0]==0 and all(y-x in (0,1) for x,y in zip(A,A[1:]))


def avanzar(A,B,l,extra):
    U=[min(x+l,y) for x,y in zip(A,B)]
    assert prefijo(U)
    # Elegir siempre la primera fila donde se pueda agregar la unidad.
    usadas=set()
    for _ in range(extra):
        for i in range(1,len(A)):
            if i in usadas or U[i]==B[i]:
                continue
            if U[i]==U[i-1] and (i==len(A)-1 or U[i]<U[i+1]):
                usadas.add(i)
                U[i]+=1
                break
        else:
            raise AssertionError((A,B,l,extra,U))
    assert prefijo(U)
    return U


def libres(A,B,c,cuenta):
    antes=A
    d=Counter()
    columnas=0
    for h in reversed(range(1,len(c))):
        while d[h]<c[h]:
            lugares=sum(y-x>=h for x,y in zip(A,B))
            assert lugares>0
            r=c[h]-d[h]
            parcial=r<lugares
            cuenta['pasos parciales']+=int(parcial)
            U=avanzar(A,B,h-1,r) if parcial else avanzar(A,B,h,0)
            d.update(y-x for x,y in zip(A,U) if x<y)
            A=U
            columnas+=1
    assert A==B and d==Counter({i:x for i,x in enumerate(c) if x})
    assert columnas<=max(y-x for x,y in zip(antes,B))
    assert columnas<=c[1]
    cuenta['máximo '+str(len(c)-1)]+=1


def particiones(t,h):
    if h==1:
        yield [0,t]
        return
    for a in range(t//h+1):
        for v in particiones(t-a*h,h-1):
            yield v+[a]


def ensayo(n,cuenta):
    estados=[list(accumulate((0,)+v)) for v in product([0,1],repeat=n-1)]
    for A in estados:
        for B in estados:
            d=[y-x for x,y in zip(A,B)]
            if min(d)<0:
                continue
            for h in range(1,max(d)+1):
                for c in particiones(sum(d),h):
                    if not c[h]:
                        continue
                    if h==2:
                        if c[1]<sum(v%2 for v in d):
                            continue
                    elif any(c[j]<sum(v>=j for v in d) for j in range(1,h)):
                        continue
                    libres(A,B,c,cuenta)


def binarias(A,B,cargas):
    w=sum(cargas)
    d=[y-x for x,y in zip(A,B)]
    t=0
    while t<max(d) and sum(min(t+1,v) for v in d)<=w:
        t+=1
    U=avanzar(A,B,t,w-sum(min(t,v) for v in d))
    # Construir una matriz de los márgenes y equilibrarla entre filas.
    resid=[u-x for u,x in zip(U,A)]
    M=[]
    for a in cargas:
        filas=sorted(range(len(A)),key=lambda i:-resid[i])[:a]
        M.append([int(i in filas) for i in range(len(A))])
        for i in filas:
            resid[i]-=1
    assert not any(resid)
    while True:
        P=A[:]
        for col in M:
            P=[x+y for x,y in zip(P,col)]
            if prefijo(P):
                continue
            i=next(j for j in range(1,len(A)) if P[j]-P[j-1] not in (0,1))
            lado=A[i]-A[i-1]
            for v in M:
                if v[i]!=v[i-1]:
                    v[i-1],v[i]=lado,1-lado
                    lado=1-lado
            break
        else:
            assert P==U and cargas==[sum(x) for x in M]
            return U


def con_binarias():
    cuenta=Counter()
    rng=Random(8013)
    for n in (18,40,81,110):
        for _ in range(20):
            # Estados de extremos con pendientes cero o uno.
            A=list(accumulate([0]+[int(rng.randrange(9)==0) for _ in range(n-1)]))
            B=list(accumulate([0]+[int(rng.randrange(9)!=0) for _ in range(n-1)]))
            B=[max(a,b) for a,b in zip(A,B)]
            d=[b-a for a,b in zip(A,B)]
            b=sorted([rng.randint(1,n//4) for j in range(n//2)],reverse=True)
            assert all(sum(b[:t])<=sum(min(t,v) for v in d) for t in range(1,len(b)+1))
            U=binarias(A,B,b)
            D=[y-x for x,y in zip(U,B)]
            for h in range(2,10):
                c=[0]+[sum(v>=j for v in D) for j in range(1,h)]
                saldo=sum(D)-sum(j*c[j] for j in range(1,h))
                if saldo<h:
                    break
                c.append(saldo//h)
                c[1]+=saldo%h
                libres(U,B,c,cuenta)
    print('Con binarias fijas',dict(sorted(cuenta.items())))


if __name__=='__main__':
    assert __debug__
    cuenta=Counter()
    for n in range(2,8):
        ensayo(n,cuenta)
    print('Todas las parejas de estados hasta siete filas',dict(sorted(cuenta.items())))
    con_binarias()
