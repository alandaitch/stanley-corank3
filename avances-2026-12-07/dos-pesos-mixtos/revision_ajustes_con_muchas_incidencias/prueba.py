"""Verificaciones auxiliares, con Python 3 y aserciones activas."""
from pathlib import Path
from sys import argv
from itertools import product
from collections import Counter
import re

CC=(Path(argv[1] if len(argv)>1 else '..')/'COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md').read_text()
def comprobar(filas):
    # Recibe las filas desde abajo y agrega marcas sobre los bordes.
    a={(i,j):int(v) for j,s in enumerate(filas) for i,v in enumerate(s)}
    b={}
    for i,j in sorted(a,reverse=True):
        b[i,j]=0 if not a[i,j] else 1+min(b.get((i+1,j),0),b.get((i,j+1),0))
    assert a==b
    c=Counter(a.values())
    return c[1],c[2],c[3]

def piezas():
    piezas={}
    for s in CC.splitlines():
        if not re.fullmatch(r'[a-i] \([-,0-9]+\)( [0-3]{6}){24}',s):continue
        n,t,*a=s.split()
        delta=tuple(map(int,t[1:-1].split(',')))
        piezas[n]=(a[::-1],delta)
    assert len(piezas)==9
    n=0
    for iz,de in product(piezas,repeat=2):
        l,c=piezas[iz]
        r,d=piezas[de]
        u=[l[i]+str(3-i%4)+r[i]+str(3-i%4)+'2100'[i%4]+'1000'[i%4] for i in range(24)]
        assert comprobar(u)==tuple(x+y+z for x,y,z in zip(c,d,(96,90,84)))
        n+=1
    print('Parejas de correcciones de CC',n)
    f='00000 00111 11222 22210 21021 21002'.split()[::-1]
    for k in range(1,19):
        fila=[s*k+'100100'[i] for i,s in enumerate(f)]
        assert comprobar(fila)==(9*k+2,10*k,0)
    for d in range(1,23):
        assert comprobar(['3'*d+'21','2'*d+'10','1'*d+'00','0'*(d+2)])==(d+2,d+1,d)
        assert comprobar(['2'*d+'1','1'*d+'0','0'*(d+1)])==(d+1,d,0)
    assert comprobar(['101','110','011','100'])==(7,0,0)
    print('Bloques de BA',18,'grupos de columnas',44,'pieza de siete unos',1)

def parametros():
    total=0
    for K in [6,7,8,9,37,998,999,1000,10**30,10**40]:
        D=2*10**7*K
        for d,t,dp,r,z in product([0,1,K-1,K],[0,K],[0,K+1],[1,10**7*K-1],[-1,0,2*K+1]):
            for G in sorted({0,1,2,max(0,K-d),K+1-d}):
                if d+G>K+1:continue
                e=int(d+G==1)
                q=(d+G-e)%2
                p=(d+G-e-3*q)//2
                f4=r+z
                for X,L0,V in [(-1,1,0),(0,0,7*K),(10*K,17*K*K,10**70)]:
                    s=10**12*K; k=10**12*K
                    L=L0+r
                    F=X+s+L
                    C=2*k+s+V+d-f4
                    J=C+L0+V+dp-t
                    H2=2*(k+C+J)+F+J
                    A2=H2+2*(G+p+3*q)
                    k1=k+p+2*q
                    xi2=4*(F+J)-A2+4*k1
                    ea=H2-12*k-X-4*L-6*s-8*V
                    ec=C-2*k-s-V
                    ej=J-2*k-s-2*V-L
                    assert (ea,ec,ej)==(-8*r+5*(d-z)+3*(dp-t),d-f4,d-f4+dp-t-r)
                    assert abs(ea)<10*D and max(abs(ec),abs(ej))<5*D
                    assert A2-12*k1-X-4*L-6*s-8*V==ea+2*(G-5*p-9*q)
                    assert abs(G-5*p-9*q)<10*K
                    ex=xi2-3*X-4*L-2*s
                    assert ex==-d+z+dp-t+2*(p+q-G)
                    assert abs(ex)<40*K and s>=25000*D and k1>=5000*D
                    total+=1
    print('Sustituciones y tolerancias',total)

def anchos():
    n=0
    for K in range(6,1000):
        W=10**25*K**4
        B=W-K
        assert 2*10**13*K*K*60000<W*K
        assert 4*(K//3)>=K
        assert 100*(6*K+3*(K//3))*99>51*100*12*K
        for d in range(6):
            b=B+(d==1)
            h=6+(b-6)%12
            assert 6<=h<=17 and (b-h)%12==0
            assert K*(K+1)+K*h<=50*2*10**7*K
            assert K*(13+4*10**12*K+3*3*10**12*K+3*6*K)+K*(K+1)//2<=2*10**13*K*K
            n+=1
    print('Extremos del caso de ancho pequeño',n)

def muchos():
    n=0
    for K in (10**40,10**40+1,10**71+7):
        u=K//4
        def finales(d):
            assert d>=0
            return (d+(u-3))//(u-2)
        assert 7*10**30+2<=u and 10**35<=u-2 and 5*10**28+1<=u
        assert 42*10**30<10**35
        assert 24+7*10**14<=10**16 and 64*10**27<=10**30
        for k,a,b in product([10**35,10**12*K-1],[-10**27,0,3*10**12*K],[-10**27,0,K+1]):
            j4=finales(k-42*10**30)
            j3=finales(max(a,0))
            cp=k+j4+max(a,0)
            jp=k+2*j4+max(a,0)+j3
            assert abs(k+a-cp-6)<4*10**27
            assert abs(k+a+min(0,b)-jp-12)<4*10**27
            assert k+a+b-(k+a+min(0,b))==max(0,b)
            n+=1
        for k,a in product([1,10**35-1],[1,K,3*10**12*K]):
            j3=finales(a-1)
            assert k+1+(a-1)==k+a and k+2+(a-1)+j3<=k+a+a
            n+=1
        for k,a,b in product([1,10**35-1],[K//3,3*10**12*K],[-10**27,K+1]):
            q=10**28
            otros=a-1-10*q
            j3=finales(otros)
            assert k+1+10*q+otros==k+a
            faltan=k+a+b-(k+2+9*q+2+otros+j3)
            assert 0<=faltan==b+q-3-j3<=2*K
            n+=1
        for W in [K,2*K,10**26*K**4]:
            assert W*K>=60000*(10**16*K+11*K+5*W+72)
            assert W*K>=30000*(10**14*K+16*K)
    print('Cuentas para K grande',n)

piezas()
parametros()
anchos()
muchos()
