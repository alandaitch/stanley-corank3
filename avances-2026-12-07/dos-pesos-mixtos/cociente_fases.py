"""Control de CDFX1. Los valores formales son funciones impares arbitrarias."""
from math import gcd
from collections import Counter


def valor(q,nombre,d,k,signo=1):
    h = k%d
    if h and 2*h!=d:
        q[nombre,min(h,d-h)] += signo*(1 if 2*h<d else -1)


def recorrer(c,t,estado,camino):
    d = gcd(c,t)
    a,b,z = estado
    gasto = Counter()
    pasos = 0
    for letra in camino:
        if letra=='T':
            valor(gasto,'g',d,b-z)
            b,z = z,b
            continue
        tau = 1 if letra=='E' else 0
        m = (a-b-tau)%d
        cuenta = 0
        while (a-b-tau)%c!=m:
            r = (b-z-t)%c
            valor(gasto,'g',d,r)
            b,z = (b-r)%c,(z+r)%c
            r = (b-z)%c
            valor(gasto,'g',d,r)
            b,z = (b-r)%c,(z+r)%c
            cuenta += 1
            assert cuenta<c
        pasos += cuenta
        assert m==0 or t+c-(b-z)%c>=c+1+(m-c-1)%c
        valor(gasto,'f',d,m)
        a,b = (a-m)%c,(b+m)%c
    return (a%d,b%d,z%d),gasto,pasos


def segunda(q,nombre,d,i,signo):
    valor(q,nombre,d,i,signo)
    valor(q,nombre,d,i-1,-2*signo)
    valor(q,nombre,d,i-2,signo)


def conmutador(c,t,x,y):
    d = gcd(t,c)
    estado = (x,0,(-y)%c)
    izquierdo,u,i = recorrer(c,t,estado,'EATEAT')
    derecho,v,j = recorrer(c,t,estado,'TEATEA')
    assert izquierdo==derecho==((x-2)%d,1%d,(1-y)%d)
    u.subtract(v)
    ref = Counter()
    segunda(ref,'f',d,x-1,1)
    segunda(ref,'f',d,x+y-1,-1)
    segunda(ref,'g',d,y+1,1)
    assert u==ref
    return i+j


if __name__=='__main__':
    pasos = casos = 0
    for c in range(2,16):
        for t in range(c+2,3*c+1):
            for x in range(c):
                for y in range(c):
                    pasos += conmutador(c,t,x,y)
                    casos += 1
    print('2 <= c <= 15, c+2 <= t <= 3c')
    print('Pares de recorridos',casos)
    print('Ajustes terminales de dos intercambios',pasos)
