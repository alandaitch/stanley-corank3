"""Recuento independiente de NUEVE_UNITARIOS, §§4–6. Python 3.10+."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from collections import Counter
import platform

conteo=Counter()

def techo(n,m):
    return -((-n)//m)

def bmax(v,z):
    return v+2*z+comb(v,2) if v else z

def grandes():
    for u in range(9,40):
        for a in range(2,u+1):
            v=u-a;c=min(a,v+1)
            for i in (0,1):
                # b = pb*z+qb. Se calculan las pendientes de las diferencias.
                pb=i*(2 if v else 1)
                qb=i*(v+comb(v,2))
                coste=max(Q(1),Q(c,2))
                pf=pb*v+u-2*coste
                qf=(qb-1)*v-v*coste
                ps=4+2*pb
                qs=u+v-4+2*qb
                delta1=pf-ps
                delta2=4*pf-6-2*ps
                inicial1=delta1*112+qf-qs+2
                inicial2=delta2*112+4*qf-3*v*(2*a+v-1)+7-2*qs
                if (u,a)!=(9,5):
                    assert delta1>=0 and inicial1>=0
                else:
                    assert pf==4*pb+4 and qf==4*qb-14
                assert delta2>=0 and inicial2>=0
                conteo["extremos de pendientes"]+=1
    for B in range(1,22):
        techo_coef=max([Q(1)]+[Q(i*(B+2-i),2*B) for i in range(3,6)])
        assert (Q(5,2)-techo_coef)*228>22
    assert 22-2*(9-4)+2-14==0

def cinco(u,d,h,j,c):
    # Aplicar (5) a la recta que tiene h unitarios y j dobles.
    v=u-h;z=d-j
    s=v+z;k=v+2*z
    W=u+2*d-4
    K=min(k,W)
    return max(v*(j-1)+u*z-(max(2,c)*K)//2,
               h*s-comb(s,2)+v*(h+j-1),
               (h-2)*z+v*(h+j-2),
               techo((h-1)*k,3)+v*(h+j-1),
               techo(v*W+(h-c)*K,3))

def directo(u,a,z,b):
    v=u-a;c=min(a,v+1)
    W=u+2*(b+z)-4;K=min(W,v+2*z)
    F=cinco(u,b+z,a,b,c)
    # F+3 max(0,F-X) es el máximo entre F y 4F−3X.
    X=K+v*(2*a+v-2)
    demanda=max(W+K-2,min(2*(W+K)-7,techo(2*(W+K)-7+3*X,4)))
    return F>=demanda

def primeros():
    for u in range(9,40):
        for a in range(2,u+1):
            v=u-a
            for z in range(max(6-v,0),112):
                inf=max(0,3-z)
                sup=bmax(v,z)
                conteo["tuplas"]+=sup-inf+1
                if v<=5:
                    for b in range(inf,sup+1):
                        if not directo(u,a,z,b):yield u,a,z,b
                else:
                    # Si v>=6 y K=k es constante, las cinco cotas no redondeadas
                    # crecen al menos cuatro por cada doble añadido. El umbral para F
                    # crece como máximo cuatro unidades. Se resuelve por bisección.
                    if a+2*inf<4:
                        if not directo(u,a,z,inf):yield u,a,z,inf
                        inf+=1
                    l=inf;r=sup+1
                    while l<r:
                        h=(l+r)//2
                        if directo(u,a,z,h):r=h
                        else:l=h+1
                    if l<=sup:assert directo(u,a,z,l)
                    if l>inf:assert not directo(u,a,z,l-1)
                    for b in range(inf,l):yield u,a,z,b

def por_masa(u,a,z,b):
    d=z+b;v=u-a;k=v+2*z
    W=u+2*d-4;K=min(W,k)
    c=min(a,v+1)
    F0=cinco(u,d,a,b,c)
    # Enumerar contenidos de una recta máxima y agrupar directamente por masa.
    relevos={}
    for h,j in product(range(a+1),range(d+1)):
        B=h+2*j-4
        if B<=0 or B<W-K or u+d-h-j<6:continue
        if B>W-K and (h>c or j>z+1):continue
        F=cinco(u,d,h,j,min(a,u-h+1))
        relevos[B]=min(relevos.get(B,F),F)
    for B,F1 in sorted(relevos.items()):
        conteo["tuplas con masa admisible"]+=1
        numerador=max([2*B]+[i*(B+2-i) for i in range(3,c+1)])
        F2=v*(b-1)+u*z-(numerador*K)//(2*B)
        F=max(F0,F1,F2)
        g=max(0,F+v-K-v*(2*a+v-1))
        T=W-B
        assert T>=6 and F>=W+T-2, (u,a,z,b,B,F,g)
        if W%2:
            mu=max([1]+[n for n in (B,W-K) if n%2])
            resto=max(0,T+(B%2)-2*mu-1)
        else:
            resto=g
        L2=2*W+min(2*T,resto)
        zonas=2 if T>=17 else int(T>=11 or min(T,B)>=8)
        usadas=max(0,techo(L2-F-3*g-7,24))
        assert usadas<=zonas,(u,a,z,b,B,F,g,L2,usadas,zonas)
        conteo["necesitan "+str(usadas)+" zonas"]+=1
        if usadas==2:print("Dos zonas (u,a,z,b,B,F,g,T,2L)",u,a,z,b,B,F,g,T,L2)

def precondiciones():
    for u in range(9,40):
        for a in range(2,u+1):
            v=u-a
            for z in range(max(6-v,0),115):
                k=v+2*z
                b=bmax(v,z)+1
                # Extremo menor de b, las cuatro desigualdades aumentan con b.
                assert a+2*b-6>k and a+b-2>=6 and z+b-1>=3
                if z:assert (b-1)*z>=k

if __name__=="__main__":
    assert __debug__
    print("Python",platform.python_version())
    grandes();precondiciones()
    for parametros in primeros():
        conteo["tuplas para refinar"]+=1
        por_masa(*parametros)
    conteo["pasan directamente"]=conteo["tuplas"]-conteo["tuplas para refinar"]
    for k,n in sorted(conteo.items()):print(k,n)
