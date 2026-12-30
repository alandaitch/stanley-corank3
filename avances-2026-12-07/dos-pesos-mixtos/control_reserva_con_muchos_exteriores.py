"""Control de recortes y cambios de RMEX1. Python 3.10 o superior."""
from collections import Counter

def histograma(m,W,H,u,B):
    fila=[B+2]*(W+2)
    q=Counter()
    for y in range(H,0,-1):
        for x in range(W,0,-1):
            z=0 if (x,y) in m else 1+min(fila[x+1],fila[x])
            assert z<=B
            q[z]+=1
            fila[x]=z
    assert q[0]==len(m)
    for j in range(u):
        assert q[j]==(j+1)*q[0]
    return q

def bloque(m,x,y,w,h,u):
    assert u<=w<2*u
    k=2*u-(w-u) if w>u else u
    n,r=divmod(h,k)
    assert n>=r
    for i in range(n):
        if w>u:
            m.add((x+u,y+u))
        y+=k+(i<r)
        m.add((x+w,y))

def recorte(u,c,b):
    H=b+u
    d=c-u
    D=c+u-2
    B=c+b-2
    ancho=2*u+c
    T=H+c+4*u*u
    m=set()
    for y in (0,T):
        m.update({(u,y+u),(2*u,y+c),(ancho,y+u),(ancho,y+H)})
        bloque(m,0,y+c,2*u-d,b-d,u)
        for x,w,h in [(0,u,c),(u,u,c),(2*u,c,u)]:
            m.add((x+w,y+H+h))
            bloque(m,x,y+H+h,w,T-H-h,u)
    q=histograma(m,ancho,2*T,u,B)
    for j in range(D+1,B+1):
        def R(s):
            return sum(0<=j-i<b for i in range(s))
        assert q[j]==2*(2*R(c)-R(u)),(u,c,b,j,q[j])
    return 2*T*ancho

def cambio(a,j):
    k=j-a+2
    extra=(-k)%a
    h=k+extra*(a+1)
    y=h
    m={(2*a,h)}
    for i in range(extra):
        y-=(k if i==0 else a+1)
        m.add((2*a,y))
    m.update((a,y) for y in range(a,h+1,a))
    q=histograma(m,2*a,h,a,j)
    normal={(x,y) for y in range(a,h+1,a) for x in (a,2*a)}
    p=histograma(normal,2*a,h,a,j)
    assert q[j]-p[j]==1
    return 4*a*h

if __name__=='__main__':
    n=t=0
    for u in range(2,13):
        for c in range(u+1,2*u):
            for b in (4*u*u+c,5*u*u+1,8*u*u+u):
                t+=recorte(u,c,b)
                n+=1
    print('Recortes dobles',n,'celdas',t)
    n=t=0
    for a in range(1,13):
        for j in range(2*a if a>1 else 1,81):
            t+=cambio(a,j)
            n+=1
    print('Cambios',n,'celdas',t)
    n=0
    for K in range(2,121):
        for L in range(1,K):
            for S in range(L+1,K+1):
                assert S*(K-L)-(K-S)*L==K*(S-L)>0
                n+=1
    print('Comparaciones del apartado 4',n)
