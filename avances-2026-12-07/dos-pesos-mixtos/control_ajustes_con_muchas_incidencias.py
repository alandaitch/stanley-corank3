"""Control de la construcción de Ajustes. Python 3, aserciones activas."""
from pathlib import Path
import re
from itertools import product
from random import Random

def comprobar(rows):
    counts=[0]*4
    arriba=[8]*len(rows[0])
    for r in rows:
        e=8
        for x in range(len(r)-1,-1,-1):
            e=min(e,arriba[x])+1 if r[x]!='0' else 0
            assert e==int(r[x])
            counts[e]+=1
            arriba[x]=e
    return tuple(counts[1:])

def bloques():
    cc=Path(__file__).with_name('COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md').read_text()
    piezas=re.findall(r'^[a-i] \([-0-9,]+\) ([0-3 ]+)$',cc,flags=re.M)
    assert len(piezas)==9
    n=0
    for fila in piezas:
        for m in range(1,10):
            rows=[(r+str(i%4))*m+'0012'[i%4]+'0001'[i%4]+'00' for i,r in enumerate(fila.split())]
            j,c,k=comprobar(rows)
            for d,v,z in zip('123',(j,c,k),[12,6,0]):
                assert v==fila.count(d)*m+6*m+z
            n+=1
    print('Final de las posiciones de ajuste',n)
    for m in range(1,101):
        trozo='00000 00111 11222 22210 21021 21002'.split()
        def unir(cola):
            return [r*m+c+'00' for r,c in zip(trozo,cola)]
        assert comprobar(unir('001001'))==(9*m+2,10*m,0)
        try:
            comprobar(unir('000001'))
        except AssertionError:
            pass
        else:
            raise ValueError('El final sin el segundo uno no protege el borde.')
        assert comprobar([i*m+j+'0' for i,j in zip('0123',['00','00','10','21'])])==(m+2,m+1,m)
        assert comprobar([i*m+j+'0' for i,j in zip('012','001')])==(m+1,m,0)
    print('Tamaños de filas de columnas y de dibujos con el final corregido',100)

def capacidades():
    n=0
    for w in range(6,401):
        assert 4*(w//3)>=w
        for j in range(6*w+3*(w//3)+1):
            extras=max(j-6*w,0)
            uso=7*extras
            assert uso<=j<=uso+(12*w-12*extras)//2
            n+=1
    print('Objetivos de unos en doce filas',n)
    n=0
    for K in [6,7,999,1000,1001]+[10**a for a in [4,10,29,40,52]]:
        W=10**25*K**4
        assert W*K>60000*2*10**13*K*K
        for d,g in product([0,1,K//2,K],repeat=2):
            eps=int(d+g==1)
            q=(d+g-eps)%2
            p=(d+g-eps-3*q)//2
            assert p>=0 and abs(g-5*p-9*q)<10*K
            for dif,e,t in product([-1,2*K+1],[0,K+1],[0,K]):
                # Doble error en xi, tras sustituir (2).
                assert abs(-d+dif+e-t-2*g+2*p+2*q)<40*K
                n+=1
    print('Extremos de los errores de área y de xi',n)

def incidencias():
    rng=Random(74)
    n=0
    for K in [10**40,10**42,10**89]:
        u=K//4
        for k in [1,10**35-1,10**35,10**12*K-1]:
            for _ in range(200):
                tau=rng.randrange(10**27)
                if k>=10**35:
                    a=rng.randint(-tau,3*10**12*K)
                    b=rng.randint(-tau,K)
                    r3=(max(0,a)+u-3)//(u-2)
                    r4=(k-42*10**30+u-3)//(u-2)
                    dc=a-max(0,a)-6-r4
                    dj=a+min(b,0)-max(0,a)-12-2*r4-r3
                    assert 8*(abs(dc)+abs(dj))<=10**30
                    assert 24+3*r3+4*r4<=10**16
                else:
                    a=rng.randint(K//3,3*10**12*K)
                    b=rng.randint(-tau,K)
                    q=10**28
                    r3=(a-1-10*q+u-3)//(u-2)
                    assert r3>=0 and 10+3*r3<=10**16
                    assert 0<=b+q-3-r3<=2*K
                n+=1
    print('Perfiles de la zona inferior',n)

if __name__=='__main__':
    bloques()
    capacidades()
    incidencias()
