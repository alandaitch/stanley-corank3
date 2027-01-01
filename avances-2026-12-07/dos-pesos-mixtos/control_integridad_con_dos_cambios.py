"""Controles locales de los dos cambios de destino."""
from itertools import product
from collections import Counter

def dos():
    casos=Counter()
    for t,A,B in product((-1,1),(0,1),(0,1)):
        pasos=A+t,A-t,B-t,B+t
        if min(pasos)<0:
            casos['negativo']+=1
            continue
        assert A==B==1 and (pasos[0]==2 or pasos[2]==2)
        casos['repetición']+=1
    print('Caso dos',dict(casos))

def tres():
    cuenta=Counter()
    for d in range(3,9):
        for i,j in product(range(d),repeat=2):
            if j<=i:
                continue
            # Todas las duraciones entre i+1 y j, activas en j.
            for birth in range(i+1,j+1):
                for death in range(j,d):
                    for k in set(range(d))-{i,j}:
                        for v,rho in product(range(2),range(-1,2)):
                            N=int(birth<=k<=death)
                            p=(1,v)
                            q=(0,N)
                            pp=(0,v-rho)
                            qq=(1,N+rho)
                            if min(pp+qq)<0:
                                continue
                            mul=lambda a:a[0]*a[1]
                            dif=mul(pp)+mul(qq)-mul(p)-mul(q)
                            assert dif==-v+N+rho
                            if k<i and dif==0:
                                assert pp[1]==0
                                cuenta['anterior']+=1
                            if i<k<j:
                                assert -dif<=1
                                cuenta['intermedia']+=1
                            if k>j and j==i+1 and pp[1]>=1:
                                assert -rho<2
                                cuenta['destino posterior']+=1
    print('Caso tres',dict(cuenta))

if __name__=='__main__':
    dos()
    tres()
