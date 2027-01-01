"""Revisión de interpolación y pedidos sin usar el programa del autor."""
from itertools import combinations,accumulate
from math import comb


def estados(n):
    l=[(0,)]
    for _ in range(n-1):
        l=[a+(a[-1]+d,) for a in l for d in (0,1)]
    return l


def interpolacion(n,tope):
    E=estados(n)
    sucesores={}
    for A in E:
        posibles={}
        for B in E:
            d=[b-a for a,b in zip(A,B)]
            if min(d)>=0 and max(d)<=2:
                posibles[B]=d.count(2)
        sucesores[A]=posibles
    pruebas=0
    for A in E:
        caminos={A:1}
        for m in range(1,tope+1):
            nuevos={}
            for B,w in caminos.items():
                for C,r in sucesores[B].items():
                    nuevos[C]=nuevos.get(C,0)|(w<<r)
            caminos=nuevos
            for C in E:
                d=[c-a for a,c in zip(A,C)]
                if min(d)<0:continue
                minimo=sum(max(0,j-m) for j in d)
                maximo=sum(j//2 for j in d)
                pedido=0 if max(d)>2*m else (2<<maximo)-(1<<minimo)
                assert pedido==caminos.get(C,0)
                pruebas+=1
    return pruebas


def cortes(n,r):
    for t in range(r+1):
        for z in combinations(range(1,n+1),2*t):
            salto=[0]*n
            for u,v in zip(z[::2],z[1::2]):
                salto[u:v]=[1]*(v-u)
            yield list(accumulate(salto))


def perfiles(n):
    t=comb(n,2)
    # Estados con soporte de saltos unión de hasta dos intervalos.
    por_c=[[] for _ in range(t+1)]
    for A in cortes(n,2):
        c=sum(A)
        q=sum(x//2 for x in A)
        q0=sum((r-x)//2 for r,x in enumerate(A))
        por_c[c].append((A,q,q0))
    total=extremos=0
    for c,candidatos in enumerate(por_c):
        D=t-c
        for q in range(1+c//3):
            p=c-2*q
            m=max(2,(2*p+q+n-1)//n)
            max_q0=min(D//3,1-q) if n==4 else D//3
            if max_q0<0:continue
            for A,u,v in candidatos:
                if q<=u and max_q0<=v and max(A)<=2*m and sum(max(0,a-m) for a in A)<=q:
                    break
            else:
                raise AssertionError((n,c,p,q,m,D,max_q0))
            for q0 in range(max_q0+1):
                assert sum(A)==c and 0<=q<=u and 0<=q0<=v
                assert p>=q and D-2*q0>=q0
                total+=1
            extremos+=1
    return extremos,total


if __name__=="__main__":
    assert __debug__
    print('intervalos de interpolación',sum(interpolacion(n,5) for n in range(1,8)))
    t=z=0
    for n in range(3,21):
        a,b=perfiles(n)
        print(n,a,b)
        t+=a
        z+=b
    print('extremos',t,'total',z)
