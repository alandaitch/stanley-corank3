"""Dos colas. Python 3 sin dependencias. Control ilustrativo de la construcción."""
from math import comb, isqrt
from bisect import bisect_left
from collections import Counter
import sys
sys.dont_write_bytecode=True
from control_prefijos_dobles import apto, demandas, area
from control_torre_por_corridas import U, ejecutar


def pila(k,K,R,lam,mu,otros,delta,ms,C):
    cadenas=[lam]+otros+[mu]
    libres=k+K-1-sum(len(l)+1 for l in cadenas)
    bars=[len(l)+1 for l in cadenas]
    bars[1:1]=[1]*libres
    residual=delta
    previo=set()
    for j in range(1,k+1):
        assert len(bars)>=2 and sum(bars)==k+K-j
        assert bars[0]==1+sum(x>=j for x in lam)
        if mu[0]>=j:
            assert bars[-1]==1+sum(x>=j for x in mu)
        assert bars[1:1+ms[j]]==[1]*ms[j]
        t=min(ms[j]//2,residual)
        residual-=t
        fusion=bars[:1]+[2]*t+bars[1+2*t:]
        assert len(fusion)>=2
        for h in fusion:
            if h>=2:
                R[h-2]-=1
        parcial=0
        cortes=set()
        for h in fusion[:-1]:
            parcial+=h
            cortes.add(parcial)
        if j>1:
            assert all(x in previo or x+1 in previo for x in cortes)
        previo=cortes
        C['pisos']+=1
        if j==k:
            break
        activos=iter(l for l in cadenas if l[0]>=j)
        bajas=[i for i,h in enumerate(bars) if h>1 and j in next(activos)]
        if bajas:
            for i in reversed(bajas):
                bars[i]-=1
                if i!=bajas[-1]:
                    bars.insert(i+1,1)
        else:
            bars.remove(1)
    assert not residual and not any(R)


def construir(k,K,m,P,S,C):
    R=demandas(m)
    J=len(R)
    E=sum(m.values())
    assert apto(k,K,m,R)
    s=max(max(P),max(S))-2
    D=[r-U(P,i+2) for i,r in enumerate(R)]
    Y=[d-U(S,i+2) for i,d in enumerate(D)]+[0]
    b=sum(t>=k for t in D)
    assert 2<=b<s<=J
    for i in range(b+1,J+1):
        c=sum(h>=i+2 for h in S)
        assert not c or Y[i-1]>=(i+1)*min(c-1,(Y[i]+i+1)//(i+2))
    F=list(range(1,k))+[k]*(K-b-1)
    lam=[k]*b+[d for d in D[b:] if d]
    cola=[U(P,i+2) for i in range(b,J) if U(P,i+2)]
    pedidos=sorted(lam[b:]+cola)
    X,Z=len(lam)-b,len(cola)
    costo=0
    for t in pedidos:
        costo+=F.pop(bisect_left(F,t))-t
    ms=[0,0]
    veces=Counter(pedidos)
    for j in range(1,k):
        ms.append(max(0,ms[-1]+veces[j]-1))
    assert sum(ms)==costo<=X*Z and sum(h>0 for h in ms)<=X+Z
    B=D[0]-D[1]
    W=b*(X+Z)+comb(b,2)
    delta=max(0,(W+costo+isqrt(b*B+k)-E+1)//2)
    assert 5*delta<=B
    if delta:
        assert 2*delta<=costo-X-Z
    C['delta total']+=delta
    C['coste total']+=costo
    C['casos']+=1
    C['delta positivo']+=int(delta>0)
    C['b máximo']=max(C['b máximo'],b)
    w=K-s-2
    assert all(F[-i-1]>=k-max(0,i-w) for i in range(b+1))
    top={i+1:F[-i-1] for i in range(1,b+1)}
    top.update({j:k+1 for j in range(b+2,max(P))})
    A=[r-k for r in R[:b]]
    A[0]-=delta
    filas=[]
    while any(A):
        while A[-1]==0:
            A.pop()
        h=len(A)
        assert min(A)>0 and all(x>y for x,y in zip(A,A[1:]))
        assert len(F)>h
        u=[F[-1-i] if not filas else min(k,F[-1-h]+h-i) for i in range(h+1)]
        pagos=[min(a,b) for a,b in zip(A,u[1:])]
        l=sum(x==y for x,y in zip(pagos,u[1:]))
        assert pagos[:l]==u[1:l+1]
        if l:
            del F[-1-l:]
        for i in range(l,len(pagos)):
            F.pop(bisect_left(F,pagos[i]))
            if i==0:
                F.pop(bisect_left(F,pagos[i]))
        filas.append(pagos)
        A=[x-y for x,y in zip(A,pagos)]
    mu=filas[0]+cola
    for l in [lam,mu]+filas[1:]:
        assert all(a>h or a==h==k for a,h in zip(l,l[1:]))
    for rayos,lista,lim in [(P,mu,top),(S,lam,{j:k for j in range(2,max(S))})]:
        T={j:lista[j-2] if j-2<len(lista) else 0 for j in range(2,max(rayos)+1)}
        ejecutar(rayos,k,T,lim,C)
    pila(k,K,[r-t for r,t in zip(R,R[1:]+[0])],lam,mu,filas[1:],delta,ms,C)


def proyectivos():
    C=Counter()
    for r in range(4,15):
        for u in range(2,r+1):
            for v in range(2,u+1):
                K=r+u
                k=r*r-1+u+2*v
                P=[K]+[r]*(r-2)+[r-1]+[1]*(2*v)
                S=[r+v]*2+[r]*(r-2)+[1]*(2*u)
                m=Counter(h for h in P+S if h>1)
                m[r+1]+=r*(r-1)
                m[2]+=area(k,K)-sum(comb(h,2)*f for h,f in m.items())
                assert m[2]>=0
                construir(k,K,m,P,S,C)
    return C


def aritmeticos():
    C=Counter()
    for J,b in [(60,8),(75,10),(100,6),(100,8),(100,10),(120,8),(120,10)]:
        K=J+2
        E=(J+1)**2+1
        a=(E-2)*comb(b+2,2)+2*comb(K,2)
        k=isqrt(2*a)+2
        while area(k-1,K)>=a:
            k-=1
        t,z=divmod(area(k,K)-a,comb(b+2,2))
        rectas={K:2,b+2:E-2+t,2:z}
        construir(k,K,rectas,[K]+[1]*(k-K),[K]+[1]*k,C)
    return C


if __name__=='__main__':
    for nombre,f in [('Proyectivos extendidos',proyectivos),('Rebajas numéricas',aritmeticos)]:
        C=f()
        print(nombre)
        for a in sorted(C):
            print(a,C[a])
