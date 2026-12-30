"""Comprobaciones independientes de Umbral para tres caídas."""
from pathlib import Path
from itertools import product
from random import Random
from sys import argv
import re

ruta=Path(argv[1] if len(argv)>1 else '..')
rng=Random(30582)

def control(tab):
    a={(i,j):int(v) for j,r in enumerate(tab) for i,v in enumerate(r)}
    for (i,j),v in a.items():
        if v:assert v==1+min(a.get((i+1,j),9),a.get((i,j+1),9))
    return len(a)

def anchos():
    pruebas=celdas=0
    for K in range(6,34):
        def filas(d,h):
            return ['0'*(K-d)+str(i)*d for i in reversed(range(h))]
        for n,m in product(range(1,K+1),repeat=2):
            for h,j in product([3,4],repeat=2):
                celdas+=control(filas(n,h)+filas(m,j))
                pruebas+=1
    print('Pares al borde',pruebas,'celdas',celdas)

def apilar():
    cc=(ruta/'COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md').read_text()
    casillas=[s.split()[2:][::-1] for s in cc.splitlines()
              if re.fullmatch(r'[a-i] \([-,0-9]+\)( [0-3]{6}){24}',s)]
    assert len(casillas)==9
    fondos=[str(3-i%4) for i in range(24)]
    casillas.append([v*6 for v in fondos])
    cc=[]
    for _ in range(32):
        col=rng.choices(casillas,k=rng.randrange(1,7))
        cc.append([''.join(c[i]+f for c in col)+'2100'[i%4]+'1000'[i%4] for i,f in enumerate(fondos)])
    ba='00000 00111 11222 22210 21021 21002'.split()[::-1]
    ba=[[r*j+'100100'[i] for i,r in enumerate(ba)] for j in range(1,9)]
    barras=[]
    for j in range(1,41,2):
        barras.append(['3'*j+'21','2'*j+'10','1'*j+'00','0'*(j+2)])
        barras.append(['2'*j+'1','1'*j+'0','0'*(j+1)])
    a=[r.ljust(46,'0') for r in ['0']]
    grupos=[[f.ljust(46,'0') for f in g] for g in cc+ba+barras]
    celdas=sum(control(a+f+g+a) for f,g in product(grupos,repeat=2))
    print('Pares apilados',len(grupos)**2,'celdas',celdas)

def rangos():
    W=10**23
    for K in range(6,1001):
        if K<460:
            q=10**13*K*K
            assert max(10**12*K**4,10**15*K**3)<=W
            assert 12*max(K*K+K+15*q,K*(10**12*K+K)+2*K+7*K*q)<=W
            assert 5*(W-K+5-2*K*(K-1))>=4*W
            assert 36*W-300*(10**12+1)*K>=25*W
        else:
            assert (109*W+2030+17*10**12*K)*200<=73*W*K
            assert K//4>=115
            assert K-24-6*38-64-2>=4*16
            assert 4*K-4*78-6*182-4*52-2>=4*16
            assert 13*K-4*K-6*(K+1)-4*56-2>=4*16
    for K in (6,999,1000,10**10):
        assert W-K+5>4*(2*10**12*K+K)
        costo=K*(K+1)//2+20*K+4*10**12*K+3*(3*10**12*K+6*K)
        assert costo<2*10**13*K and 60000*costo<W*K
        assert 100*(10**14*K+16*K)*300<=W*K
    print('Umbrales pequeños y extremos de recta larga',995,4)

def grandes():
    W0=10**23
    casos=0
    for K in (10**10+1,10**10+4,10**11,10**20,10**23,10**30,10**99):
        W=max(K,W0)
        u=K//4
        assert (10**16*K+11*K+5*W+72)*60000<=W*K
        for d in [1,2,3,14,45,110,10**6,10**12,2*10**12]:
            q=min(K,85*d*d)
            p=32*q+1024*d
            assert q*q<=100*d*d*K and 42*p*100<=14*d*K
            j4=(d*K+u-3)//(u-2)
            j3=((d+1)*K+u-3)//(u-2)
            jp=(p-1)//((u-2)//7)+1
            z=q+100*d
            jz=(z-1)//((u-1)//5)+1
            assert j4<=6*d and j3<=16*d and max(jp,jz)<=2*d
            assert 8*(3*q+3*j4+18*jp+j3)<=p
            assert 34*d*K>=100*(j4+10*z)
            assert z>=q+j4+2*jz+j3
            assert 4*j4+3*j3+max(24*jp,6*jz)<=10**16
            assert 30000*(10**14*K+4*K+2+200*d)<=W*K
            casos+=1
    print('Perfiles de márgenes grandes',casos)

rangos()
grandes()
anchos()
apilar()
