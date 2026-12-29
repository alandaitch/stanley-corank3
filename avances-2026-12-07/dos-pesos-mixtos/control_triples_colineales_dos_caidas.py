"""Verificaciones locales de TRIPLES_COLINEALES_DOS_CAIDAS.md. Python 3.10+."""
from collections import Counter
from itertools import combinations
import platform
from control_tres_pesos_dos_caidas import vector, sombra, comprobar_divisores, estadistica

def tablero(pesos,A,otras):
    pares=set(combinations(range(len(pesos)),2))
    largas=[tuple(sorted(A))]+[tuple(sorted(L)) for L in otras]
    for recta in largas:
        lp=set(combinations(recta,2))
        assert lp<=pares
        pares-=lp
    lineas=largas+sorted(pares)
    h=vector(pesos,lineas)
    W=sum(pesos)-4;k=sum(pesos[i] for i in range(len(pesos)) if i not in A)
    assert h[-3]>=h[-4] and h[-3]>=h[-2]
    perdidas=[sum(pesos[i] for i in L)-4 for L in lineas[1:]]
    perdidas=[p for p in perdidas if p>0]
    assert sum(perdidas)<=k
    alturas=[]
    for c in perdidas:
        alturas.extend([W-len(alturas)-c]*c)
    while len(alturas)<k:
        alturas.append(W-len(alturas))
    B={(x,y)for x,t in enumerate(alturas)for y in range(t)}
    assert len(B)==h[-3] and sombra(B)==B
    return h,B,k,W

def verificar(S,h,B,modo):
    assert sombra(sombra(S))==B and len(sombra(S))==h[-2] and len(S)==h[-1]
    comprobar_divisores(S,h)
    estadistica[modo]+=1

def dos_rectas(U,s,z):
    w=[1]*U+[3]*s+([z] if z else [])
    comun=[U+s]if z else []
    A=list(range(U))+comun
    P=list(range(U,U+s))+comun
    h,B,k,W=tablero(w,A,[P])
    assert k==3*s and W==U+k+z-4
    assert h[-1]==U*s-(z==0)
    assert h[-3]-h[-2]==U*s+z-3
    assert h[-2]-h[-1]==U*s-2*(z==0)-(z==1)
    S={(x,y)for x,y in B if y<U-3 and x%3==2}
    l=k+z-3
    S.update((x,U-1)for x in range(l))
    if z<3:S.add((l,U-2))
    if z<2:S.add((l+1,U-3))
    verificar(S,h,B,"dos rectas z="+str(z))
    # Comprobación de restitución de un triple, después de transponer.
    w1=[1]*U+[3]*(s+1)+([z]if z else [])
    A1=list(range(U))+([U+s+1]if z else [])
    P1=list(range(U,U+s+1))+([U+s+1]if z else [])
    h1,B1,k1,W1=tablero(w1,A1,[P1])
    S1={(x+3,y)for x,y in S}|{(2,y)for y in range(U)}
    verificar(S1,h1,B1,"restitución de triples")

def ejercicio(u,d,t,v,f,g,criterio):
    # A con u unitarios, d dobles, t triples, luego v unitarios, f dobles y g triples.
    pesos=[1]*u+[2]*d+[3]*t+[1]*v+[2]*f+[3]*g
    A=list(range(u+d+t))
    assert not (g and t>1) and t+g>0
    h,B,k,W=tablero(pesos,A,[tuple(range(len(pesos)-g,len(pesos)))] if g>=3 else [])
    T=h[-1];D=h[-3]-h[-2];J=h[-2]-T
    assert J>=D>=0
    F=2*T-J
    S=set(B)
    if criterio==4:
        y=2*D-J;x=J-D
        assert y>0 and 3*((y+k-1)//k)<=W-k and T-D>=W+4*k
        a=0
        while y:
            l=min(y,k)
            S.difference_update((i,z)for i in range(k-l,k)for z in [a,a+1])
            y-=l;a+=3
        Q=sorted((i,j) for i,j in B if i%2 and j>=a and (j-a)%2)
        assert len(Q)>=x
        for i,j in Q[:x]:
            S.difference_update({(i,j-1),(i-1,j),(i-1,j-1)})
    if criterio==5:
        x=min(D,J-D);y=D-x;l=J-D-x
        assert 2*(T-J)+x>=2*(k*k+7*k)
        a=0
        while x:
            m=min(k//2,x)
            for i in range(m):S.difference_update({(2*i,a),(2*i+1,a),(2*i,a+1)})
            a+=2;x-=m
        while y:
            m=min(k,y)
            S.difference_update((i,z)for i in range(k-m,k)for z in [a,a+1])
            a+=3;y-=m
        while l:
            m=min(k,l)
            S.difference_update((i,a)for i in range(m))
            a+=2;l-=m
        assert a<=W-k
    if criterio==3:
        assert J>=2*D and F>=W+k and F+3*(J-2*D)>=2*(W+k)
        Q=sorted(((i,j)for i,j in B if i%2 and j%2),key=lambda ij:(sum(ij),ij))
        assert len(Q)>=D
        S=set(Q[:D]);C=B-{(i-dx,j-dy)for i,j in S for dx in range(2)for dy in range(2)}
        opciones=[]
        for clase in range(3):
            V={(i,j)for i,j in C if(i+2*j)%3==clase}
            opciones.append(V | (C-sombra(V)))
        V=min(opciones,key=len)
        assert len(V)<=T-D<=len(C)
        S.update(V)
        S.update(sorted(C-V)[:T-len(S)])
    verificar(S,h,B,"criterio "+str(criterio))
    if g==0:
        h1,B1,_,_=tablero(pesos[:len(A)]+[2]+pesos[len(A):],list(range(len(A)+1)),[])
        S1={(x,y+2)for x,y in S}
        S1.update((x,1)for x in range(1,2*f,2))
        S1.update((x,1)for x in range(2*f,k))
        verificar(S1,h1,B1,"restitución de dobles")

if __name__=="__main__":
    assert __debug__
    print("Python",platform.python_version())
    for U in [8,11,22]:
        for s in [8,9,12]:
            for z in range(4):dos_rectas(U,s,z)
    for t in [1,2,3,5]:
        ejercicio(70,8,t,10,0,0,3)
    for z in [1,2,3]:
        ejercicio(90,0,0,7-z,0,z+1,4)
    for z in [1,2,3]:
        ejercicio(110,0,0,8-z,0,z,5)
    for k,v in sorted(estadistica.items()):print(k,v)
