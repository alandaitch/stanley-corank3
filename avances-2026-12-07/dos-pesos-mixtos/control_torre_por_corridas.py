"""Verificación de TORRE_POR_CORRIDAS. Python 3 sin dependencias."""
from collections import Counter
from itertools import combinations_with_replacement
import sys
sys.dont_write_bytecode=True
from control_prefijos_dobles import demandas, apto, resolver


def U(F,j):
    return sum(max(0,h-j) for h in F)


def techo(a,b):
    return -((-a)//b)


def ejecutar(F,k,T,cap,C):
    largo=sum(F)
    assert k<=largo
    M=max(F)
    alturas=[]
    d=0
    for j in range(M-1,1,-1):
        c=sum(h>j for h in F)
        assert len(alturas)==U(F,j+1)+(j+1)*d
        assert d<=c
        if T[j]>=cap[j]:
            g=c
        else:
            g=min(c,max(d,techo(T[j+1]-U(F,j+1),j+1)))
            C['etapas ajuste']+=1
            C['ajustes divididos']+=int(d<g<c)
        for _ in range(d,g):
            alturas.extend(reversed(range(j+1)))
        alturas.extend([j]*(c-g))
        if d==c:
            C['etapas sin ficha']+=1
        if g+1<c:
            C['mesetas']+=1
        assert 1+max(a for a,b in enumerate(alturas) if b==j)==U(F,j)+j*min(c-1,g)
        d=g
    c=sum(h>1 for h in F)
    alturas.extend([1,0]*(c-d))
    alturas.extend([0]*(len(F)-c))
    assert Counter(alturas)==Counter(v for h in F for v in range(h))
    assert alturas[-1]==0
    assert all(v<=z+1 for v,z in zip(alturas,alturas[1:]))
    defecto=False
    for a,v in enumerate(alturas,1):
        if v<2:
            assert not v or alturas[a]==0
            continue
        assert a>k or a<=T[v]
        if alturas[a]>=v:
            assert a<=k and T[v+1]<a<=T[v]
            defecto=True
    C['torres']+=1
    C['con defectos']+=int(defecto)
    C['pasos']+=len(alturas)


def control_S():
    C=Counter()
    for r in range(1,5):
        for F in combinations_with_replacement(range(2,8),r):
            M=max(F)
            if M<3:
                continue
            for l in range(4):
                for Y in combinations_with_replacement(range(3,9),l):
                    X={j:U(Y,j) for j in range(2,M+1)}
                    for k in range(1,sum(F)+1):
                        T={j:min(k,U(F,j)+X[j]) for j in X}
                        C['listas']+=1
                        for j in range(2,M):
                            c=sum(h>j for h in F)
                            if T[j]<k and X[j]<j*min(c-1,techo(X[j+1],j+1)):
                                break
                        else:
                            if any(T[j]<min(k,U(F,j)+j*(sum(h>j for h in F)-1))
                                   for j in range(2,M)):
                                C['fuera de descensos puros']+=1
                            ejecutar(F,k,T,{j:k for j in T},C)
    return C


def control_P():
    C=Counter()
    for m in range(5,32):
        for l in range(m):
            # Planos de orden m, quitando l puntos del común.
            k,K=m*m-2-l,m+1
            P=[m]*(m-1)+([m-1-l] if m>l+1 else [])
            rectas={m+1:m*(m-1-l)-1,m:m*(l+2)}
            if m-1-l>=2:
                rectas[m-1-l]=1
            if rectas[m+1]<1:
                continue
            R=demandas(rectas)
            assert apto(k,K,rectas,R)
            B=m
            s=B-2
            if R[s-1]-U(P,B-1)<k:
                continue
            if l==3:
                assert R[s-1]==2*m*m-3*m-2
                assert R[s-1]-k<(m-1)**2
            w=K-s-2
            etiquetas=resolver(k,K,R,s,Counter())[1]+[0]*B
            T={j:etiquetas[j-2] for j in range(2,B+1)}
            cap={j:k-max(0,j-1-w) for j in T}
            C['extremo extra']+=int(T[B]>0 and T[B-1]<cap[B-1])
            C['fuera de descensos puros']+=int(any(
                T[j]<min(k,U(P,j)+j*(sum(h>j for h in P)-1)) for j in range(2,B)))
            ejecutar(P,k,T,cap,C)
    return C


def control_extra():
    C=Counter()
    k,K=14,6
    rectas={6:7,4:5,2:40}
    P=[4,4,4,1,1]
    R=demandas(rectas)
    assert apto(k,K,rectas,R) and R==[38,26,14,7]
    L=resolver(k,K,R,2,C)
    assert L[:2]==[[14,14,13,7],[14,12,1]]
    ejecutar(P,k,{2:14,3:12,4:1},{2:14,3:14},C)
    return C


if __name__=='__main__':
    for nombre,f in [('S numerico',control_S),('P proyectivo',control_P),('P adicional',control_extra)]:
        print(nombre)
        C=f()
        for a in sorted(C):
            print(a,C[a])
