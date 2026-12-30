"""Control independiente TRCI1. Ejecutar con aserciones activas."""
from collections import Counter
from fractions import Fraction as F
from math import lcm


def familia(c,u):
    yield 3*c,[(2*c,u),(2*c,2*c),(2*c+u,c),(3*c-u,2*c+u),(3*c,c+u),(3*c,0)]
    yield 3*c-u,[(c,c),(2*c-u,2*c-u),(2*c,c-u),(3*c-u,c),(3*c,0)]
    yield 3*c,[(c,c-u),(2*c-u,3*c-u),(2*c,2*c-u),(3*c-u,2*c),(3*c,c),(3*c,0)]


def objetivo(c,u,k):
    C=Counter()
    for n,h in [
        [(6,0),(-10,c),(4,3*c),(1,c+u),(1,2*c-u),(-1,2*c+u),(-1,3*c-u)],
        [(5,0),(-7,c),(-3,2*c),(2,3*c),(1,c+u),(1,2*c-u),(2,3*c-u),(-1,2*c-2*u)],
        [(6,0),(-8,c),(-2,2*c),(1,3*c),(-1,2*c-u),(3,2*c+u),(2,3*c-u),(-1,c+2*u)]
    ][k]:
        C[h+0*c]+=n
    return C


def igual(A,B):
    assert not A-B and not B-A


class Forma(tuple):
    """Par de coeficientes de una forma lineal en c,u."""
    def __add__(self,t):
        if t==0:
            return self
        return Forma((self[0]+t[0],self[1]+t[1]))
    __radd__=__add__
    def __sub__(self,t):
        return self+(-1)*t
    def __rmul__(self,n):
        return Forma((n*self[0],n*self[1]))
    def val(self,x):
        return self[0]+self[1]*x


def simbolico():
    c=Forma((1,0))
    u=Forma((0,1))
    # Tratamos formas enteras sin identificar exponentes distintos.
    puntos=sorted({F(n,d) for d in range(1,9) for n in range(d//2+1)})
    cajas=0
    for k,(H,P) in enumerate(familia(c,u)):
        P=[(x,y+0*c) for x,y in P]
        for a,b in zip(puntos,puntos[1:]):
            def clave(t):
                return t.val((a+b)/2)
            def le(t,s):
                for r in [a,b]:
                    assert t.val(r)<=s.val(r)
            def cortes(L,fin):
                U=sorted({0*c,fin,*L},key=clave)
                R=list(zip(U,U[1:]))
                for x,y in R:
                    le(x,y)
                return R
            Q=Counter()
            for x,X in cortes([i for i,j in P],3*c):
                for y,Y in cortes([j for i,j in P],H):
                    V=[i+j+n*H for i,j in P for n in (0,1)
                       if clave(i)>=clave(X) and clave(j+n*H)>=clave(Y)]
                    v=min(V,key=clave)
                    for z in V:
                        le(v,z)
                    le(X+Y,v)
                    le(v,x+y+3*c)
                    for i,s in ((x,-1),(X,1)):
                        for j,t in ((y,-1),(Y,1)):
                            Q[v-i-j]+=s*t
                    cajas+=1
            igual(Q,objetivo(c,u,k))
    print("intervalos",len(puntos)-1,"cajas",cajas)

def finito(c,M,h,marcas):
    W=c*M
    A=[10**9]*(W+2)
    C=Counter()
    for y in range(h,0,-1):
        for x in range(W,0,-1):
            A[x]=0 if (x,y) in marcas else min(A[x],A[x+1])+1
        if y==h:
            assert max(A[1:-1])<c
        C.update(A[1:-1])
    assert max(C)<=5*c-2
    assert C[0]==len(marcas)
    assert all(C[j]==(j+1)*len(marcas) for j in range(c))
    return C


def controles():
    periodos=rectangulos=bloques=celdas=0
    for c in range(2,18):
        for u in range(1,c//2+1):
            for k,(H,P) in enumerate(familia(c,u)):
                Q=Counter()
                for x in range(1,3*c+1):
                    for y in range(H):
                        z=min(i-x+(j-y)%H for i,j in P if i>=x)
                        Q[z]+=1
                A=Counter()
                for z,n in Q.items():
                    A[z]+=n
                    A[z+1]-=2*n
                    A[z+2]+=n
                igual(A,objetivo(c,u,k))
                assert max(Q)<=3*c-2
                assert all(Q[j]==(j+1)*len(P) for j in range(c))
                periodos+=1
                celdas+=sum(Q.values())
                if c>10:
                    continue
                for M in [3,5]:
                    p=(M-3)*c
                    def cerrar(h,interior):
                        marcas={(p+i,y) for i,y in interior}
                        marcas.update((p+i,h+c) for i in (c,2*c,3*c))
                        n,r=divmod(h+c,c)
                        assert n>=r
                        for t in range(1,n+1):
                            marcas.update((i,t*c+min(t,r)) for i in range(c,p+1,c))
                        return finito(c,M,h+c,marcas)
                    valores=[]
                    for n in [c,c+1]:
                        h=c-1+n*H
                        marcas=[(i,c+j+t*H) for i,j in P for t in range(n)]
                        if M==3:
                            C=cerrar(h,marcas)
                            valores.append(C)
                            bloques+=1
                            celdas+=sum(C.values())
                        else:
                            C=cerrar(h,marcas)
                            bloques+=1
                            celdas+=sum(C.values())
                    if M==3:
                        igual(valores[1],valores[0]+Q)
                    if k==0:
                        a,b=c+u,2*c-u
                        h=lcm(a,b)*c
                        marcas=[(a,y) for y in range(b,h+1,b)]
                        marcas.extend((3*c,y) for y in range(a,h+1,a))
                        C=cerrar(h,marcas)
                        rectangulos+=1
                        celdas+=sum(C.values())
    print("periodos",periodos,"bloques",bloques,"rectangulos",rectangulos)
    print("celdas",celdas)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Activar aserciones.")
    simbolico()
    controles()
    print("Sin diferencias.")
