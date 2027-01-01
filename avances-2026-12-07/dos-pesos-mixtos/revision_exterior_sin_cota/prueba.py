"""Control auxiliar de la reducción a una recta de masa dominante."""
from collections import Counter
from itertools import combinations
from math import comb, isqrt
from fractions import Fraction as F
from random import Random


def vec(w,j):
    return max(0,sum(w)-j-1)-sum(max(0,a-j-1) for a in w)


def distancias(ancho,pilas):
    """Apilar (veces,alto,partes), cerrando las filas altas."""
    prev=[9**9]*(ancho+1)
    salida=Counter()
    for n,a,b in pilas:
        assert sum(b)==ancho
        tope=set()
        x=0
        for h in b:
            x+=h
            tope.add(x-1)
        for y in range(a*n):
            z=[9**9]*(ancho+1)
            for p in reversed(range(ancho)):
                z[p]=0 if y==0 or (y%a==0 and p in tope) else 1+min(prev[p],z[p+1])
                salida[z[p]]+=1
            prev=z
    return salida


def ejemplo(e,a,p):
    # e puntos exteriores dobles, una recta A y 3e transversales
    # con dos de los exteriores y un centro cada una.
    s=a+3
    K=2*e
    u=e
    M=isqrt(e)*K
    centros=[a]*(e*e)+[1]*u
    pt=[s+1] if p else []
    w=centros+pt+[2]*e
    n=sum(w);r=n-3
    m=len(w)
    c=len(centros)+len(pt)
    A=tuple(range(c))
    Q=range(c,m)
    lineas=[A]
    pares=list(combinations(Q,2))
    raros=3*e
    assert raros<=len(pares)
    for i,(x,y) in enumerate(pares[:raros]):
        lineas.append((i,x,y))
    lineas.extend(pares[raros:])
    for i in A:
        ya=pares[i] if i<raros else ()
        lineas.extend((i,x) for x in Q if x not in ya)
    assert sum(comb(len(l),2) for l in lineas)==comb(m,2)
    masas=Counter(sum(w[i] for i in l) for l in lineas)
    f=Counter(i for l in lineas for i in l)
    P=Counter()
    for i,v in enumerate(w):
        P[v]+=f[i]-1
    def z(x):return comb(x+2,2) if x>=0 else 0
    def h(d):
        return z(d)-sum(num*z(d-n+x) for x,num in masas.items())+sum(num*z(d-n+x) for x,num in P.items())
    q=[h(r-j)-(h(r-j+1) if j else 0) for j in range(s)]
    assert min(q)>0 and h(r-s+1)>=h(r-s)
    if not p:assert 2*q[0]-q[1]==P[1]
    buenas=[l for l in lineas[1:] if not p or c-1 not in l]
    t=Counter(tuple(w[i] for i in l) for l in buenas)
    V=[sum(nu*vec(v,j) for v,nu in t.items()) for j in range(s)]
    B=sum(w[:c])-(s+1)
    assert q==[v+(0 if p else e*max(0,1-j)-K) for j,v in enumerate(V)]
    d=a+1
    assert q[d:]==([6*e,3*e] if p else [4*e,e])
    if p:
        alturas=[B+2*j for j in reversed(range(e)) for _ in range(2)]
    else:
        alturas=[B+K-j for j in range(K)]
    assert sum(alturas)==sum(q)
    # Retener todos los centros con terna, M centros de peso a
    # adicionales para garantizar V'_j >= M y todos los unitarios.
    descartados=e*e-M-raros
    assert descartados>0
    v2=[V[j]-descartados*e*vec((a,2),j) for j in range(s)]
    assert min(v2[:d])>=M
    assert 2*v2[0]-v2[1]==e*e
    ret=distancias(K,[(descartados,a,[2]*e)])
    assert max(ret)<d
    q2=[q[j]-ret[j] for j in range(s)]
    assert min(q2)>0 and q2[d:]==q[d:]
    err=max(abs(v-z) for v,z in zip(v2,q2))
    assert err<=(s+1)*K
    assert B-descartados*a>=M-(s+1)
    assert sum(q2)==sum(alturas)-K*a*descartados
    return len(lineas),sum(ret.values()),err


def compresion(seed):
    # Perfiles sintéticos con un mismo a y tres tipos de partición.
    rng=Random(seed)
    a=rng.randrange(1,6)
    b=rng.randrange(2,7)
    K=2*b*rng.randrange(4,11)
    l=K//(2*b)
    # Se reemplazan dos partes b por una 2b, un número variable de veces.
    s=a+2*b-1
    w=[rng.randrange(1,8) for _ in range(l+1)]
    u=sum(w);v=sum(i*j for i,j in enumerate(w))
    def partes(i):
        return [2*b]*i+[b]*(2*l-2*i)
    def perfil(i,j):
        return sum(vec((a,z),j) for z in partes(i))
    y=F(v,l)
    x=u-y
    T=[sum(n*perfil(i,j) for i,n in enumerate(w)) for j in range(s)]
    assert T==[x*perfil(0,j)+y*perfil(l,j) for j in range(s)]
    R=distancias(K,[(int(x),a,partes(0)),(int(y),a,partes(l))])
    assert max(R)<s
    assert sum(R.values())==K*a*(int(x)+int(y))
    assert max(abs(T[j]-R[j]) for j in range(s))<=4*s*K
    return int(y.denominator>1),sum(R.values())


if __name__=='__main__':
    tot=Counter()
    for e in (10,12,16,24):
        for a in range(2,6):
            for p in (False,True):
                n,c,d=ejemplo(e,a,p)
                tot['geometrias']+=1
                tot['rectas']+=n
                tot['celdas']+=c
                tot['error maximo']=max(tot['error maximo'],d)
    print(dict(tot))
    print('Perfiles 200, no enteros y celdas',*[sum(v) for v in zip(*(compresion(i) for i in range(200)))])
