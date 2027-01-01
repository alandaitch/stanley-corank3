"""Controles aritméticos de la cota. Python 3.12, con aserciones."""
from itertools import product, combinations
from fractions import Fraction
from math import isqrt, ceil, lcm
from collections import Counter


def punto(rayos, pesos):
    return tuple(sum(x*y for x,y in zip(col, pesos)) for col in zip(*rayos))


def bajar(rayos, pesos, P):
    c = tuple(ceil(Fraction(t, P))-1 for t in pesos)
    b = tuple(t-q*P for t,q in zip(pesos,c))
    assert all(0<t<=P for t in b)
    a, y = punto(rayos,pesos), punto(rayos,b)
    assert all(0<i<=j and int(i)==i for i,j in zip(y,a))
    assert all(u==v+P*w for u,v,w in zip(a,y,punto(rayos,c)))
    return a,y,c


def cubo(a):
    # Para tres puntos no colineales una terna de anchuras es el certificado.
    n = sum(a)
    objetivo = Counter({0:1, n:-1})
    for x in a:
        objetivo[x] -= 1
        objetivo[n-x] += 1
    serie = Counter()
    for r in range(4):
        for s in combinations(a,r):
            serie[sum(s)] += (-1)**r
    assert serie==objetivo


def tres():
    D = isqrt(3*6**2)
    M = isqrt(4*6**3)
    P = lcm(*range(1,D+1))
    Q = isqrt(3**3*M**4)
    R = [(1,0,0),(M,1,0),(M*M+M,M,1)]
    assert max(map(sum,R))<=Q
    print('m=3 h=1 D M P Q cota',D,M,P,Q,3*P*Q)
    a,y,c = bajar(R,[8*P,11*P+17,30*P+1],P)
    assert sum(a)>3*P*Q>=sum(y)
    cubo(y)
    cubo(a)
    rep = punto(R,[1,1,1])
    cubo(rep)
    print('original reducido representante',a,y,rep)
    total = 0
    for x,z,w in product(range(-M,M+1),repeat=3):
        if x==z==w==0:
            continue
        valores = [x*i+z*j+w*k for i,j,k in R+[a,y,rep]]
        if valores[-1]<0:
            valores = [-u for u in valores]
        assert min(valores[:3])>=0 and min(valores[3:])>0
        total += 1
    print('signos no nulos',total)


def fracciones():
    # Cono auxiliar 2x>=y>=z>=0. Fibra 2u=x, 3v=z.
    # La traslación por seis veces un rayo conserva los dos residuos.
    R = [(1,0,0),(1,2,0),(1,2,2)]
    total = exitos = saltos = 0
    for t in product(range(30),repeat=3):
        if not t[2] or sum(t)%2:
            continue
        r = [u for u,v in zip(R,t) if v]
        p = [Fraction(v,2) for v in t if v]
        a,b,c = bajar(r,p,6)
        total += 1
        saltos += a!=b
        assert (2*a[0]==a[1])==(2*b[0]==b[1])
        assert (a[1]==a[2])==(b[1]==b[2])
        assert (a[0]%2,a[2]%3)==(b[0]%2,b[2]%3)
        if b[0]%2 or b[2]%3:
            continue
        u,v = b[0]//2,b[2]//3
        for (x,_,z),q in zip(r,c):
            u += 3*q*x
            v += 2*q*z
        assert 2*u==a[0] and 3*v==a[2]
        exitos += 1
    print('cono auxiliar casos restas efectivas extensiones',total,saltos,exitos)


if __name__=='__main__':
    assert __debug__
    tres()
    fracciones()
